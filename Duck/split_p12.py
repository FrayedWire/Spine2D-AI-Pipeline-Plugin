import cv2
import numpy as np

p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
# Let's see what is in p12
# Let's save the top part (head) and bottom part (body) of p12
cv2.imwrite('p12_top_head.png', p12[:75, :])
cv2.imwrite('p12_bottom_body.png', p12[70:, :])
print("Saved p12_top_head.png and p12_bottom_body.png")

