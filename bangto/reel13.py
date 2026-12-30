"""EP13, the diet. "오늘부터 다이어트다~!!" and the doorbell rings, because one of them ordered before the speech. 100 BPM (P=9), 22 s. Dembow, and a dance that is mostly eating.
The first one made after seeing where people leave: a second of the best bit, the reason in one shot, and dancing by 6.5 s.
First verse: just one bite. Second: a scale. Third: the buildings stack themselves into a burger, and guess who is the tomato."""
import studio
from studio import *
P, END = 9, 315
RING, SAD, WORD, BUILD, DROP, MORE, V2, OUT, WIN = 27, 43, 66, 76, 81, 108, 135, 189, 279
SHOTS = {0, RING, SAD, WORD, BUILD, DROP, MORE, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, RING, "오늘부터", 132, WH), (0, RING, "다이어트다~!!", 176, WH), (RING, SAD, "(본인이 시킴)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 3, "춤을 춰!!!", 124, Y), (DROP + 4, MORE, "(딱 한 입만)", 124, Y), (V2 + 1, V2 + 26, "(큰 토마토 됨)", 124, Y), (OUT + 1, OUT + 30, "(건물 버거)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "0칼로리", 170, Y)]
SAYS = [(3, RING - 2, "드디어 나 먹음? ㅋㅋ", "let", .85), (RING + 6, SAD, "치킨 왔음 ㅋㅋ", "bkt", 1.95), (MORE + 2, V2 - 1, "나도 한 입임", "stk_2", 1.1), (V2 + 28, OUT - 1, "한 명씩 올라와 ㅋㅋ", "scl_d", 1.75), (OUT + 14, OUT + 36, "무거워 ㅋㅋ", "bgr_a", 1.6), (OUT + 54, OUT + 74, "토마토 추가요", "bgr_t", 2.6), (WIN + 12, END, "맛있으면 나임 ㅋㅋ", "zero", 2.25)]
CUT = dict(hook=(261, 279, "다이어트", "첫날 특 ㅋㅋ"), y=410, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP
KG = [(0, 20), (DROP + 4, 20), (V2, 960), (V2 + 17, 3000), (V2 + 18, 21000), (V2 + 35, 60000), (V2 + 36, 300000), (OUT, 999000), (END, 999000)]


def hud(d, f, font):
    """What they weigh. A cherry tomato is twenty grams. Was."""
    from PIL import ImageFont
    if f >= OUT: t = "측정불가"
    else:
        v = next((lerp(u, w, (f - a) / max(1, b - a)) for (a, u), (b, w) in zip(KG, KG[1:]) if a <= f <= b), 20); t = f"{v:,.0f}g" if v < 1000 else f"{v / 1000:,.0f}kg"
    hot = f >= DROP + 4; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(110, 20, 70)); d.fontmode = "1"; x = 64 + (6 * sin(f * 5) if V2 <= f < OUT and (f - V2) % 18 < 5 else 0)
    d.text((x, 276), "몸무게", fill=(255, 255, 255), **k); d.text((x + d.textlength("몸무게", font=ft) + 36, 276), t, fill=(255, 226, 70) if hot else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={RING + 4: 5, DROP: 5, DROP + 1: 3, MORE: 4, V2: 5, V2 + 18: 7, V2 + 19: 4, V2 + 36: 9, V2 + 37: 6, OUT + 9: 5, OUT + 18: 6, OUT + 27: 6, OUT + 36: 6, OUT + 45: 8, OUT + 46: 5, WIN: 4}, flash={RING: .25, WORD: .3, DROP: .55, DROP + 1: .2, MORE: .3, V2: .5, OUT: .55, WIN: .3})
