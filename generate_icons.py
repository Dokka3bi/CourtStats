#!/usr/bin/env python3
"""
Generate all required PWA icon sizes for CourtStats.
Creates a basketball-themed icon in all needed sizes.
Run: python3 generate_icons.py
Requires: pip install Pillow --break-system-packages
"""

from PIL import Image, ImageDraw, ImageFont
import os

SIZES = [72, 96, 128, 144, 152, 192, 384, 512]
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'icons')
os.makedirs(OUTPUT_DIR, exist_ok=True)

def make_icon(size):
    # Background: court blue
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    pad = size * 0.04
    r = size / 2

    # Rounded square background
    bg_color = (24, 95, 165)   # #185FA5
    draw.rounded_rectangle([0, 0, size-1, size-1], radius=size*0.22, fill=bg_color)

    # Basketball circle
    cx, cy = size / 2, size / 2
    ball_r = size * 0.32
    ball_color = (220, 100, 30)
    draw.ellipse([cx-ball_r, cy-ball_r, cx+ball_r, cy+ball_r], fill=ball_color)

    # Basketball lines
    line_color = (160, 60, 10)
    lw = max(1, int(size * 0.028))

    # Vertical line
    draw.line([cx, cy-ball_r, cx, cy+ball_r], fill=line_color, width=lw)
    # Horizontal line
    draw.line([cx-ball_r, cy, cx+ball_r, cy], fill=line_color, width=lw)
    # Left arc
    draw.arc([cx-ball_r*1.1, cy-ball_r*0.6, cx, cy+ball_r*0.6], start=-30, end=210, fill=line_color, width=lw)
    # Right arc
    draw.arc([cx, cy-ball_r*0.6, cx+ball_r*1.1, cy+ball_r*0.6], start=-30, end=210, fill=line_color, width=lw)

    # "CS" text below ball
    text = "CS"
    font_size = max(8, int(size * 0.16))
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (size - tw) / 2
    ty = cy + ball_r + size * 0.04

    draw.text((tx, ty), text, fill=(255, 255, 255), font=font)

    return img

for size in SIZES:
    icon = make_icon(size)
    path = os.path.join(OUTPUT_DIR, f'icon-{size}.png')
    icon.save(path, 'PNG')
    print(f"✓ Generated icon-{size}.png")

print(f"\nAll {len(SIZES)} icons saved to {OUTPUT_DIR}/")
