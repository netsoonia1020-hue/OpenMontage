"""EP01, reel cut: "난 슬플 때 춤을 춰". The camera operator is a character: gets hit by the door, falls over, ends up dancing.
15 fps, 6 frames per beat (150 BPM). EDIT is the running order: 516 frames = 34.4 s.

reel01.py RENDER_DIR FRAMES FONT          reel01.py finish RENDER_DIR OUT_DIR FONT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H, SHUT, DROP, SAD, TOTAL = 360, 640, 15, 72, 240, 264
Y, WH = (255, 226, 60), (255, 255, 255)
COLD = 300                                                             # nobody joins in ... then one does ... then another
SUBS = [(0, 15, "출근길 8시 지옥철", 146)]
CAPTIONS = [(0, 15, "내릴게요~!!", 96, WH), (19, 30, "...", 300, WH), (31, 51, "난 슬플 때...", 96, WH), (51, 72, "춤을 춰!!!", 96, Y),
            (170, 190, "(열차도 신남)", 440, WH), (241, 252, "(내릴 역 지나침)", 96, WH), (252, 264, "(부장님도 지각)", 96, WH),
            (COLD + 8, COLD + 24, "(정적)", 470, WH), (COLD + 26, COLD + 36, "(눈치)", 470, WH), (COLD + 36, COLD + 48, "통통통통", 96, WH), (COLD + 48, COLD + 60, "띠띠띠띠", 96, WH), (COLD + 60, COLD + 72, "땡~ 땡~", 96, WH), (COLD + 72, COLD + 84, "(...어?)", 470, Y)]
TONG, KEYS, BELL, ALL = [COLD + q for q in (36, 39, 42, 45)], [COLD + q for q in (48, 51, 54, 57)], [COLD + q for q in (60, 66)], [COLD + q for q in (72, 75, 78, 81)]
NOTES = [(f, 236 + 10 * (i % 2), 330) for i, f in enumerate(TONG)] + [(f, 226 + 12 * i, 330) for i, f in enumerate(KEYS)] + [(f, 180 + 40 * i, 210) for i, f in enumerate(BELL)] + [(f, x + 6 * i, 330) for i, f in enumerate(ALL) for x in (70, 180, 290)]
PAL = [(255, 84, 120), (40, 190, 164), (255, 206, 60), (120, 96, 250), (70, 170, 255)]
BRK, FIN, THI = 400, 450, 546                                                     # the head of department gets on (48 frames) / and cannot help himself (72 frames)
CAPTIONS += [(BRK + 2, BRK + 16, "(부장님 탑승)", 450, WH), (BRK + 16, BRK + 28, "(전원 얼음)", 96, WH), (BRK + 28, BRK + 39, "(까딱)", 96, WH), (BRK + 39, BRK + 48, "(까딱까딱)", 96, WH), (FIN, FIN + 22, "부장님 해방!!!", 96, Y), (THI, THI + 14, "(뇌절)", 96, Y), (THI + 14, THI + 26, "(그만해)", 96, WH), (THI + 26, THI + 48, "부장님이 앵콜함", 134, Y)]
EDIT = [*range(0, 72), *range(COLD, COLD + 84), *range(72, 168), *range(192, 240), *range(BRK, BRK + 48), *range(FIN, FIN + 24), *range(168, 192), *range(FIN + 24, FIN + 72), *range(240, 264), *range(THI, THI + 48)]      # 516 frames, 34.4 s. just when you think it is over, it is not


SUBS += [(THI + 26, THI + 48, "지각 사유", 92)]                                        # every episode ends on a deadpan reason nobody saw coming


def haze_at(f):
    return .85 if 30 <= f < 51 or SAD <= f < 252 else .16


def spin(f):
    a = 0.0
    for i in range(50, f): a += 1.36 if DROP - 2 <= i < SAD else 0.1 if SAD <= i < 252 else 0.6 if i >= 252 else 0.05 + 1.3 * ((i - 50) / 20) ** 2
    return a


sin_ = math.sin
if sys.argv[1] == "finish":
    import glob
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import retro
    src, out, font = sys.argv[2:5]; os.makedirs(out, exist_ok=True); ft = ImageFont.truetype(font, 36)
    capfont = sys.argv[5]; k_, n_ = map(int, (sys.argv[6] if len(sys.argv) > 6 else "0/1").split("/"))
    for p in sorted(glob.glob(src + "/*.png"))[k_::n_]:
        nm = os.path.basename(p); f = int(nm[:4]) + {"a": .25, "b": .5, "c": .75}.get(nm[4], 0); im = retro.finish(Image.open(p), haze_at(f), 1, 64)
        a = np.asarray(im, np.float32); h, w = a.shape[:2]; yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]
        sh = {DROP: 5, DROP + 1: 3, DROP + 2: 2, 18: 4, 19: 3, 20: 1, SAD: 3, SAD + 1: 2}.get(int(f), 0)               # lens knocked out of line
        if sh: a = np.stack([np.roll(a[..., 0], sh, 1), a[..., 1], np.roll(a[..., 2], -sh, 1)], 2)
        a = a * (1 - (0.30 if 30 <= f < 51 or DROP - 12 <= f < DROP else 0.10) * np.clip((xx ** 2 * .8 + yy ** 2 * .9 - .55), 0, 1))[..., None]      # vignette
        glow = lambda f: {THI: .60, THI + 1: .25, FIN: .60, FIN + 1: .25, DROP: .60, DROP + 1: .25, 51: .30, 52: .10}.get(f, .10 if DROP < f < SAD and (f - DROP) % 24 == 0 else 0)
        fl_ = glow(f) if f % 1 == 0 else glow(int(f)) * (1 - f % 1) + glow(int(f) + 1) * (f % 1) * (int(f) + 1 not in (DROP, 51, FIN, THI)); a = a + (255 - a) * fl_
        # grade: shadows lean violet, lights lean warm; blue and drained when sad, cold for the boss, full colour for the party
        l_ = a.mean(2, keepdims=True) / 255; sad_ = 30 <= f < 51 or SAD <= f < 252; cold_ = BRK + 7 <= f < BRK + 39; sat = .80 if sad_ else .90 if cold_ else 1.16 if DROP <= f < SAD or f >= FIN else 1.08
        tint_ = np.array((-16, -2, 20) if sad_ else (-8, -4, 14) if cold_ else (0, 0, 0), np.float32); a = l_ * 255 + (a - l_ * 255) * sat + tint_ * (1 - abs(2 * l_ - 1)) + np.array((3, -3, 9), np.float32) * np.clip(.5 - l_, 0, .5) * 2 + np.array((5, 2, -5), np.float32) * np.clip(l_ - .5, 0, .5) * 2
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im); d.fontmode = "1"; rr = lambda i, k: (sin_(i * 127.1 + k * 311.7) * 43758.5453) % 1
        party = DROP <= f < SAD and not 168 <= f < 192 or f >= FIN; big = f >= FIN
        if party:                             # confetti, square, obviously
            for i in range(110 if f >= THI else 70 if big else 34):
                q = f - DROP + 40 * rr(i, 3); y_ = (rr(i, 1) * h + q * (5 + 5 * rr(i, 2))) % (h + 20) - 10; x_ = (rr(i, 4) * w + 9 * sin_(q * .3 + i)) % w; b_ = 3 + (i % 3); fl2 = (int(q) + i) % 4
                d.rectangle((int(x_), int(y_), int(x_) + (b_ if fl2 else 1), int(y_) + b_ + (fl2 == 0)), fill=PAL[i % 5])
        fn = ImageFont.truetype(font, 48)
        for i, (f0_, x0, y0) in enumerate(NOTES + [(q, x, 300) for q in [*range(DROP, SAD, 6), *range(FIN, FIN + 72, 6), *range(THI, THI + 48, 6)] for x in ((40, 300) if q // 6 % 2 else (90, 260))]):
            q = f - f0_
            if 0 <= q < 8 and not 168 <= f < 192 and not BRK <= f < FIN and not (SAD <= f < 270):
                m = Image.new("L", im.size); ImageDraw.Draw(m).fontmode = "1"; d2 = ImageDraw.Draw(m); d2.fontmode = "1"; d2.text((x0 + 8 * (1 if (q // 2) % 2 else -1), int(y0 - 14 * q + q * q)), "♪", font=fn, fill=255)
                im.paste((255, 255, 255), (0, 0), m.filter(ImageFilter.MaxFilter(5))); im.paste(PAL[i % 5], (0, 0), m)
        im = im.resize((im.width * 3, im.height * 3), Image.NEAREST); d = ImageDraw.Draw(im)
        def line(t, y, size, col, q=9.0, dx=0, dy=0):                               # round, plain, readable: full resolution, never pixels. pops in
            z = size * (1 - .45 * math.exp(-1.1 * q) * math.cos(1.5 * q)); d.text((im.width / 2 + dx, y * 3 + 54 + dy), t, font=ImageFont.truetype(capfont, max(8, round(z))), fill=col, anchor="mm", stroke_width=round(z * .11), stroke_fill=(26, 14, 16))
        for a, b, t, y, col in CAPTIONS:
            if a <= f < b: loud = t.endswith("!!!"); line(t, y, 132 if loud else 112, col, f - a, 7 * sin_(f * 3.1) * loud, 7 * sin_(f * 4.3 + 1) * loud)
        for a, b, t, y in SUBS:
            if a <= f < b: line(t, y - 2, 68, (255, 190, 180))
        im.save(f"{out}/{nm}", compress_level=1)
    sys.exit()

import bpy, retro
from metro import Metro, EX
from ep01 import move_point, move_jump, move_twist, parse
from moves import wiggle
import stage, outfit, smile
pi, sin, cos = math.pi, math.sin, math.cos
out, spec, font = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
s, cam = retro.setup(W, H, samples=5)
c_ = s.cycles; c_.use_denoising, c_.denoiser, c_.denoising_input_passes, c_.denoising_prefilter = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL", "FAST"      # many lamps = grain; the pixels themselves stay hard
s.render.use_persistent_data = True; s.render.threads_mode, s.render.threads = "AUTO", 0        # scene kept in memory between frames
c_.max_bounces, c_.diffuse_bounces, c_.glossy_bounces = 2, 1, 1
M = Metro(font, morning=True); sun = bpy.data.lights["sun"]
for m_ in bpy.data.materials:                                            # push the distance fog back: these cameras stand further away
    for n_ in m_.node_tree.nodes if m_.use_nodes else []:
        if n_.type == "MAP_RANGE" and n_.inputs[1].default_value == 9.0: n_.inputs[1].default_value, n_.inputs[2].default_value = 13.0, 48.0
for o_ in bpy.data.objects:                                                # outside: light only gets out through windows and doors
    if o_.name.startswith(("tr_s", "dr0", "dr1")): o_.visible_shadow = True
rig = stage.Rig(s)
wet = retro.material("m_wet", retro.to_image("wet", __import__("numpy").full((4, 4, 3), (178, 226, 255), "uint8")), rough=0.1, spec=1.0, haze=0)
sweat = stage.Sweat(18, wet)
KICK = [(18, 19.5, 1.1), (30, 40, -.17), (SAD, SAD + 5, .62)]              # door, pulling away, emergency brake
LEGS = [(0, 0), (30, 0), (44, 5.5), (SAD, 7), (SAD + 6, 0), (TOTAL, 0)]
two = [retro.Toy("tori"), retro.Toy("rella")]
for q_ in two: outfit.dress(q_, "gingham")                                # she forgot to take the roller out. nobody tells her
chief = retro.Toy("pump"); outfit.boss(chief); outfit.head_tie(chief); outfit.roller(chief); LOOT = [o for o in bpy.data.objects if o.name.startswith(("pump_bandm", "pump_knot", "pump_tail", "pump_rm", "pump_rh"))]; LOST = [o for o in bpy.data.objects if o.name.startswith(("rella_rm", "rella_rh", "pump_ntie"))]; band_ = outfit.head_tie(two[0]); BAND, NECK = [o for o in bpy.data.objects if o.name.startswith(("tori_bandm", "tori_knot", "tori_tail"))], bpy.data.objects["tori_ntie"]
KINDS8 = ["leek", "egg", "onion2", "egg", "leek", "onion2", "leek", "egg"]
crowd = [retro.Toy(k, f"{k}_{i}") for i, k in enumerate(KINDS8)]
STARE = dict(hands=((-1.5, -.4, .15), (1.5, -.4, .15)))
DISCO = [(1.0, 0.10, 0.45), (0.08, 0.55, 1.0), (1.0, 0.55, 0.05), (0.35, 0.15, 1.0)]
lerp = lambda a, b, t: a + (b - a) * max(0, min(1, t))


def aim(loc, tgt, lens, roll=0.0, hand=1.0):
    """Hand-held: a slow drift plus a little tremble on top of whatever the shot asks for."""
    n = lambda q, k: hand * (0.030 * sin(f * 0.31 * k + q) + 0.014 * sin(f * 1.9 * k + 2 * q))
    retro.aim(cam, (loc[0] + n(1, 1), loc[1], loc[2] + n(4, 1.1)), (tgt[0] + n(2, .9), tgt[1], tgt[2] + n(5, 1)), lens, roll + n(3, .8) * 0.5)


mix = lambda p, q, u: tuple(lerp(i, j, u) for i, j in zip(p, q))
snap = lambda r, n=3: 1 - (1 - max(0, min(1, r / n))) ** 3                # fast start, soft landing
say = lambda f, on, off: on if (f // 2) % 2 == 0 else off               # flapping mouth


OUT = [(-.78, 1.30), (.05, 1.62), (.80, 1.36), (-.42, 1.95), (.44, 2.0), (-.95, 1.95), (.98, 1.95), (0, 2.05)]          # behind the doors: no air left
SEAT = [(-1.16, 1.22), (0, 1.22), (1.16, 1.22), (-1.46, .10), (1.42, .22), (1.55, -.55), (-1.55, -.62), (.0, .62)]       # three sitting, five standing far too close
FLOOR = [(-1.30, .25), (0, .45), (1.30, .25), (-.68, 1.15), (.68, 1.15), (1.75, -.55), (-1.75, -.55), (0, 1.5)]            # V formation


np_ = __import__("numpy"); flat = lambda n, c, **k: retro.material("m_" + n, retro.to_image(n, np_.full((4, 4, 3), c, "uint8")), **k)
phone, cup = retro.empty("phone"), retro.empty("cup")
for nm, sz, lo, m_ in (("b", (.24, .024, .40), (0, 0, 0), flat("ph", (255, 150, 190), rough=.3, spec=.6)), ("c", (.08, .012, .08), (-.05, -.015, .135), M.dark), ("s", (.20, .004, .36), (0, .015, 0), M.lamp)):
    o_ = retro.box("ph_" + nm, sz, lo, m_, 1, phone)
    if nm == "b": o_.modifiers.new("b", "BEVEL").width = .014
retro.lathe("cup_b", [(.095, 0), (.10, .02), (.125, .30), (.125, .31)], flat("cup", (60, 206, 190), rough=.25, spec=.7), cup, 18); retro.lathe("cup_l", [(.136, .30), (.136, .345), (.11, .365)], flat("cupl", (255, 255, 250), rough=.3), cup, 18)
retro.lathe("cup_s", [(.014, .34), (.014, .52)], flat("cups", (255, 84, 120)), cup, 8).rotation_euler = (0, .16, 0)
smile.put("phone", 0, -.018, -.04, .20, phone); smile.put("cup", 0, -.128, .17, .17, cup)
since = lambda f, H: min([f - q for q in H if q <= f] or [99])


def band(g, idle=False):
    """Three strangers, one hook: tumbler, phone keys, grab handle. Each keeps going once started."""
    f = COLD + g; hit = [since(f, H) for H in (KEYS + ALL + [COLD + 60 + 6 * q for q in range(2)], TONG + ALL + [COLD + 48 + 6 * q for q in range(4)], BELL + [COLD + 72, COLD + 78])]; on = (g >= 48, g >= 36, g >= 60)
    for i in range(3):
        k = min(hit[i], 5); sq = [.84, 1.08, 1.04, 1.0, 1.0, 1.0][k] if on[i] and not idle else 1.0; x, y = SEAT[i]; up = 0
        if i == 2 and on[2] and not idle: up = [.40, .30, .10, 0, 0, .12][k]; sq = [.90, 1.12, 1.06, .84, .94, 1.12][k]         # headbutts the handle
        tap = .9 if k < 2 and on[i] else 0
        H = {0: ((-1.4, -.4, .1), (.95, -1.5, .30 - .25 * tap)), 1: ((-1.45, -.3, .1), (1.45, -.8, .85 - .85 * tap)), 2: ((-1.4, -.4, .1 + 1.0 * (up > .05)), (1.4, -.4, .1 + 1.0 * (up > .05)))}[i]
        crowd[i].pose(x=x, y=y, z=.44 + up, squash=sq, lean=(.05 if k < 3 else -.02) * (1 if i != 2 else -1) * on[i] * (not idle), hands=H)
        look = "side" if (g < 36 or idle) else "blank"
        crowd[i].expr(("smug" if g < 76 else "laugh") if on[i] and not idle else look)
    kc = since(f, TONG + ALL) if not idle else 9
    phone.location = (SEAT[0][0] + .20, 1.22 - .46, .44 + .20 - .02 * (hit[0] < 2 and on[0])); phone.rotation_euler = (-.55, .12, .1); cup.location = (.44, 1.22 - .34, .44); cup.scale = (1.12, 1.12, .82) if kc == 0 else (.95, .95, 1.08) if kc == 1 else (1, 1, 1); cup.rotation_euler = (0, .10 * (kc == 0) - .05 * (kc == 1), 0)
    q = M.straps[4]; r_ = since(f, BELL + [COLD + 72, COLD + 78]) if not idle else 99; q.location = (SEAT[2][0], 1.10, 2.36 + .16 * (r_ == 0)); q.rotation_euler = (0, .75 * math.exp(-r_ * .22) * cos(r_ * 1.1) if r_ < 40 else 0, 0)


def splash(two_x, y):
    """Sweat thrown off on each landing of the dance; tears that keep going when the train does not."""
    B = []
    for b in range(28):
        f0 = DROP + 6 * b
        for j in (0, 1):
            for m in range(3):
                q = b * 7 + j * 3 + m; an = 2.4 * q; B.append((f0, (two_x[j] + .3 * sin(an), y - .15, .95), (1.1 * sin(an), -.5 + .5 * cos(an), 2.6 + .5 * sin(q * 1.7))))
    for j in (0, 1):
        for m in range(3): B.append((SAD + 1 + m, (two_x[j] + .2, y - .5, .62), (3.2 - .5 * m, -.2, 1.2 + .3 * m)))
    return B


def light(f, bar, r, k, dancing, st):
    """Every mood has its own set-up. Colours only ever come from behind; faces stay readable."""
    c1, c2 = DISCO[(f - DROP) // 6 % 4], DISCO[((f - DROP) // 6 + 1) % 4]
    amb, sunk, sunc = ((1, .92, .86), .72), 1.5, (1, .92, .80)                                  # 8 a.m., merciless
    dusk = pin = rim = cab = plat = 0.0; lamp = ((1, 1, 1), 1.0)
    KEY = [(1, .88, .94), (.84, .94, 1), (1, .94, .78), (.92, .84, 1), (1, .90, .84), (.86, 1, .94), (1, .86, .92)]                 # every bar of the party has its own air
    if f < 30: cab, plat = (0.15 if f in (18, 20, 21) else .8), .30; amb, sunk = ((.92, .94, 1.0), .68), 1.0
    elif f < 51: amb, sunk, dusk, pin = ((.62, .72, 1.0), .62), .85, .55, .30
    elif f < DROP: amb, sunk, pin = ((.62, .56, 1.0), .42), .55, .9; rim = 0 if f < 60 else (f % 2) * (f - 58) / 14
    elif dancing: amb, sunk, rim, pin, lamp = (KEY[bar % 7], .72), 1.15, .55, .45, (c1, 1.0); cab = .8; plat = .30 if bar == 4 else 0.0; sunk = .9 if bar == 4 else sunk
    elif SAD <= f < 252: off = f in (SAD, SAD + 1, SAD + 3); amb, sunk, lamp = (((.72, .84, .95), .10 if off else .60), .2 if off else 1.1, ((.9, 1, .97), .1 if off else 1.0))
    if f == COLD + 5: amb, sunk, sunc, pin = ((.70, .70, 1.0), .52), .75, (.88, .86, 1), .55       # the boss brings his own weather
    elif f >= COLD: g = f - COLD; rim = .5 * max(0, (g - 72) / 12); pin = .35 if g < 24 else .12
    rig.ambient(*amb); sun.energy, sun.color = sunk, sunc; M.lamps(*lamp)
    pulse = [1.35, 1.1, .85, .75, .7, .8][k] if dancing else 1.0; sw = sin(f * 2 * pi / 24)
    rig.spot("dusk", (1.9, 4.3, 3.05), (-.35, -1.6, .15), 5200 * dusk, (1.0, .80, .50), 58, .10)
    rig.spot("dusk2", (-2.3, 4.3, 3.0), (.55, -1.2, .3), 2600 * dusk, (1.0, .84, .62), 50, .10)
    rig.spot("rimL", (-2.0 + .5 * sw, 1.45, 3.25), (.55 + .5 * sw, -.7, .2), 2300 * rim * pulse, c1, 52, .05)
    rig.spot("rimR", (2.0 + .5 * sw, 1.45, 3.25), (-.55 + .5 * sw, -.7, .2), 2300 * rim * pulse, c2, 52, .05)
    rig.spot("pin", (-.7 + .4 * sw * dancing, -3.6, 3.9), (0, -.45, .35), 2900 * pin * (1.0 if not dancing else .75 + .25 * pulse), (1.0, .95, .86), 38, .05, .2)
    rig.spot("cab", (EX + .3 * sw * dancing, 1.0, 2.75), (EX, -.4, .1), (620 if f < 30 else 1900) * cab * pulse, (1.0, .93, .82) if f < 30 else c1, 150, .12, .5)
    rig.spot("cab2", (EX, 1.9, 1.3), (EX + 1.2 * sw * dancing, -3.5, 0), (3200 * pulse if dancing and bar == 4 else 0), c2, 80, .06, .5)      # through the doors, across the platform
    rig.spot("plat", (EX - 1.0, -4.6, 5.2), (EX, .2, .6), 2300 * plat, (.86, .95, 1.0) if f < 30 else c2, 62, .08)
    show = dancing and bar not in (2, 3, 4)
    for i in range(4): rig.beam(i, ((-1.5, -.5, .5, 1.5)[i], .85, 3.5), .55 * sin(f * 2 * pi / 24 + i * 1.3), DISCO[((f - DROP) // 6 + i) % 4], (.16 * pulse if show else 0))


def moods(f):
    """What the furniture thinks. It smiles through everything, except the boss."""
    if f in (18, 19, 20): return "wince"
    if SAD <= f < 252 or BRK + 6 <= f < BRK + 39: return "shock"
    if COLD <= f < COLD + 60 or 252 <= f < COLD: return "side"
    return "party" if DROP <= f < SAD or f >= FIN or 51 <= f < 72 or COLD + 72 <= f < BRK + 6 else "smile"


def riders(f, amt, st=None, where="seat", push=0.0, amts=None, alone=False):
    """Commuters. They shove, they stare at nothing; when they join the dance their faces still never change."""
    for i, c in enumerate(crowd):
        free = DROP <= f0 < SAD or COLD + 76 + i % 4 <= f0 < BRK                # the moment of release: the first smile of the day
        c.expr(("laugh", "proud", "laugh", "laugh", "tongue", "proud", "laugh", "laugh")[i] if free else ("side", "blank", "side", "blank", "side", "blank", "blank", "side")[i] if not SAD <= f0 < SAD + 5 else "blank")
        if amts: amt = amts[i] if i < len(amts) else 0.0
        if alone and i > 2: c.pose(x=40 + 3 * i); continue
        k = (f + 3 * (i % 2)) % 6; b = 1 if ((f + 3 * i) // 6) % 2 else -1
        sh = push * sin(f * 0.9 + i * 2.1) * .6; late = stage.inertia(max(0, f - i % 3), KICK) if not DROP + 14 < f < SAD and f < COLD else 0.0      # nobody falls at the same moment
        p = dict(squash=1 + amt * ([0.82, 0.93, 1.05, 1.09, 1.03, 0.93][k] - 1) + .05 * sh, lean=amt * 0.15 * b + .07 * sh + .85 * late,
                 hands=((-1.45, -.3, .1 + amt * .9 * (b > 0)), (1.45, -.3, .1 + amt * .9 * (b < 0))))
        if where == "out": x, y = OUT[i]; c.pose(x=EX + x + .05 * sh, y=y, z=st["hop"], scale=1.0 + .12 * (i in (3, 4, 7)), **p)
        elif where == "floor":
            x, y = FLOOR[i]; q = (move_point if f % 48 < 24 else move_jump)(f, 1); q["twist"] = 0
            c.pose(x=x, y=y, scale=1.05, crown=f * 0.9, **q)
        else:
            x, y = SEAT[i]
            if i < 3: c.pose(x=x + .10 * late, y=y, z=0.44 + amt * [0, .05, .17, .21, .13, .02][k], **p)
            else: out_ = 1 + .16 * min(1, amt) * (i < 7); c.pose(x=x * out_ + .34 * late - .10 * sh * (1 if x > 0 else -1), y=y, z=amt * [0, .03, .10, .12, .08, .01][k], **p)


def hold(c, j, e="blank", x=None, y=-.3, **k): c.expr(e); c.pose(x=(-.60, .60)[j] if x is None else x, y=y, **{**dict(hands=((-1.4, -.4, 1.0), (1.4, -.4, 1.0)), lean=.10 * (1, -1)[j], squash=1.0), **k})


def boarding(g):
    """The doors open on the party of the year. The boss is standing there. Nobody breathes. His shoe has other ideas."""
    global f0
    f0 = DROP + 30 if g < 7 else 20; st = M.dance(g, 1.0 if g < 7 else 0.0, 0, 0, 0, 40.0); still = min(g, 6); T_ = [30, 36, 39, 42, 45]; k = since(g, T_); up = min([q - g for q in T_ if q > g] or [9])
    for o in [M.ceil] + M.lamps_o + M.poles: o.hide_render = False
    for o in BAND: o.hide_render = False
    NECK.hide_render = True; two[1].skirt.scale = (1, 1, 1); two[1].skirt.rotation_euler = (0, 0, 0); sweat.place([], 0); foot = .10 * (up <= 2) if g >= 27 else 0
    if g < 16:
        light(5, -1, 0, 0, False, st); M.door(snap(g, 4)); riders(still * 1, 1.0 if g < 7 else 0.0, st, "out", 0.0)
        for j, c in enumerate(two):
            c.expr("laugh" if g < 7 else "blank"); p = move_jump(still, (1, -1)[j]) if g < 7 else dict(hands=((-1.35, -.2, 1.05), (1.35, -.2, 1.05)), lean=.12 * (1, -1)[j]); p["twist"] = 0; c.pose(x=EX + (-.50, .46)[j], y=.55, scale=.9, **p)
        chief.expr("side"); chief.pose(x=EX + .72, y=-2.3, yaw=pi - .25, scale=1.30, hands=((-1.5, -.2, 0), (1.5, -.2, 0)), hop=.03 * (g < 3)); aim((EX - .55, -7.0 + .02 * g, 1.45), (EX + .12, 0, .92), 50, .02, .4)
        return
    light(COLD + 5, -1, 0, 0, False, st); riders(0, 0.0, None, "seat", 0.0)
    for j, c in enumerate(two): hold(c, j, "blank" if g < 40 else "side" if j else "blank", x=(-.98, .98)[j], y=-.2)
    hit = 1 - .10 * (k == 0) + .04 * (k == 1); chief.expr("side" if g < 28 else "blank" if g < 42 else "smug")
    chief.pose(x=0, y=-1.5, scale=1.25, squash=hit if g >= 39 else 1.0, lean=.06 * (1 if g % 6 < 3 else -1) * (g >= 39), hands=((-1.5, -.2, 0), (1.5, -.2, 0)), feet=((0, 0, 0, 0), (0, -.02, foot, .1)))
    if g < 28: aim((0, -7.2 + .06 * (g - 16), 1.0), (0, -1.5, .60), 62, 0, 0.0)                                    # he looks. they look.
    elif g < 39: aim((.95, -4.1, .34), (.28, -1.6, .16), 62, -.04, 0.0)                                           # the shoe
    else: u = (g - 39) / 8; aim((0, lerp(-5.6, -3.6, u * u), lerp(.9, .66, u)), (0, -1.5, .58), lerp(60, 44, u), .05 * (1 if g % 2 else -1) * u, 0.0)


# ---- in-betweens: 15 poses a second are the choreography; "tween" draws the three real frames between two of them (60 fps) ----
# every joint, lamp and lens follows a curve through four neighbouring poses, so nothing moves in straight lines
TWEEN = sys.argv[4] if len(sys.argv) > 4 else ""                              # which ones: "b" = the middle (30 fps), "ac" = the rest (60 fps)
SHOTS = {0, 18, 30, 60, 72, 96, 120, 126, 132, 138, 144, 168, 180, 192, 216, 240, 252, 264, COLD, COLD + 24, COLD + 36, COLD + 48, COLD + 60, COLD + 72, COLD + 84,
         BRK, BRK + 16, BRK + 28, BRK + 39, BRK + 48, FIN, FIN + 24, FIN + 48, FIN + 72, THI, THI + 24, THI + 48}
keep, phase = {}, "plain"


def state():
    D = {}
    for o in bpy.data.objects:
        D[o.name] = [o.location.copy(), o.rotation_euler.to_quaternion(), o.scale.copy(), [tuple(p.co) for q in o.data.splines for p in q.bezier_points] if o.type == "CURVE" else None,
                     (o.data.energy, tuple(o.data.color)) if o.type == "LIGHT" else (o.data.lens,) if o.type == "CAMERA" else None]
    return D


def curve(p, a, b, n, t):                                                # Catmull-Rom, a little tighter so squashes do not overshoot
    m0, m1 = (b - p) * .42, (n - a) * .42; t2, t3 = t * t, t * t * t
    return a * (2 * t3 - 3 * t2 + 1) + m0 * (t3 - 2 * t2 + t) + b * (3 * t2 - 2 * t3) + m1 * (t3 - t2)


def between(t):
    P, A, B_, N_ = (keep[k] for k in "PABN")
    for o in bpy.data.objects:
        p, a, b, n = P[o.name], A[o.name], B_[o.name], N_[o.name]; far = 1e9 if o.type == "CAMERA" else 1.5
        L = [q[0].copy() for q in (p, a, b, n)]
        if o.name.startswith("city"):
            for q in L: q.x += 32 * round((L[1].x - q.x) / 32) if abs(L[1].x - q.x) > 8 else 0
        if (L[2] - L[1]).length > far: continue                                            # parked or respawned, not moving
        if (L[0] - L[1]).length > far: L[0], p = L[1], a
        if (L[3] - L[2]).length > far: L[3], n = L[2], b
        Q = [q[1].copy() for q in (p, a, b, n)]
        for i in (1, 2, 3):
            if Q[i - 1].dot(Q[i]) < 0: Q[i].negate()
        o.location = curve(*L, t); o.scale = curve(p[2], a[2], b[2], n[2], t)
        if max((Q[1] - q).magnitude for q in Q) > 1e-6: r_ = type(Q[0])([curve(*c, t) for c in zip(*Q)]); r_.normalize(); o.rotation_euler = r_.to_euler(o.rotation_euler.order)
        if a[3]:
            for h, *c in zip([h for z in o.data.splines for h in z.bezier_points], p[3], a[3], b[3], n[3]): h.co = [curve(*q, t) for q in zip(*c)]
        if o.type == "LIGHT": o.data.energy = max(0, a[4][0] + (b[4][0] - a[4][0]) * t); o.data.color = [i + (j - i) * t for i, j in zip(a[4][1], b[4][1])]
        if o.type == "CAMERA": o.data.lens = curve(p[4][0], a[4][0], b[4][0], n[4][0], t)


def extend(A, B_):                                                       # one pose past the end of a shot, on the way it was going
    D = {}
    for k, a in A.items():
        b = B_[k]; q = b[1].copy(); q = -q if a[1].dot(q) < 0 else q
        D[k] = [b[0] * 2 - a[0], q * 2 - a[1], b[2] * 2 - a[2], [tuple(2 * j - i for i, j in zip(x, y)) for x, y in zip(a[3], b[3])] if a[3] else None, (b[4][0], b[4][1]) if len(b[4] or ()) == 2 else (2 * b[4][0] - a[4][0],) if b[4] else None]
        if (b[0] - a[0]).length > 1.5 and k != "cam": D[k] = b
    return D


def shoot(f1):
    if phase in keep_: keep[phase] = state(); return
    if phase == "plain": s.render.filepath = f"{out}/{f1:04d}.png"; bpy.ops.render.render(write_still=True); return
    if f1 in SHOTS: keep["P"] = extend(keep["B"], keep["A"]) if f1 + 1 not in SHOTS else keep["A"]
    if f1 + 1 in SHOTS: keep["B"] = extend(keep["P"], keep["A"]); keep["N"] = extend(keep["A"], keep["B"])
    elif f1 + 2 in SHOTS: keep["N"] = extend(keep["A"], keep["B"])
    for i in ["_abc".index(q) for q in TWEEN]:
        if os.path.exists(p_ := f"{out}/{f1:04d}{'abc'[i - 1]}.png"): continue
        between(i / 4); s.render.filepath = p_; bpy.ops.render.render(write_still=True)


keep_ = "PABN"


def frames():
    global phase
    for q in parse(spec):
        if TWEEN:
            for phase, g in (("P", q - 1), ("B", q + 1), ("N", q + 2), ("A", q)):
                if g == q or (phase == "P" and q not in SHOTS) or (phase == "B" and q + 1 not in SHOTS) or (phase == "N" and q + 1 not in SHOTS and q + 2 not in SHOTS): yield g
            phase = "mid"
        yield q


for f in frames():
    f1 = f; fin = f - FIN if f >= FIN else -1; fb = fin // 24
    for q_ in (phone, cup): q_.location = (0, 0, -9)
    chief.pose(x=40, y=0); smile.set_all(moods(f), f // 6); tre = f >= THI                  # third verse: he has her roller now, and a tie round the head
    for o in LOOT: o.hide_render = not tre
    for o in LOST: o.hide_render = tre
    if BRK <= f < FIN: boarding(f - BRK); shoot(f1); continue
    if fin >= 0: f = 192 + fin % 24
    t = f / 15; d = max(f - DROP, 0); beat = d // 6; bar, r = divmod(d, 24); k = f % 6
    dancing = DROP <= f < SAD
    roll_ = stage.inertia(f, KICK) if not DROP + 14 < f < SAD else 0.0; hang = stage.inertia(f, KICK, 4.6, .07) if not dancing else 0.0
    f0 = f; cold = f - COLD
    for p_ in M.poles: p_.hide_render = 24 <= cold < 72 or 252 <= f < COLD
    for q_ in (phone, cup): q_.scale = (1, 1, 1); q_.location = (0, 0, -9)
    tied = 51 <= f; NECK.hide_render = tied                              # the moment he lets go: tie off the neck, round the head
    for o in BAND: o.hide_render = not tied
    if cold >= 0: d = cold; k = d % 6; roll_ = hang = 0.0
    st = M.dance(d, .25 + .45 * (cold - 72) / 12 if cold >= 72 else 0.0, t, 0.0, 0.0, stage.ride(72, LEGS) + cold * .35) if cold >= 0 else M.dance(d, 1.0 if dancing else 0.0, t, 1.0 if dancing and bar == 6 else 0.0, -1.5 * hang, stage.ride(f, LEGS))
    light(f, bar if dancing else -1, r, k, dancing, st)
    top = dancing and bar == 3
    for o in [M.ceil] + M.lamps_o: o.hide_render = top
    pu = [0.45, 0.20, 0.07, 0, 0, 0][k] if dancing else 0
    a = spin(f); fl = (1, -1)
    if f < 30:                                                       # 1-2 so close / slam
        M.door(1.0 if f < SHUT else lerp(1, 0, (f - SHUT + 1) / 4)); riders(f, 0, st, "out", 1.0)
        for j, c in enumerate(two):
            if f < SHUT:
                c.expr(say(f, "wince", "blank") if j == 0 else "wince" if f % 8 < 5 else "angry")
                p = dict(squash=[1.24, 1.12, 1.18][(f + j) % 3], lean=0.10 * (1 if (f // 3 + j) % 2 else -1), hands=((-1.3, -.6, 1.1 if j == 0 and (f // 2) % 2 else .2), (1.3, -.6, 1.1 if j and (f // 2) % 2 else .2)))
            else: c.expr("blank"); p = dict(squash={18: 0.72, 19: 1.15, 20: 0.95}.get(f, 1.0), hands=((-.9, -1.1, .5), (.9, -1.1, .5)))
            c.pose(x=EX - 0.43 * fl[j] + .05 * sin(f * 1.3), y=lerp(0.80, 0.62, (f - 3) / 9), scale=0.90, crown=0.35, **p)
        if f < SHUT:                                                 # starts inside his mouth, snaps back
            u = snap(f - 2, 4); aim(mix((EX - .47, -2.6, .62), (EX - .1, -7.4, 1.15), u), mix((EX - .47, .3, .50), (EX, .4, .86), u), lerp(52, 72, u), lerp(.10, 0, u))
        else:                                                        # the door hits the camera too
            j = f - 18; hit = math.exp(-j * .45) * cos(j * 2.1) if j >= 0 else 0; u = max(0, (f - 23) / 7)
            aim((EX + .15 * hit, lerp(-7.4, -9.6, snap(j, 2)) + 2.0 * u, 1.45 + .35 * hit), (EX, 0, 1.25 - .35 * u + .25 * hit), 66, .30 * hit)
    elif cold >= 0:                                                  # the awkward silence, then the bug spreads
        g = cold; j3 = 1 if g < 48 else 0 if g < 60 else 2           # aubergine, leek, onion
        on = lambda i, at: .75 * snap(g - at, 6) if g >= at else 0.0
        am = [on(0, 50), on(1, 38), on(2, 62)] + [on(i, 72 + (i % 3) * 2) for i in range(3, 8)]
        riders(g, 0, None, "seat", 0.0, am, 24 <= g < 72); band(g)
        for j, c in enumerate(two):
            p = (move_twist if g < 12 or g >= 72 else move_point)(g % 24, fl[j]); c.expr("smug" if g < 14 else ("side" if (g // 3) % 4 == 3 and g < 24 else "smug"))
            c.pose(x=(-0.60, 0.60)[j] if not 24 <= g < 72 else 50 + 3 * j, y=-0.3, crown=g * .5 * fl[j], crown_lift=.03, **p)
        X = (-1.16, 0.0, 1.16)[j3]
        if g < 24: aim((0, -9.8, 1.15), (0, 0, 1.02), 66, 0, 0.0)                                            # tripod. nobody moves. excruciating.
        elif g < 36: aim((0, -4.3 + (g - 24) * .02, 1.10), (0, 1.22, .98), 32, 0, 0.0)                        # three faces, no comment
        elif g < 72: r_ = (g - 36) % 12; u = snap(r_, 3); z3 = (0, 0, .30)[(g - 36) // 12]; aim((X * .90 + .10, lerp(-3.4, -2.35, u) - z3 * 2 + .12 * (r_ > 2 and k == 0), 1.0 + z3), (X + (.10, .10, 0)[(g - 36) // 12], 1.22, .96 + z3), 46, (.06, -.06, .06)[(g - 36) // 12] * u)      # snap zoom on whoever cracked
        else: u = (g - 72) / 11; aim((0, lerp(-9.8, -6.6, u), 1.15), (0, 0, lerp(1.02, .80, u)), 62, .06 * st["s"] * u)
    elif 252 <= f:                                                   # nothing happened. nobody saw anything. (one last twitch)
        riders(0, 0, None, "seat", 0.0, None, True); band(0, True)
        if f in (258, 259, 261, 262): crowd[1].pose(x=0, y=1.22, z=.44, squash=.88 if f in (258, 261) else 1.07, hands=((-1.45, -.3, .1), (1.45, -.8, .0))); cup.scale = (1.12, 1.12, .82) if f in (258, 261) else (.95, .95, 1.08)
        for j, c in enumerate(two): c.pose(x=50 + 3 * j)
        aim((0, -4.3 + (f - 252) * .03, 1.10), (0, 1.22, .98), 32, 0, 0.0)
    elif f < DROP or f >= SAD:                                       # faces
        riders(f, 0, None, "seat", 1.0 if f < 60 or f >= SAD else 0.0)
        for j, c in enumerate(two):
            tr, sq = 0, 1.0
            if f < 48: e = say(f, "sorry", "blank") if j == 0 and 33 <= f < 45 else "sorry"
            elif f < 60: e = "sorry" if f < 51 else say(f, "laugh", "smug") if j else "smug"; sq = {51: .86, 52: 1.10}.get(f, 1.0) if j else 1.0
            elif f < DROP: e = say(f, "laugh", "smug"); tr = 0.05 * (1 if f % 2 else -1); sq = 1 - 0.014 * (f - 60)
            elif f < 252: e = "sorry"
            else: e = say(f, "laugh", "smug") if j or f > 255 else "smug"
            c.expr(e); c.pose(x=(-0.54, 0.54)[j] + .30 * roll_, y=-0.3, lean=tr + (0.06 * fl[j] if e == "sorry" else 0) + .8 * roll_,  squash=sq + .10 * abs(roll_), crown=a * fl[j], crown_lift=0.04 * (f > 62), **STARE)
        g = f - 30; T0, R0 = (-0.54, -0.3, 0.55), (0.54, -0.3, 0.58)
        if f < 46: aim((-1.25 + g * .03, -5.9 + g * .05, .80), T0, 78, -.09 + g * .004)                       # soap-opera push
        elif f < 60:                                                                                         # whip to her, punch in on the word
            u, z = snap(f - 45, 3), snap(f - 51, 2); aim(mix((-.75, -5.1, .8), (.95, -5.6 + .9 * z, .70), u), mix(T0, R0, u), lerp(78, 80, u), .07 * z)
        elif f < DROP:                                                                                       # vertigo: closer and wider at once
            u = (f - 60) / 11; aim((0, lerp(-9.4, -3.3, u), lerp(.9, .62, u)), (0, -.3, .66), lerp(84, 33, u), .05 * (1 if f % 2 else -1) * u)
        elif f < 252: aim((.25 * roll_, -8.9 + (f - SAD) * .04, .95), (.1 * roll_, -.3, .74), 74, -.22 * roll_, .3)                         # dead still
        else: u = snap(f - 256, 7); aim(mix((.2, -7.6, .8), (-.54, -3.2, .58), u), mix((0, -.3, .66), (-.54, -.3, .50), u), lerp(74, 52, u), .10 * u)      # back into his mouth: loop
    elif bar == 4:                                                   # outside: the whole train
        M.door([1.0, 0.75, 0.15, 0.0, 0.35, 0.8][k]); riders(d, 1, st, "out")
        for j, c in enumerate(two):
            c.expr("proud" if beat % 2 else "laugh"); p = move_jump(r, fl[j]); p["twist"] = 0; p["hop"] = p["hop"] * 0.45 + st["hop"]
            c.pose(x=EX + (-0.47, 0.47)[j], y=0.72, scale=0.86, crown=a * fl[j], **p)
        if r < 12: aim((EX - 3.4 + r * .28, -11.6 + pu, .55), (EX - .5 + r * .05, 0, 1.45), 60, -.13 + .04 * st["s"])      # running alongside, low
        else: aim((EX + .8, -12.8 + pu * 1.6, 1.8 + [.0, .10, .25, .30, .2, .05][k]), (EX, 0, 1.55), 62, .09 * st["s"])      # camera hops against the train
    else:
        group = bar >= 5; riders(d, 1.0, None, "floor" if group else "seat")
        for j, c in enumerate(two):
            yaw, lift, y, x = 0, 0.04, -0.3, (-0.60, 0.60)[j]
            if bar in (0, 5): p = move_point(r, 1 if group else fl[j]); e = "smug"
            elif bar == 1: p = move_twist(r, fl[j]); e = "laugh" if beat % 2 else "smug"
            elif bar == 2: p = move_point(r, fl[j]); e = "tongue" if r % 12 >= 6 else "smug"
            elif bar == 3: p = wiggle(r, fl[j]); e = "smug"; yaw = pi * fl[j] * (min(1, (r + 1) / 4) if r < 19 else 1 + min(1, (r - 18) / 4))
            else: p = move_jump(r, fl[j]); e = "proud" if beat % 2 else "laugh"; lift = 0.10
            if group: y = -1.05
            if bar in (0, 1, 5):                                          # real jumps, and a full turn to show off the back
                p["hop"] = p.get("hop", 0) + [0, .08, .17, .19, .11, .01][k]; p["lean"] = p.get("lean", 0) * 1.35
                if bar in (0, 5) and r >= 18: yaw = fl[j] * 2 * pi * snap(r - 17, 6)
            if bar in (0, 6): fr = (1 if (beat // 2) % 2 == j else -1) * (snap(r % 12, 4) * 2 - 1 if r >= 12 or bar == 6 else snap(r, 4) * 2 - 1); y -= .55 * fr; x *= 1 - .12 * fr       # taking turns in front
            c.expr(e); c.pose(x=x, y=y, yaw=yaw, crown=a * fl[j], crown_lift=lift, **p)
        tx, rx = (-.60, -.3, .60), (.60, -.3, .62)
        if bar == 0: u = snap(r, 4); aim((0, lerp(-3.6, -9.6, u) + pu, lerp(.62, 1.05, u)), (0, 0, lerp(.60, .95, u)), lerp(33, 66, u), .035 * st["s"])      # blown backwards
        elif bar == 1:                                                                                        # on the floor, then kicked over
            u = max(0, (r - 16) / 7); aim((lerp(-1.5, 1.5, r / 23), -6.2 + pu * .5, .28 + .5 * sin(pi * u)), (0, 0, 1.0), 48, .06 * st["s"] + 2 * pi * u * u * (3 - 2 * u))
        elif bar == 2:                                                                                        # face, face, face, aubergine
            q, u = r // 6, snap(k + 1, 3)
            if q < 3: g_ = (tx, rx, tx)[q]; sd = (-1, 1, 1)[q]; aim((g_[0] + sd * 1.0, lerp(-7.8, (-5.2, -5.2, -4.0)[q], u), .85), g_, 72, -.10 * sd * u)
            else: aim((0, .02, 1.02), (0, 1.22, .98 + .5 * [0, .05, .17, .21, .13, .02][k]), 25, 0, .3)
        elif bar == 3: aim((.9 * sin(r / 24 * 2 * pi), -5.2, 7.4 - pu), (0, .1, .55), 58, lerp(-.5, .5, r / 23) + .05 * st["s"])      # spinning from the ceiling
        elif bar == 5: u = r / 23; w = lerp(1.05, -.55, u * u * (3 - 2 * u)); aim((9.2 * sin(w), -.4 - 9.2 * cos(w) + pu, lerp(3.0, 1.9, u)), (0, -.5, .95), 66, .05 * st["s"])      # orbit
        else:                                                                                                 # the operator is dancing as well
            u = snap(r - 20, 4) if r > 20 else 0; aim(mix((.9 * st["s"], -10.3 + pu * 2.2, 1.8 + [0, .1, .3, .35, .2, .05][k]), (.60, -4.6, .75), u), mix((.15 * st["s"], -.5, .88), (.60, -1.05, .75), u), lerp(66, 60, u), .15 * st["s"] * (1 - u))
    kk = [.0, -.05, -.03, .04, .11, .08][k] if dancing else 0; yv = .13 if dancing and bar in (0, 5) and r >= 18 else .10 if dancing and bar == 3 else 0      # skirt: pressed on the way up, blown open on the way down and in turns
    two[1].skirt.scale = (1 + kk + yv, 1 + kk + yv, 1 - 2.6 * kk - 2.2 * yv); two[1].skirt.rotation_euler = (0, .10 * st["s"] * dancing, -.25 * st["s"] * dancing)
    if fin >= 0:
        fb = fb if not tre else (0, 2)[fb - 4]
        p = (move_jump if fb != 1 else move_point)(r, 1); p["twist"] = p.get("twist", 0) if fb == 2 else 0; p["hop"] = p.get("hop", 0) * .8 + .5 * [0, .08, .17, .19, .11, .01][k]
        if tre and fb == 2 and r >= 17: p.update(hop=0, squash=1.0 + .03 * (r % 2), lean=0, twist=0)                                         # feet on the floor for the close-up
        chief.expr("laugh" if tre and fb == 2 and r >= 17 else ("laugh", "tongue", "laugh")[fb] if beat % 2 else ("laugh", "smug", "proud")[fb]); chief.pose(x=0, y=-1.0, scale=1.42 if not tre else 1.45 + .09 * ((f1 - THI) // 6), yaw=2 * pi * snap(r - 17, 6) if tre and fb == 0 and r >= 18 else 0, crown=0, **p)
        for j, c in enumerate(two):
            p = (move_point, move_twist, move_jump)[fb](r, fl[j]); p["hop"] = p.get("hop", 0) + [0, .08, .17, .19, .11, .01][k] * (fb != 2); p["lean"] = p.get("lean", 0) * 1.35
            c.pose(x=(-.88, .88)[j], y=-2.0, scale=.92, yaw=fl[j] * 2 * pi * snap(r - 17, 6) if r >= 18 and fb != 2 else 0, crown=a * fl[j], crown_lift=.08, **p)
        if tre and fb == 0: u = snap(r - 5, 5) if r > 5 else 0; aim((.3 * st["s"] * u, lerp(-3.5, -9.6, u) + pu, lerp(1.0, 1.0, u)), (0, -1.1, lerp(.82, 1.0, u)), lerp(44, 64, u), .10 * st["s"])      # look what he is wearing
        elif tre: u = snap(r - 17, 6) if r > 17 else 0; w = 2 * pi * min(1, r / 17); aim((2.6 * sin(w) * (1 - u), lerp(-9.8 + pu * 2, -4.3, u), lerp(1.7, .85, u)), (0, -1.0, lerp(1.0, .74, u)), lerp(64, 40, u), 2 * pi * snap(r, 17))      # one barrel roll too many, then straight into his mouth: loop
        elif fb == 0: u = snap(r, 5); aim((0, lerp(-3.4, -9.4, u) + pu, lerp(.7, .75, u)), (0, -1.2, lerp(.62, 1.02, u)), lerp(34, 62, u), .06 * st["s"] * u)                 # out of his glasses, low
        elif fb == 1: w = 2 * pi * r / 24; aim((3.6 * sin(w), -8.6 + pu * 1.5, 1.5 + .9 * cos(w)), (0, -.9, .85), 56, .16 * sin(w))                                  # the whole car swings round him
        else: aim((1.0 * st["s"], -10.0 + pu * 2.4 - .05 * r, 1.9 + [0, .1, .3, .35, .2, .05][k]), (.15 * st["s"], -.8, .92), 62, .13 * st["s"])
    elif dancing and bar == 4: chief.expr("laugh"); chief.pose(x=EX, y=1.45, z=.30 + st["hop"] * 1.4, scale=1.2, hands=((-1.35, -.2, 1.05), (1.35, -.2, 1.05)), lean=.10 * st["s"])
    elif SAD <= f < 252: chief.expr("sorry"); chief.pose(x=.30 * roll_, y=.28, scale=1.15, lean=.8 * roll_, z=.16)
    elif 252 <= f < COLD:                                             # he took her cup, too
        crowd[1].pose(x=46); tp = f in (258, 261); chief.expr("side"); chief.pose(x=-.02, y=1.16, z=.44, scale=.98, squash=.90 if tp else 1.06 if f in (259, 262) else 1.0, hands=((-1.45, -.3, .1), (1.3, -1.0, .0 if tp else .3))); cup.location = (.60, .82, .44)
    lx = (-.60, .60) if fin < 0 else (-.88, .88); ly = -1.05 if dancing and bar >= 5 else -.3
    sweat.place([] if f < DROP or cold >= 0 or (dancing and bar == 4) else splash(lx, ly), f)
    shoot(f1)
