"""EP17, the cat. "츄르 사 왔다아~!!" 30,000 won. It smells it, it looks away, and it gets into the box it came in. 112 BPM (P=8), 24 s. Electro swing.
The reason gets four shots this time: we hope, it says no, it moves into the box, nobody says anything. First verse: everybody kneads. Second: cats are liquid, and it turns out tomatoes are too. Third: the cat has a shelf with planets on it, and has to know."""
import studio
from studio import *
P, END = 8, 344
NO, BOX, HMM, SAD, WORD, BUILD, DROP, V2, CUP, OUT, MN, FL_, WIN = 24, 44, 64, 78, 100, 111, 120, 168, 194, 216, 272, 280, 304
SHOTS = {0, NO, BOX, HMM, SAD, WORD, BUILD, DROP, V2, CUP, OUT, FL_, WIN, END}
SUBS = []
CAPTIONS = [(0, NO, "고양이", 132, WH), (0, NO, "츄르 사 왔다~!!", 176, WH), (NO, BOX, "(냄새만 맡음)", 124, Y), (BOX, HMM, "(상자가 더 좋음)", 124, Y), (HMM, SAD, "(츄르 3만 원어치임)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, V2 - 8, "(고양이 안마 중)", 124, Y), (V2 + 1, CUP - 1, "(고양이는 액체임)", 124, Y), (CUP + 2, OUT - 1, "(우린 그냥 주스)", 124, Y), (OUT + 1, OUT + 32, "(우주에서도 밀어버림)", 124, Y), (FL_ + 1, WIN - 1, "(지구 떨어짐)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "상자", 170, Y)]
SAYS = [(4, NO - 1, "나 3만 원임 ㅋㅋ", "chu", 2.3), (NO + 11, BOX, "안 먹음", "cat0_h", 1.0), (BOX + 6, HMM, "상자 개꿀 ㅋㅋ", "ctn", 2.5), (DROP + 10, V2 - 14, "거기거기 ㅋㅋ", "doh", .95), (V2 + 10, CUP - 1, "편함", "jar1", 2.1), (OUT + 3, OUT + 15, "또 시작이네 ㅋㅋ", "shf", -2.1), (OUT + 24, OUT + 32, "아 잠만", "sat", 1.2), (OUT + 50, FL_, "이건 지구인데??", "erth", -2.1), (FL_ + 5, WIN - 1, "나 먼저 감 ㅋㅋ", "mars", 1.2), (WIN + 12, END, "집사야 치워라", "cat0_h", 1.05)]
CUT = dict(hook=(258, 276, "고양이", "키우는 집 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """Where you stand in your own house."""
    from PIL import ImageFont
    t = "1위" if f < NO + 11 else "2위" if f < BOX + 4 else "3위" if f < DROP else f"{4 + int((f - DROP) // P) * 3}위" if f < OUT else "우주 꼴찌"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(20, 90, 90)); d.fontmode = "1"
    d.text((64, 276), "집사 서열", fill=(255, 255, 255), **k); d.text((64 + d.textlength("집사 서열", font=ft) + 32, 276), t, fill=(255, 226, 70) if f >= NO + 11 else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if HMM <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={NO + 11: 4, BOX + 6: 6, BOX + 7: 3, DROP: 5, DROP + 1: 3, V2 + 8: 6, V2 + 16: 6, V2 + 24: 6, CUP + 6: 7, OUT: 5, OUT + 16: 8, OUT + 32: 8, OUT + 48: 9, FL_: 9, WIN: 4}, flash={WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, CUP: .3, OUT: .55, FL_: .4, WIN: .3})
KA, KB = ((-.42, -1.5, .15), (.42, -1.3, .75)), ((-.42, -1.3, .75), (.42, -1.5, .15))
PAWS = [KA, KB]
from space import reach
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1)); RIM = ((-1.0, -.9, .55), (1.0, -.9, .55))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RM, CT, CC, CH, LB, SP, SH, SX, PX, NY, DO
    import cats, town, cast, smile, space; from outfit import cloth; from office import soft; from retro import box, empty
    PX, SX = cats.PX, space.SX; B = K.beat; C = cast.Cast(K, P, PAWS, DROP); RM, CC, CH, LB = cats.Room(K.font), cats.Carton(), cats.churu(K.font), cats.Lab(K.font); CT = [cats.Cat("cat0"), cats.Cat("cat1", (250, 246, 240), None, (250, 246, 240)), cats.Cat("cat2", (70, 64, 92), None)]
    for c in CT:
        for e in c.ck: [town.drop(o) for o in list(e.children)]
    NY = [cats.Nya(c, x) for c, x in zip(K.two, ("tomato", "tomato2"))]; DO = [empty("doh"), empty("doh_i")]; DO[1].parent = DO[0]; soft(box("doh_b", (4.3, .95, .62), (0, 0, .31), cloth("dohm", (255, 246, 226), (255, 206, 214), 16, 6), 1, DO[1]), .28); smile.put("doh", 0, -.50, .33, .95, DO[1])
    SP = space.Space(); SH = K.bpy.data.objects["shf"]
    for c in (*K.two,):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 9.0
    for c in CT:
        for o in (c.o, *c.o.children_recursive): o["far"] = 9.0


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    CH.at(70, 0, -30, 0, B, 0); CC.at(70, 0, -30, 0, B, amt=0); [c.at(70, 0, -30, 0, B) for c in CT]; DO[0].location = (70, 0, -30); SP.streaks(0, 0); [p.at(70, 0, -60) for p in (*SP.p, SP.e)]; [j.at(70, 0, -60, 0, B) for j in (*LB.j, *LB.c)]; [n.on(f >= DROP) for n in NY]; [n.wag(sin(2 * pi * f / (2 * P) + i)) for i, n in enumerate(NY)]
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
    """The cat has the sky to itself. There is a shelf in it."""
    t, r = K.two; X = SX; s = B.sway(f); w = B.sway(f, 2); g = f - OUT; COL = [((1, .55, .75), (.4, 1, .9)), ((1, .75, .3), (.6, .5, 1)), ((.5, 1, .8), (1, .5, .8))]; c0 = CT[0]; SH.location = (X, 0, 0); E = SP.e; SP.streaks(f, FL_ <= f < WIN)
    if f >= WIN:                                                         # the box flies. Everything it dropped goes round it
        g = f - WIN; u = over(g + 1, 7); SH.location = (X, 0, -60); zb = lerp(-4.5, 0, u) + .16 * sin(f * .39); CC.at(X, 0, zb, f, B, 1.45, .8); CC.o.rotation_euler = (0, .08 * s, 0); c0.at(X, -.05, zb + .62 + .06 * B.hop(f, 1), f, B, 1.12, 0, 0, 0, .7, .85); C.light(f, "night", (X, 0, 0), 1.5, COL, pu=pu)
        for i, p in enumerate((*SP.p, E)): a = f * .105 + i * pi / 2; k = (.62, .62, .62, .46)[i]; p.at(X + 1.95 * cos(a), .4 + 1.9 * sin(a), 2.0 + .55 * sin(a + .6), k, .2 * w, 0, f * .1)
        for i, (c, d) in enumerate(((t, -1), (r, 1))): C.act(c, f, X + d * 1.02, -1.75, -.30 + .22 * sin(f * .3 + 2 * i), .6, .80, i=i, lean=d * .16, T=[((-.5, -1.4, 1.1), (.7, -.9, .5)), ((-.7, -.9, .5), (.5, -1.4, 1.1))])
        K.aim(f, (X, -lerp(7.0, 8.3, u) + .6 * pu, 1.9), (X, 0, 1.75), 36, .04 * s); return
    if f >= FL_:                                                         # so that is what happens
        g = f - FL_; c0.at(X, 9, 5.0, f, B, 2.5, 0, 0, 0, .3); c0.h.rotation_euler = (.35, .1 * s, 0); [reach(c0, i, (X + d * 1.9, 7.2, 5.5), 2.5) for i, d in enumerate((-1, 1))]; SH.location = (X, 8.0, 4.9); rl = .26 * sin(f * .28); z = -1.3 + .25 * sin(f * .5); E.at(X, 0, z, 1.35, rl, 0, .5 * sin(f * .2)); R = 1.35 * 1.35
        for i, p in enumerate(SP.p): a = f * (.22 + .05 * i); p.at(X + (-2.9, 2.9, -2.3)[i] + .25 * sin(f * .3 + i), (1.6, 2.4, 3.6)[i], (2.6, -2.9, -3.4)[i] + .6 * sin(f * .25 + 2 * i), .95, a, 0, a)
        for i, (c, d) in enumerate(((t, -1), (r, 1))): a = rl + d * .52; h = .5 + .5 * sin(f * .8 + i * pi); c.expr("wince" if (g // 4 + i) % 3 == 0 else "laugh"); c.pose(x=X + (R - .06) * sin(a), y=-.45, z=z + (R - .06) * cos(a) + .22 * h, scale=1.42, squash=1 + .16 * h, lean=a * .7, hands=((-1.0, -.5, 1.9 + .3 * sin(f * 1.3)), (1.0, -.5, 1.9 - .3 * sin(f * 1.3))), crown=f * .9 * (1 if i else -1), crown_lift=.08)
        C.light(f, "night", (X, 0, .5), 1.9, COL, pu=pu); K.aim(f, (X + .5 * sin(f * .2), -13.2 + 1.0 * pu, 2.4 - .02 * g), (X, 0, 1.45), 40, .10 * sin(f * .22)); return
    LAND, PX_ = (16, 32, 48), (-3.05, 3.05, -3.05); HX = (-1.2, 1.2, -1.2); k = 4.3; ph = min(2, max(0, (g + 6) // 16 - 0)) if g < 48 else 3; n = 0 if g < 20 else 1 if g < 36 else 2 if g < 52 else 3
    cx = {0: -1.15, 1: 1.15, 2: -1.15, 3: 0}; m = {0: g + 20, 1: g - 20, 2: g - 36, 3: g - 52}[n]; prev = cx[max(0, n - 1)]; x0 = lerp(prev, cx[n], ease(m / 6)); c0.at(X + x0, 3.4, 2.0 + .10 * w, f, B, k, 0, 0, 0, .35); c0.h.rotation_euler = (.16, .10 * s + .05 * (cx[n]), -.12 * cx[n])
    for i, p in enumerate(SP.p):                                         # it is only checking
        q = g - LAND[i]; dl = 32 if i == 2 else 0; x, z = PX_[i], p.r
        if i == 2 and g < 24: x, z = PX_[i], 9 - 9 * over(clamp((g - 17) / 7) * 6, 6) + p.r if g > 17 else -40
        if q < 0: j = .08 * hop(q + 40, 4) * (q > -10); p.at(X + x, -.25 - .10 * j, z + .16 * B.hop(f + 3 * i, 1), 1, .10 * w, 0, 0)
        elif q < 13: p.at(X + x + (.05 if x < 0 else -.05) * q, -.6 - .34 * q, z + .16 * q - .085 * q * q, 1, .22 * q * (1 if x > 0 else -1), .20 * q, .3 * q)
        else: p.at(X, 0, -60)
    tip = ease((f - MN) / 8); E.at(X, -.3 - .95 * tip ** 2, 1.35 + .10 * B.hop(f, 1) * (1 - tip) - .1 * tip, 1, .05 * w, .50 * tip ** 2, .3 * s); R = 1.35
    for i, (c, d) in enumerate(((t, -1), (r, 1))): a = d * .62 + .05 * w; al = f >= MN + 2; C.act(c, f, X + R * sin(a), -.42 - 1.0 * tip ** 2, E.o.location.z + R * cos(a) - .05, 1 - .8 * tip, 1.22, i=i, lean=a * .5, e="wince" if al else ("laugh", "tongue"), hands=WOO if al else None, sway=.5, pitch=.4 * tip ** 2)
    act = n if n < 3 else 3; L = (*LAND, FL_ - OUT)[act]; q = g - L; push = clamp((q + 4) / 4) if q < 0 else 1 - ease(q / 5); tap = .22 * hop(q + 40, 4) * (-12 < q < -4)
    for i, d in enumerate((-1, 1)):
        on = (act in (0, 2) and i == 0) or (act == 1 and i == 1) or act == 3; bx = PX_[act] if act < 3 else d * .62; bz = SP.p[act].r if act < 3 else 1.5; y1 = -.25 + (SP.p[act].r if act < 3 else 1.15)
        reach(c0, i, (X + bx, y1 + .25 - .95 * push - tap * .6, bz + .25 + .3 * tap + .5 * (1 - push) * (q >= 0)) if on else (X + d * 4.05, .75, .25 + .10 * B.hop(f, 1)), k)
    hit = max([exp(-(g - q) * .45) for q in LAND if g >= q], default=0); SH.rotation_euler = (0, .012 * w + .02 * hit * sin(g * 2), 0)
    C.light(f, "night", (X, -2, 1.5), 2.6, COL, pu=pu); up = ease(g / 64); K.aim(f, (X + lerp(-1.2, 1.2, up), -19.4 + 1.0 * pu + 2.5 * ease((f - MN) / 8), 5.0), (X + .1 * w, 0, 3.65), 40, .025 * s)
if __name__ == "__main__": main(sys.modules["__main__"])
