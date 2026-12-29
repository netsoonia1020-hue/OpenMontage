"""emoticons.py RENDER_DIR [part/parts]   then   emoticons.py pack RENDER_DIR OUT_DIR FONT
Twelve 360 px emoticons, six each."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
up = lambda s, z=1.2: (s * 1.0, -0.5, z)
SET = [  # who, name, words, expression, pose
    ("tori", "whatever", "모르겠고", "smug", dict(lean=-0.10, hands=((-1.5, -.4, .75), (1.5, -.4, .75)))),
    ("tori", "so", "어쩔", "tongue", dict(lean=0.14, squash=0.92, hands=((-1.5, -.3, .1), (1.4, -.6, .9)))),
    ("tori", "dance", "춤이나 추자", "proud", dict(hop=0.12, lean=0.14, squash=1.06, hands=(up(-1), up(1, 1.3)), feet=((-.10, 0, .02, 0), (.10, 0, .02, 0)))),
    ("tori", "snap", "꼭지 돈다", "angry", dict(squash=0.90, crown_lift=0.15, hands=((-1.5, -.3, -.1), (1.5, -.3, -.1)))),
    ("tori", "sorry", "안 미안", "sorry", dict(squash=0.95, pitch=0.05, hands=((-.45, -1.3, .28), (.45, -1.3, .28)))),
    ("tori", "home", "퇴근", "side", dict(squash=0.62, hands=((-.8, -1.2, .05), (.8, -1.2, .05)))),
    ("rella", "aing", "아잉", "smug", dict(lean=0.13, hands=((-.55, -1.2, .42), (.55, -1.2, .42)))),
    ("rella", "nope", "시룬데", "wince", dict(twist=0.22, lean=-0.10, hands=((-1.5, -.3, .5), (1.5, -.3, .5)))),
    ("rella", "lol", "ㅋㅋㅋ", "laugh", dict(squash=0.88, lean=-0.14, hands=((-1.4, -.4, .8), (1.4, -.4, .8)))),
    ("rella", "hmph", "흥", "smug", dict(yaw=math.pi - 0.35, lean=0.10, sway=0.05, hands=((-1.5, 0, .1), (1.5, 0, .1)))),
    ("rella", "huh", "?", "blank", dict(lean=0.20, hands=((-1.4, -.4, .1), (1.4, -.4, .1)))),
    ("rella", "meh", "메롱", "tongue", dict(lean=-0.08, squash=1.04, hands=(up(-1, .9), up(1, .9)))),
]

if sys.argv[1] == "pack":
    from PIL import Image
    import retro
    src, out, font = sys.argv[2:5]; os.makedirs(out, exist_ok=True)
    sheet = Image.new("RGB", (4 * 380 + 20, 3 * 380 + 20), (247, 240, 234))
    for i, (who, n, words, *_ ) in enumerate(SET):
        p = retro.sticker(Image.open(f"{src}/{i:02d}.png"), words, font); p.save(f"{out}/{i + 1:02d}_{who}_{n}.png")
        order = [0, 6, 1, 7, 8, 2, 9, 3, 4, 10, 5, 11].index(i)
        sheet.paste(p, (20 + order % 4 * 380, 20 + order // 4 * 380), p)
    sheet.save(f"{out}/sheet.png")
else:
    import bpy, retro
    out = sys.argv[1]; k, n = map(int, sys.argv[2].split("/")) if len(sys.argv) > 2 else (0, 1)
    os.makedirs(out, exist_ok=True)
    s, cam = retro.setup(120, 120, 64); s.render.film_transparent = True
    s.render.image_settings.color_mode = "RGBA"
    for m in ("key",):
        l = bpy.data.lights.new(m, "AREA"); l.energy, l.size = 60, 1.4
        o = bpy.data.objects.new(m, l); s.collection.objects.link(o); o.location = (-1.6, -3.2, 3.2); o.rotation_euler = (0.80, 0, -0.45)
    two = {w: retro.Toy(w) for w in ("tori", "rella")}
    for i, (who, _, _, e, pose) in enumerate(SET):
        if i % n != k: continue
        for w, c in two.items():
            c.expr(e); c.pose(**({"x": 0, "yaw": 0.0, **pose} if w == who else {"x": 60}))
        retro.aim(cam, (0, -8.0, 1.5), (0, 0, 0.40), 166)
        s.render.filepath = f"{out}/{i:02d}.png"; bpy.ops.render.render(write_still=True)
