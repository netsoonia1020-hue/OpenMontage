"""EP11, new year. "올해는 진짜 달라진다~!!" Three resolutions, three days. 150 BPM (P=6), 548 poses = 36.5 s. Hardstyle with a temple bell in it, and the rocket dance: down, down, down, gone.
First verse: the resolutions dance, they have the time. Second: the first sunrise of the year, which overslept. Third: the buildings go off like fireworks."""
import studio
from studio import *
P, END = 6, 548
PLAN, D2, D3, LOOK_, CRY, SAD, WORD, BUILD, DROP, SOLO, V2, ZZ, RISE, OUT, SKY_, WIN, HOME = 27, 42, 55, 72, 88, 95, 118, 127, 140, 188, 236, 260, 284, 332, 386, 458, 512
SHOTS = {0, PLAN, D2, D3, LOOK_, CRY, WORD, BUILD, DROP, SOLO, V2, ZZ, RISE, OUT, SKY_, WIN, HOME, END}
SUBS = [(0, 26, "1월 1일 (새 사람임)", 88)]
CAPTIONS = [(0, PLAN, "올해는 진짜", 124, WH), (0, PLAN, "달라진다~!!", 168, WH), (PLAN + 1, D2, "(계획 완벽)", 104, Y), (D2 + 1, D3, "(1월 2일)", 104, WH), (D3 + 1, LOOK_, "(1월 3일)", 104, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD + 3, "춤을 춰!!!", 104, Y), (DROP + 1, DROP + 26, "(작심삼일 파티)", 104, Y), (V2 + 1, V2 + 24, "(해돋이 보러 옴)", 104, Y), (RISE + 1, RISE + 22, "(8시간 지각)", 104, Y), (OUT + 1, OUT + 24, "(건물 발사)", 104, Y), (WIN + 1, HOME, "오늘의 1등", 104, WH), (WIN + 10, HOME, "구정", 150, Y), (HOME + 1, END, "(362일 남음)", 104, WH)]
SAYS = [(PLAN + 2, D2, "우리만 믿어 ㅋㅋ", "plan1", 1.55), (D2 + 6, D3, "아 졸려 ㅋㅋ", "plan0", .9), (D3 + 7, LOOK_, "벌써 끝남? ㅋㅋ", "cal", .55), (DROP + 26, DROP + 46, "난 하루 버팀 ㅋㅋ", "plan0", 1.5), (SOLO + 2, SOLO + 22, "나 헬스 1년 끊음", "plan1", 1.5), (SOLO + 25, V2 - 1, "아임 파인 ㅋㅋ", "plan2", 1.5), (V2 + 26, ZZ + 1, "해 어디 감?", "leek", 1.5), (ZZ + 3, RISE, "5분만 ㅋㅋ", "sunr", 1.3), (RISE + 24, OUT - 2, "나도 작심삼일임", "sunr", 1.8), (OUT + 10, OUT + 28, "야 어디 가?", "hcom", 6.6), (SKY_ + 4, SKY_ + 24, "월세 안 내도 됨?", "hcom", 7.6), (SKY_ + 28, SKY_ + 48, "착륙 어떻게 함?", "hchk", 4.6), (SKY_ + 51, WIN - 1, "나 9층인데 ㅋㅋ", "hcu", 4.2), (WIN + 16, HOME - 4, "나 때 다시 해 ㅋㅋ", "pch", 1.55), (HOME + 8, END, "내년에 봐 ㅋㅋ", "plan1", .6)]
KIT = dict(looks=("suit", "gingham"), arm=.42)
CUT = dict(hook=(396, 414, "새해 다짐", "3일 컷 ㅋㅋ"), y=408, seg=[(0, 27), (55, 72), (95, 134), (144, 186), (192, 210), (240, 258), (288, 306), (336, 384), (390, 432), (462, 504)])
party = lambda f: DROP <= f < HOME
LOOK = dict(mood=lambda f: "cold" if D3 <= f < CRY or ZZ <= f < RISE else "sad" if CRY <= f < WORD else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if party(f) else "day", haze=lambda f: .30 if CRY <= f < WORD else .05,
            shake={PLAN + 1: 4, D2 + 5: 6, D3 + 4: 6, D3 + 6: 8, DROP: 5, DROP + 1: 3, V2: 6, RISE + 2: 7, OUT: 6, OUT + 24: 5, OUT + 30: 5, OUT + 36: 6, OUT + 42: 8, OUT + 43: 5, SKY_: 5, WIN: 4, HOME: 4}, flash={PLAN: .25, D2: .3, D3: .3, WORD: .3, DROP: .55, DROP + 1: .2, V2: .6, V2 + 1: .2, RISE: .5, OUT: .5, OUT + 42: .4, SKY_: .4, WIN: .3, HOME: .5})
