import os
import math
from PIL import Image, ImageDraw, ImageFont

def make_analysis_grid():
    ref_path = "Raptor/Raptor-reference.png"
    parts_dir = "Raptor/parts"
    out_path = "Raptor/parts_analysis_grid.png"

    ref = Image.open(ref_path).convert("RGBA")
    
    # Categorize parts
    categories = {
        "Raptor Body & Limbs": [
            "raptor-body.png", "raptor-front-leg.png", "raptor-hindleg-back.png",
            "raptor-front-arm.png", "raptor-back-arm.png", "raptor-tail-shadow.png"
        ],
        "Raptor Head & Mouth": [
            "raptor-jaw.png", "raptor-jaw-tooth.png", "raptor-mouth-inside.png",
            "raptor-tongue.png", "raptor-horn.png", "raptor-horn-back.png"
        ],
        "Saddle & Equipment": [
            "raptor-saddle-w-shadow.png", "raptor-saddle-strap-front.png", "raptor-saddle-strap-back.png",
            "stirrup-strap.png", "stirrup-front.png", "stirrup-back.png"
        ],
        "Rider (Kid Character)": [
            "head.png", "visor.png", "eyes-open.png", "mouth-smile.png", "mouth-grind.png", "neck.png",
            "torso.png", "front-arm.png", "front-bracer.png", "front-hand.png", "front-open-hand.png",
            "back-arm.png", "back-bracer.png", "back-hand.png", "front-thigh.png", "lower-leg.png",
            "back-thigh.png", "back-knee.png", "gun.png", "gun-nohand.png"
        ]
    }

    # Grid dimensions
    canvas_w = 1200
    canvas_h = 1600
    grid_img = Image.new("RGBA", (canvas_w, canvas_h), (22, 27, 34, 255))
    draw = ImageDraw.Draw(grid_img)

    # Title
    draw.rectangle([0, 0, canvas_w, 60], fill=(13, 17, 23, 255))
    draw.text((20, 16), "SPINE RAPTOR & RIDER — ASSET BREAKDOWN & SEGREGATED PARTS", fill=(88, 166, 255))

    # Paste reference image in top-left
    ref_thumb = ref.resize((480, int(480 * ref.size[1] / ref.size[0])), Image.LANCZOS)
    draw.rectangle([18, 78, 22 + ref_thumb.size[0], 82 + ref_thumb.size[1]], outline=(48, 54, 61), width=2)
    grid_img.paste(ref_thumb, (20, 80), ref_thumb)
    draw.text((25, 85 + ref_thumb.size[1]), f"Reference Image ({ref.size[0]}x{ref.size[1]})", fill=(139, 148, 158))

    # Reference info box next to reference thumbnail
    info_x = 520
    info_y = 80
    draw.rectangle([info_x, info_y, canvas_w - 20, 80 + ref_thumb.size[1]], fill=(13, 17, 23, 255), outline=(48, 54, 61), width=1)
    lines = [
        "RIG & ASSET SPECIFICATIONS",
        "-----------------------------------------",
        "• Total Segregated Parts: 38 Transparent PNGs",
        "• Resolution: 2.0x High-Res Source Art Assets",
        "  - Raptor Body Master: 1264 x 465 px",
        "  - Raptor Front Leg:   382 x 514 px",
        "• Bones: 76 bones (Spine, Tail 1-10, Legs, Rider)",
        "• Inverse Kinematics (IK): 9 Solvers",
        "  - Digigrade Leg & Foot IK (Front & Back)",
        "  - Saddle Stirrup Strap IK",
        "  - Rider Arm & Hand IK (Anchored to Horns)",
        "  - Rider Leg & Foot IK (Anchored to Stirrups)",
        "• Mesh Deformations: 13 Weighted Meshes",
        "• Target Animations:",
        "  ✓ Walk Cycle (1.27s loop - Predatory Stalk)",
        "  ✓ Run Cycle  (0.60s sprint - High-Speed Sprint)"
    ]
    cur_y = info_y + 15
    for l in lines:
        col = (240, 246, 252) if "SPECIFICATIONS" in l else ((63, 185, 80) if "✓" in l else (201, 209, 217))
        draw.text((info_x + 15, cur_y), l, fill=col)
        cur_y += 24

    # Now draw categories of parts below
    start_y = 510
    cell_w = 110
    cell_h = 110
    pad = 8

    for cat_name, file_list in categories.items():
        draw.text((20, start_y), f"■ {cat_name.upper()} ({len(file_list)} parts)", fill=(210, 153, 34))
        draw.line([20, start_y + 20, canvas_w - 20, start_y + 20], fill=(48, 54, 61), width=1)
        cur_x = 20
        row_y = start_y + 28
        
        for p in file_list:
            if cur_x + cell_w > canvas_w - 20:
                cur_x = 20
                row_y += cell_h + pad + 18
            
            p_path = os.path.join(parts_dir, p)
            if os.path.exists(p_path):
                pim = Image.open(p_path).convert("RGBA")
                # Box background
                draw.rectangle([cur_x, row_y, cur_x + cell_w, row_y + cell_h], fill=(13, 17, 23, 255), outline=(48, 54, 61), width=1)
                
                # Fit image inside box
                max_side = max(pim.size)
                scale = (cell_h - 16) / max_side
                tw, th = int(pim.size[0] * scale), int(pim.size[1] * scale)
                thumb = pim.resize((max(1, tw), max(1, th)), Image.LANCZOS)
                paste_x = cur_x + (cell_w - tw) // 2
                paste_y = row_y + (cell_h - th) // 2
                grid_img.paste(thumb, (paste_x, paste_y), thumb)
                
                # Label
                short_name = p.replace(".png", "")
                if len(short_name) > 14:
                    short_name = short_name[:12] + ".."
                draw.text((cur_x + 4, row_y + cell_h + 2), short_name, fill=(139, 148, 158))
            
            cur_x += cell_w + pad
        
        start_y = row_y + cell_h + 36

    grid_img.save(out_path)
    print(f"Saved analysis visual grid to {out_path} ({os.path.getsize(out_path) // 1024} KB)")

if __name__ == "__main__":
    make_analysis_grid()

