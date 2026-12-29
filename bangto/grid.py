"""grid.py OUT IN... : 2-column pixel comparison grid, labelled A, B, C..."""
import sys
from PIL import Image, ImageDraw, ImageFont
from pixel import pixelate
out, *ins = sys.argv[1:]
W, H = 1080, 810
g = Image.new("RGB", (W * 2, H * ((len(ins) + 1) // 2)))
ft = ImageFont.load_default(size=90)
for i, f in enumerate(ins):
    p = pixelate(Image.open(f), 270, 20, .15, W); ImageDraw.Draw(p).text((36, 20), "ABCDEFGH"[i], font=ft, fill=(60, 30, 25))
    g.paste(p, ((i % 2) * W, (i // 2) * H))
g.save(out)
