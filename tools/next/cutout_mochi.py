# Mochi cut-outs: the three poses share one scale, so the character does not change size between moods.
# Usage: cutout_mochi.py <masters dir> <masks dir>   (masks are <name>.png from lift.swift)
import os, sys
import numpy as np
from PIL import Image, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
masters, masks = sys.argv[1], sys.argv[2]
POSES = {'mochi-idle': 0, 'mochi-puff': 0, 'mochi-happy': .07}    # how far each pose floats above the ground line
cut = {}
for n in POSES:
    src = Image.open(f'{masters}/{n}.png').convert('RGB')
    a = Image.open(f'{masks}/{n}.png').convert('RGBA').getchannel('A').resize(src.size)
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    im = src.copy(); im.putalpha(a)
    cut[n] = im.crop(Image.fromarray((np.asarray(a) > 40).astype(np.uint8) * 255).getbbox())
side = int(max(max(c.size) for c in cut.values()) * 1.12)
for n, lift in POSES.items():
    c = cut[n]; out = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    out.paste(c, ((side - c.width) // 2, side - c.height - int(side * (.03 + lift))))
    out.resize((520, 520), Image.LANCZOS).save(f'{R}app/next/img/{n}.webp', quality=90, method=6)
    print(n, c.size)
