"""Tiles 1:1 crops of an image: python tools/closeups.py IMAGE OUT x,y [x,y ...] (centres, 560 px each)."""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB"); at = [tuple(map(int, a.split(","))) for a in sys.argv[3:]]
S = 560; out = Image.new("RGB", (S * 2 + 8, (S + 8) * ((len(at) + 1) // 2)), "white")
for i, (x, y) in enumerate(at):
    out.paste(im.crop((x - S // 2, y - S // 2, x + S // 2, y + S // 2)), (i % 2 * (S + 8), i // 2 * (S + 8)))
out.save(sys.argv[2])
