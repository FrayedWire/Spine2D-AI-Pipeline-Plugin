import cv2
import numpy as np

sh = cv2.imread('duck_parts/shadow_large.png', cv2.IMREAD_UNCHANGED)
print("Shadow shape:", sh.shape)
# If rotated 90 degrees:
sh_rot = cv2.rotate(sh, cv2.ROTATE_90_CLOCKWISE)
cv2.imwrite('shadow_ground.png', sh_rot)
print("Rotated shadow to (w, h) =", sh_rot.shape[1], sh_rot.shape[0])

