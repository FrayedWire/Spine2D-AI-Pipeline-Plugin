import cv2
import numpy as np
import os

files = sorted([f for f in os.listdir('duck_parts') if f.endswith('.png')])

for fname in files:
    im = cv2.imread(os.path.join('duck_parts', fname), cv2.IMREAD_UNCHANGED)
    h, w = im.shape[:2]
    alpha = im[:, :, 3]
    rgb = im[:, :, :3]
    # mean color
    mask = alpha > 100
    if not np.any(mask): continue
    b, g, r = rgb[mask].mean(axis=0)
    
    # check if white, yellow, orange, red, black, etc.
    desc = []
    if r > 200 and g > 200 and b > 200:
        desc.append("white")
    elif r > 180 and g > 140 and b < 100:
        desc.append("yellow")
    elif r > 190 and g < 80 and b < 80:
        desc.append("red")
    elif r > 180 and 80 <= g <= 140 and b < 60:
        desc.append("orange")
    elif r < 60 and g < 60 and b < 60:
        desc.append("black/dark")
    else:
        desc.append(f"color({int(r)},{int(g)},{int(b)})")
        
    print(f"{fname:28s}: {w:3d}x{h:3d}, {' '.join(desc)}")

