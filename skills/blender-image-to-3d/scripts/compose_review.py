"""
COMPOSE REVIEW
Build one compare sheet from a reference image and a review render, and measure the
silhouette match numerically so iteration is driven by numbers, not impressions.

python scripts/compose_review.py --ref ref/front.png --render review/02_blockout/clay_ref.png \
  --out review/02_blockout/compare_ref.png --overlay 0.5 --gameplay-px 128 --measure

Needs Pillow (pip install pillow). Renders from review_render.py have transparent backgrounds,
which gives an exact render mask. The reference mask uses its alpha channel when present,
otherwise the corner colour is treated as background (works for plain-background concepts,
approximate for photos: crop or matte those first).

Visual panels:
  REF | RENDER | OVERLAY | DIFF (Green=match, Red=render overhang, Blue=ref missing) | GAMEPLAY

--measure prints and saves JSON: silhouette aspect ratios, IoU, overhang/missing pixel %,
and per-band (top-to-bottom 0..9) width, left-edge, right-edge, and center-X diffs so
horizontal shifts and one-sided errors are caught immediately.
"""
import argparse, json, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

GREY = (110, 110, 110, 255)
DIFF_BG = (38, 38, 42, 255)
DIFF_MATCH = (55, 195, 95, 255)      # Green: ref & render overlap
DIFF_OVERHANG = (235, 65, 65, 255)   # Red: render sticks out past ref (too wide/tall)
DIFF_MISSING = (65, 155, 245, 255)   # Blue: ref missing from render (too thin/short)


# MASKS

def load(path):
    return Image.open(path).convert("RGBA")


def render_mask(img, thresh=16):
    return img.getchannel("A").point(lambda v: 255 if v > thresh else 0)


def ref_mask(img, tol=40):
    a = img.getchannel("A")
    lo, hi = a.getextrema()
    if lo < 250:
        return a.point(lambda v: 255 if v > 16 else 0)
    rgb = img.convert("RGB")
    w, h = rgb.size
    pads = [rgb.crop(b) for b in ((0, 0, 8, 8), (w - 8, 0, w, 8), (0, h - 8, 8, h), (w - 8, h - 8, w, h))]
    px = [p.getpixel((x, y)) for p in pads for x in range(p.width) for y in range(p.height)]
    bg = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
    diff = ImageChops.difference(rgb, Image.new("RGB", (w, h), bg)).convert("L")
    return diff.point(lambda v: 255 if v > tol else 0)


def bbox_of(mask):
    return mask.getbbox()


def crop_pad(img, mask, pad_frac=0.03):
    b = bbox_of(mask)
    if not b:
        return img, mask
    w, h = b[2] - b[0], b[3] - b[1]
    p = int(max(w, h) * pad_frac)
    box = (max(0, b[0] - p), max(0, b[1] - p), min(img.width, b[2] + p), min(img.height, b[3] + p))
    return img.crop(box), mask.crop(box)


def fit_height(img, height, resample=Image.LANCZOS):
    s = height / img.height
    return img.resize((max(1, int(round(img.width * s))), height), resample)


def over_grey(img):
    bg = Image.new("RGBA", img.size, GREY)
    return Image.alpha_composite(bg, img)


