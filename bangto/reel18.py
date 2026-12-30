"""EP18, rock paper scissors. "가위바위보~!!" and a tomato has no fingers, so it is always rock. 90 to look at, 180 to listen to (P=10), 21 s. Drum and bass, and the third bum dance: writing with it.
First verse: one letter, very seriously. Second: an exam, both at once. Third: the buildings laugh across the whole sky, in their own handwriting."""
import studio
from studio import *
P, END = 10, 310
LOSE, SAD, WORD, BUILD, DROP, V2, OUT, READ, WIN = 21, 38, 60, 71, 80, 120, 170, 230, 270
SHOTS = {0, LOSE, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, LOSE, "너도 내!!", 132, WH), (0, LOSE, "가위바위보~!!", 176, WH), (LOSE, SAD, "(주먹밖에 못 냄)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 3, "춤을 춰!!!", 124, Y), (DROP + 4, V2 - 2, "(엉덩이로 이름 쓰기)", 124, Y), (V2 + 1, V2 + 30, "(뭐라고 썼게)", 124, Y), (OUT + 1, OUT + 26, "(건물도 벌칙)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "보 낸 사람", 170, Y)]
SAYS = [(LOSE + 5, SAD, "손가락이 없네 ㅋㅋ", "h_paper", 1.9), (DROP + 8, V2 - 2, "글씨 개못써 ㅋㅋ", "rella_mesh", 1.4), (V2 + 8, V2 + 30, "맞춤법 봐라 ㅋㅋ", "h_rock", 1.55), (V2 + 33, OUT - 1, "0점", "h_scissors", 1.9), (OUT + 28, OUT + 48, "나도 쓸래", "hcu", 4.4), (READ + 6, READ + 28, "명필이네 ㅋㅋ", "st_moon", 2.8), (WIN + 12, END, "너였냐 ㅋㅋ", "h_paper", 2.1)]
CUT = dict(hook=(213, 231, "벌칙", "엉덩이로 이름 쓰기"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """The record. It only goes one way."""
    from PIL import ImageFont
    n = 0 if f < LOSE else 1 if f < DROP else 2 + int((f - DROP) // P) * 7 if f < OUT else 100 + int((f - OUT) // P) * 90 if f < WIN else 999; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(50, 20, 130)); d.fontmode = "1"
    d.text((64, 276), "전적", fill=(255, 255, 255), **k); d.text((64 + d.textlength("전적", font=ft) + 32, 276), f"0승 {n}패", fill=(255, 226, 70) if n else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={14: 4, LOSE: 6, LOSE + 1: 3, DROP: 5, DROP + 1: 3, V2: 5, V2 + 40: 5, OUT: 5, READ: 8, READ + 1: 5, READ + 2: 3, WIN: 4}, flash={LOSE: .25, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, READ: .5, WIN: .3})
RA, RB = ((-.5, -1.3, 1.5), (1.2, -.7, .4)), ((-1.2, -.7, .4), (.5, -1.3, 1.5)); CA, CB = ((-1.3, -.5, 1.7), (1.3, -.5, 1.7)), ((-1.4, -.6, 1.0), (1.4, -.6, 1.0))
JAN = [RA, RB, CA, CB]
OUTS = ((-1.6, -.2, .75), (1.6, -.2, .75)); WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RG, EXM, HD, PT, PB, PO, PK, ST, RR, BM, HALO, EX, QX, bum
    import janken, town, cast, feast, bum; from street import EX; from outfit import cloth
    QX = janken.QX; B = K.beat; C = cast.Cast(K, P, JAN, DROP); RG, EXM = janken.Ring(K.font), janken.Exam(K.font); HD = {k: janken.Hand("h_" + k, k, c) for k, c in (("rock", (255, 150, 70)), ("scissors", (90, 200, 255)), ("paper", (255, 214, 90)))}
    PT, PB, PO = janken.Pen("pt", "토", (255, 240, 90), .085), janken.Pen("pb", "바", (255, 240, 90), .075), janken.Pen("po", "보", (120, 255, 220), .075); PK = [janken.Pen(f"pk{i}", "ㅋ", c, .30) for i, c in enumerate(((255, 236, 90), (255, 130, 190), (130, 255, 220)))]
    t, r = K.two; BM = [bum.Bum(t, cloth("bma", (255, 206, 84), (112, 70, 236), 16, 6)), bum.Bum(r, cloth("bmb", (255, 130, 170), (255, 255, 255), 16, 6), 1.08)]
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.65, (112, 70, 236), (196, 244, 70)); RR = [bum.Rear(h, cloth(h.n + "_rm", c)) for h, c in ((ST.chick, (255, 120, 90)), (ST.com, (255, 206, 84)), (ST.cu, (255, 140, 190)))]
    for h in (ST.com, ST.chick, ST.cu):
        for o in (h.o, *h.o.children_recursive): o["far"] = 9.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 9.0
    sky(K.bpy.data.objects["st_sky"], [(0, (40, 20, 120)), (.5, (92, 50, 200)), (.8, (190, 90, 230)), (1, (255, 160, 200))], 14, (170, 120, 250), 31)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); [b.wag() for b in BM]; [h.at(70, 0, -30, 0, B, 0) for h in HD.values()]; [p.off() for p in (PT, PB, PO, *PK)]
    RG.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((.8, .6, 1), (.85, 1, .4))] * 3, pu=pu); one(f, pu)
    elif f < OUT: exam(f, pu)
    else: skywrite(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1)
    if f < LOSE:                                                         # ga. wi. ba. wi. bo
        g = f; u = (g % 5) / 5 if g < 15 else 1; up = sin(pi * u) if g < 15 else 0; th = over(g - 14, 5) if g >= 14 else 0
        for i, (c, d) in enumerate(((t, -1), (r, 1))): C.put(c, d * .78, "laugh" if g % 4 < 2 else "proud", z=.12 * up, yaw=-d * .35, squash=1 + .10 * up - .10 * th * (g < 17), lean=-d * .12 * th, hands=(((-1.1, -.6, .3), (.2, -1.45, .5 + 1.3 * up)) if d < 0 else ((-.2, -1.45, .5 + 1.3 * up), (1.1, -.6, .3))))
        HD["paper"].at(0, 1.3, .15 * up, 0, B, 0, 1.25); HD["scissors"].at(-1.6, 1.7, .15 * up, 0, B, 0, 1.0); HD["rock"].at(1.6, 1.7, .15 * up, 0, B, 0, 1.0); A(f, (0, lerp(-7.6, -6.3, ease(g / 21)), 1.7), (0, 0, 1.40), 42, .03)
    elif f < SAD:                                                        # fist. fist. and somebody with fingers
        g = f - LOSE; u = over(g + 1, 5); HD["paper"].at(0, lerp(1.3, .2, u), .3, g, B, .5, 1.35); [C.put(c, x, "blank" if g < 9 else e, y=-1.25, scale=.98, yaw=0, hands=h) for c, x, e, h in ((t, -.84, "blank", ((-1.2, -.7, .3), (.1, -1.5, .7))), (r, .88, "side", ((-.1, -1.5, .7), (1.2, -.7, .3))))]; A(f, (0, lerp(-6.8, -6.0, g / 17), 1.6), (0, 0, 1.32), 41, 0)
    elif f < WORD: HD["paper"].at(1.0, 1.6, 0, 0, B, 0, 1.0); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 12)


