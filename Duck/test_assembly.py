import cv2
import numpy as np

# Load duck body
body = cv2.imread('duck_parts/part_12_orig_2_117.png', cv2.IMREAD_UNCHANGED)
bh, bw = body.shape[:2]

# Load eyes:
# part_02 (51x48 white egg) and part_20 (40x31 white egg)
# OR part_06 and part_10 (eyes with stalks)
eye_white_left = cv2.imread('duck_parts/part_02_orig_297_3.png', cv2.IMREAD_UNCHANGED)
eye_white_right = cv2.imread('duck_parts/part_20_orig_299_140.png', cv2.IMREAD_UNCHANGED)
eye_stalk_left = cv2.imread('duck_parts/part_06_orig_217_48.png', cv2.IMREAD_UNCHANGED)
eye_stalk_right = cv2.imread('duck_parts/part_10_orig_265_81.png', cv2.IMREAD_UNCHANGED)

# Pupils:
pupil1 = cv2.imread('duck_parts/part_15_orig_181_120.png', cv2.IMREAD_UNCHANGED)
pupil2 = cv2.imread('duck_parts/part_00_orig_2_2.png', cv2.IMREAD_UNCHANGED)

# Beaks:
beak_open = cv2.imread('duck_parts/part_22_orig_374_153.png', cv2.IMREAD_UNCHANGED)
beak_side = cv2.imread('duck_parts/part_11_orig_339_102.png', cv2.IMREAD_UNCHANGED)
beak_low = cv2.imread('duck_parts/part_28_orig_355_196.png', cv2.IMREAD_UNCHANGED)
beak_up = cv2.imread('duck_parts/part_29_orig_389_197.png', cv2.IMREAD_UNCHANGED)

# Wings:
wing_main = cv2.imread('duck_parts/part_05_orig_151_45.png', cv2.IMREAD_UNCHANGED)

# Feet:
foot1 = cv2.imread('duck_parts/part_09_orig_348_66.png', cv2.IMREAD_UNCHANGED)
foot2 = cv2.imread('duck_parts/part_23_orig_409_165.png', cv2.IMREAD_UNCHANGED)
foot3 = cv2.imread('duck_parts/part_27_orig_315_197.png', cv2.IMREAD_UNCHANGED)

# Bow tie:
bowtie = cv2.imread('duck_parts/part_07_orig_264_51.png', cv2.IMREAD_UNCHANGED)

print("Loaded all key parts successfully!")

