import cv2
import numpy as np

p12 = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
h, w = p12.shape[:2]

# Head: y from 0 to 68
head = np.zeros_like(p12)
head[:68, :] = p12[:68, :]
# In the neck area (y=60..72), round it off slightly
# Torso: y from 62 to h
torso = np.zeros_like(p12)
torso[62:, :] = p12[62:, :]

# Let's crop both to non-empty
def trim(img):
    a = img[:, :, 3]
    ys, xs = np.where(a > 10)
    return img[ys.min():ys.max()+1, xs.min():xs.max()+1]

head_trimmed = trim(head)
torso_trimmed = trim(torso)

cv2.imwrite('test_head.png', head_trimmed)
cv2.imwrite('test_torso.png', torso_trimmed)
print(f"Head: {head_trimmed.shape[1]}x{head_trimmed.shape[0]}")
print(f"Torso: {torso_trimmed.shape[1]}x{torso_trimmed.shape[0]}")

