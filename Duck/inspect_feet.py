import cv2
import numpy as np

f1 = cv2.imread('duck_parts/part_09_orig_348_66.png', cv2.IMREAD_UNCHANGED)
f2 = cv2.imread('duck_parts/part_23_orig_409_165.png', cv2.IMREAD_UNCHANGED)
f3 = cv2.imread('duck_parts/part_27_orig_315_197.png', cv2.IMREAD_UNCHANGED)

# Let's inspect their visual content and orientations
print("f1 (part_09) shape:", f1.shape)
print("f2 (part_23) shape:", f2.shape)
print("f3 (part_27) shape:", f3.shape)

# Let's see what part_26 is:
p26 = cv2.imread('duck_parts/part_26_orig_263_194.png', cv2.IMREAD_UNCHANGED)
print("p26 shape:", p26.shape)

