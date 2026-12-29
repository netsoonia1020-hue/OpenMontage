"""EP01, reel cut: "난 슬플 때 춤을 춰". The camera operator is a character: gets hit by the door, falls over, ends up dancing.
15 fps, 6 frames per beat (150 BPM). EDIT is the running order: 288 frames = 19.2 s. Frames 300-383 are the awkward bit before the drop.

reel01.py RENDER_DIR FRAMES FONT          reel01.py finish RENDER_DIR OUT_DIR FONT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H, SHUT, DROP, SAD, TOTAL = 360, 640, 15, 72, 240, 264
Y, WH = (255, 226, 60), (255, 255, 255)
SUBS = [(0, 15, "퇴근길 6시 지옥철", 146)]
CAPTIONS = [(0, 15, "내릴게요~!!", 96, WH), (19, 30, "...", 490, WH), (31, 51, "난 슬플 때...", 96, WH), (51, 72, "춤을 춰!!!", 96, Y),
            (170, 190, "(열차도 신남)", 96, WH), (241, 252, "(내릴 역 지나침)", 96, WH), (252, 264, "(다들 모른 척)", 96, WH)]


COLD = 300                                                             # nobody joins in ... then one does ... then another
CAPTIONS += [(COLD + 8, COLD + 24, "(정적)", 96, WH), (COLD + 26, COLD + 36, "(눈치)", 96, WH), (COLD + 38, COLD + 48, "(들썩)", 96, WH), (COLD + 50, COLD + 60, "(들썩들썩)", 96, WH), (COLD + 62, COLD + 72, "(못 참음)", 96, Y)]
EDIT = [*range(0, 72), *range(COLD, COLD + 84), *range(72, 120), *range(144, 156), *range(180, 204), *range(216, 264)]


def haze_at(f):
    if f >= COLD: return 0.34
    if 30 <= f < 52 or SAD <= f < 252: return 1.15
    return 0.24 if DROP <= f < SAD else 0.38


def spin(f):
    a = 0.0
    for i in range(50, f): a += 1.36 if DROP - 2 <= i < SAD else 0.1 if SAD <= i < 252 else 0.6 if i >= 252 else 0.05 + 1.3 * ((i - 50) / 20) ** 2
    return a


if sys.argv[1] == "finish":
    import glob
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import retro
    src, out, font = sys.argv[2:5]; os.makedirs(out, exist_ok=True); ft = ImageFont.truetype(font, 36)
    for p in sorted(glob.glob(src + "/*.png")):
        f = int(os.path.basename(p)[:4]); im = retro.finish(Image.open(p), haze_at(f), 1, 64)
        a = np.asarray(im, np.float32); h, w = a.shape[:2]; yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]
        sh = {DROP: 5, DROP + 1: 3, DROP + 2: 2, 18: 4, 19: 3, 20: 1, SAD: 3, SAD + 1: 2}.get(f, 0)               # lens knocked out of line
        if sh: a = np.stack([np.roll(a[..., 0], sh, 1), a[..., 1], np.roll(a[..., 2], -sh, 1)], 2)
        a = a * (1 - (0.42 if DROP - 21 <= f < SAD or 30 <= f < 51 or f >= COLD else 0.22) * np.clip((xx ** 2 * .8 + yy ** 2 * .9 - .55), 0, 1))[..., None]      # vignette
        fl_ = {DROP: .60, DROP + 1: .25, 51: .30, 52: .10}.get(f, .10 if DROP < f < SAD and (f - DROP) % 24 == 0 else 0); a = a + (255 - a) * fl_
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        for a, b, t, y, col in CAPTIONS:
            if a <= f < b:
                m = Image.new("L", im.size); d = ImageDraw.Draw(m); d.fontmode = "1"; loud = t.endswith("!!!")
                dy = {0: 5, 1: -4, 2: 2}.get(f - a, (f % 2) * 2 if loud else 0); dx = ((f // 2) % 2 * 4 - 2) if loud else 0
                d.text(((im.width - d.textlength(t, font=ft)) // 2 + dx, y + dy), t, font=ft, fill=255)
                im.paste((26, 14, 16), (0, 0), m.filter(ImageFilter.MaxFilter(7))); im.paste(col, (0, 0), m)
        for a, b, t, y in SUBS:
            if a <= f < b:
                f2 = ImageFont.truetype(font, 24); m = Image.new("L", im.size); d = ImageDraw.Draw(m); d.fontmode = "1"
                d.text(((im.width - d.textlength(t, font=f2)) // 2, y), t, font=f2, fill=255); im.paste((26, 14, 16), (0, 0), m.filter(ImageFilter.MaxFilter(5))); im.paste((255, 170, 160), (0, 0), m)
        im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(f"{out}/{f:04d}.png")
    sys.exit()

import bpy, retro
from metro import Metro, EX
from ep01 import move_point, move_jump, move_twist, parse
from moves import wiggle
import stage
pi, sin, cos = math.pi, math.sin, math.cos
out, spec, font = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
s, cam = retro.setup(W, H, samples=14)
c_ = s.cycles; c_.use_denoising, c_.denoiser, c_.denoising_input_passes, c_.denoising_prefilter = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL", "ACCURATE"      # many lamps = grain; the pixels themselves stay hard
M = Metro(font, dusk=True); sun = bpy.data.lights["sun"]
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


phones = []
for i_, c_o in enumerate(((255, 170, 196), (150, 224, 206), (255, 220, 120))):      # everyone is suddenly very interested in their phone
    q_ = retro.empty(f"phone{i_}"); np_ = __import__("numpy")
    b_ = retro.box(f"ph_b{i_}", (.20, .022, .34), (0, 0, 0), retro.material(f"m_ph{i_}", retro.to_image(f"ph{i_}", np_.full((4, 4, 3), c_o, "uint8")), rough=.3, spec=.6), 1, q_)
    b_.modifiers.new("b", "BEVEL").width = .012
    retro.box(f"ph_c{i_}", (.07, .012, .07), (-.045, -.014, .115), M.dark, 1, q_)
    retro.box(f"ph_s{i_}", (.17, .004, .30), (0, .014, 0), M.lamp, 1, q_); phones.append(q_)


def handsets(f, show, thrown=(None, None, None), dip=0.0):
    """Held low while pretending; thrown away, with real gravity, when they crack."""
    for i, q in enumerate(phones):
        X = (-1.16, 0, 1.16)[i]; z = .44 + (.30, .27, .24)[i]; q.scale = (1, 1, 1) if show else (0, 0, 0)
        q.location = (X + (.10, .10, .12)[i], 1.22 - (.44, .50, .60)[i], z - dip); q.rotation_euler = (-.45, .10 * sin(f * .2 + i), .05)
        if thrown[i] is not None and f >= thrown[i]:
            t = (f - thrown[i]) / 15; q.location = (X + .10 + (1 - i) * .1 * t + (.9, .8, -.9)[i] * t, .72 - .5 * t, z + 4.4 * t - 4.9 * t * t); q.rotation_euler = (9 * t, 5 * t, 3 * t)
            if q.location.z < -.5: q.scale = (0, 0, 0)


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
    amb, sunk, sunc = ((.62, .70, .95), .40), .75, (.85, .92, 1.0)
    dusk = pin = rim = cab = plat = 0.0; lamp = ((1, 1, 1), 1.0)
    if f < 30: cab, plat = (0.15 if f in (18, 20, 21) else 1.0), 1.0; sunk = .55
    elif f < 51: amb, sunk, sunc, dusk, lamp = ((.66, .50, .78), .50), 1.05, (1, .84, .74), 1.25, ((1, .82, .66), .45); pin = .42
    elif f < DROP: amb, sunk, pin, lamp = ((.30, .26, .62), .16), .12, 1.0, ((.3, .3, .4), .15); rim = 0 if f < 60 else (f % 2) * (f - 58) / 14
    elif dancing:
        amb, sunk, rim, pin, lamp = ((.36, .22, .85), .30), .26, 1.0, .85, (c1, 1.0); sunc = (1, .92, .95); cab = 1.0; plat = .42 if bar == 4 else 0.0
        if bar == 4: amb = ((.17, .15, .46), .85); sunk = .35
    else: off = f in (SAD, SAD + 1, SAD + 3); amb, sunk, lamp = (((.72, .84, .95), .10 if off else .55), .2 if off else 1.1, ((.9, 1, .97), .1 if off else 1.0))
    if f >= COLD:                                                    # one spotlight, eight stares
        g = f - COLD; w = max(0, (g - 72) / 12); amb, sunk, sunc, pin, lamp = ((.34, .32, .68), .34 + .1 * w), .42, (.85, .88, 1.0), 1.0, ((.45, .45, .6), .35); rim = .8 * w; dusk = .35
        if 24 <= g < 72: pin = .25; sunk = .75
    rig.ambient(*amb); sun.energy, sun.color = sunk, sunc; M.lamps(*lamp)
    pulse = [1.35, 1.1, .85, .75, .7, .8][k] if dancing else 1.0; sw = sin(f * 2 * pi / 24)
    rig.spot("dusk", (1.9, 4.3, 3.05), (-.35, -1.6, .15), 5200 * dusk, (1.0, .42, .14), 58, .10)
    rig.spot("dusk2", (-2.3, 4.3, 3.0), (.55, -1.2, .3), 2600 * dusk, (1.0, .30, .30), 50, .10)
    rig.spot("rimL", (-2.0 + .5 * sw, 1.45, 3.25), (.55 + .5 * sw, -.7, .2), 2300 * rim * pulse, c1, 52, .05)
    rig.spot("rimR", (2.0 + .5 * sw, 1.45, 3.25), (-.55 + .5 * sw, -.7, .2), 2300 * rim * pulse, c2, 52, .05)
    rig.spot("pin", (-.7 + .4 * sw * dancing, -3.6, 3.9), (0, -.45, .35), 2900 * pin * (1.0 if not dancing else .75 + .25 * pulse), (1.0, .95, .86), 38, .05, .2)
    rig.spot("cab", (EX + .3 * sw * dancing, 1.0, 2.75), (EX, -.4, .1), (620 if f < 30 else 1900) * cab * pulse, (1.0, .93, .82) if f < 30 else c1, 150, .12, .5)
    rig.spot("cab2", (EX, 1.9, 1.3), (EX + 1.2 * sw * dancing, -3.5, 0), (3200 * pulse if dancing and bar == 4 else 0), c2, 80, .06, .5)      # through the doors, across the platform
    rig.spot("plat", (EX - 1.0, -4.6, 5.2), (EX, .2, .6), 2300 * plat, (.86, .95, 1.0) if f < 30 else c2, 62, .08)
    show = dancing and bar not in (2, 3, 4)
    for i in range(4): rig.beam(i, ((-1.5, -.5, .5, 1.5)[i], .85, 3.5), .55 * sin(f * 2 * pi / 24 + i * 1.3), DISCO[((f - DROP) // 6 + i) % 4], (.30 * pulse if show else 0))


def riders(f, amt, st=None, where="seat", push=0.0, amts=None, alone=False):
    """Commuters. They shove, they stare at nothing; when they join the dance their faces still never change."""
    for i, c in enumerate(crowd):
        free = DROP <= f0 < SAD or f0 >= COLD + 76 + i % 4                # the moment of release: the first smile of the day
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


for f in parse(spec):
    t = f / 15; d = max(f - DROP, 0); beat = d // 6; bar, r = divmod(d, 24); k = f % 6
    dancing = DROP <= f < SAD
    roll_ = stage.inertia(f, KICK) if not DROP + 14 < f < SAD else 0.0; hang = stage.inertia(f, KICK, 4.6, .07) if not dancing else 0.0
    f0 = f; cold = f - COLD
    for p_ in M.poles: p_.hide_render = 24 <= cold < 72 or 252 <= f < COLD
    handsets(f, cold >= 0 or SAD + 5 <= f < COLD, (COLD + 50, COLD + 38, COLD + 62) if cold >= 0 else (None,) * 3, .5 * (1 - snap(f - SAD - 5, 5)) if f < COLD else 0)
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
        riders(g, 0, None, "seat", 0.0, am, 24 <= g < 72)
        for j, c in enumerate(two):
            p = (move_twist if g < 12 or g >= 72 else move_point)(g % 24, fl[j]); c.expr("smug" if g < 14 else ("side" if (g // 3) % 4 == 3 and g < 24 else "smug"))
            c.pose(x=(-0.60, 0.60)[j] if not 24 <= g < 72 else 50 + 3 * j, y=-0.3, crown=g * .5 * fl[j], crown_lift=.03, **p)
        X = (-1.16, 0.0, 1.16)[j3]
        if g < 24: aim((0, -11.4, 1.25), (0, 0, 1.30), 66, 0, 0.0)                                            # tripod. nobody moves. excruciating.
        elif g < 36: aim((0, -4.3 + (g - 24) * .02, 1.10), (0, 1.22, .98), 32, 0, 0.0)                        # three faces, no comment
        elif g < 72: r_ = (g - 36) % 12; u = snap(r_, 3); aim((X * .86, lerp(-2.6, -1.55, u) + .12 * (r_ > 2 and k == 0), 1.02), (X, 1.22, 1.0), 46, (.07, -.07, .07)[(g - 36) // 12] * u)      # snap zoom on whoever cracked
        else: u = (g - 72) / 11; aim((0, lerp(-11.0, -7.0, u), 1.15), (0, 0, lerp(1.3, .95, u)), 62, .06 * st["s"] * u)
    elif 252 <= f:                                                   # nothing happened. nobody saw anything. (one last twitch)
        riders(f - 252, 0, None, "seat", 0.0, [0, .55 if f >= 258 else 0, 0], True)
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
        else: aim((EX + .8, -15.0 + pu * 1.6, 1.9 + [.0, .10, .25, .30, .2, .05][k]), (EX, 0, 1.55), 62, .09 * st["s"])      # camera hops against the train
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
            c.expr(e); c.pose(x=x, y=y, yaw=yaw, crown=a * fl[j], crown_lift=lift, **p)
        tx, rx = (-.60, -.3, .60), (.60, -.3, .62)
        if bar == 0: u = snap(r, 4); aim((0, lerp(-3.3, -11.6, u) + pu, lerp(.62, 1.15, u)), (0, 0, lerp(.66, 1.50, u)), lerp(33, 66, u), .035 * st["s"])      # blown backwards
        elif bar == 1:                                                                                        # on the floor, then kicked over
            u = max(0, (r - 16) / 7); aim((lerp(-1.5, 1.5, r / 23), -6.4 + pu * .5, .28 + .5 * sin(pi * u)), (0, 0, 1.18), 48, .06 * st["s"] + 2 * pi * u * u * (3 - 2 * u))
        elif bar == 2:                                                                                        # face, face, face, aubergine
            q, u = r // 6, snap(k + 1, 3)
            if q < 3: g_ = (tx, rx, tx)[q]; sd = (-1, 1, 1)[q]; aim((g_[0] + sd * 1.0, lerp(-7.8, (-5.2, -5.2, -4.0)[q], u), .85), g_, 72, -.10 * sd * u)
            else: aim((0, .02, 1.02), (0, 1.22, .98 + .5 * [0, .05, .17, .21, .13, .02][k]), 25, 0, .3)
        elif bar == 3: aim((.9 * sin(r / 24 * 2 * pi), -5.2, 7.4 - pu), (0, .1, .55), 58, lerp(-.5, .5, r / 23) + .05 * st["s"])      # spinning from the ceiling
        elif bar == 5: u = r / 23; w = lerp(1.05, -.55, u * u * (3 - 2 * u)); aim((10.8 * sin(w), -.4 - 10.8 * cos(w) + pu, lerp(3.2, 2.0, u)), (0, -.4, 1.05), 66, .05 * st["s"])      # orbit
        else:                                                                                                 # the operator is dancing as well
            u = snap(r - 20, 4) if r > 20 else 0; aim(mix((.9 * st["s"], -12.4 + pu * 2.4, 2.1 + [0, .1, .3, .35, .2, .05][k]), (.60, -4.6, .75), u), mix((.15 * st["s"], -.3, 1.25), (.60, -1.05, .75), u), lerp(66, 60, u), .15 * st["s"] * (1 - u))
    lx = (-.60, .60); ly = -1.05 if dancing and bar >= 5 else -.3
    sweat.place([] if f < DROP or cold >= 0 or (dancing and bar == 4) else splash(lx, ly), f)
    s.render.filepath = f"{out}/{f:04d}.png"
    bpy.ops.render.render(write_still=True)
