import cv2
import numpy as np

canvas = np.zeros((300, 350, 4), dtype=np.uint8)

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

torso = cv2.imread('test_torso.png', cv2.IMREAD_UNCHANGED)
head = cv2.imread('test_head.png', cv2.IMREAD_UNCHANGED)

foot_back = cv2.imread('duck_parts/part_27_orig_315_197.png', cv2.IMREAD_UNCHANGED)
foot_front = cv2.imread('duck_parts/part_09_orig_348_66.png', cv2.IMREAD_UNCHANGED)

stalk_l = cv2.imread('duck_parts/part_06_orig_217_48.png', cv2.IMREAD_UNCHANGED)
stalk_r = cv2.imread('duck_parts/part_10_orig_265_81.png', cv2.IMREAD_UNCHANGED)

beak = cv2.imread('duck_parts/part_22_orig_374_153.png', cv2.IMREAD_UNCHANGED)
wing = cv2.imread('duck_parts/part_05_orig_151_45.png', cv2.IMREAD_UNCHANGED)
bowtie = cv2.imread('duck_parts/part_07_orig_264_51.png', cv2.IMREAD_UNCHANGED)
shadow = cv2.imread('duck_parts/shadow_large.png', cv2.IMREAD_UNCHANGED)

feather1 = cv2.imread('duck_parts/part_03_orig_147_4.png', cv2.IMREAD_UNCHANGED)
feather2 = cv2.imread('duck_parts/part_19_orig_202_139.png', cv2.IMREAD_UNCHANGED)

# Shadow
paste_onto(canvas, shadow, 130, 225)

# Feathers floating behind (to the left, as duck runs right)
paste_onto(canvas, feather1, 15, 120)
paste_onto(canvas, feather2, 45, 165)

# Back foot
paste_onto(canvas, foot_back, 160, 210)

# Torso
paste_onto(canvas, torso, 110, 140)

# Front foot
paste_onto(canvas, foot_front, 130, 215)

# Stalk eyes (popping forward out of sockets!)
paste_onto(canvas, stalk_l, 145, 65)
paste_onto(canvas, stalk_r, 195, 75)

# Head
paste_onto(canvas, head, 110, 80)

# Beak
paste_onto(canvas, beak, 185, 125)

# Bow tie
paste_onto(canvas, bowtie, 160, 140)

# Wing
paste_onto(canvas, wing, 105, 145)

cv2.imwrite('assembled_duck_stalks.png', canvas)
print("Saved assembled_duck_stalks.png")

