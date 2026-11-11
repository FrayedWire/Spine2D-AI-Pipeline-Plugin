import cv2
import numpy as np
import os

files = sorted([f for f in os.listdir('duck_parts') if f.endswith('.png')])
lines = []
for fname in files:
    path = os.path.join('duck_parts', fname)
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    h, w = im.shape[:2]
    alpha = im[:, :, 3]
    opaque = im[alpha > 100]
    if len(opaque) > 0:
        mean_b = int(opaque[:, 0].mean())
        mean_g = int(opaque[:, 1].mean())
        mean_r = int(opaque[:, 2].mean())
        color_str = f"R={mean_r:3d}, G={mean_g:3d}, B={mean_b:3d}"
    else:
        color_str = "transparent"
    lines.append(f"{fname:30s} | {w:3d}x{h:3d} | {color_str}")

print("\n".join(lines))

