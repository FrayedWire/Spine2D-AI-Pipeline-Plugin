import cv2
import numpy as np
import os

files = sorted([f for f in os.listdir('duck_parts') if f.endswith('.png')])

for idx, f in enumerate(files):
    im = cv2.imread(os.path.join('duck_parts', f), cv2.IMREAD_UNCHANGED)
    h, w = im.shape[:2]
    print(f"[{idx:02d}] {f:30s} shape=({w:3d},{h:3d})")

