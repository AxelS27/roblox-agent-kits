"""
FIND REF CAM
Coarse-to-fine automatic camera calibration against a reference image so `--ref-cam AZ EL LENS`
is measured instead of guessed (prevents warping 3D geometry to compensate for a wrong angle).

blender --background --python scripts/find_ref_cam.py -- \
  --blend asset/asset_master.blend --ref asset/ref/concept.png \
  --collections LOW --out asset/review/ref_cam.json

Optional hints to narrow search (faster when you know the approximate quadrant):
  --init-az 35 --init-el 15 --az-span 60 --el-span 25 --lenses 0,35,50,85

Uses only bpy + numpy (bundled with Blender; no Pillow required). Uses identical camera framing
math as review_render.py so the winning (AZ, EL, LENS) plugs directly into:
  review_render.py --ref-cam <AZ> <EL> <LENS>
"""
import argparse
import json
import math
import os
import sys
import tempfile
import numpy as np


# PURE-NUMPY SILHOUETTE & IoU HELPERS (also unit-testable outside Blender)

def rgba_to_mask(rgba, is_render=False, ref_tol=40.0):
    """Convert float RGBA (H, W, 4) in [0..1] to boolean mask (H, W)."""
    alpha = rgba[:, :, 3]
    if is_render or float(alpha.min()) < 0.98:
        return alpha > (16.0 / 255.0)
    rgb = rgba[:, :, :3] * 255.0
    h, w, _ = rgb.shape
    p = min(8, h, w)
    corners = np.concatenate([
        rgb[:p, :p].reshape(-1, 3),
        rgb[:p, w - p:].reshape(-1, 3),
        rgb[h - p:, :p].reshape(-1, 3),
        rgb[h - p:, w - p:].reshape(-1, 3),
    ], axis=0)
    bg = corners.mean(axis=0)
    diff = np.abs(rgb - bg).mean(axis=2)
    return diff > ref_tol


def crop_and_resize_mask(mask, target_h=128):
    """Tightly crop boolean mask to its foreground bbox and nearest-resize to target_h."""
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        return None
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    sub = mask[y0:y1, x0:x1]
    sh, sw = sub.shape
    tw = max(1, int(round(sw * (target_h / float(sh)))))
    yi = np.clip((np.arange(target_h) * sh / float(target_h)).astype(np.int32), 0, sh - 1)
    xi = np.clip((np.arange(tw) * sw / float(tw)).astype(np.int32), 0, sw - 1)
    return sub[np.ix_(yi, xi)]


def mask_iou_np(m_ref, m_ren):
    """Compute IoU after horizontally centering two same-height boolean masks."""
    if m_ref is None or m_ren is None:
        return 0.0
    h = m_ref.shape[0]
    w = max(m_ref.shape[1], m_ren.shape[1])
    a = np.zeros((h, w), dtype=bool)
    b = np.zeros((h, w), dtype=bool)
    ox_a = (w - m_ref.shape[1]) // 2
    ox_b = (w - m_ren.shape[1]) // 2
    a[:, ox_a:ox_a + m_ref.shape[1]] = m_ref
    b[:, ox_b:ox_b + m_ren.shape[1]] = m_ren
    inter = int(np.logical_and(a, b).sum())
    union = int(np.logical_or(a, b).sum())
    return (inter / float(union)) if union else 0.0


# BLENDER EXECUTION

def load_image_rgba(path):
    import bpy
    img = bpy.data.images.load(os.path.abspath(path), check_existing=False)
    w, h = img.size[0], img.size[1]
    arr = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(arr)
    rgba = arr.reshape((h, w, 4))[::-1, :, :]   # flip bottom-up -> top-down
    bpy.data.images.remove(img)
    return rgba


def parse_args(argv):
    p = argparse.ArgumentParser(description="Find best-matching --ref-cam AZ EL LENS against a reference silhouette.")
    p.add_argument("--blend", required=True, help="Master .blend file")
    p.add_argument("--ref", required=True, help="Reference image path")
    p.add_argument("--collections", default="LOW", help="Comma list of collections to render")
    p.add_argument("--only", default="", help="Optional comma list of object names")
    p.add_argument("--out", default="", help="Optional output JSON path")
    p.add_argument("--init-az", type=float, default=None, help="Approximate azimuth hint (deg)")
    p.add_argument("--init-el", type=float, default=None, help="Approximate elevation hint (deg)")
    p.add_argument("--az-span", type=float, default=60.0, help="Half-width azimuth search around --init-az (deg)")
    p.add_argument("--el-span", type=float, default=25.0, help="Half-width elevation search around --init-el (deg)")
    p.add_argument("--lenses", default="0,35,50,85", help="Comma list of focal lengths in mm (0 = orthographic)")
    p.add_argument("--ref-tol", type=float, default=40.0, help="Corner background diff threshold for opaque refs")
    p.add_argument("--res", type=int, default=160, help="Fast silhouette render resolution (default 160)")
    p.add_argument("--margin", type=float, default=1.15, help="Framing margin (must match review_render.py)")
    return p.parse_args(argv)


