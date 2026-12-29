"""pfp.py RENDER_DIR duo|tori|rella   then   pfp.py pack RENDER_DIR OUT_DIR : 1080 px profile pictures, safe inside a circle."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageFilter
import retro
SKY = dict(duo=((150, 200, 244), (226, 238, 246)), tori=((255, 214, 120), (255, 240, 200)), rella=((176, 224, 196), (232, 246, 232)))

if sys.argv[1] == "pack":
    src, out = sys.argv[2:4]; os.makedirs(out, exist_ok=True); prev = Image.new("RGB", (1500, 760), (250, 250, 250))
    for i, n in enumerate(("duo", "tori", "rella")):
        im = Image.open(f"{src}/{n}.png").convert("RGBA"); w = im.width
        t = np.linspace(0, 1, w)[:, None, None]
        bg = np.array(SKY[n][0]) * (1 - t) + np.array(SKY[n][1]) * t
        bg = np.repeat(bg, w, 1) + (retro.fbm(w, w, (4, 4), 5, 5)[..., None] - 0.5) * 20
        a = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))
        on = Image.fromarray(((np.asarray(im)[..., 3] > 110) * 255).astype(np.uint8))
        a.paste((255, 255, 255), (0, 0), on.filter(ImageFilter.MaxFilter(7))); a.paste(im.convert("RGB"), (0, 0), on)
        big = retro.finish(a, 0.45, 1080 // w); big.save(f"{out}/profile_{n}.png")
        yy, xx = np.mgrid[0:480, 0:480]; m = Image.fromarray(((((xx - 240) ** 2 + (yy - 240) ** 2) < 240 ** 2) * 255).astype(np.uint8))
        prev.paste(big.resize((480, 480)), (10 + i * 500, 10), m)
        tiny = big.resize((110, 110), Image.LANCZOS); prev.paste(tiny, (195 + i * 500, 560), m.resize((110, 110)))
    prev.save(f"{src}/preview.png")
else:
    import bpy
    out, n = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
    s, cam = retro.setup(216, 216, 64); s.render.film_transparent = True; s.render.image_settings.color_mode = "RGBA"
    l = bpy.data.lights.new("key", "AREA"); l.energy, l.size = 60, 1.4
    o = bpy.data.objects.new("key", l); s.collection.objects.link(o); o.location, o.rotation_euler = (-1.6, -3.2, 3.2), (0.80, 0, -0.45)
    if n != "rella":
        a = retro.Toy("tori"); a.expr("smug")
        a.pose(**(dict(x=-0.42, lean=0.10, hands=((-1.2, -.8, .9), (0.4, -1.2, .1))) if n == "duo" else dict(lean=-0.08, hands=((-1.4, -.5, .1), (1.4, -.5, .9)))))
    if n != "tori":
        b = retro.Toy("rella"); b.expr("smug")
        b.pose(**(dict(x=0.44, y=0.05, lean=-0.12, hands=((-0.4, -1.2, .1), (1.2, -.8, .9))) if n == "duo" else dict(lean=0.09, hands=((-.5, -1.2, .36), (.5, -1.2, .36)))))
    retro.aim(cam, (0, -8.0, 1.2), (0, 0, 0.46 if n == "duo" else 0.50 if n == "tori" else 0.53), 133 if n == "duo" else 176)
    s.render.filepath = f"{out}/{n}.png"; bpy.ops.render.render(write_still=True)