# the rocket: three, two, one, gone. Then it rocks on the launch pad
D_, U_ = ((-.9, -1.0, .10), (.9, -1.0, .10)), ((-.30, -.5, 2.2), (.30, -.5, 2.2)); M_ = ((-1.1, -.9, .55), (1.1, -.9, .55)); L_, R_ = ((-1.5, -.4, 1.5), (.7, -1.0, .3)), ((-.7, -1.0, .3), (1.5, -.4, 1.5))
ROCK = [M_, D_, D_, U_, M_, D_, D_, U_, L_, R_, L_, R_, L_, R_, D_, U_]
BYE = ((-1.2, -.5, .35), (1.05, -.7, 1.75))


def build(K):
    global B, C, RM, PK, ST, EX, PCH, HALO, chief, staff, leek, egg, onion, peas, BU, FLM, MX, STARS
    import newyear, town, office, cast, reel10; from street import EX; import numpy as np; from metro import mk
    MX = newyear.MX; B = K.beat; C = cast.Cast(K, P, ROCK, DROP); chief = K.boss(); RM, PK, PCH = newyear.Room(K.font), newyear.Peak(K.font), newyear.Pouch(K.font)
    leek, egg, onion = office.Staff("leek", "leek", (255, 116, 92)), office.Staff("egg", "egg", (255, 202, 64)), office.Staff("onion2", "onion2", (72, 132, 240)); peas = [office.Staff("pea", f"pea{i}") for i in range(3)]; staff = [leek, egg, onion, *peas]
    for c in (*staff, chief): c.ARM = .36
    ST = town.Town(K.font); import feast; feast.road(); HALO = cast.halo(K, "halo", 1.62, (60, 110, 240), (255, 206, 70)); BU, FLM = newyear.fireworks(9), [newyear.Flame(i) for i in range(3)]
    for i, h in enumerate((ST.com, ST.chick, ST.cu, *ST.flats)):
        newyear.party_hat(h, i)
        for o in (h.o, *h.o.children_recursive): o["far"] = 4.0
    o = K.bpy.data.objects["st_sky"]; h = 200; t = np.linspace(0, 1, h); g = np.stack([np.interp(t, (0, .5, .82, .93, 1), c) for c in ((26, 48, 110, 236, 255), (22, 40, 60, 110, 170), (92, 150, 190, 150, 120))], 1)[:, None].repeat(400, 1); r = np.random.default_rng(4)
    for _ in range(420): y, x = r.integers(0, 170), r.integers(0, 400); g[y, x] = (255, 246, 200)
    o.data.materials.clear(); o.data.materials.append(mk("skyny", g, emit=True, haze=0))


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "side" if D3 <= f < CRY else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(DROP <= f < HOME); pu = B.pump(f) * a
    C.gone(chief, *staff); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); PCH.pose(70, 0, -30); [b.at(0, 0, 0, None) for b in BU]; [q.at(0, 0, -40, 0, f) for q in FLM]
    v1, v2, st = DROP <= f < V2, V2 <= f < OUT, OUT <= f < HOME; RM.pose(f, B, a * v1); RM.day(0 if f < D2 else 1 if f < D3 else 2)
    for i, m in enumerate(RM.plan): m.at((-1.15, 0, 1.15)[i], 1.25, 0, f, B, 0, 1.1)
    PK.pose(f, B, a * v2, 0)
    if f < DROP: story(f)
    elif v1: C.light(f, "party", pu=pu); room(f, pu)
    elif v2: C.light(f, "party" if not ZZ <= f < RISE else "cold", (MX, -1, 0), 1.15, [((1, .6, .3), (1, .4, .6))] * 3, pu=pu); peak(f, pu)
    elif st: outside(f, pu)
    else: home(f)


