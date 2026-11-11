import cv2
import numpy as np

p4 = cv2.imread('duck_parts/part_04_orig_2_12.png', cv2.IMREAD_UNCHANGED)
# Let's rotate p4 by 30, 45, 60, 90, -30, -45, -60, -90 degrees
h, w = p4.shape[:2]

for ang in [0, 45, 60, 90, -45, -60, -90, 180]:
    M = cv2.getRotationMatrix2D((w/2, h/2), ang, 1.0)
    rot = cv2.warpAffine(p4, M, (w, h), borderMode=cv2.BORDER_CONSTANT, borderValue=[0,0,0,0])
    cv2.imwrite(f'p4_rot_{ang}.png', rot)
print("Saved rotated p4 images")

