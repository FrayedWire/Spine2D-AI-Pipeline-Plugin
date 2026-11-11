import json
import math
import cv2
import numpy as np
from PIL import Image

with open('export/duck.json') as f:
    skel = json.load(f)

bones_list = skel["bones"]
slots_list = skel["slots"]
default_skin = skel["skins"][0]["attachments"]
anim = skel["animations"]["run_for_life"]

bone_map = {b["name"]: b for b in bones_list}

images = {}
for slot_name, att_dict in default_skin.items():
    for att_name in att_dict.keys():
        im = cv2.imread(f'duck_assets/{att_name}.png', cv2.IMREAD_UNCHANGED)
        if im is not None:
            images[att_name] = im

D = 0.4
fps = 60
num_frames = 24  # 24 frames over 0.4s = 60fps
dt = D / num_frames

def get_timeline_val(frames, t, default_val):
    if not frames:
        return default_val
    if t <= frames[0]["time"]:
        return frames[0]
    if t >= frames[-1]["time"]:
        return frames[-1]
    
    for i in range(len(frames) - 1):
        f0 = frames[i]
        f1 = frames[i + 1]
        t0, t1 = f0["time"], f1["time"]
        if t0 <= t <= t1:
            ratio = (t - t0) / (t1 - t0) if t1 > t0 else 0
            return (f0, f1, ratio)
    return frames[-1]

def interp_scalar(frames, t, prop, default=0.0):
    res = get_timeline_val(frames, t, None)
    if res is None:
        return default
    if isinstance(res, dict):
        return res.get(prop, default)
    f0, f1, ratio = res
    v0 = f0.get(prop, default)
    v1 = f1.get(prop, default)
    return v0 + (v1 - v0) * ratio

def render_frame(t, cw=420, ch=320, ox=210, oy=250):
    local_mats = {}
    for b in bones_list:
        bname = b["name"]
        bx = b.get("x", 0.0)
        by = b.get("y", 0.0)
        brot = b.get("rotation", 0.0)
        bsx = b.get("scaleX", 1.0)
        bsy = b.get("scaleY", 1.0)
        
        anim_bone = anim.get("bones", {}).get(bname, {})
        if "translate" in anim_bone:
            bx += interp_scalar(anim_bone["translate"], t, "x", 0.0)
            by += interp_scalar(anim_bone["translate"], t, "y", 0.0)
        if "rotate" in anim_bone:
            brot += interp_scalar(anim_bone["rotate"], t, "value", 0.0)
        if "scale" in anim_bone:
            bsx *= interp_scalar(anim_bone["scale"], t, "x", 1.0)
            bsy *= interp_scalar(anim_bone["scale"], t, "y", 1.0)
            
        rad = math.radians(brot)
        cos_r = math.cos(rad)
        sin_r = math.sin(rad)
        
        mat = np.array([
            [cos_r * bsx, -sin_r * bsy, bx],
            [sin_r * bsx,  cos_r * bsy, by],
            [0, 0, 1]
        ], dtype=float)
        local_mats[bname] = mat

    world_mats = {}
    def calc_world(name):
        if name in world_mats:
            return world_mats[name]
        b = bone_map[name]
        pname = b.get("parent")
        lmat = local_mats[name]
        if not pname:
            world_mats[name] = lmat
            return lmat
        pmat = calc_world(pname)
        wmat = pmat @ lmat
        world_mats[name] = wmat
        return wmat

    for b in bones_list:
        calc_world(b["name"])

    canvas = np.zeros((ch, cw, 4), dtype=np.uint8)
    
    for slot in slots_list:
        sname = slot["name"]
        bname = slot["bone"]
        att_name = slot.get("attachment")
        if not att_name or sname not in default_skin:
            continue
        att_dict = default_skin[sname].get(att_name)
        if not att_dict or att_name not in images:
            continue
            
        img = images[att_name]
        ih, iw = img.shape[:2]
        
        ax = att_dict.get("x", 0.0)
        ay = att_dict.get("y", 0.0)
        arot = att_dict.get("rotation", 0.0)
        asx = att_dict.get("scaleX", 1.0)
        asy = att_dict.get("scaleY", 1.0)
        
        arad = math.radians(arot)
        acos_r = math.cos(arad)
        asin_r = math.sin(arad)
        att_mat = np.array([
            [acos_r * asx, -asin_r * asy, ax],
            [asin_r * asx,  acos_r * asy, ay],
            [0, 0, 1]
        ], dtype=float)
        
        final_mat = world_mats[bname] @ att_mat
        
        corners = np.array([
            [-iw/2,  ih/2, 1],
            [ iw/2,  ih/2, 1],
            [ iw/2, -ih/2, 1],
            [-iw/2, -ih/2, 1],
        ]).T
        
        world_corners = final_mat @ corners
        canvas_pts = np.zeros((4, 2), dtype=np.float32)
        for i in range(4):
            wx, wy = world_corners[0, i], world_corners[1, i]
            canvas_pts[i] = [ox + wx, oy - wy]
            
        src_pts = np.array([
            [0, 0],
            [iw, 0],
            [iw, ih],
            [0, ih]
        ], dtype=np.float32)
        
        try:
            M = cv2.getPerspectiveTransform(src_pts, canvas_pts)
            warped = cv2.warpPerspective(img, M, (cw, ch), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=[0,0,0,0])
            
            wa = warped[:, :, 3:4].astype(float) / 255.0
            ca = canvas[:, :, 3:4].astype(float) / 255.0
            out_a = wa + ca * (1.0 - wa)
            out_rgb = (warped[:, :, :3].astype(float) * wa + canvas[:, :, :3].astype(float) * ca * (1.0 - wa)) / np.maximum(out_a, 1e-6)
            canvas[:, :, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
            canvas[:, :, 3:4] = np.clip(out_a * 255.0, 0, 255).astype(np.uint8)
        except Exception:
            pass

    return canvas

frames = []
for i in range(num_frames):
    t = i * dt
    c = render_frame(t)
    rgba = cv2.cvtColor(c, cv2.COLOR_BGRA2RGBA)
    bg = Image.new("RGBA", (420, 320), (22, 27, 34, 255))
    fg = Image.fromarray(rgba)
    bg.paste(fg, (0, 0), fg)
    frames.append(bg)

frames[0].save(
    'export/duck_run_for_life.gif',
    save_all=True,
    append_images=frames[1:],
    duration=int(1000 * D / num_frames),
    loop=0
)
print("Saved export/duck_run_for_life.gif with 24 frames!")
