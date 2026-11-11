import cv2
import numpy as np

canvas = np.zeros((300, 300, 4), dtype=np.uint8)

def paste_onto(dst, src, x, y):
    sh, sw = src.shape[:2]
    dh, dw = dst.shape[:2]
    
    x1, y1 = max(0, x), max(0, y)
    x2, y2 = min(dw, x + sw), min(dh, y + sh)
    
    sx1, sy1 = max(0, -x), max(0, -y)
    sx2, sy2 = sx1 + (x2 - x1), sy1 + (y2 - y1)
    
    if x2 <= x1 or y2 <= y1: return
    
    src_rgb = src[sy1:sy2, sx1:sx2, :3].astype(float)
    src_a = (src[sy1:sy2, sx1:sx2, 3:4].astype(float)) / 255.0
    
    dst_rgb = dst[y1:y2, x1:x2, :3].astype(float)
    dst_a = (dst[y1:y2, x1:x2, 3:4].astype(float)) / 255.0
    
    out_a = src_a + dst_a * (1.0 - src_a)
    out_rgb = (src_rgb * src_a + dst_rgb * dst_a * (1.0 - src_a)) / np.maximum(out_a, 1e-6)
    
    dst[y1:y2, x1:x2, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
    dst[y1:y2, x1:x2, 3:4] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)

# Load parts
torso = cv2.imread('test_torso.png', cv2.IMREAD_UNCHANGED)
head = cv2.imread('test_head.png', cv2.IMREAD_UNCHANGED)

# Feet
foot_r = cv2.imread('duck_parts/part_27_orig_315_197.png', cv2.IMREAD_UNCHANGED)
foot_l = cv2.imread('duck_parts/part_09_orig_348_66.png', cv2.IMREAD_UNCHANGED)

# Stalk eyes vs regular eyes
stalk_l = cv2.imread('duck_parts/part_06_orig_217_48.png', cv2.IMREAD_UNCHANGED)
stalk_r = cv2.imread('duck_parts/part_10_orig_265_81.png', cv2.IMREAD_UNCHANGED)

eye_l = cv2.imread('duck_parts/part_02_orig_297_3.png', cv2.IMREAD_UNCHANGED)
eye_r = cv2.imread('duck_parts/part_20_orig_299_140.png', cv2.IMREAD_UNCHANGED)

beak = cv2.imread('duck_parts/part_22_orig_374_153.png', cv2.IMREAD_UNCHANGED)
wing = cv2.imread('duck_parts/part_05_orig_151_45.png', cv2.IMREAD_UNCHANGED)
bowtie = cv2.imread('duck_parts/part_07_orig_264_51.png', cv2.IMREAD_UNCHANGED)
shadow = cv2.imread('duck_parts/shadow_large.png', cv2.IMREAD_UNCHANGED)

# Let's assemble a test composition:
# Shadow at ground
paste_onto(canvas, shadow, 110, 220)

# Back foot
paste_onto(canvas, foot_r, 140, 210)

# Torso
paste_onto(canvas, torso, 80, 140)

# Front foot
paste_onto(canvas, foot_l, 100, 215)

# Eyes (behind head or through sockets)
# In head, Hole 1 is at x=43+80 = 123, y=32+80 = 112
paste_onto(canvas, eye_l, 115, 100)
paste_onto(canvas, eye_r, 165, 105)

# Head
paste_onto(canvas, head, 80, 80)

# Beak
paste_onto(canvas, beak, 155, 125)

# Bow tie
paste_onto(canvas, bowtie, 130, 140)

# Wing
paste_onto(canvas, wing, 75, 145)

cv2.imwrite('assembled_duck.png', canvas)
print("Saved assembled_duck.png")