# one for the left hand, one for the right hand, rub it in, and look how big
mir = lambda q: ((-q[1][0], *q[1][1:]), (-q[0][0], *q[0][1:]))
EA = ((-.20, -1.45, .72), (1.25, -.7, .55)); EB = mir(EA); RA, RB = ((-.55, -1.35, .30), (.30, -1.40, .55)), ((-.30, -1.40, .55), (.55, -1.35, .30)); BIG, UP_ = ((-1.45, -.9, .55), (1.45, -.9, .55)), ((-.7, -.5, 2.0), (.7, -.5, 2.0))
CHEW = [EA, EB, EA, EB, RA, RB, BIG, UP_]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
REST = ((-1.25, -.7, .25), (1.25, -.7, .25))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, KT, BK, LF, SC, BG, ST, ZC, PH, HALO, EX, D_, STK
    import diet, town, cast, feast; from street import EX; from game import Mob
    D_ = diet; B = K.beat; C = cast.Cast(K, P, CHEW, DROP); KT, BK, LF, SC, BG, ZC = diet.Kitchen(K.font), diet.Bucket(K.font), diet.Leaf(), diet.Scale(K.font), diet.Burger(), diet.can(K.font); STK = [diet.stick(str(i)) for i in range(8)]
    PH = Mob("phn", "주문완료", 1.0, 1.8, (-.10, 1.05, .78), (255, 255, 255), (232, 40, 110), K.font, lz=.52); diet.soft(diet.box("phn_b", (1.12, .16, 1.75), (0, 0, .92), diet.cloth("phnb", (60, 50, 96)), 1, PH.b), .12); diet.soft(diet.box("phn_s", (.98, .02, 1.5), (0, -.085, .92), diet.glow("phns", (255, 190, 214)), 1, PH.b), .04)
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.55, (255, 214, 76), (255, 104, 158))
    for h in (ST.com, ST.chick, ST.cu):
        for o in (h.o, *h.o.children_recursive): o["far"] = 6.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 4.0
    sky(K.bpy.data.objects["st_sky"], [(0, (255, 84, 150)), (.5, (255, 130, 160)), (.8, (255, 206, 110)), (1, (255, 236, 150))], 22, (255, 214, 226), 71)


def fat(c, k): s = c.root.scale; c.root.scale = (s[0] * k, s[1] * (1 + .6 * (k - 1)), s[2] * (1 + .25 * (k - 1)))


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); ZC.at(70, 0, -30, 0, B, 0); PH.at(70, 0, -30, 0, B, 0); BK.at(70, 0, -30, 0, B, 0); LF.at(70, 0, -30, 0, B, 0); KT.pose(f, B, a if f < V2 else 0); KT.door(None); KT.tb.location = (0, 1.35, 0)
    for o in STK: o.location = (70, 0, -30)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), pu=pu); bite(f, pu)
    elif f < OUT: scales(f, pu)
    else: outside(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", q=1)
    if f < RING:                                                         # the speech
        g = f; w = sin(g * 1.2); LF.at(0, 1.2, .98 + .22 * hop(g, 5), 0, B, 0, 1.05, (1.2 + .4 * w, 1.2 - .4 * w))
        for i, (c, x) in enumerate(((t, -.66), (r, .70))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-6.9, -5.9, ease(g / 26)), 1.5), (0, 0, 1.28), 42, .03)
    elif f < SAD:                                                        # ding dong. One of them knew
        g = f - RING; KT.tb.location.z = -30; KT.door(over(g - 1, 4) if g > 1 else 0); u = ease((g - 2) / 5); BK.at(0, lerp(.6, -.1, u), .5 * sin(pi * u) + .16 * hop(g, 4) * (g > 7), 0, B, 0, 1.35, 0, (1.0 + .5 * sin(g), 1.0 - .5 * sin(g)))
        C.put(t, -.98, "blank", y=-1.2, scale=1.0, yaw=-.15); C.put(r, 1.0, "blank" if g < 9 else "smug", y=-1.2, scale=1.0, yaw=.15 if g < 9 else -.35); A(f, (0, lerp(-8.0, -7.5, g / 20), 1.7), (0, 0, 1.45), 39, 0)
    elif f < WORD: BK.at(1.0, 1.2, .98, 0, B, 0, .95); C.cry(f, f - SAD + 6)
    elif f < BUILD: BK.at(0, 1.2, .98, 0, B, 0, .95); C.shout(f, f - WORD)
    else: BK.at(0, 1.2, .98, 0, B, 0, .95); C.wind(f, 5 + 2 * (f - BUILD), 13, hands=((-.20, -1.45, .72), (.20, -1.45, .72)))


