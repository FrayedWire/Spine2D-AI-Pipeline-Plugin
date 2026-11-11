import cv2
import numpy as np

p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
alpha = p12[:, :, 3]
h, w = alpha.shape

# find internal transparent areas (holes)
# invert alpha: holes are > 0
inv = (alpha < 50).astype(np.uint8) * 255
# floodFill from outer corners to find outside
flood = inv.copy()
cv2.floodFill(flood, None, (0, 0), 0)
cv2.floodFill(flood, None, (w-1, 0), 0)
cv2.floodFill(flood, None, (0, h-1), 0)
cv2.floodFill(flood, None, (w-1, h-1), 0)

# remaining non-zero in flood are internal holes!
num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(flood)
print("Internal holes in Part 12:", num_labels - 1)
for i in range(1, num_labels):
    print(f"  Hole {i}: bbox={stats[i][:4]}, area={stats[i][4]}, center={centroids[i]}")