def nib(c, b, i, f, x, y, z, k, v, e=("laugh", "tongue")):
    """Put the bum exactly there. v: which way it is going, so that the rest of it can lag."""
    s = sin(2 * pi * f / (P / 2)); c.expr(e if isinstance(e, str) else e[(B.n(f) // 2 + i) % 2]); c.pose(x=x, y=y, z=z - .30 * k, yaw=pi, scale=k, squash=1 + .05 * s, lean=clamp(-v[0] * .10, -.5, .5), pitch=.12 + clamp(v[1] * .10, -.35, .35), twist=.10 * s, hands=OUTS, feet=((-.05, .1, -.02, 0), (.05, .1, -.02, 0)), crown=f * .4, crown_lift=.05); b.wag(.5 * s, -.5 * s, clamp(v[0] * .5, -1, 1), .4)


def go(pen, u, du, *a):
    p = pen.at(max(0, min(1, u - du)), *a); q = pen.at(max(0, min(1, u)), *a); return q, ((q[0] - p[0]) * 6, (q[1] - p[1]) * 6)


def one(f, pu):
    """토. Every stroke matters."""
    t, r = K.two; s = B.sway(f, 2); g = f - DROP; u = clamp((g + 1) / 36); q, v = go(PT, u, 1 / 36, -1.22, -1.62, .62, 2.05, 2.15); nib(t, BM[0], 0, f, q[0], -.72, q[1], 1.05, v) if u < 1 else bum.rump(C, t, BM[0], f, -.55, .2, 0, 1.05, "roll", 0)
    C.act(r, f, 1.15, -1.9, 0, 1, .82, i=1, yaw=-.35 if g % 20 < 10 else .1, e=("smug", "laugh")); HD["scissors"].at(-1.9, 1.6, 0, f, B, 1, 1.1); HD["rock"].at(1.75, 1.5, 0, f, B, 1, 1.1, ph=1); HD["paper"].at(0, 2.2, 0, f, B, 1, 1.35, ph=2); K.aim(f, (lerp(-.5, .5, ease(g / 40)), -8.2 + .8 * pu, 1.8), (0, 0, 1.78), 40, .025 * s)


def exam(f, pu):
    t, r = K.two; X = QX; s = B.sway(f, 2); g = f - V2; C.light(f, "party", (X, -1, .8), 1.35, [((.7, .5, 1), (.85, 1, .4))] * 3, pu=pu); EXM.pose(f, B); u = clamp((g + 1) / 42)
    for i, (pen, c, x) in enumerate(((PB, t, -1.60), (PO, r, .28))):
        q, v = go(pen, u, 1 / 42, X + x, -1.7, .60, 1.28, 1.70)
        if u < 1: nib(c, BM[i], i, f, q[0], -.85, q[1], .92, v)
        else: C.act(c, f, X + (-1.0, 1.0)[i], -.6, 0, 1, .95, i=i, hands=WOO, e="proud")
    [HD[k].at(X + x, 2.7, .72, f, B, 1, 1.2, ph=j) for j, (k, x) in enumerate((("scissors", -1.6), ("rock", 0), ("paper", 1.6)))]; K.aim(f, (X + lerp(.35, -.35, ease(g / 50)), -9.5 + .8 * pu, 2.0), (X, 0, 2.05), 40, .03 * s)


def skywrite(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f, 2); g = f - OUT; COL = [((.8, .6, 1), (.85, 1, .4)), ((1, .5, .8), (.5, .8, 1)), ((.7, .6, 1), (1, .9, .4))]; ST.moon.location = (EX + 4.2, 26, 23.5); ST.moon.rotation_euler = (0, .25 * s, 0); [q.location.__setitem__(2, 0 if i in (0, 1, 2, 8, 9, 10) else -20) for i, q in enumerate(ST.tree)]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
    if f >= WIN:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); [q.wag() for q in RR]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); HD["paper"].at(EX, y, lerp(-2.6, .1, u), f, B, 1, 1.42); [bum.rump(C, c, BM[i], f, EX + x, y - .6, 0, .9, "roll", i, turn=pi if (g // 10) % 2 == i else 0) for i, (c, x) in enumerate(((t, -1.22), (r, 1.22)))]
        HALO[0].location = (EX, y + 1.0, 1.45 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.8, 6.9, u) + pu, 1.55), (EX, y, 1.72), 36, .03 * s); return
    Hs = (ST.chick, ST.com, ST.cu); home = (-5.2, 0, 5.2); lift = over(f - READ + 1, 8) if f >= READ else 0
    for i, h in enumerate(Hs):
        u = clamp((g - 2 - 14 * i) / 28); x0 = EX - 6.95 + 4.95 * i; zz = 4.6 + 6.6 * lift + (.8 * B.hop(f + 2 * i, 1) if lift else 0); wob = (lambda a, b, i=i: (.16 * sin(f * .5 + 5 * b + i), .16 * sin(f * .4 + 4 * a))) if not lift else (lambda a, b, i=i: (.5 * s * (b - .5), .14 * s * (a - .5)))
        w = 0 < u < 1; q = v = None
        if u > 0: q, v = go(PK[i], u, 1 / 28, x0, -4.0, zz, 3.9, 5.2, wob)
        lg = 1.5
        if w: h.pose(q[0] - EX, -1.0, 1, 0, 1 + .06 * sin(f), clamp(-v[0] * .03, -.35, .35), pi, (.75 + .3 * s, .75 - .3 * s), 0, 1.0); h.o.location.z = q[1] - RR[i].base[0][2]; RR[i].wag(.5 * sin(f), -.5 * sin(f), clamp(v[0] * .1, -1, 1), .4)
        elif lift: k = i * 2; d = pi if (f - READ) < 20 else 0; bum.heave(h, RR[i], f, P, home[i], 0, 0, "roll", i, B.hop(f, 1.4), B.sq(f, .8), (.8 + .4 * s, .8 - .4 * s), lg, 1, twist=d)
        else: h.pose(home[i], .6, 1, B.hop(f + i, 1.8), B.sq(f, .8), .10 * s, 0, (.6 + .5 * s, .6 - .5 * s), 0, lg); RR[i].wag()
    for i, h in enumerate(ST.flats): h.pose((i - 2) * 4.6, 10.5 + i % 2, .8, B.hop(f + i, 1.4), B.sq(f, .8), .06 * s * (1 - 2 * (i % 2)), 0, (.9, .9), 0, 1.4)
    ST.hold(); [c.at((-5.6, 5.6)[i], -5.0, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); back = cos(o.rotation_euler[2]) < 0
    for i, (c, d) in enumerate(((t, -1), (r, 1))): p = M @ Vector(((-d if back else d) * .95, 0, ST.com.h + .10)); bum.rump(C, c, BM[i], f, p.x, p.y, p.z, 1.6, "roll", i, turn=pi if back else 0)
    C.light(f, "night", (EX, -3, 5), 3.0, COL, pu=pu); K.aim(f, (EX + lerp(-2.5, 2.5, ease(g / 100)), -27 + 2 * pu, 6.0), (EX, 0, lerp(8.2, 8.8, lift)), 33, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
