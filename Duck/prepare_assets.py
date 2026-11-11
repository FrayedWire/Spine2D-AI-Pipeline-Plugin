import cv2
import numpy as np
import os
import shutil

os.makedirs('duck_assets', exist_ok=True)

# 1. Torso
torso = cv2.imread('test_torso.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/duck_torso.png', torso)

# 2. Head
head = cv2.imread('test_head.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/duck_head.png', head)

# 3. Eye stalks
stalk_l = cv2.imread('duck_parts/part_06_orig_217_48.png', cv2.IMREAD_UNCHANGED)
stalk_r = cv2.imread('duck_parts/part_10_orig_265_81.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/eye_stalk_left.png', stalk_l)
cv2.imwrite('duck_assets/eye_stalk_right.png', stalk_r)

# 4. Normal eyes
eye_l = cv2.imread('duck_parts/part_02_orig_297_3.png', cv2.IMREAD_UNCHANGED)
eye_r = cv2.imread('duck_parts/part_20_orig_299_140.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/eye_normal_left.png', eye_l)
cv2.imwrite('duck_assets/eye_normal_right.png', eye_r)

# 5. Beak
beak_open = cv2.imread('duck_parts/part_22_orig_374_153.png', cv2.IMREAD_UNCHANGED)
beak_side = cv2.imread('duck_parts/part_11_orig_339_102.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/beak_open.png', beak_open)
cv2.imwrite('duck_assets/beak_side.png', beak_side)

# 6. Wings
wing_main = cv2.imread('duck_parts/part_05_orig_151_45.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/wing_front.png', wing_main)

# For back wing: slightly darker/smaller for depth
wing_back = cv2.resize(wing_main, (int(wing_main.shape[1]*0.85), int(wing_main.shape[0]*0.85)))
# Multiply RGB by 0.75 to give shading/depth
wb_rgb = (wing_back[:, :, :3].astype(float) * 0.78).astype(np.uint8)
wing_back[:, :, :3] = wb_rgb
cv2.imwrite('duck_assets/wing_back.png', wing_back)

# 7. Bow tie
bowtie = cv2.imread('duck_parts/part_07_orig_264_51.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/bowtie.png', bowtie)

# 8. Feet
foot_f = cv2.imread('duck_parts/part_09_orig_348_66.png', cv2.IMREAD_UNCHANGED)
foot_b = cv2.imread('duck_parts/part_27_orig_315_197.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/foot_left.png', foot_f)

# Back foot slightly shaded
fb_back = foot_b.copy()
fb_back[:, :, :3] = (fb_back[:, :, :3].astype(float) * 0.82).astype(np.uint8)
cv2.imwrite('duck_assets/foot_right.png', fb_back)

# 9. Feathers
f1 = cv2.imread('duck_parts/part_03_orig_147_4.png', cv2.IMREAD_UNCHANGED)
f2 = cv2.imread('duck_parts/part_19_orig_202_139.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/feather_1.png', f1)
cv2.imwrite('duck_assets/feather_2.png', f2)

# 10. Shadow
sh = cv2.imread('shadow_ground.png', cv2.IMREAD_UNCHANGED)
cv2.imwrite('duck_assets/shadow.png', sh)

print("Saved all parts to duck_assets/:")
for f in sorted(os.listdir('duck_assets')):
    im = cv2.imread(os.path.join('duck_assets', f), cv2.IMREAD_UNCHANGED)
    print(f"  {f:24s}: {im.shape[1]}x{im.shape[0]}")

