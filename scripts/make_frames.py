"""Generate a tiny 2D test scene as a PNG frame sequence.

Deterministic, no external assets, no fonts beyond Pillow's built-in default.
Usage: python3 make_frames.py [outdir] [frames] [width] [height]
"""
import math
import os
import sys

from PIL import Image, ImageDraw

outdir = sys.argv[1] if len(sys.argv) > 1 else "frames"
nframes = int(sys.argv[2]) if len(sys.argv) > 2 else 48
W = int(sys.argv[3]) if len(sys.argv) > 3 else 960
H = int(sys.argv[4]) if len(sys.argv) > 4 else 540
os.makedirs(outdir, exist_ok=True)

GROUND = H - 80
for i in range(nframes):
    t = i / nframes  # 0..1 over the shot
    img = Image.new("RGB", (W, H), (18, 20, 28))
    d = ImageDraw.Draw(img)

    # sky gradient
    for y in range(0, GROUND, 6):
        k = y / GROUND
        d.rectangle([0, y, W, y + 6], fill=(int(18 + 40 * k), int(20 + 55 * k), int(28 + 80 * k)))

    # ground line + parallax posts
    d.rectangle([0, GROUND, W, H], fill=(30, 32, 40))
    d.line([0, GROUND, W, GROUND], fill=(120, 180, 220), width=2)
    for p in range(6):
        x = int(((p / 6) - t * 0.5) % 1.0 * W)
        d.rectangle([x, GROUND - 40, x + 6, GROUND], fill=(60, 66, 80))

    # bouncing ball with squash and stretch
    phase = math.sin(2 * math.pi * t * 2)
    cy = GROUND - 60 - abs(phase) * (H * 0.45)
    squash = 1.0 + 0.25 * (1 - abs(phase))
    rx, ry = 40 * squash, 40 / squash
    cx = W * (0.15 + 0.7 * t)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(240, 120, 90), outline=(255, 220, 200), width=3)

    # rotating square
    ang = 2 * math.pi * t * 3
    sq = 30
    cx2, cy2 = W * 0.8, H * 0.28
    pts = [
        (cx2 + sq * math.cos(ang + k * math.pi / 2), cy2 + sq * math.sin(ang + k * math.pi / 2))
        for k in range(4)
    ]
    d.polygon(pts, fill=(90, 200, 170), outline=(220, 255, 240))

    # frame counter
    d.text((16, 14), f"frame {i + 1:03d}/{nframes}", fill=(235, 235, 240))
    d.text((16, 32), f"{W}x{H}  test scene", fill=(150, 155, 170))

    img.save(os.path.join(outdir, f"f_{i:04d}.png"))

print(f"wrote {nframes} frames to {outdir} at {W}x{H}")
