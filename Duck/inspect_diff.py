import cv2
import numpy as np

p4 = cv2.imread('duck_parts/part_04_orig_2_12.png', cv2.IMREAD_UNCHANGED)
# Save an overlay of p4 with its components
cv2.imwrite('p4_view.png', p4)

# Let's inspect p4 vs p12:
# What is the difference between p4 and p12?
p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
print("p4 size:", p4.shape)
print("p12 size:", p12.shape)

