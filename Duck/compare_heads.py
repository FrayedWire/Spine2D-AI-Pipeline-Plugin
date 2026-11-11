import cv2
import numpy as np

p4 = cv2.imread('duck_parts/part_04_orig_2_12.png', cv2.IMREAD_UNCHANGED)
p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)

# Let's inspect the dimensions and features of part 04 vs part 12
print("p4 size:", p4.shape[1], p4.shape[0])
print("p12 size:", p12.shape[1], p12.shape[0])

# Let's crop the head of p12 (top 75 rows)
p12_head = p12[:75, :]
# save both
cv2.imwrite('compare_p4.png', p4)
cv2.imwrite('compare_p12_head.png', p12_head)
print("Saved comparison")

