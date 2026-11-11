import cv2
import numpy as np

p4 = cv2.imread('duck_parts/part_04_orig_2_12.png', cv2.IMREAD_UNCHANGED)
print("p4 shape:", p4.shape)
alpha = p4[:, :, 3]
# check holes or black eye holes in p4
rgb = p4[:, :, :3]
# check dark eye regions
dark_mask = (alpha > 100) & (rgb[:, :, 0] < 80) & (rgb[:, :, 1] < 80) & (rgb[:, :, 2] < 80)
n_d, l_d, s_d, c_d = cv2.connectedComponentsWithStats(dark_mask.astype(np.uint8))
print("Dark components in p4:", n_d - 1)
for i in range(1, n_d):
    print(f"  Dark {i}: bbox={s_d[i][:4]}, area={s_d[i][4]}, center={c_d[i]}")

