import cv2
import numpy as np

p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
h, w = p12.shape[:2]
print("p12 width:", w, "height:", h)

# Eye hole centers in p12:
# Hole 1: x~67.5, y~49.8 (left hole, width 36)
# Hole 2: x~115.3, y~49.1 (right hole, width 22)
# Notice: the right eye hole is smaller and further right (x=105..127). The left eye hole is larger (x=50..86).
# The head top tuft: where is it?
alpha = p12[:, :, 3]
top_ys, top_xs = np.where(alpha[:30, :] > 100)
print(f"Top tuft x range: {top_xs.min()}..{top_xs.max()}, mean={top_xs.mean():.1f}")

# Belly / chest: where does the body protrude most?
# In bottom half (y > 70):
bot_ys, bot_xs = np.where(alpha[70:, :] > 100)
print(f"Bottom body x range: {bot_xs.min()}..{bot_xs.max()}")
# check left profile vs right profile of bottom body:
left_profile = [np.where(alpha[y, :] > 100)[0][0] for y in range(70, h) if np.any(alpha[y, :] > 100)]
right_profile = [np.where(alpha[y, :] > 100)[0][-1] for y in range(70, h) if np.any(alpha[y, :] > 100)]
print(f"Left profile min x={min(left_profile)}, right profile max x={max(right_profile)}")

