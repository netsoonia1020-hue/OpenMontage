"""EP17, the cat. "츄르 사 왔다아~!!" 30,000 won. It smells it, it looks away, and it gets into the box it came in. 112 BPM (P=8), 24 s. Electro swing.
The reason gets four shots this time: we hope, it says no, it moves into the box, nobody says anything. First verse: everybody kneads. Second: cats are liquid, and it turns out tomatoes are too. Third: the buildings see a box."""
import studio
from studio import *
P, END = 8, 344
NO, BOX, HMM, SAD, WORD, BUILD, DROP, V2, CUP, OUT, FULL, MN, WIN = 24, 44, 64, 78, 100, 111, 120, 168, 194, 216, 264, 272, 304
SHOTS = {0, NO, BOX, HMM, SAD, WORD, BUILD, DROP, V2, CUP, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, NO, "고양이", 132, WH), (0, NO, "츄르 사 왔다~!!", 176, WH), (NO, BOX, "(냄새만 맡음)", 124, Y), (BOX, HMM, "(상자가 더 좋음)", 124, Y), (HMM, SAD, "(츄르 3만 원어치임)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, V2 - 8, "(고양이 안마 중)", 124, Y), (V2 + 1, CUP - 1, "(고양이는 액체임)", 124, Y), (CUP + 2, OUT - 1, "(우린 그냥 주스)", 124, Y), (OUT + 1, OUT + 30, "(건물도 상자 못 참음)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "상자", 170, Y)]
SAYS = [(4, NO - 1, "나 3만 원임 ㅋㅋ", "chu", 2.3), (NO + 11, BOX, "안 먹음", "cat0_h", 1.0), (BOX + 6, HMM, "상자 개꿀 ㅋㅋ", "ctn", 2.5), (DROP + 10, V2 - 14, "거기거기 ㅋㅋ", "doh", .95), (V2 + 10, CUP - 1, "편함", "jar1", 2.1), (OUT + 22, OUT + 44, "자리 있음?", "hcu", 4.6), (MN + 9, WIN - 2, "나도 ㅋㅋ", "st_moon", 3.2), (WIN + 12, END, "집사야 수고했다", "ctn", 2.2)]
CUT = dict(hook=(274, 292, "고양이", "키우는 집 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """Where you stand in your own house."""
    from PIL import ImageFont
    t = "1위" if f < NO + 11 else "2위" if f < BOX + 4 else "3위" if f < DROP else f"{4 + int((f - DROP) // P) * 3}위" if f < OUT else "상자 밑"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(20, 90, 90)); d.fontmode = "1"
    d.text((64, 276), "집사 서열", fill=(255, 255, 255), **k); d.text((64 + d.textlength("집사 서열", font=ft) + 32, 276), t, fill=(255, 226, 70) if f >= NO + 11 else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if HMM <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={NO + 11: 4, BOX + 6: 6, BOX + 7: 3, DROP: 5, DROP + 1: 3, V2 + 8: 6, V2 + 16: 6, V2 + 24: 6, CUP + 6: 7, OUT: 5, OUT + 16: 8, OUT + 32: 8, OUT + 48: 9, MN + 8: 9, WIN: 4}, flash={WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, CUP: .3, OUT: .55, MN + 8: .4, WIN: .3})
KA, KB = ((-.42, -1.5, .15), (.42, -1.3, .75)), ((-.42, -1.3, .75), (.42, -1.5, .15))
PAWS = [KA, KB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1)); RIM = ((-1.0, -.9, .55), (1.0, -.9, .55))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RM, CT, CC, CH, LB, ST, KT, HALO, EX, PX, BLD, NY, DO, BG
    import cats, town, cast, feast, smile; from street import EX; from outfit import cloth; from office import soft; from retro import box, empty
    PX = cats.PX; B = K.beat; C = cast.Cast(K, P, PAWS, DROP); RM, CC, CH, LB = cats.Room(K.font), cats.Carton(), cats.churu(K.font), cats.Lab(K.font); CT = [cats.Cat("cat0"), cats.Cat("cat1", (250, 246, 240), None, (250, 246, 240)), cats.Cat("cat2", (70, 64, 92), None)]
    for c in CT:
        for e in c.ck: [town.drop(o) for o in list(e.children)]
    NY = [cats.Nya(c, x) for c, x in zip(K.two, ("tomato", "tomato2"))]; DO = [empty("doh"), empty("doh_i")]; DO[1].parent = DO[0]; soft(box("doh_b", (4.3, .95, .62), (0, 0, .31), cloth("dohm", (255, 246, 226), (255, 206, 214), 16, 6), 1, DO[1]), .28); smile.put("doh", 0, -.50, .33, .95, DO[1])
    BG = cats.Carton("big", 9.0, 4.8, 4.4); BG.o["far"] = 8.0
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.7, (110, 220, 200), (255, 160, 64)); BLD = [ST.com, ST.chick, ST.cu, *ST.flats]; pk = cloth("catp", (255, 140, 170)); cols = ((40, 160, 170), (240, 140, 60), (120, 210, 190), (190, 130, 210), (120, 140, 230), (236, 130, 150), (140, 170, 230), (210, 160, 230))
    KT = [cats.Kitty(h, cloth(h.n + "_km", c), pk) for h, c in zip(BLD, cols)]
    for h in BLD:
        for o in (h.o, *h.o.children_recursive): o["far"] = 9.0
    ST.moon["far"] = 9.0
    for c in (*K.two,):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 8.0
    for c in CT:
        for o in (c.o, *c.o.children_recursive): o["far"] = 7.0
    sky(K.bpy.data.objects["st_sky"], [(0, (14, 90, 130)), (.5, (40, 160, 170)), (.8, (150, 220, 190)), (1, (255, 214, 140))], 16, (130, 226, 210), 23)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); CH.at(70, 0, -30, 0, B, 0); CC.at(70, 0, -30, 0, B, amt=0); [c.at(70, 0, -30, 0, B) for c in CT]; DO[0].location = (70, 0, -30); BG.at(70, 0, -60, 0, B, 1, 0); [j.at(70, 0, -60, 0, B) for j in (*LB.j, *LB.c)]; [n.on(f >= DROP) for n in NY]; [n.wag(sin(2 * pi * f / (2 * P) + i)) for i, n in enumerate(NY)]
    RM.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.2, [((1, .7, .3), (.4, 1, .85))] * 3, pu=pu); knead(f, pu)
    elif f < OUT: liquid(f, pu)
    else: street(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < HMM else "cold" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.2, q=1); c0 = CT[0]
    if f < NO:                                                           # we hope
        g = f; w = sin(g * 1.2); CH.at(0, -.2, .42 + .2 * hop(g, 5), 0, B, 0, .95); CH.arm.at(1.0 + .5 * w, 1.0 - .5 * w); CC.at(-1.15, 1.35, 0, 0, B, .85, 0); c0.at(1.0, 1.4, 0, g, B, .95, .15, amt=.4)
        for i, (c, x) in enumerate(((t, -.86), (r, .90))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.4, -6.5, ease(g / 24)), 1.6), (0, 0, 1.40), 42, .03)
    elif f < BOX:                                                        # it sniffs. It thinks. No
        g = f - NO; u = ease(g / 4); no = ease((g - 9) / 3); c0.at(.42, .1, 0, g, B, 1.5, -.18 + .14 * no, amt=.12); c0.h.location.y = -.72 - .16 * u * (1 - no); c0.h.rotation_euler = (.10 * sin(g * 2.2) * u * (1 - no) * (g > 3) - .16 * no, .10 * no, -.35 * (1 - no) + 1.05 * no)
        CH.at(-.72, -.75, .30, 0, B, 0, .72, lean=.28 * u - .34 * no); CH.arm.at(1.0 - 1.6 * no, 1.0 - 1.6 * no); e = "smug" if g < 11 else "blank"
        for c, x, y_ in ((t, -1.18, .55), (r, 1.20, -.55)): C.put(c, x, e, y=-1.65, scale=.86, yaw=y_ * -1, z=.06 * hop(g, 4) * (g < 9), hands=((-.6, -1.0, 1.5), (.6, -1.0, 1.5)) if g < 11 else ((-1.1, -.7, .2), (1.1, -.7, .2)))
        A(f, (.05, lerp(-7.6, -7.0, g / 20), 1.6), (.05, 0, 1.30), 42, 0)
    elif f < HMM:                                                        # thank you for the box
        g = f - BOX; u = clamp((g - 1) / 5); CC.at(0, .4, 0, 0, B, 1.25, 0); z = lerp(1.7, .30, u * u) if u < 1 else .30; q = .07 * sin((g - 6) * 1.6) * exp(-(g - 6) * .3) if g >= 6 else 0; c0.at(0, .42, z + q, g * 1.2, B, 1.0, 0, amt=.35)
        CH.at(-1.40, -.5, 0, 0, B, 0, .66, lean=-.22); CH.arm.at(-1.0, -1.0); C.put(t, -.98, "blank", y=-1.55, scale=.84, yaw=.3); C.put(r, 1.0, "blank" if g < 12 else "side", y=-1.55, scale=.84, yaw=-.3); A(f, (0, lerp(-7.0, -6.2, g / 20), 1.75), (0, 0, 1.25), 42, 0)
    elif f < SAD:                                                        # nobody says anything
        g = f - HMM; CC.at(1.35, 1.9, 0, 0, B, .9, 0); c0.at(1.35, 1.9, .2, g, B, .72, 0, amt=.3); CH.at(0, -.9, 0, 0, B, 0, .72, lean=lerp(0, -.62, ease((g - 3) / 6))); CH.arm.at(-1.0, -1.0); [C.put(c, x, "blank" if g not in (8, 9) else "wince", y=-1.0, scale=1.05, yaw=y_) for c, x, y_ in ((t, -.80, .12), (r, .82, -.12))]; A(f, (0, -6.0 + .014 * g, 1.2), (0, -.6, 1.02), 42, 0)
    elif f < WORD: CC.at(1.0, 1.5, 0, 0, B, .9, 0); c0.at(1.0, 1.45, .2, 0, B, .72, 0, amt=0); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 2 + 2 * (f - BUILD), 16, hands=KA)


def knead(f, pu):
    """Left. Right. Left. Right. Nobody knows why, and everybody feels better."""
    t, r = K.two; s = B.sway(f, 2); g = f - DROP; b = (f % P) / P; hit = exp(-4 * b); d = 1 if B.n(f) % 2 else -1; pr = (max(0, s), max(0, -s)); DO[0].location = (0, -1.75, 0); DO[1].scale = (1 + .06 * hit, 1 + .1 * hit, 1 - .30 * hit); DO[1].rotation_euler = (0, .07 * d * hit, 0)
    CT[0].at(0, .55, .05, f, B, 1.62, 0, 0, 0, 1, 1, punch=pr); CT[0].p.rotation_euler[0] = .10 * hit; CT[1].at(-1.95, 1.9, 0, f, B, 1.0, .1, amt=1, punch=pr[::-1], ph=.4); CT[2].at(1.95, 1.9, 0, f, B, 1.0, -.1, amt=1, punch=pr[::-1], ph=.8)
    for i, (c, x) in enumerate(((t, -.96), (r, 1.0))): C.act(c, f, x, -1.02, .30, 1, 1.10, i=i, pitch=.10 + .20 * hit, lean=.14 * s, e=("proud", "laugh"))
    w = ease(g / 48); K.aim(f, (lerp(-.8, .8, w), lerp(-7.6, -6.8, w) + .6 * pu, 1.75), (0, 0, 1.32), 42, .035 * s)


def fall(c, g, x, y, top, f, k=1.0):
    """Head first, very long, into something narrow. g: 0 leaves, 1 gone."""
    if not 0 <= g < 1: return False
    c.at(x, y, lerp(5.6, top, g * g) , f, B, k, 0, amt=0, fly=1, pitch=-.2); c.p.scale = (1 - .30 * g, 1 - .30 * g, 1 + .75 * g); return True


def liquid(f, pu):
    t, r = K.two; X = PX; g = f - V2; s = B.sway(f, 2); C.light(f, "party", (X, -1, .8), 1.4, [((1, .6, .7), (.4, 1, .85))] * 3, pu=pu); LB.pose(f, B); xs = (-1.55, .05, 1.6); tp = (2.2, 1.4, 1.9)
    for i, j in enumerate(LB.j):
        L = 8 * (i + 1); q = g - L; fall(CT[i], (q + 8) / 8, X + xs[i], .9, tp[i], f, .92); u = over(q + 1, 5) if q >= 0 else 0; j.at(X + xs[i], .75, .55, f, B, clamp(u, 0, 1.25), 1, exp(-q * .5) if q >= 0 else 0, 1.12, ph=i)
    n = min(2, g // 8 - 1); q = g - 8 * (n + 1)
    for i, o in enumerate(LB.sp): a = pi * (i + .5) / 8; h = q / 6; o.location = (xs[int(max(0, n))] + cos(a) * (.4 + 1.1 * h), .2, 2.3 + sin(a) * 1.5 * h - .9 * h * h); o.scale = (max(.001, .13 * (1 - h)) if n >= 0 and 0 <= q < 6 else .001,) * 3
    if f < CUP:
        for i, (c, x) in enumerate(((t, -1.02), (r, 1.04))): LB.c[i].at(70, 0, -30, 0, B); C.act(c, f, X + x, -1.45, 0, 1, .92, i=i, yaw=(.3, -.3)[i], hands=((-.5, -1.2, 1.2), (.5, -1.2, 1.2)) if (g // 8) % 2 else WOO)
        K.aim(f, (X + lerp(-.5, .5, g / 26), -9.3 + .8 * pu, 2.0), (X, 0, 1.95), 41, .035 * s)
    else:                                                                # us too
        g = f - CUP; v = clamp(g / 6); k = exp(-(g - 6) * .5) if g >= 6 else 0
        for i, (c, x) in enumerate(((t, -.80), (r, .80))):
            LB.c[i].at(X + x, -1.6, 0, f, B, 1, 1 if g >= 6 else 0, k, 1.12); w = B.sway(f, 2, i)
            if g < 6: C.act(c, f, X + x, -1.62, lerp(.4, .18, v) + 5.0 * v * (1 - v) + .9 * (1 - v), 0, .98, i=i, hands=WOO, e="laugh")
            else: c.expr(("tongue", "laugh")[(B.n(f) // 2 + i) % 2]); c.pose(x=X + x, y=-1.62, z=.16 + .16 * B.hop(f, 1), scale=.98, squash=B.sq(f, 1.2) * (1.10 - .3 * k), lean=.10 * w, hands=RIM, crown=f * .7 * FL[i])
        K.aim(f, (X + .3 * s, lerp(-8.4, -7.6, g / 22) + .6 * pu, 1.6), (X, -.6, 1.40), 41, -.035 * s)


def street(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .6, .3), (.4, 1, .85)), ((1, .85, .30), (.5, .8, 1)), ((1, .5, .6), (.4, 1, .85))]; w = B.sway(f, 2); [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); wg = sin(2 * pi * f / P)
    if f >= WIN:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; BG.at(70, 0, -40, 0, B, 1, 0); ST.dance(f, 1); ST.hold(); ST.moon.location = (EX + 3.2, 26, 21); ST.moon.rotation_euler = (0, .2 * s, 0); [k.wag(wg) for k in KT]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); CC.at(EX, y, lerp(-2.6, 0, u), f, B, 1.35, 1.0); CT[0].at(EX, y - .05, .35 + lerp(-2.6, 0, u) + .06 * B.hop(f, 1), f, B, 1.05, 0, 0, 0, .7, .85)
        [C.act(c, f, EX + x, y - .7, 0, 1, .84, i=i, T=[((-.5, -1.4, 1.1), (.7, -.9, .5)), ((-.7, -.9, .5), (.5, -1.4, 1.1))]) for i, (c, x) in enumerate(((t, -1.32), (r, 1.32)))]; HALO[0].location = (EX, y + 1.3, 1.65 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(6.0, 7.1, u) + pu, 1.6), (EX, y, 1.72), 36, .03 * s); return
    LAND = {1: 16, 2: 32, 0: 48}; SPOT = {1: -2.45, 0: .05, 2: 2.5}; HOME = {1: -8.6, 2: 8.6, 0: -8.8}; BY = 1.0; n = B.n(g); hits = [exp(-(g - q) * .35) for q in (*LAND.values(), MN + 8 - OUT) if g >= q]; hit = max(hits, default=0)
    BG.at(EX, BY, 0, f, B, 1, .5 + .5 * hit); BG.b.scale = (1 + .10 * hit, 1 + .06 * hit, 1 - .14 * hit); BG.fl[0].rotation_euler[1] += .5 * hit; BG.fl[1].rotation_euler[1] -= .5 * hit
    for i, (H, K_) in enumerate(zip(BLD, KT)):
        sgn = 1 - 2 * (i % 2)
        if i > 2: H.pose((i - 5) * 4.7, 10.5 + i % 2, .8, B.hop(f + i, 1.4), B.sq(f, .8), .06 * w * sgn, 0, (.9, .9), 0, 1.4); K_.wag(wg * sgn); continue
        L = LAND[i]; v = clamp((g - L + 13) / 13); q = (1.45, 1.12, 1.18)[i]
        if v <= 0:                                                       # looking at it
            H.pose(HOME[i] + 2.2 * ease((g - L + 30) / 14) * (1 if HOME[i] < 0 else -1), -1.0 if i else .4, 1, B.hop(f, 1.4), B.sq(f, .9), .08 * w, 0, (.8, .8), 0, 1.4)
        elif v < 1:                                                      # not looking at anything else
            h = 4 * v * (1 - v); x0 = HOME[i] + 2.2 * (1 if HOME[i] < 0 else -1); H.pose(lerp(x0, SPOT[i], v), lerp(-1.0 if i else .4, BY, v), 1, 0, lerp(1.1, q * 1.12, v), .25 * sin(2 * pi * v) * sgn, 0, (1.25, 1.25), 0, 1.2); H.o.location.z = 1.2 + 7.0 * h + .4 * v
        else:                                                            # full. Not that it matters
            m = g - L; up = (.5 + .5 * sin(2 * pi * f / (2 * P) + (0, pi, pi)[i])) if g >= 56 else 0; k = exp(-m * .4); H.pose(SPOT[i], BY, 1, 0, q * (1 - .14 * k) * B.sq(f, .7), .06 * w * sgn, 0, (.9 + .3 * wg * sgn, .9 - .3 * wg * sgn), 0, 1.2); H.o.location.z = (1.7 if i else .5) + (2.3 if i else 1.6) * up + .7 * hit * (m > 8)
        K_.wag(wg * sgn, 1.1)
    ST.hold(); o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); m = ST.moon; v = clamp((f - MN) / 8); lit = f >= MN + 8; top = M @ Vector((0, .2, ST.com.h + 1.75))
    m.location = (EX + 3.4, 12.5, 18.5 + .3 * w) if f < MN else (lerp(EX + 3.4, top.x, v), lerp(12.5, top.y, min(1, 2 * v)), lerp(18.5, top.z, v * v) + 2.2 * sin(pi * v)) if not lit else (top.x, top.y, top.z + .5 * hit); m.rotation_euler = (0, .2 * s if f < MN else 2 * pi * ease(v) + .15 * w, 0); m.scale = (1.0,) * 3
    for i, (c, x) in enumerate(((CT[1], -5.0), (CT[2], 5.0), (CT[0], 2.6))): c.at(EX + x, -4.0 if i < 2 else -7.6, 0, f, B, 1.9 if i < 2 else 1.5, (.5, -.5, pi)[i], amt=1, ph=i, punch=(max(0, wg), max(0, -wg)) if i < 2 else None)
    [c.at((-7.6, 7.6)[i], -7.2, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]
    for i, (c, d) in enumerate(((t, -1), (r, 1))): p = M @ Vector((d * (1.25 if f >= MN else .95), -.5, ST.com.h + .08)); C.act(c, f, p.x, p.y, p.z, 0 if clamp((g - 35) / 13) < 1 and g > 35 else 1, 1.7, i=i, hands=WOO if g < 56 else None)
    C.light(f, "night", (EX, -3, 3), 2.7, COL, pu=pu); up = ease(g / 88); K.aim(f, (EX + lerp(-2.4, 2.4, up), -25.0 + 1.5 * pu, lerp(5.6, 7.4, up)), (EX + .3 * w, 1, lerp(5.4, 7.0, up)), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
