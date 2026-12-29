"""EP03: the meeting. "이만 마칠게요~!!" It is not over. It has never once been over.
Same clock as EP02: 15 poses a second, 6 poses = 1 beat (150 BPM), 564 poses = 37.6 s, 60 pictures a second.
What changed: two-colour set, one big subject per shot, rows of people up the picture instead of empty floor, 540 px wide.

reel03.py RENDER_DIR FRAMES FONT [b|ac]          reel03.py finish RENDER_DIR OUT_DIR FONT CAPFONT k/n TRACK.json
reel03.py track TRACK.json FONT"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show
from dance import *
W, H = 540, 960
Y, WH = (255, 226, 60), (255, 255, 255)
SAD, WORD, BUILD, COLD, SHK, BEEP, CLNK, ALL_, DROP, RACE, SIDE, FLOOR, HALT, FAKE, HAIR, AGAIN, STAMP, CARD, BIG, DEAD, RISE, THI, OUT, LIFT, TOWN, WIN, END = 30, 51, 60, 72, 108, 120, 132, 144, 156, 252, 276, 288, 307, 323, 330, 348, 372, 396, 420, 444, 456, 468, 480, 492, 516, 540, 564
SHOTS = {0, 18, SAD, 45, BUILD, COLD, 96, SHK, BEEP, CLNK, ALL_, DROP, 180, 192, 204, 216, 228, RACE, SIDE, FLOOR, HALT, FAKE, HAIR, 339, AGAIN, STAMP, CARD, BIG, DEAD, RISE, THI, OUT, LIFT, TOWN, WIN, END}
SUBS = [(0, 15, "오후 5시 59분 회의실", 88)]
CAPTIONS = [(0, 17, "이만 마칠게요~!!", 118, WH), (18, 30, "(질문 하나만)", 104, Y), (31, 51, "난 슬플 때...", 472, WH), (51, 72, "춤을 춰!!!", 104, Y), (97, 108, "(눈치 개봄)", 104, WH),
            (108, 120, "쿵쿵쿵쿵", 104, WH), (120, 132, "타닥타닥", 104, WH), (132, 144, "땡~ 땡~", 104, WH), (144, 156, "(...어?)", 104, Y), (314, HAIR, "(일하는 척)", 104, WH), (AGAIN, STAMP, "부장님 해방!!!", 104, Y), (CARD + 1, BIG - 1, "(법카 나옴)", 472, Y),
            (DEAD, RISE, "(회의 끝)", 104, WH), (RISE + 1, THI, "(아 그리고)", 104, WH), (THI, OUT, "(진짜 마지막)", 104, Y), (LIFT + 1, LIFT + 13, "(회사도 퇴근)", 104, Y), (TOWN + 1, TOWN + 12, "(동네 다 퇴근)", 104, Y), (WIN + 1, END, "오늘의 1등", 104, WH), (WIN + 9, END, "화분", 150, Y)]
SAYS = [(32, 45, "아 ㅋㅋ 나 200장임", "pile", .12), (74, 88, "사장님 전화옴;;", "phn", .18), (160, 180, "부장 갔다 ㄱㄱㄱ", "of_clk", -.30), (205, 216, "내일도 옴 ㅋㅋ", "of_scr", .30), (217, 228, "나 살아있음 ㅋㅋ", "plt", 1.35), (255, 275, "자리 비움 ㅅㄱ", "ch1_t", 1.25),
        (291, 307, "야야 부장 옴 ㅌㅌ", "of_clk", -.30), (331, 339, "ㅎㅇ", "pump_crown", .42), (339, AGAIN, "아 못참겠다 ㅋㅋ", "pump_crown", .42), (375, 394, "전부 승인 ㅋㅋㅋ", "pump_crown", .30), (423, 442, "옆방에서 민원옴 ㅋㅋ", "g_wat", 1.25),
        (481, 492, "나도 나갈래 ㅋㅋ", "hcom", 5.6), (505, 516, "나 먼저 감 ㅅㄱ", "hcom", 5.6), (528, 540, "불은 누가 끔;;", "hap1", 9.0), (551, 564, "물은 언제 줌 ㅋㅋ", "plt", 2.3)]
TONG, KEYS, BELL, RUN = [108, 111, 114, 117], [120, 123, 126, 129], [132, 138], [144, 147, 150, 153]
party = lambda f: DROP <= f < HALT or AGAIN <= f < DEAD or f >= THI
sad = lambda f: SAD <= f < WORD or DEAD <= f < RISE

if sys.argv[1] == "finish":
    src, out, font, capfont = sys.argv[2:6]; T_ = json.load(open(sys.argv[7])); bub = [(a, b, t, {int(k): v for k, v in T_[str(i)].items()}) for i, (a, b, t, *_) in enumerate(SAYS)]
    notes = [(f, 236 + 14 * (i % 2), 330) for i, f in enumerate(TONG)] + [(f, 226 + 14 * i, 330) for i, f in enumerate(KEYS)] + [(f, 200 + 40 * i, 280) for i, f in enumerate(BELL)] + [(f, x + 6 * i, 330) for i, f in enumerate(RUN) for x in (90, 270)]
    flash = {51: .30, 52: .10, DROP: .5, DROP + 1: .2, AGAIN: .5, AGAIN + 1: .2, THI: .5, THI + 1: .2, OUT: .4, OUT + 1: .15, LIFT: .25, TOWN: .3, TOWN + 1: .1, WIN: .25}
    show.finish(src, out, font, capfont, sys.argv[6] if len(sys.argv) > 6 else "0/1", dict(w=W, safe=(530, 1420, 70), vig=.22, confetti=(25, 42), haze=lambda f: .55 if sad(f) else .06, mood=lambda f: "sad" if sad(f) else "build" if BUILD <= f < COLD else "big" if f >= THI or AGAIN <= f < AGAIN + 24 else "party" if party(f) else "cold" if HALT <= f < 339 or RISE <= f < THI else "day",
        shake={DROP: 5, DROP + 1: 3, DROP + 2: 2, 18: 5, 19: 3, 20: 1, AGAIN: 4, AGAIN + 1: 2, DEAD: 5, DEAD + 1: 3, THI: 4, THI + 1: 2, OUT: 6, OUT + 1: 3, LIFT: 3, TOWN: 5, TOWN + 1: 3}, flash=flash, cuts=SHOTS, notes=notes, captions=CAPTIONS, subs=SUBS, bubbles=bub)); sys.exit()

import bpy, retro, stage, outfit, smile, office
from office import Office, Staff, Hair, FARX, TOP, SEATS
TRACK = sys.argv[1] == "track"; out, spec, font = sys.argv[1:4] if not TRACK else ("", "0-563", sys.argv[3])
if not TRACK: os.makedirs(out, exist_ok=True)
s, cam = retro.setup(W, H, samples=int(os.environ.get("SPP", 2))); c_ = s.cycles
c_.use_denoising, c_.denoiser, c_.denoising_input_passes, c_.denoising_prefilter = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL", "FAST"
s.render.use_persistent_data = True; s.render.threads_mode, s.render.threads = "AUTO", 0
c_.max_bounces, c_.diffuse_bounces, c_.glossy_bounces = 2, 1, 1
O = Office(font); sun = bpy.data.lights["sun"]; sun.angle = .30; rig = stage.Rig(s)
tori, rella = two = [retro.Toy("tori"), retro.Toy("rella")]
for q in two: outfit.dress(q, "polka")
h0 = set(bpy.data.objects); outfit.head_tie(tori); BAND = [o for o in bpy.data.objects if o not in h0]; NECK = [o for o in bpy.data.objects if o.name.endswith("tori_ntie")]
chief = retro.Toy("pump"); outfit.boss(chief); hair = Hair(chief); h0 = set(bpy.data.objects); outfit.head_tie(chief); CBAND = [o for o in bpy.data.objects if o not in h0]; CNECK = [o for o in bpy.data.objects if o.name.endswith("pump_ntie")]
onion, leek, egg = crew = [Staff("onion2", "onion2", (72, 132, 240)), Staff("leek", "leek", (255, 116, 92)), Staff("egg", "egg", (255, 202, 64))]; peas = [Staff("pea", f"pea{i}") for i in range(8)]
ST = None
if TRACK or max(parse(spec)) >= OUT - 2:
    from town import Town, EX
    ST = Town(font); rig.beam(7, (0, 0, 0), 0, (1, 1, 1), 0, 9.0, 1.1)
for m in bpy.data.materials:                                            # clean air: no fog in a room this size
    for n in m.node_tree.nodes if m.use_nodes else []:
        if n.type == "MAP_RANGE" and n.inputs[1].default_value == 9.0: n.inputs[1].default_value, n.inputs[2].default_value = 24.0, 80.0
sweat = stage.Sweat(14, retro.material("m_wet", retro.to_image("wet", __import__("numpy").full((4, 4, 3), (178, 226, 255), "uint8")), rough=.15, spec=.9))
A_ = spins(50, BUILD, COLD, DROP, party)
AIR = [(1.0, .70, .25), (1.0, .36, .40), (.45, .95, .85), (1.0, .55, .20)]


def aim(f, loc, tgt, lens, roll=0.0, hand=1.0):
    n = lambda q, k: hand * (.026 * sin(f * .31 * k + q) + .010 * sin(f * 1.9 * k + 2 * q))
    retro.aim(cam, (loc[0] + n(1, 1), loc[1], loc[2] + n(4, 1.1)), (tgt[0] + n(2, .9), tgt[1], tgt[2] + n(5, 1)), lens, roll + n(3, .8) * .5)


def light(f, k, sq):
    """Late sun from both windows, a warm pool on the people, the walls falling off into deep teal."""
    p = party(f); b = max(0, f - DROP) // 24; c1, c2 = AIR[b % 4], AIR[(b + 1) % 4]; amb, sunk, sunc = ((1, .90, .82), .62), 1.75, (1, .90, .74); rim, pin, pool = .7, .35, .8
    if sad(f): amb, sunk, sunc, rim, pin, pool = ((.50, .66, 1.0), .42), .45, (.8, .88, 1), .15, .9, .1
    elif BUILD <= f < COLD: amb, sunk, rim, pin, pool = ((.62, .58, 1.0), .36), .5, .4, 1.1, .2
    elif p: amb, sunk, rim, pin, pool = ((1, .86, .84), .58), 1.45, 1.0, .5, 1.25
    elif HALT <= f < AGAIN: amb, sunk, sunc, rim, pin, pool = ((.72, .78, 1.0), .50), .9, (.9, .90, 1), .2, .6, .2
    elif RISE <= f < THI: amb, sunk, rim, pin, pool = ((.60, .56, 1.0), .34), .35, .3, 1.0, .1
    if f in (DEAD, DEAD + 2): amb, sunk = (amb[0], .10), .12
    pu = [1.10, 1.04, .98, .94, .94, .98][k] if p else 1.0; WARM = (1, .58, .24)
    rig.ambient(*amb); sun.energy, sun.color = sunk, sunc
    rig.spot("rimL", (-2.3, 2.2, 2.9), (.5, -.8, .7), 1500 * rim * pu, c1 if p else WARM, 60, .15); rig.spot("rimR", (2.3, 2.2, 2.9), (-.5, -.8, .7), 1500 * rim * pu, c2 if p else WARM, 60, .15)
    rig.spot("pin", (-.8 + .3 * sq * p, -4.4, 4.2), (0, -.5, .9), 2300 * pin * pu, (1, .94, .84), 44, .25, .5)
    rig.spot("pool", (0, -.4, 4.3), (.3 * sq * p, 2.7, 2.0), 900 * pool * pu, (1, .80, .46) if not p else c1, 84, .3, .9)
    for i in range(3): rig.beam(i, ((-1.4, 0, 1.4)[i], 1.9, 4.4), .42 * sin(f * 2 * pi / 24 + i * .5) * p, AIR[(b + i) % 4], .13 * pu if p else 0, 4.0)


def mood(f):
    if f in (18, 19, 20): return "wince"
    if HALT <= f < 339 or DEAD <= f < RISE: return "shock"
    if COLD <= f < BEEP or RISE <= f < THI: return "side"
    return "party" if party(f) or WORD <= f < COLD or ALL_ <= f < DROP else "smile"


def splash(f):
    B = [(q, (.25 * sin(q * 2.1), -.9, 1.35), (1.5 * sin(q * 1.7), -.5, 1.2 + .4 * cos(q))) for q in range(1, WORD, 3)]
    for q in range(DROP, HALT, 12):
        if not 204 <= q < 228: an = 2.4 * q; B.append((q, (.4 * sin(an), -1.0, 1.5), (1.1 * sin(an), -.5, 2.4)))
    return B + [(DEAD + m, (-.6 + .3 * m, -1.0, .9), (1.5 * sin(m * 2.0), -.3, 1.5)) for m in range(4)]


def staff_dance(f, amt=1.0, spots=None, y=0.0, scale=1.12, look=True, ups=False):
    """The office, one phase, one direction, a little smaller than whoever the shot is about."""
    k = f % 6; t = sin(f * 2 * pi / 24); spots = spots or [(x, yy, .50) for x, yy in SEATS[:3]]
    for i, c in enumerate(crew):
        x, y_, z = spots[i]
        if look: c.expr(("laugh", "tongue", "laugh")[(f // 24 + i) % 3])
        c.pose(x=x, y=y_ + y, z=z + amt * HOP6[k] * .8, scale=scale, squash=1 + amt * 1.15 * (SM[k] - 1), lean=amt * .19 * t, crown=0, hands=((-1.45, -.3, .1 + amt * (.95 if ups else .5 - .5 * t)), (1.45, -.3, .1 + amt * (.95 if ups else .5 + .5 * t))))


def interns(f, amt=1.0, y=-1.75, sc=.62, e=None, z=0.0, n=8, gap=.50):
    """Eight peas in a row. Whatever everybody does, they do."""
    k = f % 6; b = sin(f * 2 * pi / 24)
    for i, c in enumerate(peas[:n]): c.expr(e or ("laugh", "tongue")[(f // 24) % 2]); c.pose(x=(i - (n - 1) / 2) * gap, y=y, z=z + amt * HOP6[k] * .8, scale=sc, squash=1 + amt * 1.2 * (SM[k] - 1), lean=amt * .22 * b, hands=((-1.45, -.3, .1 + amt), (1.45, -.3, .1 + amt)))


def leads(f, r, fn, e, xs=(-.62, .62), ys=(-.45, -.45), z=TOP, turn=False, trade=False, scale=1.0):
    k = f % 6; a = A_(f)
    for j, c in enumerate(two):
        p = dict(fn(r)); p["hop"] = p.get("hop", 0) + HOP6[k] * .7 * (fn is not leap); p["lean"] = p.get("lean", 0) * 1.35; p.setdefault("twist", 0)
        yaw = FL[j] * 2 * pi * snap(r % 24 - 17, 6) if turn and r % 24 >= 18 else 0; x, yy = xs[j], ys[j]
        if yaw: p["twist"] = 0
        if trade: fr = (1 if (r // 12) % 2 == j else -1) * (snap(r % 12, 4) * 2 - 1); yy -= .20 * fr; x *= 1 - .10 * fr
        c.expr(e[(j + r // 12) % len(e)]); c.pose(x=x, y=yy, z=z, yaw=yaw, scale=scale, crown=a * FL[j], crown_lift=.08, **p)


def boss(f, m=None, e=None, x=0.0, y=-.3, z=TOP, scale=1.25, hands=None, **kw):
    k = f % 6; m = dict(m or {}); m.pop("hands", None); m.update(kw); chief.expr(e or ("laugh", "tongue", "proud")[(f // 12) % 3]); m["hop"] = m.get("hop", 0) * .8 + .3 * HOP6[k] * party(f)
    chief.pose(x=x, y=y, z=z, scale=scale, hands=hands or ((-1.5, -.3, 1.25), (1.5, -.3, 1.25)), **m); hair.set((1, 1, 1, 1) if f >= 345 else (0,) * 4, sin(f * 2 * pi / 12) if party(f) else 0)


def papers(f, t0, k=1.0):
    """Two hundred sheets of quarterly review, finally useful."""
    for i, o in enumerate(O.sheet):
        g = (f - t0) * .075 + i * .283; z = 3.5 - (g % 1) * 3.6; w = i * 2.4 + int(g) * 1.7; o.location = (1.45 * k * sin(w) + .18 * sin(g * 9 + i), -.9 + 1.5 * cos(w * 1.3), z); o.rotation_euler = (.5 + .7 * sin(g * 7 + i), .6 * cos(g * 6 + i), w)


CAST = [*two, chief, *crew, *peas]
SPOT = [(-1.25, -5.8, 1.6), (1.25, -5.8, 1.6), (0, -4.2, 1.7), (-2.4, -4.0, 1.4), (2.4, -4.0, 1.4), (0, -2.6, 1.4)] + [((i - 3.5) * .74, -7.4, .95) for i in range(8)]
NEAR = [(-2.45, -3.0, 1.35), (2.45, -3.0, 1.35), (0, 0, 1.6), (-3.8, -2.0, 1.15), (3.8, -2.0, 1.15), (-5.0, -2.4, 1.15)] + [((1.55 + .62 * (i % 4)) * (1 if i > 3 else -1), -4.3, .72) for i in range(8)]


def outside(f, k, a):
    """The company clocks off."""
    r = (f - LIFT) % 24; b = f // 24; sq = sin(f * 2 * pi / 24); pu = [.20, .10, .03, 0, 0, 0][k]; win = f >= WIN
    go = max(0, f - LIFT - 5); X = max(0, f - TOWN) * .42; cy = .4 - .333 * go if f < TOWN else -5.0; run = f >= TOWN                     # it walks out over the zebra crossing, then everybody runs
    if f < LIFT: ST.dance(f, 0.0 if f < OUT + 4 else .5, 0.0); ST.com.pose(0, .4, 0, 0, {0: .82, 1: 1.14, 2: 1.08}.get(f - OUT, 1 + (SM[k] - 1) * .5), .05 * sq); ST.hold()
    elif f < LIFT + 5: ST.dance(f, .5, snap(f - LIFT + 1, 5))
    else: ST.march(f, X, cy, run, snap(f - TOWN - 17, 6) if TOWN + 17 <= f < WIN else 0)
    rig.ambient((1, .80, .80), .72); sun.energy, sun.color = 1.9, (1, .82, .60)
    for q in ("rimL", "rimR", "pool"): rig.spot(q, (EX, 0, 40), (EX, 0, 0), 0)
    rig.spot("pin", (EX + X, cy - 14, 8), (EX + X, cy - 4.5, .8), 5200, (1, .92, .80), 46, .4, .5)
    for i in range(3): rig.beam(i, (0, 0, -20), 0, (1, 1, 1), 0)
    for i in range(4): rig.beam(4 + i, (EX + X + (-3.6, -1.2, 1.2, 3.6)[i], cy + 2.8, (3.5, 6.0, 6.0, 3.2)[i]), pi + .4 * sq, AIR[(b + i) % 4], .16)
    for i, c in enumerate(CAST):
        x, y, sc = (SPOT if f < LIFT else NEAR)[i]; z = HOP6[k] * (1.2 if f < TOWN else 2.3); q = SM[k]; lean = .20 * sq; feet = ((0,) * 4,) * 2; e = ("laugh", "tongue", "proud")[(b + i) % 3]; yaw = 0
        if f < LIFT:
            t = f - OUT - (i if i < 3 else 1.5 + i * .25) * .45; x0, z0 = (-1.45, 1.45, .0, -.5, .5)[i % 5], (3.2, 2.0, 4.5)[i % 3]; T = 7.5
            if t < 0: x, y, z = x0, .4, z0
            elif t < T: u = t / T; x, y, z = lerp(x0, x, u), lerp(-.9, y, u), z0 * (1 - u) + 5.4 * u * (1 - u); lean = .6 * FL[i % 2] * u; q = 1.12; e = "laugh"
            sc *= .8 + .2 * min(1, max(0, t) / T)
        elif i == 2 and f >= LIFT + 3: v_ = ST.roof(0, HOP6[k] * 1.5); x, y, z, sc = v_.x - EX - X, v_.y + 1.0 * win, v_.z, 1.6; yaw = .35 * run
        elif i < 2 and win: v_ = ST.roof((-1.35, 1.35)[i], HOP6[k] * 1.6); x, y, z, sc = v_.x - EX - X, v_.y, v_.z, 1.25; yaw = .30
        elif run: y += cy; yaw = .55 + .15 * sq; w_ = 2 * pi * f / 12 + pi * (i % 2); feet = [(-.20 * cos(w_ + pi * j), 0, .26 * max(0, sin(w_ + pi * j)), 0) for j in (0, 1)]
        else: y += cy - .4; feet = [(0, .16 * cos(2 * pi * f / 12 + pi * j), .22 * max(0, sin(2 * pi * f / 12 + pi * j)), 0) for j in (0, 1)]
        c.expr(e); c.pose(x=EX + X + x, feet=feet, y=y, z=z, yaw=yaw, scale=sc, squash=q, lean=lean, crown=a * FL[i % 2] if i < 2 else 0, crown_lift=.06 * (i < 2), hands=((-1.45, -.3, .72 - .43 * sq), (1.45, -.3, .72 + .43 * sq)))
    hair.set((1,) * 4, sin(f * 2 * pi / 12))
    if f < LIFT: g = f - OUT; aim(f, (EX, lerp(-10.8, -13.0, g / 11) + pu, 1.7), (EX, 0, lerp(3.1, 2.9, g / 11)), 38, .05 * sq)
    elif f < TOWN: u = over(r, 6); aim(f, (EX + 1.4 * sin(r / 24 * 2 * pi) * min(1, u), lerp(-7.6, -14.2, min(1.08, u)) + cy * .8 - .3 + pu * 1.4, lerp(3.6, .9, u)), (EX, 0, lerp(4.6, 5.5, u)), lerp(40, 34, u), .05 * sq)
    elif not win: u = snap(r, 6); w = .26 * sin(r / 24 * 2 * pi); aim(f, (EX + X + 1.2 + 17 * sin(w), cy + .6 - lerp(11.5, 16.5, u) * cos(w) + pu, 1.2), (EX + X + .3, cy, 5.9), lerp(35, 32, u), .08 * sq)
    else:
        r = f - WIN; hp = HOP6[k] * 1.3; q = [.80, .93, 1.08, 1.11, 1.04, .90][k]
        v_ = ST.roof(0, hp); O.plant.location = v_; O.plant.rotation_euler = (0, .20 * sq, .25 + (2 * pi * snap(r - 1, 7) if 1 <= r < 9 else 0)); O.plant.scale = (2.0 / q ** .5, 2.0 / q ** .5, 2.0 * q); tz = 10.5
        u, v = snap(r, 5), max(0, r - 18) / 5; aim(f, (EX + X + .6, cy + lerp(lerp(-6.0, -11.5, u) + pu * 1.4, -7.2, v * v), lerp(tz, tz - .5, u)), (EX + X, cy, lerp(lerp(tz, tz - 1.0, u), tz + .2, v * v)), 42, .07 * sq * (1 - v))
    sweat.place([], f)


def pose(f):
    k = f % 6; p = party(f); r = (f - DROP) % 24; amt = 1.0 if p else .25 + .45 * (f - ALL_) / 12 if ALL_ <= f < DROP else 0.0; a = A_(f); pu = [.18, .09, .03, 0, 0, 0][k] if p else 0
    O.park(); hero = "screen" if 204 <= f < 216 else "plant" if 216 <= f < 228 or f >= WIN else None; st = O.dance(f, amt, hero); sq = st["s"]; light(f, k, sq); smile.set_all(mood(f), f // 24)
    for i, c in enumerate(CAST): c.pose(x=70 + 3 * i)
    O.hand.rotation_euler = (0, -.105 if f < 18 else {18: .10, 19: -.03}.get(f, 0), 0)
    for o in NECK: o.hide_render = f >= WORD
    for o in BAND: o.hide_render = f < WORD
    for o in CNECK: o.hide_render = f >= AGAIN
    for o in CBAND: o.hide_render = f < AGAIN
    for q in [O.ceil] + O.lamp + [o for q_ in O.lamp for o in q_.children]: q.hide_render = 228 <= f < RACE
    q = two[1].skirt; kk = [0, -.05, -.03, .04, .11, .08][k] * p; q.scale = (1 + kk, 1 + kk, 1 - 2.6 * kk); q.rotation_euler = (0, .10 * sq * p, -.25 * sq * p)
    if f >= OUT: return outside(f, k, a)
    behind = [(x, y, .50) for x, y in SEATS[:3]]
    # ------------------------------------------------ one question
    if f < WORD + 9:
        pinned = f >= 18 and f < WORD; hit = f - 18; tr = .02 * sin(f * 2.9)
        q = {18: .48, 19: .68, 20: .56}.get(f, .62 + .015 * sin(f * 1.9)) if pinned else {51: .70, 52: 1.18, 53: 1.08}.get(f, 1.0); bow = max(0, sin((f - 2) / 12 * pi)) if 2 <= f < 14 else 0
        tori.expr(("wince" if hit < 6 else "blank" if f < SAD else say(f, "sorry", "blank") if 33 <= f < 45 else "sorry") if pinned else say(f, "laugh", "smug") if f < 14 else "blank" if f < 18 else "smug")
        x_ = -.10 if f < WORD else -.60
        tori.pose(x=x_, y=-.45, z=TOP, squash=q * (1 - .10 * bow), pitch=.30 * bow, lean=2 * tr * pinned, crown=.3 + a, crown_lift=-.06 * pinned, hands=((-1.5, -.3, .1), (1.5, -.3, .1)) if pinned else ((-1.4, -.4, .3 + .7 * bow), (1.4, -.4, .3 + .7 * bow)))
        up = max(0, f - WORD); fall = lerp(0, 1, (f - 13) / 5) ** 2; O.pile.rotation_euler = (0, .02 + tr * 2 + .10 * math.exp(-max(0, hit) * .35) * cos(hit * 1.8) * (hit >= 0), .04)
        O.pile.location = (lerp(.02, -.10, fall), lerp(.62, -.45, fall), lerp(2.02, TOP + .15 + tori.H * .62, fall)) if f < 18 else (x_ if pinned else -.10, -.45, TOP + .15 + tori.H * (q if pinned else .62) + .5 * up + .16 * up * up)
        rella.expr("smug" if f < 14 else "blank" if f < 24 else "side" if f < SAD else "sorry" if f < WORD else say(f, "laugh", "smug")); rella.pose(x=.95 if f < WORD else .60, y=-.30 if f < WORD else -.45, z=TOP, squash={51: .86, 52: 1.10}.get(f, 1.0), **DOWN)
        if f < SAD: chief.expr("side" if f < 12 else "smug"); down = f >= 15; chief.pose(x=0, y=.62, z=.66, scale=1.25, squash={18: .84, 19: 1.10}.get(f, 1.0 + .012 * sin(f * .6)), hands=((-1.0, -.5 * down, 1.6 - 1.1 * down), (1.0, -.5 * down, 1.6 - 1.1 * down))); hair.set((0,) * 4)
        for i, c in enumerate((onion, leek)): c.expr("laugh" if f < 14 else "blank" if f < 24 else "side"); c.pose(x=(-1.12, 1.12)[i], y=.95, z=.50, scale=1.12, hop=.08 * (f < 14) * abs(sin(f * .8)), hands=((-1.45, -.3, .9 * (f < 14) + .1), (1.45, -.3, .9 * (f < 14) + .1)))
        interns(f, 0, e="laugh" if f < 14 else "blank" if f < 24 else "side")
        if f < 18: u = over(f - 1, 6); aim(f, mix((-.10, -2.6, 1.25), (0, -7.4, 1.75), min(1.05, u)), mix((-.10, -.45, 1.10), (0, 0, 1.28), u), lerp(44, 49, u), lerp(.10, 0, u))
        elif f < SAD: h_ = math.exp(-hit * .45) * cos(hit * 2.1); u = max(0, (f - 22) / 8); aim(f, (.15 * h_, -7.4 + 1.0 * u, 1.75 + .30 * h_), (0, 0, 1.28 + .22 * h_), 49 + 6 * u, .14 * h_)
        elif f < 45: g = f - 30; aim(f, (-.75 + g * .025, -4.6 + g * .05, 1.02), (-.10, -.45, 1.16), 60, -.08 + g * .004)
        else: u, zz = snap(f - 44, 3), over(f - 51, 4) * (f >= 51); aim(f, mix((-.4, -4.3, 1.15), (.85, -4.3 + .75 * zz, 1.12), u), mix((-.10, -.45, 1.12), (.98 if f < WORD else .60, -.42, 1.12), u), lerp(60, 72, u), .08 * zz)
    elif f < COLD:
        u = (f - 60) / 11; interns(f, 0, e="blank"); [c.expr("blank") or c.pose(x=behind[i][0], y=behind[i][1], z=.5, scale=1.12) for i, c in enumerate(crew)]
        for j, c in enumerate(two): c.expr(say(f, "laugh", "smug")); c.pose(x=(-.60, .60)[j], y=-.45, z=TOP, lean=.05 * (1 if f % 2 else -1), squash=1 - .014 * (f - 60), crown=a * FL[j], crown_lift=.04, **DOWN)
        aim(f, (0, lerp(-7.6, -3.3, u), lerp(1.7, 1.25, u)), (0, -.45, 1.14), lerp(58, 36, u), .05 * (1 if f % 2 else -1) * u)
    # ------------------------------------------------ nobody saw anything
    elif f < DROP:
        g = f - COLD; free = f >= ALL_; hits = [since(f, Q) for Q in (TONG + [120, 126, 132, 138] + RUN, KEYS + [132, 138] + RUN, BELL + [144, 150])]; on = (f >= SHK, f >= BEEP, f >= CLNK); solo = -1 if not SHK <= f < ALL_ else (f - SHK) // 12
        O.stamp.location = (-1.05, .02, TOP); O.doc.location = (-1.05, -.32, TOP + .02); O.keys.location = (0, .02, TOP); O.mug.location = (1.05, -.02, TOP); hh = [min(h, 5) if o else 5 for h, o in zip(hits, on)]
        if solo < 0: [setattr(q, "location", (FARX, 0, -9)) for q in (O.stamp, O.doc, O.keys, O.mug, O.spoon)]
        for i, c in enumerate((onion, leek, egg)):
            h_ = hh[i]; q = [.82, 1.08, 1.05, 1, 1, 1][h_]; c.expr("laugh" if f >= ALL_ + 4 else ("proud" if h_ < 2 else "smug") if on[i] else "side" if f < SHK else "blank"); j = hits[i] if on[i] else 9
            hd = {0: ((-1.3, -1.0, .5), (.1, -1.6, .25 if h_ == 0 else .75)), 1: ((-.7, -1.5, .30 + .5 * (h_ > 1) * (since(f, KEYS) < 9 and (f // 3) % 2)), (.7, -1.5, .30 + .5 * (h_ > 1) * ((f // 3 + 1) % 2))), 2: ((-1.3, -1.0, .4), (.75, -1.5, .75))}[i] if on[i] and solo == i else ((-1.4, -.4, .1 + .85 * free), (1.4, -.4, .1 + .85 * free))
            c.pose(x=behind[i][0], y=behind[i][1] - .15 * (solo == i), z=.50 + .30 * (solo == i), scale=1.12, squash=q, lean=(.08 if h_ < 3 else -.03) * on[i] * (1, -1, 1)[i], hands=hd)
        if solo == 0: O.stamp.location.z = TOP + .03 + (0 if hh[0] == 0 else .34 if hh[0] == 1 else .42); O.stamp.location.y = -.32; O.stamp.scale = (1.0, 1.0, 1.0 * (.82 if hh[0] == 0 else 1.05)); O.mark.location = (-1.05, -.32, TOP + .04)
        if solo == 1:
            n = [(0, 5, 8), (3, 7, 10), (1, 4, 9), (2, 6, 11)][min(3, (f - BEEP) // 3)]
            for i, o in enumerate(O.key): o.location.z = .14 - .07 * (i in n and hh[1] == 0) + .05 * (i in n and hh[1] == 1)
            O.keys.scale = (1.0, 1.15, 1.15 * (.9 if hh[1] == 0 else 1)); O.keys.rotation_euler = (.18, 0, 0); O.keys.location.y = -.25
        if solo == 2: O.mug.scale = (1.25, 1.25, 1.25 * (.90 if hh[2] == 0 else 1.05 if hh[2] == 1 else 1)); O.mug.location.y = -.25; w = (f - CLNK) * .9; O.spoon.location = (1.05 + (.16 if hh[2] == 0 else .10 * sin(w)), -.25 + .08 * cos(w), TOP + .28); O.spoon.scale = (1.5,) * 3; O.spoon.rotation_euler = (.1, .5 if hh[2] == 0 else .22 * sin(w), 0)
        if solo < 0 and f != 96 or 96 <= f < SHK:
            for j, c in enumerate(two): c.expr("side" if f >= 86 and f < 96 and (g // 3) % 4 == 3 else "smug"); c.pose(x=(-.60, .60)[j], y=-.45, z=TOP, crown=a * FL[j], crown_lift=.03, **swing(g % 24))
        interns(f, amt, e="laugh" if f >= ALL_ + 6 else "side") if solo < 0 else None
        if f < 96: u = (f - 84) / 11; chief.expr("blank"); hair.set((0,) * 4); hop = .05 * (f % 4 < 2) * (u > 0); chief.pose(x=lerp(.02, 3.4, u), y=-2.6, z=0, scale=1.25, yaw=1.1 * (u > 0), hop=hop, squash=1 - .04 * (f % 4 < 2), hands=((-1.5, -.4, .15), (1.1, -.7, .85))); O.phone.location = [i + j for i, j in zip(chief.hands[1].location, (.02, -.06, .20))]; aim(f, (0, -7.6, 1.75), (0, 0, 1.25), 49, 0, .3)
        elif f < SHK: u = (f - 96) / 11; aim(f, (0, -5.6 + .5 * u, 3.7), (0, .10, .95), 44, 0, .3)                                                      # everybody, from above, not looking
        elif f < ALL_: j = (f - SHK) % 12; u = over(j + 1, 4); x = (-1.05, 0, 1.05)[solo]; aim(f, (x + (.35, 0, -.35)[solo] * (1 - j / 14), lerp(-4.3, -3.25, u) + .10 * (hh[solo] == 0), 1.72), (x, .35, 1.16), 44, (.05, -.04, .05)[solo])
        else: u = (f - ALL_) / 11; aim(f, (0, lerp(-7.6, -5.8, u), 1.75), (0, 0, lerp(1.25, 1.16, u)), 49, .06 * sq * u)
    # ------------------------------------------------ the boss is on the phone
    elif f < HALT:
        d = f - DROP; bar = d // 24
        if bar == 0: leads(f, r, swing, ("smug", "laugh"), turn=True, trade=True); staff_dance(f); interns(f); u = over(r, 6); aim(f, (0, lerp(-3.4, -7.5, u) + pu, lerp(1.2, 1.75, u)), (0, 0, lerp(1.14, 1.24, u)), lerp(36, 50, u), .05 * sq)
        elif bar == 1:                                                       # one each, all the way up the screen
            j = r // 12; c = two[j]; g = r % 12; o = two[1 - j]; m = dict((kick, wave)[j](r)); c.expr(("laugh", "laugh")[j]); c.pose(x=0, y=-.45, z=TOP, scale=1.15, crown=a * FL[j], crown_lift=.08, **m); staff_dance(f, 1, [(-1.15, .95, .5), (3.5, 3, 0), (1.15, .95, .5)])
            u = over(g + 1, 5); aim(f, (FL[j] * -.30 * (1 - g / 11), lerp(-4.6, -3.55, u) + pu - .02 * g, .98), (0, -.4, 1.24), 45, .07 * sq)
        elif bar == 2:
            u = over(r % 12 + 1, 5)
            if r < 12: aim(f, (.2, lerp(-1.6, -.9, u) + .02 * r, 1.95), (0, 2.6, 2.08), 48, .05 * sq); O.table.location.x = FARX
            else: O.plant.location.x = 0; O.plant.location.y = 1.7; O.table.location.x = FARX; [c_.at(FARX, 3 * i) for i, c_ in enumerate(O.chairs)]; O.water.location.x = FARX; aim(f, (0, lerp(-3.2, -2.3, u) + .015 * r, .95), (0, 1.7, 1.02), 48, .05 * sq)                 # nobody waters it. remember it
        elif bar == 3:                                                       # round table
            leads(f, r, booty, ("smug", "laugh"), ys=(-.3, -.3)); n = len(crew) + 4; O.chairs[5].at(FARX, 0)
            for i in range(5): w = 2 * pi * i / 5 + r * .045; O.chairs[i].at(2.0 * sin(w), -.3 + 1.55 * cos(w), -w + r * .16)
            for i in range(8): w = 2 * pi * (i + .5) / 8 - r * .045; c = peas[i]; c.expr("laugh"); c.pose(x=2.85 * sin(w), y=-.3 + 2.5 * cos(w), scale=.8, hop=HOP6[k], squash=SM[k], lean=.16 * sq, **UP)
            for i, c in enumerate(crew): w = 2 * pi * i / 5 + r * .045; c.expr("laugh"); c.pose(x=2.0 * sin(w), y=-.3 + 1.55 * cos(w), z=.48, scale=1.05, hop=HOP6[k] * .5, squash=SM[k], lean=.12 * sq, **UP)
            aim(f, (0, -4.6, 9.0 - pu), (0, -.45, .5), 52, lerp(-.20, .20, r / 23))
        elif f < FLOOR:                                                      # chairs. no brakes. next stop: you
            O.table.location.x = FARX; [O.chairs[i].at(FARX, 3 * i) for i in (3, 4, 5)]; run = f < SIDE; staff_dance(f, 1, [(-1.3, 2.1, 0), (3.5, 3, 0), (1.3, 2.1, 0)], ups=True)
            for i, c in enumerate((tori, leek, rella)):
                x = (-1.08, 0, 1.08)[i]; q = dict(squash=SM[k], lean=.12 * sq, **UP); g = f - RACE; w = 2 * pi * snap(g % 24 - 11, 8) * FL[i % 2] if run and g % 24 >= 12 else 0
                if run: y, z = lerp(1.1, -.5, g / 23) - .25 * (i == 1), 0; O.chairs[i].at(x, y, w)
                else:
                    j = f - SIDE - (0, 3, 5)[i]; y = -.5 - .25 * (i == 1) - .10 * (f - SIDE); z = 0; O.chairs[i].at(x, y - .12 * max(0, j), .5 * max(0, j) * FL[i % 2], 0, 1, -.06 * max(0, min(j, 4)))
                    if j >= 0: y -= .32 * j; z = max(-.4, .36 * j - .070 * j * j); q.update(pitch=.20 * min(j, 6), squash=1.0)
                c.expr(("laugh", "tongue", "laugh")[i] if run else "wince" if (f + i) % 4 < 2 else "blank"); c.pose(x=x, y=y, z=.48 + z, yaw=w, scale=.95, crown=a if i != 1 else 0, crown_lift=.06 * (i != 1), **q)
            if run: aim(f, (.2 * sq, -5.9 + pu, .42), (0, .1, 1.42), 35, .05 * sq)
            else: aim(f, (.7, -5.2, .75), (0, -.7, .95), 36, -.10 + .04 * sq)
        else: leads(f, f - FLOOR, leap, ("proud", "laugh"), xs=(-.58, .58)); staff_dance(f, ups=True); u = (f - FLOOR) / 18; w = lerp(.42, -.36, u * u * (3 - 2 * u)); aim(f, (6.6 * sin(w), -.3 - 6.6 * cos(w) + pu, lerp(2.6, 1.7, u)), (0, -.3, 1.24), 62, .05 * sq)
    # ------------------------------------------------ he is back
    elif f < AGAIN:
        g = f - HALT
        if f < FAKE:
            for j, c in enumerate(two): c.expr("blank"); q = leap(8); q.update(hop=.04, squash=1.0, lean=.12 * FL[j]); c.pose(x=(-.95, .20)[j], y=-.35, z=TOP, scale=.95, **q)
            for i, c in enumerate(crew): c.expr("blank"); c.pose(x=behind[i][0] - .2, y=behind[i][1], z=.5, scale=1.12, lean=.14 * (-1) ** i, hands=((-1.45, -.3, 1.1), (1.45, -.3, .1)))
            interns(3, 0, e="blank", n=5); hair.set((0,) * 4); chief.expr("side"); chief.pose(x=.62, y=-3.1, yaw=pi - .22, scale=1.12, squash={0: .9, 1: 1.05}.get(g % 6, 1) if 3 <= g < 12 else 1.0, hands=((-1.5, -.2, .2), (1.5, -.2, .2))); aim(f, (-.35, -8.0 + .02 * g, 2.0), (.05, 0, 1.15), 54, .02, .3)
        elif f < HAIR:                                                       # everyone was working. ask anyone
            for j, c in enumerate(two): c.expr("side" if f % 4 < 2 and j else "blank"); c.pose(x=(-.60, .60)[j], y=-.20, z=TOP, squash=.9 - .05 * (f % 2), hands=((-.6, -1.4, .2 + .25 * (f % 2)), (.6, -1.4, .2 + .25 * ((f + 1) % 2))))
            for i, c in enumerate(crew): c.expr("side"); c.pose(x=behind[i][0], y=behind[i][1], z=.5, scale=1.12, squash=.95, hands=((-.6, -1.4, .2 + .25 * ((f + i) % 2)), (.6, -1.4, .2 + .25 * ((f + i + 1) % 2))))
            for i, q in enumerate(O.laps[:2]): q.location = ((-.60, .60)[i], -.74, TOP); q.rotation_euler = (0, 0, 0)
            interns(3, 0, e="side"); aim(f, (0, -7.5 + .05 * (f - FAKE), 1.75), (0, 0, 1.24), 50, 0, 0)
        else:                                                                # his hair goes first
            T_ = [330, 336, 339, 342]; n = sum(q <= f for q in T_); h_ = since(f, T_ + [345]); hair.set([over(f - T_[i] + 1, 3) if i < n else 0 for i in range(4)], .5 * math.exp(-h_ * .5) * cos(h_ * 2.2) + (.6 * sin(f * 2.1) if f >= 345 else 0)); g = f - HAIR
            chief.expr("blank" if f < 339 else "side" if f < 343 else "smug"); chief.pose(x=0, y=-.45, z=TOP, scale=1.25, squash=1 - .07 * (h_ == 0) * (f >= 339), lean=.06 * (1 if n % 2 else -1) * (f >= 339), hands=((-1.6, -.3, .1), (1.6, -.3, .1)))
            for j, c in enumerate(two): c.expr("side"); c.pose(x=(-1.35, 1.35)[j], y=.1, z=TOP, squash=.92, scale=.95, **DOWN)
            for i, c in enumerate(crew): c.expr("side"); c.pose(x=behind[i][0] * 1.1, y=behind[i][1], z=.5, scale=1.12)
            if f < 339: aim(f, (.12, -3.0 + .03 * g, 1.62), (0, -.45, 1.55), 50, -.03, 0)
            else: u = (f - 339) / 8; interns(f, 0, e="side"); aim(f, (0, lerp(-6.0, -4.0, u * u), 1.6), (0, -.45, 1.35), lerp(56, 48, u), .05 * (1 if f % 2 else -1) * u, 0)
    # ------------------------------------------------ free at last
    elif f < DEAD:
        q = (f - AGAIN) // 24; r = (f - AGAIN) % 24; papers(f, AGAIN)
        if q == 0:
            boss(f, leap(r), y=-.25); leads(f, r, swing, ("laugh", "tongue"), xs=(-.72, .72), ys=(-1.65, -1.65), z=0, scale=.98, turn=True); staff_dance(f, ups=True)
            u = over(r, 6); aim(f, (0, lerp(-3.4, -8.0, u) + pu, lerp(1.4, 1.5, u)), (0, -.2, lerp(1.4, 1.22, u)), lerp(36, 49, u), .06 * sq * min(1, u))
        elif q == 1:                                                         # everything is approved
            h_ = f % 6; dn = [0, .30, .62, .74, .66, .34][h_]; boss(f, dict(squash=[.84, 1.0, 1.08, 1.08, 1.04, .96][h_], lean=.10 * sq), x=0, y=.62, z=.98, scale=1.35, hands=((-.45, -1.3, .30 + dn * .9), (.45, -1.3, .30 + dn * .9)))
            O.stamp.location = (0, -.42, TOP + .03 + dn); O.stamp.scale = (1.2, 1.2, 1.2 * (.80 if h_ == 0 else 1.04)); x = -.1 * h_ if h_ < 3 else 0; O.doc.location = (0, -.42, TOP + .02); O.doc.scale = (1.2, 1.2, 1.2); O.mark.location = (0, -.42, TOP + .045); O.mark.scale = (1.5,) * 3
            staff_dance(f, 1, [(-1.5, 1.1, .5), (3.5, 3, 0), (1.5, 1.1, .5)]); aim(f, (.5 * sin(r / 24 * 2 * pi), -4.6 + pu - .02 * r, 2.05), (0, .1, 1.50), 45, .05 * sq)
        elif q == 2:                                                         # and it is all on the company
            m = leap(r); m["lean"] = 0; boss(f, m, y=-.3); tl = .15 * sq; z = TOP + 1.62 + .8 * m["hop"] * 1.25 + .5 * (m["squash"] - 1); O.card.location = (0, -.35, z); O.card.rotation_euler = (0, tl, 0)
            for j, c in enumerate(two): x = (-.52, .52)[j]; c.expr(("laugh", "tongue")[(f // 12 + j) % 2]); c.pose(x=x * cos(tl), y=-.32, z=z - x * sin(tl) + .44, scale=.84, lean=tl * 1.6, squash=SM[k], hop=.4 * HOP6[k], crown=a * FL[j], crown_lift=.06, **UP)
            staff_dance(f); interns(f); u = over(r, 6); aim(f, (.25 * sq, lerp(-5.0, -7.6, u) + pu, 1.35), (0, -.3, lerp(1.9, 1.62, u)), 50, .05 * sq)
        else:                                                                # the whole department, from the ceiling
            boss(f, swing(r), y=.05, hands=swing(r)["hands"]); leads(f, r, leap, ("laugh", "proud"), xs=(-.95, .95), ys=(-.55, -.55)); staff_dance(f, 1, [(-1.05, 1.0, .5), (0, 1.35, .72), (1.05, 1.0, .5)], ups=True); interns(f, y=-1.6, sc=.70, gap=.52, n=6)
            c = peas[6:]; [q_.expr("laugh") or q_.pose(x=(-1.75, 1.75)[i], y=-.6, z=.1 + HOP6[k], scale=.95, squash=SM[k], lean=.2 * sq, **UP) for i, q_ in enumerate(c)]; u = r / 23; aim(f, (.5 * sq, lerp(-5.8, -6.4, u) + pu, lerp(4.0, 3.5, u)), (0, .05, 1.02), 50, .09 * sq)
    # ------------------------------------------------ meeting adjourned
    elif f < THI:
        g = f - DEAD; br = .03 * sin(f * .9)
        for j, c in enumerate(two): c.expr("sorry" if f < RISE + 4 else "side"); c.pose(x=(-.62, .62)[j], y=-.45, z=TOP, squash={0: .45, 1: .62}.get(g, .54 + br), hands=((-1.6, -.4, .05), (1.6, -.4, .05)))
        for i, c in enumerate(crew): c.expr("sorry" if f < RISE + 4 else "side"); c.pose(x=behind[i][0] * 1.15, y=behind[i][1], z=.5, scale=1.12, squash={0: .5, 1: .66}.get(g, .60 - br), lean=.12 * (i - 1), **DOWN)
        for i, c in enumerate(peas): c.expr("sorry" if f < RISE else "side"); c.pose(x=(i - 3.5) * .50, y=-1.75, scale=.62, squash=.62 + br, lean=.25 * FL[i % 2], **DOWN)
        O.pile.location = (-.05, -.42, TOP + .10 + tori.H * .54 * .9); O.pile.scale = (.9, .9, .35); O.pile.rotation_euler = (0, .05 + br, .1)
        if f < RISE: chief.pose(x=70); aim(f, (.2, -7.4 + g * .04, 2.0), (0, 0, 1.12), 50, .10 * math.exp(-g * .4), .3)
        else: u = snap(f - RISE, 9); chief.expr("side" if f < RISE + 7 else "smug"); hair.set([over(f - RISE - 5 - i, 3) if f > RISE + 5 + i else 0 for i in range(4)]); chief.pose(x=0, y=.62, z=lerp(-.7, .72, u), scale=1.35, hands=((-1.5, -.4, .15), (1.0, -.6, .15 + 1.0 * (u > .8)))); aim(f, (0, -7.2 + .05 * g, 1.8), (0, 0, 1.26), 50, 0, 0)
    else:
        r = f - THI; m = leap(r); boss(f, m, y=-.2); staff_dance(f, ups=True); interns(f, y=-2.4); papers(f, AGAIN); leads(f, r, leap, ("laugh", "tongue"), xs=(-.78, .78), ys=(-1.6, -1.6), z=0); u = over(r, 5); aim(f, (lerp(-.6, .6, r / 11), lerp(-3.6, -8.0, u) + pu, 1.4), (0, -.2, lerp(1.2, 1.2, u)), lerp(38, 49, u), .10 * sq)
    sweat.place(splash(f) if f < COLD or DROP <= f < HALT or f >= DEAD else [], f)


if TRACK:
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    J = {i: {} for i in range(len(SAYS))}
    for f in range(END):
        L = [(i, q) for i, q in enumerate(SAYS) if q[0] <= f < q[1]]
        if not L: continue
        pose(f); bpy.context.view_layer.update()
        for i, (_, _, t, who, up) in L: v = world_to_camera_view(s, cam, bpy.data.objects[who].matrix_world.translation + Vector((0, 0, up))); J[i][f] = (round(v.x * W, 2), round((1 - v.y) * H, 2), 0)
    json.dump(J, open(sys.argv[2], "w")); bad = [(SAYS[i][2], {k: q for k, q in v.items() if not -20 < q[0] < W + 20 or not 60 < q[1] < H}) for i, v in J.items()]; print("off screen:", [(t, len(b), list(b.items())[:1]) for t, b in bad if b]); sys.exit()
if __name__ == "__main__": show.Tween(s, out, SHOTS, sys.argv[4] if len(sys.argv) > 4 else "").run(parse(spec), pose)
