import cv2
import numpy as np

# Load head
head = cv2.imread('test_head.png', cv2.IMREAD_UNCHANGED)
hh, hw = head.shape[:2]

# In test_head:
# Where are the two eye socket holes?
alpha = head[:, :, 3]
# holes in alpha:
inv = (alpha < 50).astype(np.uint8) * 255
cv2.floodFill(inv, None, (0, 0), 0)
cv2.floodFill(inv, None, (hw-1, 0), 0)
cv2.floodFill(inv, None, (0, hh-1), 0)
cv2.floodFill(inv, None, (hw-1, hh-1), 0)

num_l, labels, stats, centroids = cv2.connectedComponentsWithStats(inv)
print("Holes in test_head:")
for i in range(1, num_l):
    print(f"  Hole {i}: bbox={stats[i][:4]}, center={centroids[i]}")

# Load eye stalks:
stalk_l = cv2.imread('duck_parts/part_06_orig_217_48.png', cv2.IMREAD_UNCHANGED)
stalk_r = cv2.imread('duck_parts/part_10_orig_265_81.png', cv2.IMREAD_UNCHANGED)
print("Stalk L shape:", stalk_l.shape)
print("Stalk R shape:", stalk_r.shape)