def story(f):
    t, r = K.two; A = K.aim; hop = lambda g, n=5: abs(sin(pi * g / n)); C.light(f, "day" if f < D2 else "cold" if f < CRY else "sad" if f < WORD else "day" if f < BUILD else "build", q=(f - BUILD) / 13)
    if f < PLAN:
        w = sin(f * 1.1); [C.put(c, x, "laugh" if (f + i) % 6 < 4 else "proud", y=-1.2, z=.30 * hop(f + 2 * i, 6), squash=1 + .10 * sin(f * 1.05 + i), lean=.08 * sin(f * .5 + i), hands=((-1.15, -.5, 1.7 + .2 * w), (1.15, -.5, 1.7 - .2 * w))) for i, (c, x) in enumerate(((t, -.62), (r, .66)))]
        A(f, (0, lerp(-7.6, -6.2, ease(f / 26)), 1.55), (0, .4, 1.62), 42, 0)
    elif f < D2:
        g = f - PLAN; C.gone(t, r); [m.at((-1.02, 0, 1.02)[i], .3, .12 * hop(g + i, 6), f, B, 0, 1.05, .05 * sin(g * .8 + i)) for i, m in enumerate(RM.plan)]; A(f, (0, lerp(-7.0, -6.3, g / 15), 1.40), (0, .3, 1.32), 42, 0)
    elif f < LOOK_:                                                      # one down on the second, all down on the third
        g = f - (D2 if f < D3 else D3); C.gone(t, r); fall = lambda s: 0 if g < s else min(1, ((g - s + 1) / 4) ** 2) if g < s + 3 else 1 + .07 * sin((g - s - 3) * 2.2) * math.exp(-.6 * (g - s - 3)) - .07
        U = (fall(2), 0, 0) if f < D3 else (.93, fall(1), fall(3))
        for i, u in enumerate(U): RM.drop(i, u, (-1.02, 0, 1.02)[i], .3, sin(g) if u == 0 else 0)
        if g < 8: RM.fly.location = (.35 * g, 2.0 - .22 * g, 2.45 + .5 * sin(g * .4) - .16 * g); RM.fly.rotation_euler = (.3 * g, .2 * g, .1 * g)
        else: RM.fly.location = (0, 0, -20)
        A(f, (0, -6.7 + .02 * g, 1.75), (0, .5, 1.62), 41, 0)
    elif f < CRY:
        g = f - LOOK_; [RM.drop(i, .93, (-1.15, 0, 1.15)[i], .5) for i in range(3)]; C.put(t, -.60, "blank" if g < 8 else "side", y=-1.2); C.put(r, .64, "blank" if g < 10 else "side", y=-1.2); A(f, (0, -5.4, 1.20), (0, -.6, .98), 42, 0)
    elif f < WORD: [RM.drop(i, .93, (-1.15, 0, 1.15)[i], .5) for i in range(3)]; C.cry(f, f - CRY)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, f - BUILD, 13, hands=D_)


def room(f, pu):
    t, r = K.two; s = B.sway(f)
    if f < SOLO:
        g = f - DROP; C.act(t, f, -.70, -1.1, 0, 1, 1.05, i=0); C.act(r, f, .72, -1.1, 0, 1, 1.05, i=1); [m.at((-1.18, 0, 1.18)[i], .35 - .25 * (i == 1), .55 * (i == 1), f, B, 1.3, 1.0, .08 * s) for i, m in enumerate(RM.plan)]; u = ease(g / 48); K.aim(f, (lerp(.9, -.9, u), lerp(-7.6, -6.4, over(g + 1, 10)) + pu, 1.55), (0, .2, 1.34), 40, .05 * s)
    else:
        g = f - SOLO; C.gone(t, r); w = B.n(g) % 8 < 4                    # the plans get their own chorus line, and they are good
        [m.at((-.98, 0, .98)[i], -.6 - .5 * (i == (1 if w else 2 * (B.n(g) % 2))), 0, f, B, 1.6, 1.05, 0, yaw=2 * pi * ease((g - 36 - 2 * i) / 8)) for i, m in enumerate(RM.plan)]; C.act(t, f, -.85, 1.1, .9, 1, .95, i=0); C.act(r, f, .85, 1.1, .9, 1, .95, i=1); K.aim(f, (.5 * s, -6.7 + pu, 1.35), (0, -.3, 1.36), 41, -.06 * s)