def bite(f, pu):
    t, r = K.two; s = B.sway(f); g = f - (DROP if f < MORE else MORE)
    if f < MORE:                                                         # popcorn, but it is chicken
        BK.at(0, 1.25, .98, f, B, 1, 1.12); [C.act(c, f, x, -.95, 0, 1, 1.06, i=i) for i, (c, x) in enumerate(((t, -.72), (r, .74)))]
        for i, o in enumerate(STK): u = (g / (P * 2) + i / 8) % 1; k = -1 if i % 2 else 1; x = k * (.2 + 2.1 * u); o.location = (x, 1.05 - .5 * u, 2.1 + 6.4 * u * (1 - u) - 1.6 * u * u); o.rotation_euler = (0, k * 2 * pi * u, 0); o.scale = (1.0 * min(1, 5 * u, 6 * (1 - u)) + .001,) * 3
        K.aim(f, (lerp(-.9, .9, ease(g / 27)), -7.6 + .4 * over(g + 1, 9) + pu, 1.75), (0, 0, 1.62), 41, .04 * s)
    else:                                                                # and round again
        BK.at(0, 1.9, .98, f, B, 1, 1.2); KT.tb.location = (0, 2.0, 0); LF.at(1.75, .9, 0, f, B, .6, .95, (-.5, -.5), .5); [C.act(c, f, x, -.7, 0, 1, 1.12, i=i, spin=.7) for i, (c, x) in enumerate(((t, -.66), (r, .68)))]
        for i, o in enumerate(STK): a = -f * 2 * pi / (P * 8) + i * pi / 4; o.location = (2.0 * sin(a), -.2 - 1.75 * cos(a), .12 + .5 * B.hop(f + 2 * i, 1.0) + .85 * (cos(a) < 0)); o.rotation_euler = (0, .28 * B.sway(f, 2, i), 0); o.scale = (.85,) * 3
        K.aim(f, (.5 * s, -8.0 + pu, 2.3), (0, 0, 1.35), 41, -.05 * s)


