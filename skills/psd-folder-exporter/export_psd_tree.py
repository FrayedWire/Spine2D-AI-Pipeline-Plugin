import os
import re
from psd_tools import PSDImage

def sanitize(name: str) -> str:
    s = re.sub(r'[\\/*?:"<>|]', "_", name).strip()
    return s if s else "unnamed"

def export_node(node, current_dir: str):
    if node.is_group():
        # Create a subfolder matching the Photoshop group name
        group_dir = os.path.join(current_dir, sanitize(node.name))
        os.makedirs(group_dir, exist_ok=True)
        for child in node:
            export_node(child, group_dir)
    else:
        # Export trimmed transparent PNG (with masks/effects composited or topil fallback for disabled/clipped layers)
        img = None
        try:
            img = node.composite()
        except Exception:
            pass
        if img is None or img.getbbox() is None:
            try:
                img = node.topil()
            except Exception:
                pass

        if img is not None:
            bbox = img.getbbox()
            if bbox:
                img = img.crop(bbox)
                out_path = os.path.join(current_dir, f"{sanitize(node.name)}.png")
                img.save(out_path)

def export_psd_folders(psd_path: str, output_root: str):
    psd = PSDImage.open(psd_path)
    os.makedirs(output_root, exist_ok=True)
    
    # Save a clean reference image using default visible layers
    ref_path = os.path.join(output_root, "reference.png")
    ref_img = psd.composite()
    if ref_img is not None:
        ref_img.save(ref_path)
    
    # Save extracted layers into parts/ preserving group hierarchy
    parts_dir = os.path.join(output_root, "parts")
    os.makedirs(parts_dir, exist_ok=True)
    
    for layer in psd:
        export_node(layer, parts_dir)

if __name__ == "__main__":
    import sys
    export_psd_folders(sys.argv[1], sys.argv[2])