def peak(f, pu):
    t, r = K.two; s = B.sway(f); X = MX; crowd = ((leek, -1.30, .55, 1.05), (egg, 1.32, .5, 1.0), (onion, -.45, .95, .95), (peas[0], .50, .95, .85), (peas[1], 1.55, -.7, .8), (peas[2], -1.58, -.7, .8))
    if ZZ <= f < RISE:                                                   # the music stops too
        g = f - ZZ; PK.pose(f, B, 0, .52 * snap(g - 2, 5) - .36 * ease((g - 16) / 6)); K.smile.set_all("side" if g > 8 else "smile")
        [C.put(c, X + x, "blank" if g < 14 else "side", y=y, scale=k, hands=REST_) for c, x, y, k in ((t, -.62, -1.1, 1.0), (r, .64, -1.1, 1.0), *crowd)]; K.aim(f, (X, lerp(-6.6, -6.2, g / 24), 1.35), (X, .5, 1.72), 38, 0); return
    if f < ZZ: g = f - V2; PK.pose(f, B, 1, 0); u = ease(g / 24); K.aim(f, (X + lerp(1.2, 0, u), lerp(-7.6, -6.4, over(g + 1, 10)) + pu, lerp(1.9, 1.35, u)), (X, .5, 1.62), 38, .05 * s)
    else: g = f - RISE; PK.pose(f, B, 1, over(g + 1, 8)); u = ease(g / 48); K.aim(f, (X + lerp(-.7, .7, u), -6.8 + pu, 1.05), (X, .8, 2.0), 36, -.05 * s)
    C.act(t, f, X - .62, -1.1, 0, 1, 1.0, i=0); C.act(r, f, X + .64, -1.1, 0, 1, 1.0, i=1); [C.act(c, f, X + x, y, 0, 1, k, i=i + 2) for i, (c, x, y, k) in enumerate(crowd)]


REST_ = ((-1.25, -.7, .25), (1.25, -.7, .25))
# who goes when, and where they hang about afterwards: (pose after OUT, x, y, z)
FLY = lambda: [(ST.chick, 24, -3.9, 1.2, 17.6), (ST.cu, 30, 3.9, 1.2, 18.6), (ST.com, 42, 0, .4, 15.2)] + [(h, 12 + 2 * i, (i - 2) * 4.0, 8.2 + i % 2, (22.5, 25.5, 28.5, 24.8, 22.0)[i]) for i, h in enumerate(ST.flats)]


