#!/usr/bin/env python3
"""Génère les icônes Android à partir de logo/logo-source.png."""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, 'android', 'res')
src = Image.open(os.path.join(ROOT, 'logo', 'logo-source.png')).convert('RGB').crop((47, 32, 1197, 1182))  # cadré sur le médaillon
for d, s in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    os.makedirs(f'{R}/mipmap-{d}', exist_ok=True)
    big = src.resize((s*4, s*4), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', big.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s*4-1, s*4-1], radius=int(s*4*.2), fill=255)
    big.putalpha(m)
    big.resize((s, s), Image.LANCZOS).save(f'{R}/mipmap-{d}/ic_launcher.png')
# icône adaptative : 108 dp dont 72 visibles, le médaillon remplit la partie visible, fond noir
for d, s in [('mdpi', 108), ('hdpi', 162), ('xhdpi', 216), ('xxhdpi', 324), ('xxxhdpi', 432)]:
    os.makedirs(f'{R}/drawable-{d}', exist_ok=True)
    fg = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    w = round(s*72/108)
    fg.paste(src.resize((w, w), Image.LANCZOS), ((s-w)//2, (s-w)//2))
    fg.save(f'{R}/drawable-{d}/ic_fg.png')
print('icônes générées')
