import math
import numpy as np
import cv2
from PIL import Image
from setup_rig import bones_def, slots_def, attachments_def

# Forward kinematics
world_transforms = {}

bone_map = {b["name"]: b for b in bones_def}

def get_world(name):
    if name in world_transforms:
        return world_transforms[name]
    b = bone_map[name]
    parent_name = b.get("parent")
    local_x = b.get("x", 0)
    local_y = b.get("y", 0)
    local_rot = b.get("rotation", 0)
    
    if not parent_name:
        # root
        mat = np.array([
            [math.cos(math.radians(local_rot)), -math.sin(math.radians(local_rot)), local_x],
            [math.sin(math.radians(local_rot)),  math.cos(math.radians(local_rot)), local_y],
            [0, 0, 1]
        ])
        world_transforms[name] = mat
        return mat
    
    p_mat = get_world(parent_name)
    rad = math.radians(local_rot)
    local_mat = np.array([
        [math.cos(rad), -math.sin(rad), local_x],
        [math.sin(rad),  math.cos(rad), local_y],
        [0, 0, 1]
    ])
    w_mat = p_mat @ local_mat
    world_transforms[name] = w_mat
    return w_mat

for b in bones_def:
    get_world(b["name"])

# Setup canvas (Spine origin at 200, 250 - Y up)
cw, ch = 450, 350
origin_x, origin_y = 200, 270

canvas = np.zeros((ch, cw, 4), dtype=np.uint8)

# Load atlas images from duck_assets
images = {}
for name in attachments_def:
    im = cv2.imread(f'duck_assets/{name}.png', cv2.IMREAD_UNCHANGED)
    if im is not None:
        images[name] = im

for s in slots_def:
    att_name = s.get("attachment")
    if not att_name or att_name not in attachments_def or att_name not in images:
        continue
    att = attachments_def[att_name]
    b_mat = world_transforms[s["bone"]]
    
    # Attachment local transform relative to bone
    att_x = att.get("x", 0)
    att_y = att.get("y", 0)
    att_rot = att.get("rotation", 0)
    rad = math.radians(att_rot)
    att_mat = np.array([
        [math.cos(rad), -math.sin(rad), att_x],
        [math.sin(rad),  math.cos(rad), att_y],
        [0, 0, 1]
    ])
    final_mat = b_mat @ att_mat
    
    # Render image onto canvas
    img = images[att_name]
    ih, iw = img.shape[:2]
    
    # The center of attachment image is at (0, 0) in attachment space
    # Image corners in local attachment space:
    # Top-left is (-iw/2, ih/2) in Spine Y-up space!
    corners = np.array([
        [-iw/2,  ih/2, 1],
        [ iw/2,  ih/2, 1],
        [ iw/2, -ih/2, 1],
        [-iw/2, -ih/2, 1],
    ]).T
    
    # Transform corners to world space
    world_corners = final_mat @ corners
    
    # Convert to canvas pixel space (Y is flipped down: py = origin_y - wy, px = origin_x + wx)
    canvas_pts = np.zeros((4, 2), dtype=np.float32)
    for i in range(4):
        wx, wy = world_corners[0, i], world_corners[1, i]
        canvas_pts[i] = [origin_x + wx, origin_y - wy]
        
    src_pts = np.array([
        [0, 0],
        [iw, 0],
        [iw, ih],
        [0, ih]
    ], dtype=np.float32)
    
    M = cv2.getPerspectiveTransform(src_pts, canvas_pts)
    warped = cv2.warpPerspective(img, M, (cw, ch), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=[0,0,0,0])
    
    # Alpha blend warped onto canvas
    wa = warped[:, :, 3:4].astype(float) / 255.0
    ca = canvas[:, :, 3:4].astype(float) / 255.0
    out_a = wa + ca * (1.0 - wa)
    out_rgb = (warped[:, :, :3].astype(float) * wa + canvas[:, :, :3].astype(float) * ca * (1.0 - wa)) / np.maximum(out_a, 1e-6)
    canvas[:, :, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
    canvas[:, :, 3:4] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)

cv2.imwrite('rendered_setup_pose.png', canvas)
print("Saved rendered_setup_pose.png")