def run_blender(a):
    import bpy
    from mathutils import Vector

    script_dir = os.path.dirname(os.path.abspath(__file__))
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    import review_render as rr

    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a.blend))
    scene = bpy.context.scene

    # Reuse exact scope & visibility rules from review_render.py
    ns = argparse.Namespace(collections=a.collections, only=a.only, show_ref=False)
    scope = rr.scope_objects(ns)
    rr.apply_visibility(scene, scope)
    corners, lo, hi = rr.world_corners(scope)
    center = (lo + hi) / 2.0

    # Prepare reference silhouette mask
    ref_rgba = load_image_rgba(a.ref)
    ref_m = crop_and_resize_mask(rgba_to_mask(ref_rgba, is_render=False, ref_tol=a.ref_tol), target_h=128)
    if ref_m is None:
        raise RuntimeError(f"Reference image produced an empty silhouette mask: {a.ref}")

    # Configure ultra-fast Workbench silhouette rendering
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.resolution_x = a.res
    scene.render.resolution_y = a.res
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    sh = scene.display.shading
    sh.light = "FLAT"
    sh.color_type = "SINGLE"
    sh.single_color = (0.0, 0.0, 0.0)
    sh.show_shadows = False
    sh.show_cavity = False
    sh.show_object_outline = False
    try:
        scene.display.render_aa = "OFF"
    except Exception:
        pass

    cam = bpy.data.objects.new("_find_cam", bpy.data.cameras.new("_find_cam"))
    scene.collection.objects.link(cam)
    scene.camera = cam

    lenses = [float(x) for x in a.lenses.split(",") if x.strip() != ""]
    tmp_png = os.path.join(tempfile.gettempdir(), f"find_ref_cam_{os.getpid()}.png")
    cache = {}

    def eval_cam(az, el, lens):
        az = round(az % 360.0, 2)
        el = round(max(-80.0, min(80.0, el)), 2)
        lens = round(max(0.0, lens), 2)
        key = (az, el, lens)
        if key in cache:
            return cache[key]
        dirv = rr.view_direction(az, el)
        rr.fit_camera(cam, corners, center, dirv, a.res, a.res, lens, a.margin)
        scene.render.filepath = tmp_png
        bpy.ops.render.render(write_still=True)
        ren_rgba = load_image_rgba(tmp_png)
        ren_m = crop_and_resize_mask(rgba_to_mask(ren_rgba, is_render=True), target_h=128)
        score = round(mask_iou_np(ref_m, ren_m), 4)
        cache[key] = score
        return score

    # Stage 1: Coarse sweep
    if a.init_az is not None:
        az_vals = [a.init_az + d for d in range(-int(a.az_span), int(a.az_span) + 1, 15)]
    else:
        az_vals = list(range(0, 360, 30))
    if a.init_el is not None:
        el_vals = [a.init_el + d for d in range(-int(a.el_span), int(a.el_span) + 1, 10)]
    else:
        el_vals = [-10, 5, 20, 35]

    coarse = []
    for lens in lenses:
        for el in el_vals:
            for az in az_vals:
                coarse.append((eval_cam(az, el, lens), az % 360.0, el, lens))
    coarse.sort(key=lambda t: t[0], reverse=True)

    # Stage 2a: Fine (az, el) search around top 2 coarse candidates
    fine = list(coarse[:5])
    for _, baz, bel, blens in coarse[:2]:
        for del_ in range(-12, 13, 4):
            for daz in range(-12, 13, 4):
                fine.append((eval_cam(baz + daz, bel + del_, blens), (baz + daz) % 360.0, bel + del_, blens))
    fine.sort(key=lambda t: t[0], reverse=True)

    # Stage 2b: Refine focal length around best (az, el) if perspective
    _, best_az, best_el, best_lens = fine[0]
    if best_lens > 0:
        for dl in (-15, -10, -5, 5, 10, 15):
            cand_l = max(18.0, best_lens + dl)
            fine.append((eval_cam(best_az, best_el, cand_l), best_az, best_el, cand_l))
        fine.sort(key=lambda t: t[0], reverse=True)
        _, best_az, best_el, best_lens = fine[0]

    # Stage 3: Ultra-fine 1-degree polish around best candidate
    polished = list(fine[:5])
    for del_ in range(-3, 4, 1):
        for daz in range(-3, 4, 1):
            polished.append((eval_cam(best_az + daz, best_el + del_, best_lens),
                             (best_az + daz) % 360.0, best_el + del_, best_lens))
    polished.sort(key=lambda t: t[0], reverse=True)

    if os.path.exists(tmp_png):
        os.remove(tmp_png)

    # Deduplicate top results
    top = []
    seen = set()
    for sc, az, el, lens in polished:
        k = (round(az, 2), round(el, 2), round(lens, 2))
        if k not in seen:
            seen.add(k)
            top.append({"iou": sc, "az": k[0], "el": k[1], "lens": k[2]})
        if len(top) >= 5:
            break

    win = top[0]
    result = {
        "blend": os.path.abspath(a.blend),
        "ref": os.path.abspath(a.ref),
        "evaluations": len(cache),
        "best": win,
        "ref_cam_arg": f"--ref-cam {win['az']:.1f} {win['el']:.1f} {win['lens']:.1f}",
        "top5": top,
    }
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as f:
            json.dump(result, f, indent=2)
    print(f"Best camera ({len(cache)} evals): IoU={win['iou']:.4f}  {result['ref_cam_arg']}")
    if a.out:
        print("saved", a.out)
    return result


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    run_blender(parse_args(argv))
