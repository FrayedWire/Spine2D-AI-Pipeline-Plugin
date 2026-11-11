import cv2
import numpy as np

p26 = cv2.imread('duck_parts/part_26_orig_263_194.png', cv2.IMREAD_UNCHANGED)
alpha = p26[:, :, 3]
ys, xs = np.where(alpha > 50)
print(f"p26 non-zero pixels: {len(ys)}")
# Let's inspect where the line curves
for y in range(0, p26.shape[0], 5):
    row_xs = np.where(alpha[y, :] > 50)[0]
    if len(row_xs) > 0:
        print(f"y={y:2d}: xs={row_xs.tolist()}")

