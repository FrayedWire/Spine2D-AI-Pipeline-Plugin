import cv2
import numpy as np

p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
h, w = p12.shape[:2]

# Let's inspect rows 50 to 90 where the neck joins head to body
# In p12, eye holes end around y=70.
# Where is the neck narrowest?
alpha = p12[:, :, 3]
widths = []
for y in range(40, 95):
    nz = np.count_nonzero(alpha[y, :] > 50)
    widths.append((y, nz))

for y, nw in widths[::2]:
    print(f"y={y}: width={nw}")

