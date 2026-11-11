import cv2
import numpy as np
import os

# Let's inspect the bounding boxes and visual features of all parts in duck_parts
# We want to identify the best set of parts for our animated character:
# 1. Torso/Body
# 2. Head
# 3. Left Eyeball (stalk / eye)
# 4. Right Eyeball (stalk / eye)
# 5. Pupils
# 6. Beak (upper and lower, or screaming beak)
# 7. Red Bow Tie
# 8. Left Wing
# 9. Right Wing (or back wing)
# 10. Left Leg / Foot
# 11. Right Leg / Foot
# 12. Floating/Trailing Feathers
# 13. Shadow

files = sorted([f for f in os.listdir('duck_parts') if f.endswith('.png')])
print(f"Total parts: {len(files)}")
for f in files:
    im = cv2.imread(os.path.join('duck_parts', f), cv2.IMREAD_UNCHANGED)
    print(f"{f}: {im.shape[1]}x{im.shape[0]}")

