import cv2
import numpy as np

p4 = cv2.imread('duck_parts/part_04_orig_2_12.png', cv2.IMREAD_UNCHANGED)
p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)

print("Part 04 shape:", p4.shape)
print("Part 12 shape:", p12.shape)

# Let's inspect what's inside part 12:
# What colors are in part 12?
# Does part 12 have eyes?
alpha12 = p12[:, :, 3]
rgb12 = p12[:, :, :3]
# check white pixels (eyes) in part 12:
white_mask = (alpha12 > 100) & (rgb12[:, :, 0] > 240) & (rgb12[:, :, 1] > 240) & (rgb12[:, :, 2] > 240)
print("Part 12 white pixels count:", np.count_nonzero(white_mask))

# In part 04:
alpha4 = p4[:, :, 3]
rgb4 = p4[:, :, :3]
black_mask = (alpha4 > 100) & (rgb4[:, :, 0] < 50) & (rgb4[:, :, 1] < 50) & (rgb4[:, :, 2] < 50)
print("Part 04 black pixels count:", np.count_nonzero(black_mask))