def outside(f, pu):
    t, r = K.two; g = f - OUT; s = B.sway(f); com = ST.com; NIGHT = [((1, .5, .3), (.4, .6, 1)), ((1, .85, .30), (1, .40, .7)), ((.35, 1, .85), (.7, .5, 1))]
    if f >= WIN:
        ST.dance(f, 1); ST.hold(); g = f - WIN; u = over(g + 1, 8); y = -8.4; C.light(f, "night", (EX, y, 0), 1.2, NIGHT, pu=pu); PCH.pose(EX, y, lerp(3.2, 0, min(1, (g / 5) ** 2)) + B.hop(f, 1.4), 1.15, .16 * s, B.sq(f, 1.2) if g != 5 else .7, s, s); [C.act(c, f, EX + x, y - .4, 0, 1, .88, i=i) for i, (c, x) in enumerate(((t, -1.16), (r, 1.16)))]
        HALO[0].location = (EX, y + 1.0, 1.35 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .95,) * 3; [b.at(EX + x, 5, z, (g - d) % 24 if g >= d else None, 3.0) for b, (x, z, d) in zip(BU, ((-4, 10, 2), (4, 11.5, 8), (0, 13, 14), (-5, 7.5, 18)))]; K.aim(f, (EX, y - lerp(5.4, 6.4, u) + pu, 1.35), (EX, y, 1.62), 36, .03 * s); return
    ST.dance(f, 1); ST.pole.location = (EX, 0, -40); [c.at(0, 0, -40) for c in ST.cars]; [q.location.__setitem__(2, -20) for q in ST.tree]; top = None
    for i, (h, t0, x, y, z) in enumerate(FLY()):
        d = g - t0; x0 = (0, -4.0, 4.0)[(ST.com, ST.chick, ST.cu).index(h)] if i < 3 else (i - 5) * 4.3; y0 = y if i < 3 else 9.5; leg = ST.LEG if h is com else 1.3; w = B.sway(f + 5 * i)
        if d < -8 or (d < 0 and i > 2): h.pose(x0, y0, 1, B.hop(f, 2.4), B.sq(f, 1), .12 * s, 0, (.55 + .45 * s, .55 - .45 * s), 0, leg)
        elif d < 0: q = (d + 8) / 8; h.pose(x0 + .08 * (1 if f % 2 else -1) * q, y0, 1, 0, 1 - .34 * q, 0, 0, (.1, .1), 0, leg * (1 - .4 * q))      # fuse
        else:                                                            # up, and then nobody has thought about the next part
            T_ = 14 if i < 3 else 12; v = d / T_; k = ease(.18 + .82 * v) if v < 1 else 1; k = (k - ease(.18)) / (1 - ease(.18)); zz = z * k + (0 if v < 1 else .45 * sin((d - T_) * pi / P / 2 + i)); fl = v < 1
            h.pose(lerp(x0, x, k), lerp(y0, y, k), 1, 0, 1.22 if fl and v < .7 else B.sq(f, .8), (.05 if fl else .20) * w, 0 if fl else .25 * B.sway(f, 8, i), (1.05, 1.05) if fl else (.62 + .42 * w, .62 - .42 * w), 0, leg, None, (f * .9 + i, 1, 0, .75, .35)); h.o.location.z += zz
        if i < 3 and d >= -2: FLM[(1, 2, 0)[i]].at(EX + h.o.location.x - EX, h.o.location.y, h.o.location.z - (.4 if h is com else .1), (1.5 if h is com else 1.0) * (1 if d < 15 else 0), f)
        if h is com: top = com.o
        if i >= 3: BU[i - 3].at(EX + x, y + 2, z + 2, d - 12 if d < 30 else None, 3.4)
    ST.hold(); from mathutils import Matrix, Vector
    M4 = Matrix.LocRotScale(top.location, top.rotation_euler, top.scale)
    for i, (c, x) in enumerate(((t, -1.20), (r, 1.20))): v = M4 @ Vector((x, -.65, com.h + .12)); C.act(c, f, v.x, v.y, v.z, 1, 1.55, i=i, e=("laugh", "tongue") if not 34 <= g < 42 else "blank")
    if f < SKY_:                                                         # on the ground, and then all the way up behind them
        cz = lerp(3.4, 17.8, ease((g - 40) / 12)); u = over(g + 1, 10); C.light(f, "night", (EX, -1, cz - 1), 2.4, NIGHT, pu=pu); K.aim(f, (EX + 1.6 * sin(g * .05), -20.5 - 1.2 * (1 - u) + pu, cz - 1.6), (EX, 0, cz + 1.6), 32, .03 * s)
    else:
        g2 = f - SKY_; w = lerp(-.42, .42, ease(g2 / 72)); C.light(f, "night", (EX, -1, 18), 2.4, NIGHT, pu=pu)
        for i, b in enumerate(BU): c_ = 18; q = g2 + 2 * i; n = q // c_; b.at(EX + (-5.2, 4.6, 0, -3, 5.6, -6, 2.4, 6.4, -1)[(i + n) % 9], 7 + (i % 3), (24.5, 13.6, 27, 12.6, 20.5, 18.5, 26, 23, 14.5)[(i * 2 + n) % 9], q % c_, 4.6)
        K.aim(f, (EX + 20 * sin(w), -20 * cos(w) + pu, 13.6 + 1.2 * sin(g2 * .06)), (EX, 1, 19.6), 31, .05 * s)


def home(f):
    t, r = K.two; g = f - HOME; C.light(f, "day"); K.smile.set_all("smile"); [RM.drop(i, .93, (-1.15, 0, 1.15)[i], .5) for i in range(3)]; RM.day(2); m = RM.plan[1].o
    if g >= 6: m.rotation_euler = (-pi / 2 * (.93 - .16 * snap(g - 6, 4)), 0, 0)
    C.put(t, -.60, "sorry" if g < 6 else "blank", y=-1.2, scale=1.05, squash=.92 + .02 * sin(g * .5)); C.put(r, .64, "blank" if g < 20 else "side", y=-1.2, scale=1.05, squash=.92 + .02 * sin(g * .5 + 1)); K.aim(f, (0, lerp(-6.4, -6.0, g / 36), 1.55), (0, -.2, 1.40), 42, 0)


if __name__ == "__main__": main(sys.modules["__main__"])
