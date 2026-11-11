import cv2
import numpy as np
import os
from PIL import Image, ImageDraw, ImageFont

files = sorted([f for f in os.listdir('duck_parts') if f.endswith('.png')])
n = len(files)
cols = 6
rows = (n + cols - 1) // cols
cell_w, cell_h = 160, 160

grid = Image.new('RGBA', (cols * cell_w, rows * cell_h), (30, 30, 40, 255))
draw = ImageDraw.Draw(grid)

for idx, fname in enumerate(files):
    r = idx // cols
    c = idx % cols
    x0 = c * cell_w
    y0 = r * cell_h
    
    # draw background box
    draw.rectangle([x0+2, y0+2, x0+cell_w-2, y0+cell_h-2], fill=(45, 45, 60, 255), outline=(70, 70, 90, 255))
    
    # load image
    part_path = os.path.join('duck_parts', fname)
    part_im = Image.open(part_path).convert('RGBA')
    pw, ph = part_im.size
    
    # scale if too big
    scale = min(1.0, 100.0 / max(pw, ph))
    if scale < 1.0:
        part_im = part_im.resize((int(pw * scale), int(ph * scale)), Image.LANCZOS)
        pw, ph = part_im.size
        
    px = x0 + (cell_w - pw) // 2
    py = y0 + 10 + (100 - ph) // 2
    grid.paste(part_im, (px, py), part_im)
    
    # draw label
    label = f"{idx}: {fname.split('_orig')[0]}"
    draw.text((x0 + 6, y0 + cell_h - 36), label, fill=(255, 255, 255, 255))
    draw.text((x0 + 6, y0 + cell_h - 18), f"{part_im.size}", fill=(180, 180, 200, 255))

grid.save('duck_parts_grid.png')
print("Saved duck_parts_grid.png")