def scales(f, pu):
    """Two beats a size. They are cherry tomatoes; this is a promotion."""
    t, r = K.two; g = f - V2; s = B.sway(f); k = min(2, g // (2 * P)); q = g - k * 2 * P; u = over(q + 1, 6); S = (1.0, 1.45, 2.05); W = lerp(S[max(0, k - 1)], S[k], u) if k else 1.0; X = GX_(); C.light(f, "party", (X, -1, .6), 1.3, pu=pu)
    SC.pose(f, B, (W - 1), 2 * pi * (.08 + .28 * k + .28 * u * (k > 0)) + .15 * sin(f * 2) + (f * .9 if k == 2 else 0)); z = SC.p.location.z + .60
    for i, (c, d) in enumerate(((t, -1), (r, 1))): C.act(c, f, X + d * (.30 + .44 * W), -.6, z, 1, .98 * W ** .55, i=i, sway=.7, hands=BIG if q < 7 and k else None, e="blank" if q < 5 and k else ("laugh", "tongue")); fat(c, W ** .5 * (1 + .12 * sin(q * 1.3) * exp(-q * .22) * (k > 0)))
    for i, o in enumerate(STK): d = (-1, 1)[i % 2]; j = i // 2; o.location = (X + d * (2.2 + .75 * j), 1.7 + .5 * j, .1 + .55 * B.hop(f + 2 * j, 1)); o.rotation_euler = (0, .25 * B.sway(f, 2, i), 0); o.scale = (1.5,) * 3
    v = ease(clamp((g - 10) / 34)); K.aim(f, (X + .4 * s, lerp(-7.6, -9.0, v) + pu, 2.3), (X, 0, 2.35), 41, .035 * s)


GX_ = lambda: D_.GX
ORDER = ["base", "chick", "leaf", "com", "cheese", "cu", "patty", "two", "top"]
FALL_AT = dict(base=-99, chick=4, leaf=9, com=13, cheese=18, cu=22, patty=27, two=36, top=45)


def tower(f, g):
    """Everybody stands on somebody. Jelly rules: the higher you are, the later and further you go."""
    from mathutils import Matrix
    t, r = K.two; H = dict(base=1.0, chick=ST.chick.h + .1, leaf=.32, com=ST.com.h + .1, cheese=.24, cu=ST.cu.h + .1, patty=.85, two=1.45, top=2.2); z = .42 + B.hop(f, 1.3) * (g > 50); full = ease((g - 46) / 9); x = 0.0; last_ = z
    q0 = B.sq(f, .5); Z = {}
    for n in ORDER:
        a = g - FALL_AT[n]; land = 1 if a >= 0 else 0; dz = 0 if land else min(26, 1.1 * a * a * .32 + -a * .2); Z[n] = (z, dz, a); z += H[n] * q0
    ph = 2 * pi * f / (P * 4)
    for n in ORDER:
        z, dz, a = Z[n]; hz_ = z - .4; am = .0052 * (.35 + 1.0 * full) * hz_ ** 1.75; w = ph - hz_ * .10; x = am * sin(w); ln = .0052 * (.35 + full) * 1.75 * hz_ ** .75 * sin(w); sq = q0 * (1 - .22 * exp(-a * .5) * cos(a * 1.4) if 0 <= a < 14 else 1); P_ = (EX + x, 0, z + dz); wd = 1 / math.sqrt(sq)
        if n in ("chick", "com", "cu"):
            h = getattr(ST, n); v = .5 + .5 * B.sway(f, 2, hz_); h.pose(0, 0, 1, 0, sq, 0, 0, (.35 + .7 * v, 1.05 - .7 * v) if a >= 0 else (1.1, 1.1), 0, .3); h.o.location = P_; h.o.rotation_euler = (0, ln, .12 * B.sway(f, 4, hz_ * .2)); [setattr(o, "hide_render", True) for o in (*h.legs, *h.feet)]
        elif n == "two":
            for i, c in enumerate((t, r)): d = (-1.12, 1.12)[i]; C.act(c, f, EX + x + d * cos(ln), -.55, z + dz - d * sin(ln), 1 if a > 4 else 0, 1.7, i=i, sway=.5, lean=ln, hands=WOO if a < 6 else None, e="wince" if a < 3 else ("laugh", "tongue"))
        else: o = BG.L[n]; o.location = (P_[0], P_[1], P_[2] + (.35 * B.hop(f, 1) if n == "top" and a > 6 else 0)); o.rotation_euler = (0, ln + (.10 * B.sway(f, 2) if n == "top" and a > 6 else 0), 0); o.scale = (wd, wd, sq)
    for i, o in enumerate(BG.foot): o.location = ((-1, 1)[i] * 1.5, -.6, -.08 + .5 * max(0, (-1, 1)[i] * B.sway(f, 2)) * full)
    ST.hold(); return Z


def outside(f, pu):
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .5, .3), (1, .4, .75)), ((1, .85, .30), (1, .45, .6)), ((1, .35, .5), (1, .75, .3))]; ST.moon.location.z = -60
    [q.location.__setitem__(2, 0 if i in (0, 1, 2, 8, 9, 10) else -20) for i, q in enumerate(ST.tree)]
    if f < WIN:
        ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
        for i, h in enumerate(ST.flats): h.pose((-11, -6.8, 0, 6.8, 11)[i], 9.5 if i != 2 else 40, .8, B.hop(f + i, 1.4), B.sq(f, .8), .05 * B.sway(f, 4, i), 0, (.9, .9), 0, 1.4)
        for i, c in enumerate(ST.cars): c.at((-4.3, 4.3)[i], -1.4, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s)
        Z = tower(f, g); top = max([z + (3.6 if g >= 0 else 0) for n, (z, d, a) in Z.items() if a > -7] or [5]); T_ = lambda q: 8.0 + 14.6 * ease(q / 44); h = T_(g); d = max(15, h * 1.02) * (1 - .06 * ease((g - 48) / 40)); C.light(f, "night", (EX, -2, h * .5), 2.6, COL, pu=pu); w = ease((g - 60) / 12); tp = Z["two"][0]; K.aim(f, (EX + lerp(-3.5, 3.0, ease(g / 90)) * (1 - .8 * w), lerp(-d - 1.5, -13.0, w) + 2 * pu, lerp(h * .30 + 1.2, tp - .6, w)), (EX + (.10 + .5 * w) * s, 0, lerp(h * .50 + .3, tp + .5, w)), 33, .025 * s)
    else:
        [setattr(o, "location", (EX, 0, -60)) for o in BG.L.values()]; ST.dance(f, 1); ST.hold(); g = f - WIN; u = over(g + 1, 8); y = -8.4; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); ZC.at(EX, y, lerp(-2.4, 0, u), f, B, 1.0, 1.15); ZC.arm.at(.7 + .8 * s, .7 - .8 * s)
        for i, (c, x) in enumerate(((t, -1.18), (r, 1.18))): C.act(c, f, EX + x, y - .4, 0, 1, .86, i=i); fat(c, 1.18)
        HALO[0].location = (EX, y + 1.0, 1.40 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.6, 6.6, u) + pu, 1.45), (EX, y, 1.72), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
