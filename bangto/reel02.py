"""EP02: the gym. One more. (There is always one more.)
15 poses a second, 6 poses = 1 beat (150 BPM), 564 poses = 37.6 s in running order, 60 real pictures a second.

reel02.py RENDER_DIR FRAMES FONT [TWEEN]          reel02.py finish RENDER_DIR OUT_DIR FONT CAPFONT k/n TRACK.json
reel02.py track TRACK.json FONT        (where every speech bubble points, no rendering)"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show
W, H = 360, 640
Y, WH = (255, 226, 60), (255, 255, 255)
SAD, WORD, BUILD, COLD, SHK, BEEP, CLNK, ALL_, DROP, MILL, SIDE, FLOOR, HALT, FAKE, PEC, AGAIN, ORB, PLATE, BIG, DEAD, RISE, THI, OUT, LIFT, TOWN, WIN, END = 30, 51, 60, 72, 108, 120, 132, 144, 156, 252, 276, 288, 307, 323, 330, 348, 372, 396, 420, 444, 456, 468, 480, 492, 516, 540, 564      # OUT: the third verse does not fit in the room any more
SHOTS = {0, 18, SAD, 45, BUILD, COLD, 96, SHK, BEEP, CLNK, ALL_, DROP, 180, 204, 210, 216, 222, 228, MILL, SIDE, FLOOR, HALT, FAKE, PEC, AGAIN, ORB, PLATE, BIG, DEAD, RISE, THI, OUT, LIFT, TOWN, WIN, END}
SUBS = [(0, 15, "퇴근 후 7시 헬스장", 104)]
CAPTIONS = [(0, 16, "그만할게요~!!", 58, WH), (18, 30, "(하나 더)", 58, Y), (31, 51, "난 슬플 때...", 58, WH), (51, 72, "춤을 춰!!!", 58, Y),
            (75, 84, "(정적)", 470, WH), (84, 96, "(트레이너 화장실 감)", 470, WH), (97, 108, "(눈치 개봄)", 470, WH), (108, 120, "통통통통", 58, WH), (120, 132, "삑삑삑삑", 58, WH), (132, 144, "깡~ 깡~", 58, WH), (144, 156, "(...어?)", 470, Y),
            (254, 270, "(오운완)", 58, WH), (HALT + 2, FAKE, "(트레이너 복귀)", 58, WH), (FAKE, PEC, "(운동하는 척)", 58, WH), (PEC, 339, "(까딱)", 58, WH), (339, AGAIN, "(까딱까딱)", 58, WH), (AGAIN, 370, "트레이너 해방!!!", 58, Y), (PLATE + 2, PLATE + 18, "(양쪽 5kg)", 58, WH),
            (DEAD, RISE, "(찐막)", 58, WH), (RISE + 2, THI, "(하나 더)", 58, WH), (THI, OUT, "(찐찐막)", 58, Y), (OUT, LIFT, "(다 나옴)", 58, Y), (LIFT + 1, TOWN, "(건물도 하나 더)", 58, Y), (TOWN, WIN + 1, "(동네 하나 더)", 58, Y), (WIN + 1, END, "오늘의 1등", 56, WH), (WIN + 10, END, "정수기", 102, Y)]
# from, to, words, who says it (object name), how far above its origin
SAYS = [(4, 17, "아 ㅋㅋ 나 5kg임", "bar", .12), (20, 30, "우리 스티로폼임 ㅋㅋ", "bar", .12), (33, 45, "얘 왜 울어 ㅋㅋ", "bar", .12), (61, 71, "어 뭐야 ㄱㄱ?", "g_wat", 1.5),
        (77, 88, "아 급똥;;", "pep", 1.35), (98, 107, "눈 마주치면 지는거임", "g_bx0", .55), (109, 120, "아 토할거같아;;", "shk", .45), (121, 132, "아 그만 눌러 ㅡㅡ", "tm0_h", .25), (133, 144, "우리 썸타는 중 ㅎ", "broc", 1.15), (146, 155, "벽인데 못참겠네", "g_ad4", -.40),
        (158, 169, "쌤 갔다 ㄱㄱㄱ", "g_sb", -1.0), (170, 180, "엉덩이 개무겁네", "g_bn0", .5), (182, 192, "아 때리지마 ㅋㅋ", "g_sb", -1.0), (193, 203, "엄마 나 릴스 나옴", "sq3", .5), (204, 210, "개재밌네 ㅋㅋㅋ", "tori", 1.0), (210, 216, "합쳐서 3kg ㅋㅋ", "g_db1", .2), (216, 222, "근손실 ㅊㅋ", "g_ih", .3), (222, 228, "물은 셀프 ㅇㅇ", "g_wat", 1.5),
        (230, 240, "공인데 개신남", "g_yb0", .8), (241, 251, "나 왜 신남?", "g_kb0", .5), (253, 264, "님 어디감", "tm1_h", .25), (265, 276, "거기 내 앞인데;;", "tm0_h", .25), (278, 288, "ㅂㅂ ㅋㅋㅋ", "tm1_h", .25), (290, 300, "벽 3년차 개꿀", "g_ad4", -.40), (301, 307, "야야 쌤 옴 ㅌㅌ", "g_wat", 1.5),
        (311, 322, "난 말렸음 ㅇㅇ", "g_wat", 1.5), (324, 330, "나 들린거 처음임", "hold1", .25), (331, 336, "ㅎㅇ", "pep_pq-1", -.12), (336, 339, "ㅎㅇㅎㅇ", "pep_pq1", -.12), (340, 347, "아 못참겠다 ㅋㅋ", "pep_pq1", -.12),
        (350, 360, "아 내려줘 ㅋㅋ", "bar2", .15), (361, 371, "쌤 나 솜사탕임", "bar2", .15), (373, 383, "가슴이 시킴 ㄹㅇ", "pep_pq-1", -.12), (384, 395, "환불 되나여", "g_bx1", .6), (398, 408, "과일은 또 첨이네", "bar2", .15), (409, 419, "나 7kg인데 ㅋㅋ", "rella", 1.0), (422, 432, "층간소음 신고옴 ㅋㅋ", "g_ad4", -.40), (433, 443, "ㅇㅇ 내가 함", "g_bx0", .6),
        (446, 455, "119 ㄱ?", "g_wat", 1.5), (458, 467, "야 튀어 ㅌㅌㅌ", "g_wat", 1.5), (470, 479, "또??? 에반데", "bar2", .15), (481, 491, "아 왜 다 나가 ㅋㅋ", "hgym", 4.9),
        (494, 504, "하체 첨 해봄 ㅋㅋ", "hgym", 4.9), (505, 516, "나 주차중이었는데", "car0", 1.2), (518, 527, "치킨 ㄱ? ㄱㄱ", "hchk", 3.6), (528, 540, "아 집값 떨어져;;", "hap1", 9.0), (552, 564, "서있기만 함 ㅋㅋ", "g_wat", 2.75)]
TONG, KEYS, BELL, RUN = [108, 111, 114, 117], [120, 123, 126, 129], [132, 138], [144, 147, 150, 153]
party = lambda f: DROP <= f < HALT or AGAIN <= f < DEAD or f >= THI
sad = lambda f: SAD <= f < WORD or DEAD <= f < RISE

if sys.argv[1] == "finish":
    src, out, font, capfont = sys.argv[2:6]; T_ = json.load(open(sys.argv[7])); bub = [(a, b, t, {int(k): v for k, v in T_[str(i)].items()}) for i, (a, b, t, *_) in enumerate(SAYS)]
    notes = [(f, 236 + 10 * (i % 2), 330) for i, f in enumerate(TONG)] + [(f, 226 + 12 * i, 330) for i, f in enumerate(KEYS)] + [(f, 180 + 40 * i, 250) for i, f in enumerate(BELL)] + [(f, x + 6 * i, 330) for i, f in enumerate(RUN) for x in (70, 180, 290)]
    notes += [(q, x, 300) for q in range(DROP, END, 6) if party(q) and party(q + 5) for x in ((40, 300) if q // 6 % 2 else (90, 260))]
    flash = {51: .30, 52: .10, DROP: .60, DROP + 1: .25, AGAIN: .60, AGAIN + 1: .25, THI: .60, THI + 1: .25, OUT: .5, OUT + 1: .2, LIFT: .35, LIFT + 1: .1, TOWN: .4, TOWN + 1: .15, WIN: .35, WIN + 1: .1, 180: .1, 204: .1, 228: .1, MILL: .1, ORB: .1, PLATE: .1, BIG: .1}
    show.finish(src, out, font, capfont, sys.argv[6] if len(sys.argv) > 6 else "0/1", dict(haze=lambda f: .85 if sad(f) else .16, mood=lambda f: "sad" if sad(f) else "build" if BUILD <= f < COLD else "big" if f >= THI or AGAIN <= f < AGAIN + 24 else "party" if party(f) else "cold" if HALT <= f < 339 or RISE <= f < THI else "day",
        shake={DROP: 5, DROP + 1: 3, DROP + 2: 2, 18: 5, 19: 3, 20: 1, AGAIN: 4, AGAIN + 1: 2, DEAD: 5, DEAD + 1: 3, THI: 4, THI + 1: 2, OUT: 6, OUT + 1: 3, LIFT: 3, TOWN: 5, TOWN + 1: 3}, flash=flash, cuts={51, DROP, AGAIN, THI, OUT, LIFT, TOWN, WIN, 180, 204, 228, MILL, ORB, PLATE, BIG}, notes=notes, captions=CAPTIONS, subs=SUBS, bubbles=bub)); sys.exit()

import bpy, retro, stage, outfit, smile, foods
from gym import Gym, FARX
from ep01 import move_point, move_jump, move_twist, parse
from moves import wiggle
from outfit import cloth
pi, sin, cos = math.pi, math.sin, math.cos
TRACK = sys.argv[1] == "track"; out, spec, font = sys.argv[1:4] if not TRACK else ("", "0-563", sys.argv[3])
if not TRACK: os.makedirs(out, exist_ok=True)
s, cam = retro.setup(W, H, samples=5); c_ = s.cycles
c_.use_denoising, c_.denoiser, c_.denoising_input_passes, c_.denoising_prefilter = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL", "FAST"
s.render.use_persistent_data = True; s.render.threads_mode, s.render.threads = "AUTO", 0
c_.max_bounces, c_.diffuse_bounces, c_.glossy_bounces = 2, 1, 1
G = Gym(font); sun = bpy.data.lights["sun"]; rig = stage.Rig(s)
tori, rella = two = [retro.Toy("tori"), retro.Toy("rella")]
for q in two: foods.gymwear(q)
h0 = set(bpy.data.objects); outfit.head_tie(tori); BAND = [o for o in bpy.data.objects if o not in h0]; NECK = [o for o in bpy.data.objects if o.name.endswith("_ntie")]
yam, boil, broc = crew = [foods.Food(k) for k in ("yam", "boil", "broc")]; pep = foods.Trainer()
extras = [foods.Food(k, n) for k, n in (("chick", "chick"), ("nut", "nutA"), ("nut", "nutB"), ("nut", "nutC"))]; squad = [foods.Food("boil", f"sq{i}") for i in range(8)]      # half a tray of eggs
for m in bpy.data.materials:                                            # long lenses: push the distance fog back
    for n in m.node_tree.nodes if m.use_nodes else []:
        if n.type == "MAP_RANGE" and n.inputs[1].default_value == 9.0: n.inputs[1].default_value, n.inputs[2].default_value = 13.0, 48.0
ST = None
if TRACK or max(parse(spec)) >= OUT - 2:                                 # only build the street when somebody goes out
    from street import Street, EX, HOP as HOPS, SQ
    ST = Street(font); rig.beam(3, (0, 0, 0), 0, (1, 1, 1), 0, 4.2); rig.beam(7, (0, 0, 0), 0, (1, 1, 1), 0, 9.0, 1.1)
sweat = stage.Sweat(18, retro.material("m_wet", retro.to_image("wet", __import__("numpy").full((4, 4, 3), (178, 226, 255), "uint8")), rough=.15, spec=.9))
# things to hold
shaker = retro.empty("shk"); retro.lathe("sh_b", [(.10, 0), (.105, .02), (.125, .28)], cloth("shb", (255, 236, 246)), shaker, 18); retro.lathe("sh_l", [(.132, .28), (.132, .34), (.06, .37), (.05, .42), (.02, .43)], cloth("shl", (255, 96, 150)), shaker, 18); smile.put("shk", 0, -.130, .15, .20, shaker)
DB = [retro.empty(f"hold{i}") for i in range(6)]
for i, q in enumerate(DB): G.dumbbell(f"hd{i}", q, ((90, 170, 255), (255, 214, 60), (255, 96, 128))[i // 2], .9)
stackm = [retro.lathe(f"pod{i}", [(r * .94, 0), (r, .02), (r, .12), (r * .94, .14), (.001, .14)], cloth(f"pod{i}", c), None, 32) for i, (r, c) in enumerate(((.72, (232, 52, 60)), (.58, (44, 110, 232)), (.46, (255, 208, 50))))]

lerp = lambda a, b, t: a + (b - a) * max(0, min(1, t))
mix = lambda p, q, u: tuple(lerp(i, j, u) for i, j in zip(p, q))
snap = lambda r, n=3: 1 - (1 - max(0, min(1, r / n))) ** 3
say = lambda f, on, off: on if (f // 2) % 2 == 0 else off
since = lambda f, Q: min([f - q for q in Q if q <= f] or [99])
UP, DOWN = dict(hands=((-1.4, -.4, 1.05), (1.4, -.4, 1.05))), dict(hands=((-1.5, -.4, .15), (1.5, -.4, .15)))
ARM = dict(hands=((-1.5, -.3, 1.3), (1.5, -.3, 1.3)), arm=.75)
HOP6, FL = [0, .08, .17, .19, .11, .01], (1, -1)
DISCO = [(1.0, .10, .45), (.08, .55, 1.0), (1.0, .55, .05), (.35, .15, 1.0)]
BENCH = [(-1.16, 1.22), (0, 1.22), (1.16, 1.22)]
BALLS = [(q.location.x, q.location.y) for q in G.balls]
VEE = [(-1.35, .35), (0, .75), (1.35, .35)]


def aim(f, loc, tgt, lens, roll=0.0, hand=1.0):
    n = lambda q, k: hand * (.030 * sin(f * .31 * k + q) + .014 * sin(f * 1.9 * k + 2 * q))
    retro.aim(cam, (loc[0] + n(1, 1), loc[1], loc[2] + n(4, 1.1)), (tgt[0] + n(2, .9), tgt[1], tgt[2] + n(5, 1)), lens, roll + n(3, .8) * .5)


def spin(f):
    a = 0.0
    for i in range(50, f): a += 1.36 if party(i) else .05 + 1.3 * ((i - 50) / 20) ** 2 if i < COLD else .5 if i < DROP else 0
    return a


def light(f, k, st):
    """After work, before dinner. White tubes when nothing happens, colour from behind when it does."""
    p = party(f); beat = max(0, f - DROP) // 6; c1, c2 = DISCO[beat % 4], DISCO[(beat + 1) % 4]; bar = max(0, f - DROP) // 24
    KEY = [(1, .88, .94), (.86, .95, 1), (1, .94, .78), (.92, .86, 1), (1, .90, .84), (.86, 1, .94), (1, .86, .92)]
    amb, sunk, sunc = ((1, .97, .93), .80), 1.35, (1, .95, .86); rim = pin = 0.0; lamp = ((1, 1, 1), 1.0)
    if sad(f): amb, sunk, pin = ((.62, .72, 1.0), .52), .55, .7; lamp = ((.8, .9, 1), .5)
    elif BUILD <= f < COLD: amb, sunk, pin, rim = ((.66, .60, 1.0), .44), .55, .9, (f % 2) * (f - 58) / 14
    elif p: amb, sunk, rim, pin, lamp = (KEY[bar % 7], .72), 1.05, .55, .45, (c1, 1.0)
    elif HALT <= f < AGAIN: amb, sunk, sunc, pin = ((.80, .80, 1.0), .58), .85, (.9, .88, 1), .5
    elif RISE <= f < THI: amb, sunk, pin, rim = ((.70, .62, 1.0), .40), .45, .8, .3
    if SIDE <= f < FLOOR: amb = (amb[0], 1.15)
    if f in (DEAD, DEAD + 2): amb, sunk = (amb[0], .12), .15
    pulse = [1.35, 1.1, .85, .75, .7, .8][k] if p else 1.0; sw = sin(f * 2 * pi / 24)
    rig.ambient(*amb); sun.energy, sun.color = sunk, sunc; G.lamps(*lamp)
    rig.spot("rimL", (-2.2 + .5 * sw, 1.7, 3.6), (.55 + .5 * sw, -.7, .2), 2600 * rim * pulse, c1, 52, .05); rig.spot("rimR", (2.2 + .5 * sw, 1.7, 3.6), (-.55 + .5 * sw, -.7, .2), 2600 * rim * pulse, c2, 52, .05)
    rig.spot("pin", (-.7 + .4 * sw * p, -3.8, 4.1), (0, -.45, .35), 2900 * pin * (.75 + .25 * pulse if p else 1.0), (1, .95, .86), 42, .05, .2)
    for i in (0, 1): q = FL[i]; rig.spot(f"wash{i}", (-1.9 * q, -.6, 4.25), (-1.5 * q + .5 * sw, 2.3, 2.3), 1500 * pulse if p else 0, (c1, c2)[i], 75, .1, .8)      # colour on the concrete
    for i in range(4): rig.beam(i, ((-1.5, -.5, .5, 1.5)[i], 1.6, 4.2), .55 * sin(f * 2 * pi / 24 + i * 1.3), DISCO[(beat + i) % 4], .16 * pulse if p else 0, 4.2)


def mood(f):
    if f in (18, 19, 20): return "wince"
    if HALT <= f < 339 or DEAD <= f < RISE: return "shock"
    if COLD <= f < BEEP or RISE <= f < THI: return "side"
    return "party" if party(f) or WORD <= f < COLD or ALL_ <= f < DROP else "smile"


def splash(f):
    B = [(q, (.25 * sin(q * 2.1), -.55, .85), (1.5 * sin(q * 1.7), -.5, 1.2 + .4 * cos(q))) for q in range(1, WORD, 2)]      # sweating for real
    for q in range(DROP, END, 6):
        if party(q) and not (204 <= q < 228 or MILL <= q < FLOOR or PLATE <= q < BIG):
            for j in range(6): an = 2.4 * (q + j); B.append((q, ((-.6, .6)[j % 2] + .3 * sin(an), -.9, .95), (1.1 * sin(an), -.5 + .5 * cos(an), 2.6 + .5 * sin(q * 1.7 + j))))
    for m in range(5): B.append((DEAD + m, (-.6 + .3 * m, -.9, .4), (1.5 * sin(m * 2.0), -.3, 1.5)))
    return B


def hold(i, c, off=(0, 0, 0)):
    """A dumbbell in each hand."""
    for j in (0, 1): DB[2 * i + j].location = [a + b for a, b in zip(c.hands[j].location, off)]


def crew_dance(f, amt=1.0, spots=VEE, y=0.0, scale=1.0, look=True):
    for i, c in enumerate(crew):
        k = (f + 3 * (i % 2)) % 6; b = 1 if ((f + 3 * i) // 6) % 2 else -1; x, y_ = spots[i][:2]; z = spots[i][2] if len(spots[i]) > 2 else 0
        if look: c.expr(("laugh", "proud", "laugh")[i] if ((f // 6) + i) % 2 else ("tongue", "laugh", "smug")[i])
        c.pose(x=x, y=y_ + y, z=z + amt * HOP6[k] * 1.3, scale=scale, squash=1 + amt * ([.80, .93, 1.06, 1.10, 1.03, .92][k] - 1), lean=amt * .18 * b, twist=amt * .25 * b, crown=(f * .9 if amt >= 1 else 0) * (i == 2), hands=((-1.45, -.3, .1 + amt * (b > 0)), (1.45, -.3, .1 + amt * (b < 0))))


def crowd(f, amt=1.0, mode="row", e=None):
    """Everybody else: the chicken and an almond up on the boxes, two almonds on the rings, and the eggs wherever the eggs feel like."""
    k = f % 6
    for i, c in enumerate(extras[:2]):
        j = (f + 3 * i) % 6; b = 1 if (f // 6 + i) % 2 else -1; c.expr(e or ("laugh", "tongue", "proud")[(f // 6 + i) % 3]); c.pose(x=(-1.80, 1.80)[i], y=1.68, z=.62 + amt * HOP6[j] * 1.6, squash=1 + amt * ([.78, .93, 1.07, 1.12, 1.03, .92][j] - 1), lean=.2 * b * amt, twist=.3 * b * amt, hands=((-1.45, -.3, .1 + amt), (1.45, -.3, .1 + amt)))
    for i, c in enumerate(extras[2:]):
        w = G.ring[i].rotation_euler.y; c.expr(e or "laugh"); x0 = G.ring[i].location.x; c.pose(x=x0 - 1.98 * sin(w), y=1.45, z=3.9 - 1.98 * cos(w), lean=w * 2, scale=.85, hands=((-.5, -.2, 1.5), (.5, -.2, 1.5)), feet=((-.08 * amt * sin(f), 0, .02, 0), (.08 * amt * sin(f), 0, .02, 0)))
    if mode is None: return
    for i, c in enumerate(squad):
        j = (f - i) % 6; h = amt * HOP6[j] * (1.0 if mode in ("row", "conga") else 1.7); q = 1 + amt * ([.74, .92, 1.10, 1.14, 1.03, .90][j] - 1); yaw = 0
        if mode == "row": x, y = (i - 3.5) * .40, -3.9 if party(f) else -3.25
        elif mode == "conga": x, y = -2.9 + (f % 48) * .125 - i * .40 + 1.4, -4.0; yaw = 1.0
        elif mode == "ring": w = 2 * pi * i / 8 + f * .10; x, y = 1.75 * sin(w), -1.1 + 1.9 * cos(w)
        else: x, y = mode[i]
        c.expr(e or ("laugh" if (f // 6 + i) % 2 else "tongue")); c.pose(x=x, y=y, z=h, yaw=yaw, scale=.44, squash=q, lean=amt * .22 * (1 if (f // 6 + i) % 2 else -1), hands=((-1.45, -.3, .1 + amt), (1.45, -.3, .1 + amt)))


def leads(f, r, fn, e, xs=(-.60, .60), y=-.6, turn=False, trade=False, scale=1.0, big=1.0):
    k = f % 6; a = spin(f)
    for j, c in enumerate(two):
        p = dict(fn(r, FL[j])); p["hop"] = p.get("hop", 0) + HOP6[k] * big * (fn is not move_jump); p["lean"] = p.get("lean", 0) * 1.35; p.setdefault("twist", 0)
        yaw = FL[j] * 2 * pi * snap(r % 24 - 17, 6) if turn and r % 24 >= 18 else 0; x, yy = xs[j], y
        if yaw: p["twist"] = 0
        if trade: fr = (1 if (r // 12) % 2 == j else -1) * (snap(r % 12, 4) * 2 - 1); yy -= .5 * fr; x *= 1 - .12 * fr
        c.expr(e[(j + r // 6) % len(e)]); c.pose(x=x, y=yy, yaw=yaw, scale=scale, crown=a * FL[j], crown_lift=.08, **p)


CAST = [*two, pep, *crew, *extras, *squad]
SPOT = [(-1.15, -5.6, 1.5), (1.15, -5.6, 1.5), (0, -3.9, 1.7), (-2.5, -4.4, 1.35), (2.5, -4.4, 1.35), (-1.5, -3.2, 1.4), (1.5, -3.2, 1.4), (-3.2, -3.3, 1.35), (3.2, -3.3, 1.35), (0, -2.6, 1.3)] + [((i - 3.5) * .72, -7.0 - .3 * (i % 2), .72) for i in range(8)]

NEAR = [(-2.05, -2.3, 1.15), (2.05, -2.3, 1.15), (0, -.7, 1.0), (-3.0, -1.7, 1.0), (3.0, -1.7, 1.0), (-3.9, -2.4, 1.0), (3.9, -2.4, 1.0), (-4.7, -1.7, 1.0), (4.7, -1.7, 1.0), (0, 1.9, .9)] + [((i - 3.5) * .62, -3.5 - .3 * (i % 2), .52) for i in range(8)]     # round its feet, so the feet show


def outside(f, k, a):
    """Nobody can be kept in. Then nothing can."""
    r = (f - LIFT) % 24; b = f // 6; s_ = 1 if b % 2 else -1; pu = [.45, .20, .07, 0, 0, 0][k]; pulse = [1.35, 1.1, .85, .75, .7, .8][k]; c1, c2 = DISCO[b % 4], DISCO[(b + 1) % 4]; win = f >= WIN
    stand = 0.0 if f < LIFT else snap(f - LIFT + 1, 5); top = ST.dance(f, 0.0 if f < OUT + 4 else .45 if f < TOWN else 1.0, stand, LIFT <= f < TOWN); gz = ST.gym.o.location.z + ST.gym.h * ST.gym.o.scale.z
    if f < LIFT: ST.gym.pose(0, .4, 0, 0, {0: .82, 1: 1.14, 2: 1.08}.get(f - OUT, 1 + (SQ[k] - 1) * .5), .05 * s_)
    rig.ambient((.88, .82, 1.0), .86); sun.energy, sun.color = 1.35, (1, .86, .74)
    for q in ("rimL", "rimR"): rig.spot(q, (EX, 0, 40), (EX, 0, 0), 0)
    for i in (0, 1): rig.spot(f"wash{i}", (EX - 6.5 * FL[i], -9, 6.5), (EX - 1.0 * FL[i], 0, 3.6), 6200 * pulse, (c1, c2)[i], 48, .2, .6)
    rig.spot("pin", (EX, -14, 8), (EX, -4.5, .8), 5200, (1, .95, .88), 46, .4, .5)
    for i in range(4): rig.beam(i, (0, 0, -20), 0, c1, 0)
    for i in range(4): rig.beam(4 + i, (EX + (-3.6, -1.2, 1.2, 3.6)[i], 3.2, (3.5, 6.0, 6.0, 3.2)[i]), pi + .5 * sin(f * 2 * pi / 24 + i * 1.3), DISCO[(b + i) % 4], .20 * pulse)
    for i, c in enumerate(CAST):
        x, y, sc = (SPOT if f < LIFT else NEAR)[i]; j = (f + 3 * (i % 2)) % 6; z = HOP6[j] * (1.6 if f < TOWN else 4.2); q = [.76, .92, 1.08, 1.12, 1.03, .92][j]; lean = .20 * (1 if (b + i) % 2 else -1); c.expr(("laugh", "tongue", "proud")[(b + i) % 3]); yaw = 0; kw = {}
        if f < LIFT:                                                         # out of the windows, over the pavement, past your ear
            t = f - OUT - (i * 5 % 18) * .22; x0, z0 = (-1.45, -.5, .5, 1.45)[i % 4], (2.0, 3.2, 4.7)[i % 3]; T = 7.5
            if t < 0: x, y, z = x0, .2, z0
            elif t < T: u = t / T; x, y, z = lerp(x0, x, u), lerp(-.9, y, u), z0 * (1 - u) + 3.4 * u * (1 - u) * 1.6; lean = .6 * (-1) ** i * u; q = 1.12; c.expr("laugh" if i % 3 else "wince")
            sc *= .8 + .2 * min(1, max(0, t) / T)
        elif i < 2 and win: x, y, z, sc = (-1.35, 1.35)[i], -.35, gz + .12 + HOP6[k] * 1.6, 1.25
        elif f >= TOWN and i < 10 and (f - TOWN) % 24 >= 18: yaw = 2 * pi * snap((f - TOWN) % 24 - 17, 6) * (-1) ** i
        if c is pep: kw = dict(flex=(1.1, 1.1), pecs=(1.4 * (k < 3), 1.4 * (k >= 3)), arm=.62)
        c.pose(x=EX + x, y=y, z=z, yaw=yaw, scale=sc, squash=q, lean=lean, crown=a * (-1) ** i if i < 3 else 0, crown_lift=.06 * (i < 2), hands=((-1.45, -.3, 1.15 if s_ > 0 or i % 2 else .3), (1.45, -.3, 1.15 if s_ < 0 or i % 2 else .3)), **kw)
    if f < LIFT: g = f - OUT; aim(f, (EX + .5 * sin(g), lerp(-10.5, -13.2, g / 11) + pu, 1.8), (EX, 0, lerp(3.2, 3.0, g / 11)), 36, .05 * s_)
    elif f < TOWN: u = snap(r - 1, 6); aim(f, (EX + lerp(0, 1.6 * sin(r / 24 * 2 * pi), u), lerp(-7.6, -14.4, u) + pu * 1.5, lerp(3.6, .9, u)), (EX, 0, lerp(4.4, 4.75, u)), lerp(40, 32, u), .05 * s_ * u)      # it stands up. it has cars
    elif not win: u = snap(r, 6); w = .30 * sin(r / 24 * 2 * pi); aim(f, (EX + 19 * sin(w), 1 - lerp(14, 19.5, u) * cos(w) + pu * 2.5, 2.6 + 6 * HOP6[k]), (EX, 0, 5.3), lerp(31, 25.5, u), .08 * s_)
    else:                                                                    # and the winner is standing on top of everything
        r = f - WIN; hp = HOP6[k] * 1.3
        for i, o in enumerate(stackm): o.location = (EX, -.35, gz + .10 + .14 * i)
        G.water.location = (EX, -.35, gz + .52 + hp); G.water.rotation_euler = (0, .24 * s_, 2 * pi * snap(r - 1, 7) if 1 <= r < 9 else 0); q = [.78, .93, 1.08, 1.12, 1.04, .90][k]; G.water.scale = (1.7 / q ** .5, 1.7 / q ** .5, 1.7 * q)
        u, v = snap(r, 5), max(0, r - 18) / 5; aim(f, (EX, lerp(lerp(-6.5, -14.0, u) + pu * 1.5, -6.5, v * v), lerp(8.4, 7.6, u)), (EX, -.3, lerp(lerp(8.6, 8.75, u), 9.3, v * v)), lerp(42, 42, u), .07 * s_ * (1 - v))
    sweat.place([], f)


def reset(f, st):
    for i, c in enumerate([*crew, *two, pep, *extras, *squad]): c.pose(x=60 + 3 * i)
    for q in (shaker, *DB): q.location = (70, 0, -9); q.rotation_euler = (0, 0, 0); q.scale = (1, 1, 1)
    for i, m in enumerate(G.mills): m.at(FARX + 3 * i, 0); m.run(f * .15)
    G.mills[0].at(0, .95); G.scale.location = (FARX, 6, 0); G.bar.at((80, 0, 0)); G.bar2.at((84, 0, 0))
    for i in range(4): G.bar2.add(i, True)
    for o in stackm: o.location = (90, 0, 0)
    for q, (x, y) in zip(G.balls, BALLS): q.location.x, q.location.y = x, y
    G.wz, G.wk = .42, .86; G.water.location.x, G.water.location.y = .60, 1.86; G.cab.location = (.60, 1.86, .21); G.water.rotation_euler = (0, 0, 0)
    for o in G.medal.children_recursive: o.hide_render = f < WIN
    for o in [G.ceil] + G.lamps_o: o.hide_render = 228 <= f < MILL
    for o in NECK: o.hide_render = f >= WORD
    for o in BAND: o.hide_render = f < WORD
    q = two[1].skirt; q.scale = (1, 1, 1); q.rotation_euler = (0, 0, 0)


def pose(f):
    k = f % 6; p = party(f); r = (f - DROP) % 24; amt = 1.0 if p else .25 + .45 * (f - ALL_) / 12 if ALL_ <= f < DROP else 0.0
    st = G.dance(f, amt); reset(f, st); G.dance(f, amt) if p or amt else None; light(f, k, st); smile.set_all(mood(f), f // 6); sq = st["s"]; pu = [.45, .20, .07, 0, 0, 0][k] if p else 0; a = spin(f)
    if p:
        kk = [0, -.05, -.03, .04, .11, .08][k]; two[1].skirt.scale = (1 + kk, 1 + kk, 1 - 2.6 * kk); two[1].skirt.rotation_euler = (0, .10 * sq, -.25 * sq)
    if f >= OUT: return outside(f, k, a)
    WALLET = [(-1.9, -.2), (-1.62, -.9), (1.62, -.9), (1.9, -.2), (-1.5, .3), (1.5, .3), (-1.9, .5), (1.9, .5)]
    if f < SAD: crowd(f, 0, "row" if f >= 3 else None, "side" if f < 18 else "blank")
    elif f < COLD: crowd(f, 0, WALLET, "side")
    elif f < DROP: crowd(f, amt, "row", "laugh" if f >= ALL_ + 6 else "side")
    elif f < MILL: crowd(f, 1, ("conga", WALLET, None, "ring")[(f - DROP) // 24])
    elif f < SIDE: crowd(f, 1, "row")
    elif f < FLOOR: crowd(f, 1, None)
    elif f < HALT: crowd(f, 1, "ring")
    elif f < AGAIN: crowd(3, 0, "row" if f < PEC else WALLET, "blank" if f < FAKE else "side")
    elif f < DEAD: crowd(f, 1, ("row", "ring", "conga", "row")[(f - AGAIN) // 24])
    elif f < THI: crowd(f, 0, "row", "sorry" if f < RISE else "side"); [c.pose(x=(i - 3.5) * .40, y=-3.25, scale=.44, squash=.62, lean=.25 * (-1) ** i, **DOWN) for i, c in enumerate(squad)] if f < RISE + 3 else None
    else: crowd(f, 1, "ring")
    # ------------------------------------------------ one more
    if f < WORD + 9:
        pinned = f < WORD; tr = .02 * sin(f * 2.9); hit = f - 18
        q = [.80, .74, .77][f % 3] if f < 18 else {18: .50, 19: .66, 20: .56}.get(f, .62 + .015 * sin(f * 1.9)) if pinned else {51: .70, 52: 1.18, 53: 1.08}.get(f, 1.0)
        tori.expr((say(f, "wince", "sorry") if f < 16 else "wince" if f < 24 else "blank") if f < SAD else (say(f, "sorry", "blank") if 33 <= f < 45 else "sorry") if pinned else "smug")
        tori.pose(x=0 if f < SAD else -.54, y=-.6, squash=q, lean=2 * tr, crown=.3 + a, crown_lift=-.05 * pinned, hands=((-1.5, -.3, 1.0), (1.5, -.3, 1.0)) if pinned else DOWN["hands"])
        z = .13 + tori.H * q + .10; up = max(0, f - WORD)
        G.bar.at((tori.root.location.x, -.62, z + .5 * up + .16 * up * up), tr * 2 + .10 * math.exp(-max(0, hit) * .35) * cos(hit * 1.8) * (hit >= 0))
        rella.expr("smug" if f < SAD else "sorry" if f < WORD else say(f, "laugh", "smug")); rella.pose(x=.98 if f < SAD else .54, y=.1 if f < SAD else -.6, squash={51: .86, 52: 1.10}.get(f, 1.0), **DOWN)
        if f < SAD:
            for i, o in enumerate(stackm): o.location = (-.12, .62, .14 * i)                      # he brought something to stand on
            down = f >= 15; pep.expr("laugh" if hit >= 0 else "smug"); pep.pose(x=-.12, y=.62, z=.42, scale=1.22, squash={18: .86, 19: 1.10}.get(f, 1.0 + .015 * sin(f * .6)), flex=(.6, .6), pecs=(1 if hit in (4, 5, 8, 9) else 0, 1 if hit in (6, 7, 10, 11) else 0), arm=.62, hands=((-1.4, -.6, 1.3 - .7 * down), (1.4, -.6, 1.3 - .7 * down)))
        for c, x in ((yam, 40), (boil, -1.35), (broc, 1.5)): c.expr("side"); c.pose(x=x, y=1.3, z=.43)
        if f < 18: u = snap(f - 2, 4); aim(f, mix((0, -3.0, .50), (.15, -8.6, .95), u), mix((0, -.6, .36), (0, 0, .92), u), lerp(52, 60, u), lerp(.10, 0, u))
        elif f < SAD: j = hit; h_ = math.exp(-j * .45) * cos(j * 2.1); u = max(0, (f - 23) / 7); aim(f, (.15 * h_, -8.6 + 1.6 * u, .95 + .30 * h_), (-.05, 0, 1.0 + .22 * h_), 60, .14 * h_)
        elif f < 45: g = f - 30; aim(f, (-1.2 + g * .03, -6.1 + g * .05, .72), (-.54, -.6, .50), 66, -.09 + g * .004)
        else: u, zz = snap(f - 44, 3), snap(f - 51, 2); aim(f, mix((-.75, -5.4, .75), (.95, -5.9 + .9 * zz, .70), u), mix((-.54, -.6, .47), (.54, -.6, .56), u), lerp(67, 80, u), .07 * zz)
    elif f < COLD:
        u = (f - 60) / 11
        for j, c in enumerate(two): c.expr(say(f, "laugh", "smug")); c.pose(x=(-.54, .54)[j], y=-.6, lean=.05 * (1 if f % 2 else -1), squash=1 - .014 * (f - 60), crown=a * FL[j], crown_lift=.04, **DOWN)
        aim(f, (0, lerp(-9.6, -3.6, u), lerp(.9, .62, u)), (0, -.6, .64), lerp(84, 33, u), .05 * (1 if f % 2 else -1) * u)
    # ------------------------------------------------ nobody saw anything
    elif f < DROP:
        g = f - COLD; on = (f >= BEEP, f >= SHK, f >= CLNK); hits = [since(f, Q) for Q in (KEYS + [132, 138] + RUN, TONG + [120, 126, 132, 138] + RUN, BELL + [144, 150])]; wide = f < 96 or f >= ALL_
        G.mills[0].at(0, .95); G.mills[0].run(max(0, f - BEEP) * .10)
        for i, c in enumerate((yam, boil, broc)):
            h_ = min(hits[i], 5) if on[i] else 5; q = [.84, 1.08, 1.04, 1, 1, 1][h_]; x, y, z = ((0, 1.0, .17), (-1.16, 1.22, .43), (1.16, 1.22, .43))[i]; free = f >= ALL_ + 4
            c.expr("laugh" if free else "smug" if on[i] else "side" if f < SHK else "blank")
            hd = {0: ((-1.4, -.4, .1 + .9 * (h_ < 2)), (1.4, -.4, .1 + .9 * (h_ < 2))), 1: ((-1.45, -.3, .1), (1.3, -1.1, .55 + .30 * (h_ < 2))), 2: ((-1.3, -1.0, .55), (1.3, -1.0, .55)) if h_ > 1 else ((-.55, -1.3, .55), (.55, -1.3, .55))}[i]
            c.pose(x=x, y=y, z=z + (.12 * (h_ in (1, 2)) if i == 0 else 0), squash=q, lean=(.06 if h_ < 3 else -.02) * on[i] * (1, -1, 1)[i], hands=hd)
        shaker.location = [i + j for i, j in zip(boil.hands[1].location, (.02, -.12, -.12))]; shaker.rotation_euler = (0, .35 * (1 if hits[1] == 0 else -.6 if hits[1] == 1 else 0) * on[1], 0); shaker.scale = (1.1, 1.1, .86) if hits[1] == 0 and on[1] else (1, 1, 1); hold(2, broc, (0, -.05, 0))
        G.mills[0].head.location.z = 1.30 + (.10 if hits[0] == 0 and on[0] else 0); G.mills[0].head.rotation_euler = (0, .10 * (hits[0] < 2) * on[0] * (1 if (f // 3) % 2 else -1), 0)
        if wide:
            fn = move_twist if f < 84 or f >= ALL_ else move_point
            for j, c in enumerate(two): c.expr("smug" if f < 86 or f >= ALL_ else ("side" if (g // 3) % 4 == 3 else "smug")); c.pose(x=(-.60, .60)[j], y=-.6, crown=a * FL[j], crown_lift=.03, **fn(g % 24, FL[j]))
        if f < 96: u = (f - 76) / 18; pep.expr("side"); pep.pose(x=lerp(1.30, 4.6, u), y=.15, scale=1.15, yaw=(1.2 if u > 0 else 0), hop=.05 * (f % 4 < 2) * (u > 0), squash=1 - .04 * (f % 4 < 2), arm=.45, **DOWN); aim(f, (0, -10.2, 1.15), (0, 0, 1.05), 64, 0, 0)
        elif f < SHK: aim(f, (0, -5.4 + g * .01, 1.20), (0, 1.1, .92), 37, 0, 0)
        elif f < ALL_: i = (f - SHK) // 12; j = (f - SHK) % 12; u = snap(j, 3); x, z = ((-1.02, .92), (0, 1.02), (1.10, .95))[i]; aim(f, (x * .92, lerp(-4.0, (-2.6, -3.7, -2.7)[i], u) + .12 * (j > 2 and k == 0), z + .05), (x, 1.1, z), (45, 48, 45)[i], (.06, -.05, .06)[i] * u)
        else: u = (f - ALL_) / 11; aim(f, (0, lerp(-10.2, -7.2, u), 1.15), (0, 0, lerp(1.05, .85, u)), 62, .06 * sq * u)
    # ------------------------------------------------ the trainer is in the toilet
    elif f < HALT:
        d = f - DROP; bar = d // 24
        if bar == 0:
            leads(f, r, move_point, ("smug", "laugh"), turn=True, trade=True); crew_dance(f, 1, [(0, 1.0, .17), (-1.16, 1.22, .43), (1.16, 1.22, .43)]); shaker.location = (-1.0, .75, .45 + HOP6[k]); u = snap(r, 4)
            aim(f, (0, lerp(-4.0, -9.9, u) + pu, lerp(.62, 1.05, u)), (0, 0, lerp(.60, 1.0, u)), lerp(33, 64, u), .035 * sq)
        elif bar == 1:
            leads(f, r, move_twist, ("laugh", "smug")); crew_dance(f, 1, VEE); G.mills[0].at(FARX, 0); hold(2, broc)
            u = max(0, (r - 16) / 7); aim(f, (lerp(-1.6, 1.6, r / 23), -6.8 + pu * .5, .28 + .5 * sin(pi * max(0, min(1, u)))), (0, 0, 1.0), 48, .06 * sq + 2 * pi * u * u * (3 - 2 * u))
        elif bar == 2:
            q, u = r // 6, snap(k + 1, 3); G.mills[0].at(FARX, 0)
            if q == 0: leads(f, r, move_point, ("smug", "tongue")); aim(f, (-1.4, lerp(-7.8, -5.4, u), .85), (-.6, -.6, .62), 72, .10 * u)
            elif q == 1: G.balls[0].location.x = FARX; aim(f, (-2.3, lerp(-4.2, -2.6, u), .85), (-2.52, 1.5, .72), 58, -.08 * u)                                  # the weights are working out
            elif q == 2: G.scale.location = (0, .9, 0); boil.expr("proud"); h_ = [.70, .92, 1.10, 1.12, 1.0, .85][k]; boil.pose(x=0, y=.9, z=.14 + HOP6[k] * .7, squash=h_, **UP); aim(f, (0, lerp(-5.6, -4.2, u), 1.2), (0, .9, 1.02), 58, .05 * u)      # no change
            else: aim(f, (.60, lerp(-3.4, -1.9, u), 1.25), (.60, 1.86, 1.16), 50, .10 * sq)                                         # remember this one
        elif bar == 3:
            leads(f, r, wiggle, ("smug",), xs=(-.55, .55), y=-.5); G.mills[0].at(FARX, 0)
            for i, c in enumerate(crew): w = 2 * pi * i / 3 + r * .10; c.expr("laugh"); c.pose(x=1.35 * sin(w), y=-.5 + 1.35 * cos(w), hop=HOP6[k], squash=[.80, .93, 1.06, 1.10, 1.03, .92][k], crown=f * .9, **UP)
            for i, q in enumerate(G.balls): w = 2 * pi * i / 3 + 1.0 + r * .10; q.location.x, q.location.y = 1.55 * sin(w), -.5 + 1.55 * cos(w)
            aim(f, (.9 * sin(r / 24 * 2 * pi), -5.8, 7.6 - pu), (0, -.2, .45), 58, lerp(-.5, .5, r / 23) + .05 * sq)
        elif f < FLOOR:                                                      # wrong way round on the treadmills: next stop, your face
            v = max(0, f - MILL) * .16
            for i, x in enumerate((-1.08, 0, 1.08)): G.mills[i].at(x, .35); G.mills[i].run(v + .3 * i)
            cast = (tori, yam, rella)
            for i, c in enumerate(cast):
                x = (-1.08, 0, 1.08)[i]; g = f - MILL - (3, 7, 0)[i]; run = f < SIDE; q = move_jump(r, (1, 1, -1)[i]); q["twist"] = 0; q["hop"] *= .5
                if run: y = lerp(.75, -.10, (f - MILL) / 23); z = .17
                else: j = f - SIDE - (0, 3, 5)[i]; y = -.10 - .16 * max(0, f - SIDE); z = .17
                if not run and j >= 0: y -= .30 * j; z = max(0, .17 + .34 * j - .072 * j * j); q.update(hop=0, pitch=.22 * min(j, 6), squash=1.0 if z > 0 else .7, **UP)
                c.expr(("laugh", "tongue", "laugh")[i] if run else "wince" if (f + i) % 4 < 2 else "blank"); c.pose(x=x, y=y, z=z, crown=a, crown_lift=.06, scale=.9, **q)
            if f < SIDE: aim(f, (.5 * sq * .4, -9.4 + pu, 1.35), (0, .2, 1.02), 58, .05 * sq)
            else: aim(f, (.9, -4.9, .55), (0, -.6, .62), 34, -.10 + .04 * sq)
        else:
            leads(f, f - FLOOR, move_jump, ("proud", "laugh"), xs=(-.62, .62), y=-1.4); crew_dance(f, 1, VEE, scale=1.05); G.mills[0].at(FARX, 0); u = (f - FLOOR) / 18; w = lerp(.50, -.40, u * u * (3 - 2 * u)); aim(f, (9.4 * sin(w), -.4 - 9.4 * cos(w) + pu, lerp(3.0, 1.9, u)), (0, -.5, .95), 64, .05 * sq)
    # ------------------------------------------------ he is back
    elif f < AGAIN:
        g = f - HALT; G.mills[0].at(0, .95); G.mills[0].run(0)
        if f < FAKE:
            for j, c in enumerate(two): c.expr("blank"); q = move_jump(3, FL[j]); q["twist"] = 0; q["hop"] = .05; q["squash"] = 1.0; c.pose(x=(-.98, .30)[j], y=-.2, scale=.95, **q)
            for i, c in enumerate(crew): c.expr("blank"); c.pose(x=(-.35, -1.3, 1.35)[i], y=(.95, 1.22, 1.22)[i], z=(.17, .43, .43)[i], lean=.14 * (-1) ** i, hands=((-1.45, -.3, 1.1), (1.45, -.3, .1)))
            G.mills[0].at(-.35, .95); pep.expr("side"); pep.pose(x=.42, y=-2.9, yaw=pi - .22, scale=1.0, squash={0: .9, 1: 1.05}.get(g % 6, 1) if 3 <= g < 12 else 1.0, arm=.55, hands=((-1.5, -.2, .2), (1.5, -.2, .2))); aim(f, (-.55, -8.8 + .02 * g, 1.75), (.05, 0, .98), 56, .02, .3)
        elif f < PEC:                                                        # everyone was exercising. ask anyone
            e_ = [0, .5, 1, 1, .5, 0, 0][f - FAKE]
            for j, c in enumerate(two): c.expr("side" if f % 4 < 2 and j else "blank"); c.pose(x=(-.60, .60)[j], y=-.5, squash=1 - .22 * e_, hands=((-1.3, -.5, .5 + .7 * e_), (1.3, -.5, .5 + .7 * e_))); hold(j, c)
            for i, c in enumerate(crew): c.expr("side"); e2 = 1 - e_; c.pose(x=(0, -1.16, 1.16)[i], y=(1.0, 1.22, 1.22)[i], z=(.17, .43, .43)[i], squash=1 - .18 * e2, hop=.05 * e2 * (i == 0), hands=((-1.4, -.4, .2 + e2), (1.4, -.4, .2 + e2)))
            hold(2, broc); shaker.location = (-1.0, .75, .55); aim(f, (0, -9.6 + .05 * (f - FAKE), 1.1), (0, 0, 1.0), 64, 0, 0)
        else:
            T_ = [330, 336, 339, 342, 345]; h_ = since(f, T_); i = sum(q <= f for q in T_); v = [1, .8, .25, 0, 0, 0][min(h_, 5)]; g = f - PEC
            for j, c in enumerate(two): c.expr("side"); c.pose(x=(-1.12, 1.12)[j], y=-.2, squash=.9, scale=.95, **UP); hold(j, c)
            pep.expr("blank" if f < 339 else "side" if f < 343 else "smug"); pep.pose(x=0, y=-1.5, scale=1.15, squash=1 - .05 * (h_ == 0) * (f >= 339), lean=.05 * (1 if i % 2 else -1) * (f >= 339), flex=(.5, .5), pecs=(1.5 * v * (i % 2), 1.5 * v * (1 - i % 2)), arm=.50, hands=((-1.6, -.3, .1), (1.6, -.3, .1)))
            if f < 339: aim(f, (.25, -5.0 + .05 * g, .40), (0, -2.0, .47), 66, -.04, 0)                                          # they move on their own
            else: u = (f - 339) / 8; aim(f, (0, lerp(-6.8, -4.6, u * u), lerp(.95, .72, u)), (0, -1.5, .66), lerp(56, 40, u), .05 * (1 if f % 2 else -1) * u, 0)
    # ------------------------------------------------ free at last
    elif f < DEAD:
        q = (f - AGAIN) // 24; r = (f - AGAIN) % 24; crew_dance(f, 1, [(-1.45, .55), (0, 1.15), (1.45, .55)], scale=1.05); G.mills[0].at(FARX, 0); m = dict((move_jump, move_twist, move_jump, move_point)[q](r, 1)); m["hop"] = m.get("hop", 0) * .7 + .4 * HOP6[k]; m.pop("hands")
        pp = (1.3 if k < 3 else 0, 0 if k < 3 else 1.3); fx = ((1, .1) if (f // 6) % 2 else (.1, 1)); pep.expr(("laugh", "tongue", "proud")[(f // 6) % 3])
        if q == 0:
            m["twist"] = 0; pep.pose(x=0, y=-.9, scale=1.18, flex=(1, 1), pecs=pp, crown=a, crown_lift=.05, **m, **ARM); G.bar2.at((0, -.95, 1.86 + 1.1 * m["hop"] + .5 * (m["squash"] - 1)), .08 * sq); leads(f, r, move_point, ("laugh", "tongue"), xs=(-.92, .92), y=-2.0, scale=.9, turn=True)
            u = snap(r, 5); aim(f, (0, lerp(-3.6, -10.2, u) + pu, lerp(.7, 1.0, u)), (0, -1.0, lerp(.72, 1.16, u)), lerp(34, 60, u), .06 * sq * u)
        elif q == 1:
            for i, o in enumerate(DB): w = 2 * pi * i / 6 + r * .30; o.location = (.95 * sin(w), -1.1, 1.95 + .55 * cos(w)); o.rotation_euler = (0, w * 2, 0)                                      # juggling. he can do that
            up = (f // 6) % 2; pep.pose(x=0, y=-1.0, scale=1.18, flex=fx, pecs=pp, arm=.72, crown=a, **m, hands=((-1.5, -.3, 1.3 if up else .8), (1.5, -.3, .8 if up else 1.3))); leads(f, r, move_twist, ("smug", "laugh"), xs=(-.98, .98), y=-1.9, scale=.9)
            w = 2 * pi * r / 24; aim(f, (3.4 * sin(w), -9.0 + pu * 1.5, 1.6 + .9 * cos(w)), (0, -.9, .85), 54, .16 * sin(w))
        elif q == 2:                                                         # and now with fresh fruit instead of plates
            for i in range(4): G.bar2.add(i, False)
            tl = .16 * sq * [.3, .7, 1, 1, .8, .4][k]; m["twist"] = 0; m["lean"] = 0; pep.pose(x=0, y=-.7, scale=1.18, flex=(1.2, 1.2), pecs=pp, **m, **ARM); z = 1.88 + 1.1 * m["hop"] + .5 * (m["squash"] - 1); G.bar2.at((0, -.75, z), tl)
            for j, c in enumerate(two): x = (-1.02, 1.02)[j]; c.expr(("laugh", "tongue")[(f // 6 + j) % 2]); c.pose(x=x * cos(tl), y=-.80, z=z - x * sin(tl) - .48, scale=.92, lean=tl * 2, squash=[.86, .95, 1.06, 1.08, 1.0, .92][k], crown=a * FL[j], crown_lift=.06, feet=((-.05, -.1 * (k < 3), .10 * (k < 3), 0), (.05, -.1 * (k > 2), .10 * (k > 2), 0)), **UP)
            u = snap(r, 5); aim(f, (.5 * sq * .5, lerp(-7.0, -9.8, u) + pu, .55), (0, -.7, 1.30), 56, .05 * sq)
        else:
            pep.pose(x=0, y=-.9, scale=1.18, flex=fx, pecs=pp, arm=.72, crown=a, twist=2 * pi * snap(r - 17, 6) if r >= 18 else m.pop("twist", 0) if "twist" in m else 0, hands=((-1.5, -.3, 1.3), (1.5, -.3, 1.3)), **{i: j for i, j in m.items() if i != "twist"}); leads(f, r, move_jump, ("laugh", "proud"), xs=(-.92, .92), y=-2.1, scale=.9)
            aim(f, (1.0 * sq, -10.4 + pu * 2.4 - .05 * r, 1.9 + [0, .1, .3, .35, .2, .05][k]), (.15 * sq, -.8, .95), 60, .13 * sq)
    # ------------------------------------------------ the last one. honestly
    elif f < THI:
        g = f - DEAD; br = .03 * sin(f * .9)
        for j, c in enumerate(two): c.expr("sorry" if f < RISE + 4 else "side"); c.pose(x=(-.60, .60)[j], y=-.9, squash={0: .45, 1: .62}.get(g, .54 + br), hands=((-1.6, -.4, .05), (1.6, -.4, .05)))
        for i, c in enumerate(crew): c.expr("sorry"); c.pose(x=(0, -1.35, 1.35)[i], y=(.7, .3, .3)[i], squash={0: .5, 1: .66}.get(g, .58 - br), lean=.12 * (i - 1), **DOWN)
        G.mills[0].at(FARX, 0); G.bar.at((-.60, -.92, .13 + tori.H * .54 + .10 + br * .8 + {0: .10}.get(g, 0)), .06 * math.exp(-g * .3) * cos(g * 1.7))
        if f < RISE: aim(f, (.2, -9.2 + g * .04, 1.5), (0, -.3, .72), 62, .10 * math.exp(-g * .4), .3)
        else: u = snap(f - RISE, 9); pep.expr("side" if f < RISE + 7 else "smug"); pep.pose(x=.05, y=.35, z=lerp(-1.25, .62, u), scale=1.30, arm=.6, flex=(.4, .4), **DOWN); aim(f, (0, -9.0 + .05 * g, 1.2), (0, -.2, 1.0), 60, 0, 0)
    else:                                                                    # one more. the last one that fits indoors
        r = f - THI; crew_dance(f, 1, [(-1.45, .55), (0, 1.35), (1.45, .55)], scale=1.08); G.mills[0].at(FARX, 0); m = dict(move_jump(r, 1)); m.pop("hands"); m["twist"] = 0; m["hop"] *= 1.1
        pep.expr("laugh" if (f // 3) % 2 else "tongue"); pep.pose(x=0, y=-.8, scale=1.18, flex=(1.2, 1.2), pecs=(1.4 * (f % 3 == 0), 1.4 * (f % 3 == 1)), crown=a, **m, **ARM)
        z = 1.86 + 1.1 * m["hop"] + .5 * (m["squash"] - 1); G.bar2.at((0, -.85, z), .10 * sq); leads(f, r, move_jump, ("laugh", "tongue"), xs=(-.95, .95), y=-2.0, scale=.92, big=1.3)
        u = snap(r, 4); aim(f, (lerp(-.8, .8, r / 11), lerp(-4.6, -10.6, u) + pu, 1.0), (0, -.8, lerp(.9, 1.22, u)), lerp(40, 58, u), .10 * sq)
    sweat.place(splash(f) if f < COLD or f >= DROP else [], f)


if TRACK:
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    J = {i: {} for i in range(len(SAYS))}
    for f in range(END):
        L = [(i, q) for i, q in enumerate(SAYS) if q[0] <= f < q[1]]
        if not L: continue
        pose(f); bpy.context.view_layer.update()
        for i, (_, _, t, who, up) in L: v = world_to_camera_view(s, cam, bpy.data.objects[who].matrix_world.translation + Vector((0, 0, up))); J[i][f] = (round(v.x * W, 2), round((1 - v.y) * H, 2), int(who.startswith("pep_pq")))      # 1: hang the bubble underneath
    json.dump(J, open(sys.argv[2], "w")); bad = [(SAYS[i][2], {k: q for k, q in v.items() if not -20 < q[0] < W + 20 or not 40 < q[1] < H}) for i, v in J.items()]; print("off screen:", [(t, len(b), list(b.items())[:1]) for t, b in bad if b]); sys.exit()
show.Tween(s, out, SHOTS, sys.argv[4] if len(sys.argv) > 4 else "").run(parse(spec), pose)
