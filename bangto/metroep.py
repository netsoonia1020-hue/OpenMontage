"""EP01 '저 내릴게요', retro look. 150 BPM, 15 fps, 26 beats = 156 frames, loops.

metroep.py RENDER_DIR FRAMES FONT            render (FRAMES like 0-155:3:1 or 3,20,60)
metroep.py finish RENDER_DIR OUT_DIR FONT    haze, captions, 1080x1920 frames
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPB, TOTAL, SHUT, HUSH, DROP, SAD = 6, 156, 15, 30, 48, 144
CAPTIONS = [(0, 14, "저 내릴게요!!", 126), (18, 30, "...", 126), (38, 48, "모르겠고~", 84), (102, 114, "열차도 신남", 66), (146, 156, "(내릴 역 지나침)", 84)]


def haze_at(f):
    if f >= SAD: return 0.9 + 0.9 * min(1, (f - SAD + 1) / 3)
    return 0.62


def spin(f):
    a = 0.0
    for i in range(30, f):
        a += 0.0 if i < 34 else 0.06 + 1.3 * ((i - 34) / 13) ** 2 if i < 47 else 1.36 if i < SAD else 0.10
    return a


if sys.argv[1] == "finish":
    import glob
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import retro
    src, out, font = sys.argv[2:5]; os.makedirs(out, exist_ok=True)
    ft = ImageFont.truetype(font, 24)
    for p in sorted(glob.glob(src + "/*.png")):
        f = int(os.path.basename(p)[:4]); im = retro.finish(Image.open(p), haze_at(f), 1)
        for a, b, t, y0 in CAPTIONS:
            if a <= f < b:
                m = Image.new("L", im.size); d = ImageDraw.Draw(m); d.fontmode = "1"
                y = y0 + (2 if (f - a) == 0 else 0) - (2 if (f - a) == 1 else 0)
                d.text(((im.width - d.textlength(t, font=ft)) // 2, y), t, font=ft, fill=255)
                im.paste((26, 14, 16), (0, 0), m.filter(ImageFilter.MaxFilter(5))); im.paste((255, 255, 255), (0, 0), m)
        im.resize((im.width * 4, im.height * 4), Image.NEAREST).save(f"{out}/{f:04d}.png")
    sys.exit()

import bpy, retro
from metro import Metro, EX
from ep01 import move_point, move_jump, parse
from moves import wiggle
pi, sin, cos = math.pi, math.sin, math.cos
out, spec, font = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
s, cam = retro.setup(samples=24)
M = Metro(font)
sun = bpy.data.lights["sun"]
two = dict(tori=retro.Toy("tori"), rella=retro.Toy("rella"))
crowd = [retro.Toy("leek"), retro.Toy("egg"), retro.Toy("onion2")]
STARE = dict(hands=((-1.5, -.4, .15), (1.5, -.4, .15)))
DISCO = [(1.0, 0.78, 0.86), (0.78, 0.90, 1.0), (1.0, 0.95, 0.70), (0.80, 1.0, 0.84)]
lerp = lambda a, b, t: a + (b - a) * max(0, min(1, t))


def riders(f, amt, st=None, outside=False):
    """Deadpan vegetables. Seated they ride their seats; their faces never change."""
    for i, c in enumerate(crowd):
        c.expr(("side", "blank", "side")[i])
        k = (f + 3 * (i % 2)) % 6; b = 1 if ((f + 3 * i) // 6) % 2 else -1
        p = dict(squash=1 + amt * ([0.82, 0.93, 1.05, 1.09, 1.03, 0.93][k] - 1), lean=amt * 0.15 * b,
                 hands=((-1.45, -.3, .1 + amt * .9 * (b > 0)), (1.45, -.3, .1 + amt * .9 * (b < 0))))
        if outside:
            c.pose(x=EX + (-0.72, 0.02, 0.74)[i], y=(1.60, 1.80, 1.60)[i], z=st["hop"], scale=1.0, **p)
        else:
            c.pose(x=(-1.16, 0.0, 1.16)[i], y=1.22, z=0.44 + amt * [0, .05, .17, .21, .13, .02][k], **p)


for f in parse(spec):
    t = f / 15; d = f - DROP; bar, r = divmod(max(d, 0), 24); beat = max(d, 0) // 6; k = f % 6
    dancing = DROP <= f < SAD
    air = 1.0 if dancing and bar == 3 else 0.0
    st = M.dance(max(d, 0), 1.0 if dancing else 0.0, t, air)
    sun.color = DISCO[beat % 4] if dancing else (1.0, 0.93, 0.82)
    M.lamps(DISCO[beat % 4] if dancing else (1, 1, 1), 1.0)
    punch = [0.40, 0.18, 0.06, 0, 0, 0][k] if dancing else 0
    a = spin(f)
    if f < HUSH:                                             # platform. so close
        M.door(1.0 if f < SHUT else lerp(1, 0, (f - SHUT + 1) / 4)); riders(0, 0, st, True)
        for j, (n, c) in enumerate(two.items()):
            fl = (1, -1)[j]; step = lerp(0.80, 0.62, (f - 3) / 9)
            if f < SHUT:
                c.expr("smug" if n == "rella" else "laugh")
                p = dict(squash=[1.05, 0.94, 1.0][(f + j) % 3], lean=0.08 * (1 if (f // 3 + j) % 2 else -1),
                         hands=((-1.3, -.6, 1.15 if (f // 2) % 2 and j == 0 else .2), (1.3, -.6, 1.15 if (f // 2) % 2 or j else .2)))
            else:
                c.expr("blank")
                p = dict(squash={18: 0.74, 19: 1.14, 20: 0.95}.get(f, 1.0), pitch=0.0, hands=((-.9, -1.1, .5), (.9, -1.1, .5)))
            c.pose(x=EX - 0.47 * fl, y=step, scale=0.90, crown=0.35, **p)
        jolt = {18: 0.10, 19: -0.07, 20: 0.04}.get(f, 0); push = max(0, f - 20) * 0.10
        retro.aim(cam, (EX, -7.9 + push, 1.5 + jolt), (EX, 0, 1.12 + jolt), 66)
    elif f < DROP:                                           # inside. silence. the stalk starts to turn
        riders(0, 0); g = f - HUSH
        for j, (n, c) in enumerate(two.items()):
            c.expr("blank" if f < 40 else "smug")
            tr = 0.035 * (1 if f % 2 else -1) if f >= 40 else 0
            c.pose(x=(-0.54, 0.54)[j], y=-0.3, lean=tr, squash=1 - 0.012 * max(0, f - 40), crown=a * (1, -1)[j], **STARE)
        retro.aim(cam, (0, -8.6, 1.35), (0, 0, 0.86), 72 + 0.45 * g)
    elif f < SAD and bar == 2:                               # outside: the entire train is dancing
        M.door([1.0, 0.75, 0.15, 0.0, 0.35, 0.8][k]); riders(d, 1, st, True)
        for j, (n, c) in enumerate(two.items()):
            c.expr("proud" if beat % 2 else "laugh"); p = move_jump(r, (1, -1)[j]); p["twist"] = 0
            p["hop"] = p["hop"] * 0.45 + st["hop"]
            c.pose(x=EX + (-0.47, 0.47)[j], y=0.72, scale=0.86, crown=a * (1, -1)[j], **p)
        retro.aim(cam, (EX, -9.6 + punch, 1.5), (EX, 0, 1.35), 62, roll=0.02 * st["s"])
    elif f < SAD:
        riders(d, 1.0)
        for j, (n, c) in enumerate(two.items()):
            fl, yaw, lift = (1, -1)[j], 0, 0.03
            if bar == 0: p = move_point(r, fl); c.expr("smug")
            elif bar == 1:
                p = wiggle(r, fl); c.expr("smug"); yaw = pi * fl * (min(1, (r + 1) / 4) if r < 19 else 1 + min(1, (r - 18) / 4))
            else: p = move_jump(r, fl); c.expr("proud" if beat % 2 else "laugh"); lift = 0.10
            c.pose(x=(-0.56, 0.56)[j], y=-0.3, yaw=yaw, crown=a * fl, crown_lift=lift, **p)
        loc, tgt, lens = [((0, -8.8 + punch, 1.55), (0, 0, 1.45), 62), ((0.5 * sin(r / 24 * 2 * pi), -8.4 + punch, 0.9), (0, 0, 1.40), 62), None, ((0, -9.0 + punch * 1.4, 1.2), (0, 0, 1.55), 60)][bar]
        retro.aim(cam, loc, tgt, lens, roll=(0, 0.035, 0, 0.05)[bar] * st["s"])
    else:                                                    # they missed the stop. again
        riders(0, 0); g = f - SAD
        for j, (n, c) in enumerate(two.items()):
            c.expr("sorry"); c.pose(x=(-0.52, 0.52)[j], y=-0.3, lean=0.07 * (1, -1)[j], squash=0.97, crown=a * (1, -1)[j], hands=((-.8, -1.1, .2), (.8, -1.1, .2)))
        retro.aim(cam, (0, -8.4, 1.1), (0, 0, 0.80), 76 + 0.4 * g)
    s.render.filepath = f"{out}/{f:04d}.png"
    bpy.ops.render.render(write_still=True)
