"""
RULER OVERLAY
Overlay a calibrated ruler and subtle measurement grid onto a reference image before
modelling so part sizes and positions are read from ticks instead of eyeballed.

python scripts/ruler_overlay.py --ref ref/front.png --out ref/front_ruler.png
python scripts/ruler_overlay.py --ref ref/front.png --out ref/front_ruler.png --height-m 1.85 --ground-frac 0.04 --subject-frac 0.88

Needs Pillow (pip install pillow). Draws 0-100% normalized ticks (every 10% major, 5% minor)
along the top and left borders. When --height-m is given, also prints a meter ruler on the
right edge anchored at the ground line.
"""
import argparse
import os
from PIL import Image, ImageDraw, ImageFont


def load_font(size):
    for name in ("DejaVuSansMono.ttf", "consola.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def build_ruler_overlay(ref_path, out_path, step_pct=10, height_m=None, ground_frac=0.04, subject_frac=0.88):
    src = Image.open(ref_path).convert("RGBA")
    w, h = src.size
    margin_l = max(56, int(w * 0.06))
    margin_t = max(44, int(h * 0.05))
    margin_r = max(68, int(w * 0.07)) if height_m else 16
    margin_b = 16

    canvas = Image.new("RGBA", (w + margin_l + margin_r, h + margin_t + margin_b), (28, 28, 32, 255))
    canvas.paste(src, (margin_l, margin_t), src)

    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = load_font(max(11, min(18, int(min(w, h) * 0.018))))

    major_grid = (255, 80, 80, 95)
    minor_grid = (255, 80, 80, 40)
    tick_col = (240, 240, 245, 255)
    meter_col = (110, 235, 190, 255)

    # Border around image area
    draw.rectangle([margin_l, margin_t, margin_l + w, margin_t + h], outline=tick_col, width=1)

    minor_step = max(1, step_pct // 2)

    # X axis (0..100%)
    for pct in range(0, 101, minor_step):
        x = margin_l + int(round(w * pct / 100.0))
        is_major = (pct % step_pct == 0)
        if 0 < pct < 100:
            draw.line([(x, margin_t), (x, margin_t + h)], fill=major_grid if is_major else minor_grid, width=1)
        tick_h = 10 if is_major else 5
        draw.line([(x, margin_t - tick_h), (x, margin_t)], fill=tick_col, width=1)
        if is_major:
            draw.text((x - 10, max(4, margin_t - tick_h - 16)), f"{pct}%", fill=tick_col, font=font)

    # Y axis (0% at bottom -> 100% at top for natural elevation reading)
    for pct in range(0, 101, minor_step):
        y = margin_t + h - int(round(h * pct / 100.0))
        is_major = (pct % step_pct == 0)
        if 0 < pct < 100:
            draw.line([(margin_l, y), (margin_l + w, y)], fill=major_grid if is_major else minor_grid, width=1)
        tick_w = 10 if is_major else 5
        draw.line([(margin_l - tick_w, y), (margin_l, y)], fill=tick_col, width=1)
        if is_major:
            draw.text((6, y - 7), f"{pct}%", fill=tick_col, font=font)

    # Optional real-world meter ruler on the right edge
    if height_m and height_m > 0 and subject_frac > 0:
        ground_y = margin_t + h - int(round(h * ground_frac))
        px_per_m = (h * subject_frac) / height_m
        draw.line([(margin_l, ground_y), (margin_l + w, ground_y)], fill=(110, 235, 190, 140), width=2)
        step_m = 0.1 if height_m <= 1.2 else (0.25 if height_m <= 3.0 else (0.5 if height_m <= 8.0 else 1.0))
        m = 0.0
        while m <= height_m * 1.15:
            y = int(round(ground_y - m * px_per_m))
            if margin_t <= y <= margin_t + h:
                draw.line([(margin_l + w, y), (margin_l + w + 10, y)], fill=meter_col, width=2)
                draw.text((margin_l + w + 14, y - 7), f"{m:.2f}m", fill=meter_col, font=font)
            m = round(m + step_m, 4)

    out_img = Image.alpha_composite(canvas, overlay).convert("RGB")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    out_img.save(out_path)
    print(f"Saved ruler overlay ({out_img.width}x{out_img.height}) -> {out_path}")


def main():
    p = argparse.ArgumentParser(description="Overlay a calibrated measurement ruler onto a reference image.")
    p.add_argument("--ref", required=True, help="Path to reference image")
    p.add_argument("--out", required=True, help="Output PNG path")
    p.add_argument("--step-pct", type=int, default=10, help="Major percentage grid step (default 10)")
    p.add_argument("--height-m", type=float, default=None, help="Optional real subject height in meters")
    p.add_argument("--ground-frac", type=float, default=0.04, help="Ground line height from bottom (0..1)")
    p.add_argument("--subject-frac", type=float, default=0.88, help="Subject height fraction of image (0..1)")
    args = p.parse_args()
    build_ruler_overlay(
        args.ref,
        args.out,
        step_pct=args.step_pct,
        height_m=args.height_m,
        ground_frac=args.ground_frac,
        subject_frac=args.subject_frac,
    )


if __name__ == "__main__":
    main()