def load_font(size=18):
    for name in ("DejaVuSansMono.ttf", "consola.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


# ALIGNED DIFF & MEASURE

def align_masks(m_ref, m_ren, height=256):
    """Crop both masks to their silhouette bboxes, fit to identical height, and center horizontally."""
    br, bn = bbox_of(m_ref), bbox_of(m_ren)
    if not br or not bn:
        return None, None
    r = fit_height(m_ref.crop(br), height, resample=Image.NEAREST)
    n = fit_height(m_ren.crop(bn), height, resample=Image.NEAREST)
    w = max(r.width, n.width)

    def centre(m):
        c = Image.new("L", (w, height), 0)
        c.paste(m, ((w - m.width) // 2, 0))
        return c

    return centre(r), centre(n)


def build_diff_panel(m_ref, m_ren, height, bands=10):
    """Render a color-coded diff image with band markers (0..bands-1 top to bottom)."""
    r_al, n_al = align_masks(m_ref, m_ren, height=height)
    if r_al is None:
        return None
    w, h = r_al.size
    out = Image.new("RGBA", (w, h), DIFF_BG)
    ra, na, oa = r_al.load(), n_al.load(), out.load()
    for y in range(h):
        for x in range(w):
            pr = ra[x, y] > 127
            pn = na[x, y] > 127
            if pr and pn:
                oa[x, y] = DIFF_MATCH
            elif pn and not pr:
                oa[x, y] = DIFF_OVERHANG
            elif pr and not pn:
                oa[x, y] = DIFF_MISSING

    draw = ImageDraw.Draw(out)
    font = load_font(max(12, min(16, height // 48)))
    for i in range(bands):
        y_top = int(i * h / bands)
        y_mid = int((i + 0.5) * h / bands)
        if i > 0:
            draw.line([(0, y_top), (w, y_top)], fill=(255, 255, 255, 55), width=1)
        draw.text((4, max(0, y_mid - 7)), f"b{i}", fill=(245, 245, 245, 220), font=font)
    return out


def profile(mask, bands=10, height=256):
    """Widths and left/right/center X positions (normalized by silhouette height) at band centres."""
    b = bbox_of(mask)
    if not b:
        return None
    m = fit_height(mask.crop(b), height, resample=Image.NEAREST)
    px = m.load()
    cx_mid = m.width / 2.0
    widths, lefts, rights, centers = [], [], [], []
    for i in range(bands):
        y = int((i + 0.5) * height / bands)
        xs = [x for x in range(m.width) if px[x, y] > 127]
        if xs:
            x0, x1 = min(xs), max(xs)
            widths.append(round((x1 - x0 + 1) / height, 4))
            lefts.append(round((x0 - cx_mid) / height, 4))
            rights.append(round((x1 - cx_mid) / height, 4))
            centers.append(round(((x0 + x1) * 0.5 - cx_mid) / height, 4))
        else:
            widths.append(0.0)
            lefts.append(0.0)
            rights.append(0.0)
            centers.append(0.0)
    return {
        "aspect_w_over_h": round(m.width / height, 4),
        "band_widths": widths,
        "band_left": lefts,
        "band_right": rights,
        "band_center_x": centers,
        "_img": m,
    }


def mask_metrics(m_ref, m_ren):
    """Return IoU, overhang fraction (render outside ref), and missing fraction (ref outside render)."""
    w = max(m_ref.width, m_ren.width)
    h = max(m_ref.height, m_ren.height)

    def centre(m):
        c = Image.new("L", (w, h), 0)
        c.paste(m, ((w - m.width) // 2, (h - m.height) // 2))
        return c

    a, b = centre(m_ref).load(), centre(m_ren).load()
    inter = union = overhang = missing = 0
    for y in range(h):
        for x in range(w):
            p, q = a[x, y] > 127, b[x, y] > 127
            if p and q:
                inter += 1
                union += 1
            elif q and not p:
                overhang += 1
                union += 1
            elif p and not q:
                missing += 1
                union += 1
    if not union:
        return 0.0, 0.0, 0.0
    return (
        round(inter / union, 4),
        round(overhang / union, 4),
        round(missing / union, 4),
    )


# MAIN

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ref", required=True)
    p.add_argument("--render", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--height", type=int, default=768)
    p.add_argument("--overlay", type=float, default=0.5, help="reference opacity in the overlay panel, 0 disables")
    p.add_argument("--no-diff", action="store_true", help="disable the color-coded Red/Blue/Green diff panel")
    p.add_argument("--gameplay-px", type=int, default=0)
    p.add_argument("--grey", action="store_true")
    p.add_argument("--measure", action="store_true")
    p.add_argument("--ref-tol", type=int, default=40)
    p.add_argument("--no-crop", action="store_true", help="keep full frames instead of cropping to the silhouettes")
    a = p.parse_args()

    ref, ren = load(a.ref), load(a.render)
    rm, nm = ref_mask(ref, a.ref_tol), render_mask(ren)
    if not a.no_crop:
        ref, rm = crop_pad(ref, rm)
        ren, nm = crop_pad(ren, nm)
    if a.grey:
        ref = ImageOps.grayscale(ref).convert("RGBA")
        ren_rgb = ImageOps.grayscale(ren).convert("RGBA")
        ren_rgb.putalpha(ren.getchannel("A"))
        ren = ren_rgb

    H = a.height
    panels = [("REF", fit_height(ref, H)), ("RENDER", fit_height(over_grey(ren), H))]
    if a.overlay > 0:
        rr = fit_height(ref, H).convert("RGBA")
        rn = fit_height(over_grey(ren), H)
        w = max(rr.width, rn.width)
        base = Image.new("RGBA", (w, H), GREY)
        base.paste(rn, ((w - rn.width) // 2, 0), rn)
        top = Image.new("RGBA", (w, H), (0, 0, 0, 0))
        top.paste(rr, ((w - rr.width) // 2, 0))
        top.putalpha(top.getchannel("A").point(lambda v: int(v * a.overlay)))
        panels.append(("OVERLAY %.0f%%" % (a.overlay * 100), Image.alpha_composite(base, top)))
    if not a.no_diff:
        diff_im = build_diff_panel(rm, nm, H, bands=10)
        if diff_im is not None:
            panels.append(("DIFF (R=out B=miss)", diff_im))
    if a.gameplay_px:
        gp = a.gameplay_px
        strip = Image.new("RGBA", (fit_height(ref, gp).width + fit_height(ren, gp).width + 12, H), GREY)
        strip.paste(fit_height(ref, gp), (0, 0))
        strip.paste(fit_height(over_grey(ren), gp), (fit_height(ref, gp).width + 12, 0))
        panels.append(("GAMEPLAY %dpx" % gp, strip))

    gap, label_h = 16, 28
    W = sum(im.width for _, im in panels) + gap * (len(panels) + 1)
    sheet = Image.new("RGBA", (W, H + label_h + gap * 2), (40, 40, 40, 255))
    draw = ImageDraw.Draw(sheet)
    font = load_font(18)
    x = gap
    for name, im in panels:
        draw.text((x, gap // 2), name, fill=(230, 230, 230, 255), font=font)
        sheet.paste(im, (x, label_h + gap), im if im.mode == "RGBA" else None)
        x += im.width + gap
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    sheet.convert("RGB").save(a.out)
    print("sheet", a.out)

    if a.measure:
        pr, pn = profile(rm), profile(nm)
        if not pr or not pn:
            print("MEASURE skipped: empty mask")
            return
        iou_val, overhang_frac, missing_frac = mask_metrics(pr["_img"], pn["_img"])
        w_diff = [round(n - r, 4) for r, n in zip(pr["band_widths"], pn["band_widths"])]
        l_diff = [round(n - r, 4) for r, n in zip(pr["band_left"], pn["band_left"])]
        r_diff = [round(n - r, 4) for r, n in zip(pr["band_right"], pn["band_right"])]
        cx_diff = [round(n - r, 4) for r, n in zip(pr["band_center_x"], pn["band_center_x"])]
        res = {
            "ref": {k: v for k, v in pr.items() if k != "_img"},
            "render": {k: v for k, v in pn.items() if k != "_img"},
            "iou": iou_val,
            "overhang_frac": overhang_frac,
            "missing_frac": missing_frac,
            "band_width_diff": w_diff,
            "band_left_diff": l_diff,
            "band_right_diff": r_diff,
            "band_center_x_diff": cx_diff,
            "aspect_diff": round(pn["aspect_w_over_h"] - pr["aspect_w_over_h"], 4),
        }
        jpath = os.path.splitext(a.out)[0] + ".json"
        with open(jpath, "w") as f:
            json.dump(res, f, indent=2)
        print(
            "IoU %.3f  overhang %.1f%% (RED)  missing %.1f%% (BLUE)  aspect diff %+.3f"
            % (res["iou"], overhang_frac * 100.0, missing_frac * 100.0, res["aspect_diff"])
        )
        print("band width diff  (render - ref, b0..b9):", w_diff)
        print("band left diff   (- = sticks left, + = missing left):", l_diff)
        print("band right diff  (+ = sticks right, - = missing right):", r_diff)
        # Highlight worst 3 directional edge deltas for immediate surgical fixes
        ranked = []
        for i in range(len(w_diff)):
            if abs(l_diff[i]) >= abs(r_diff[i]):
                side = "left overhang" if l_diff[i] < 0 else "left missing"
                ranked.append((abs(l_diff[i]), f"b{i} {side} ({l_diff[i]:+.3f})"))
            else:
                side = "right overhang" if r_diff[i] > 0 else "right missing"
                ranked.append((abs(r_diff[i]), f"b{i} {side} ({r_diff[i]:+.3f})"))
        ranked.sort(key=lambda t: t[0], reverse=True)
        print("worst edges:", ", ".join(s for _, s in ranked[:3]))
        print("measure", jpath)


if __name__ == "__main__":
    main()
