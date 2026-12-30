"""EP19, the parcel. "택배 왔다아~!!" and the trousers are an XS. 100 BPM (P=9), 20 s. Bounce, and the fourth bum dance: the one you were waiting for, except that it is the only way to get them on.
First verse: up, up, down again. Second: the button, and how it feels about this. Third: a street of denim, from behind."""
import studio
from studio import *
P, END = 9, 306
TINY, SAD, WORD, BUILD, DROP, V2, POP, OUT, JUMP, WIN = 23, 41, 63, 74, 81, 117, 153, 162, 225, 270
SHOTS = {0, TINY, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, TINY, "택배 왔다~!!", 132, WH), (TINY, SAD, "(XS 시킴)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, V2 - 2, "(바지 올리는 중)", 124, Y), (V2 + 1, V2 + 28, "(숨 참는 중)", 124, Y), (OUT + 1, OUT + 28, "(건물도 안 맞음)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "고무줄 바지", 170, Y)]
SAYS = [(3, TINY - 1, "뜯지 마 ㅋㅋ", "pcl0", 1.55), (TINY + 5, SAD, "님 진심임? ㅋㅋ", "xs", 1.75), (DROP + 6, V2 - 2, "다리에서 멈춤 ㅋㅋ", "xs", 1.75), (V2 + 4, V2 + 20, "나 터진다", "btn", .55), (V2 + 21, POP - 1, "진짜 터진다", "btn", .55), (OUT + 10, OUT + 34, "찌익 소리 났는데", "hchk", 4.6), (OUT + 40, JUMP - 2, "모른 척해", "hcom", 7.0), (WIN + 12, END, "늘어남 ㅋㅋ", "gom", 3.05)]
CUT = dict(hook=(215, 233, "인터넷 쇼핑", "사이즈 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("sleep", "sleep"), arm=.42)
party = lambda f: f >= DROP
UP = [0, 1, 1, 2, 1, 2, 3, 2]                                            # half a beat each. Two steps forward


def stage(f):
    if f < DROP: return 0
    if f < V2: return UP[min(7, int((f - DROP) * 2 // P))]
    return min(5, 3 + int((f - V2) // 12))


def hud(d, f, font):
    """How much of you is in them."""
    from PIL import ImageFont
    v = (2, 14, 27, 41, 68, 99)[stage(f)]; t = "0%" if f < TINY else f"{v}%" if f < POP else "터짐"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(24, 40, 120)); d.fontmode = "1"
    d.text((64, 276), "바지", fill=(255, 255, 255), **k); d.text((64 + d.textlength("바지", font=ft) + 32, 276), t, fill=(255, 226, 70) if f >= DROP else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={TINY + 3: 5, DROP: 5, DROP + 1: 3, V2: 5, V2 + 18: 4, V2 + 36: 9, V2 + 37: 6, V2 + 38: 3, OUT: 5, JUMP + 8: 10, JUMP + 9: 7, JUMP + 10: 4, WIN: 4}, flash={TINY: .25, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, POP: .5, OUT: .55, JUMP + 8: .4, WIN: .3})
PULL, PUSH = ((-1.05, -.3, .18), (1.05, -.3, .18)), ((-1.15, -.2, .62), (1.15, -.2, .62))
KNEE, HEAD = ((-.8, -1.1, .15), (.8, -1.1, .15)), ((-.7, -.4, 1.9), (.7, -.4, 1.9))
TWK = [KNEE, KNEE, HEAD, HEAD]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, HL, FT, PC, XS, TG, GM, WR, BT, BTN, ST, RR, BM, HALO, EX, FXX, bum, BLD
    import jeans, town, cast, feast, bum; from street import EX; from outfit import cloth
    FXX = jeans.FX_; B = K.beat; C = cast.Cast(K, P, TWK, DROP); HL, FT = jeans.Hall(K.font), jeans.Fit(K.font); PC = [jeans.Parcel(0, 1.25, .95, "바지", K.font), jeans.Parcel(1, .9, .6), jeans.Parcel(2, 1.0, .8), jeans.Parcel(3, .8, .5), jeans.Parcel(4, 1.1, .55)]
    XS = jeans.Pair("xs", "XS", (110, 160, 250), (62, 104, 206), K.font, .72, 1.05); TG = [jeans.Pair(f"tg{i}", s, c, (255, 255, 255), K.font, w, h) for i, (s, c, w, h) in enumerate((("S", (120, 200, 255), .8, 1.1), ("M", (150, 130, 255), .95, 1.2), ("L", (255, 150, 90), 1.1, 1.3)))]; GM = jeans.Pair("gom", "고무줄", (255, 206, 90), (255, 110, 160), K.font, 1.7, 1.9)
    t, r = K.two; dn = cloth("denim", jeans.DEN); BM = [bum.Bum(t, dn, 1.05), bum.Bum(r, dn, 1.12)]; WR = [jeans.Worn(t), jeans.Worn(r)]
    BTN = K.retro.empty("btn"); BTN["far"] = 9.0; K.retro.ball("btn_b", (.30, .09, .30), cloth("goldb", (255, 214, 80)), BTN, (0, 0, 0), 28, 12); K.smile.put("btn", 0, -.11, 0, .40, BTN)
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.7, (62, 104, 206), (255, 130, 178)); BLD = [ST.com, ST.chick, ST.cu, *ST.flats]; [jeans.Big(h) for h in BLD]; RR = [bum.Rear(h, dn, k, .19) for h, k in zip(BLD, (1.1, 1.05, 1.05, 1, 1, 1, 1, 1))]
    for h in BLD:
        for o in (h.o, *h.o.children_recursive): o["far"] = 8.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 7.0
    sky(K.bpy.data.objects["st_sky"], [(0, (60, 90, 220)), (.5, (130, 140, 250)), (.8, (255, 160, 210)), (1, (255, 214, 190))], 16, (236, 230, 255), 47)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); BTN.location = (70, 0, -30); [b.wag() for b in BM]; [x.at(70, 0, -30, 0, B, 0) for x in (*PC, XS, *TG, GM)]; st = stage(f); show = f >= TINY; [w.on((st if show else -1), f < POP) for w in WR]
    [setattr(o, "hide_render", f < DROP) for b in BM for o in b.o.children_recursive]; HL.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((1, .7, .85), (.5, .7, 1))] * 3, pu=pu); hoist(f, pu)
    elif f < OUT: fit(f, pu)
    else: street(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1)
    if f < TINY:                                                         # the best part of owning anything
        g = f; w = sin(g * 1.2); PC[0].at(0, .3, .10 + .30 * hop(g, 5), 0, B, 0, 1.05, .08 * w); PC[1].at(-1.75, 1.5, 0, 0, B, 0); PC[2].at(1.75, 1.4, 0, 0, B, 0)
        for i, (c, x) in enumerate(((t, -.92), (r, .96))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.2, -6.3, ease(g / 23)), 1.6), (0, 0, 1.32), 42, .03)
    elif f < SAD:                                                        # it is for a tomato, but not this one
        g = f - TINY; u = over(g + 1, 5); XS.at(0, -.1, lerp(1.6, .55, u), 0, B, 0, 1.0); PC[0].at(0, .5, 0, 0, B, 0, .72); q = .05 * sin(g * 2.4) * (g > 8); C.put(t, -.88, "blank", y=-1.1, scale=.98, hands=PUSH); C.put(r, .92, "blank" if g < 9 else "side", y=-1.1, scale=.98, lean=q, z=abs(q), hands=PULL if g > 8 else PUSH); A(f, (0, lerp(-6.8, -6.0, g / 18), 1.55), (0, 0, 1.22), 41, 0)
    elif f < WORD: XS.at(1.0, 1.5, 0, 0, B, 0, .9); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 12, hands=PULL)


def hoist(f, pu):
    """One twerk, one centimetre."""
    t, r = K.two; s = B.sway(f, 2); g = f - DROP; half = (g % (P / 2)) / (P / 2); y = lerp(0, 1, half); cl = g >= 18
    hd = tuple((d * lerp(1.05, 1.2, y), -.2, lerp(.16, .75, y * y)) for d in (-1, 1))
    for i, (c, x) in enumerate(((t, -.76), (r, .80))): bum.rump(C, c, BM[i], f, x, -1.1, 0, 1.12, "twerk", i, turn=pi + (.22, -.22)[i], hands=hd, feet=((-.12, 0, 0, 0), (.12, 0, 0, 0)))
    XS.at(0, 1.2, .55, f, B, 1, 1.1); PC[0].at(0, 1.3, 0, f, B, .4, .85); PC[1].at(-1.75, 1.2, 0, f, B, 1, 1, ph=1); PC[2].at(1.75, 1.0, 0, f, B, 1, 1, ph=2); PC[3].at(-1.75, 1.2, .62 + .3 * B.hop(f, 1), f, B, 1, 1, ph=1.4); PC[4].at(1.75, 1.0, .84 + .3 * B.hop(f, 1), f, B, 1, .9, ph=2.4)
    K.aim(f, ((lerp(-.6, .6, ease(g / 18)) if not cl else -.4 * s), (-7.4 if not cl else -5.7) + .7 * pu, 1.35 if not cl else .95), (0, 0, 1.30 if not cl else .95), 41 if not cl else 42, .035 * s)


def fit(f, pu):
    """Nobody breathe."""
    t, r = K.two; X = FXX; g = f - V2; s = B.sway(f, 2); C.light(f, "party", (X, -1, .8), 1.35, [((1, .7, .85), (.6, .75, 1))] * 3, pu=pu); FT.pose(f, B); st = stage(f); pop = f >= POP; k = 1 if pop else clamp(g / 36); sh = .02 * k * sin(f * 5)
    for i, (c, x) in enumerate(((t, -.80), (r, .84))):
        w = sin(4 * pi * f / P); e = ("wince" if (B.n(f) // 2 + i) % 2 else "blank") if not pop else ("laugh", "tongue")[i]; C.act(c, f, X + x + (.12 * w if not pop else 0) + sh, -.7, .28, .5, 1.18 + (.06 * k if not pop else 0), e=e, i=i, lean=.12 * w * (not pop), hands=PULL if not pop else WOO); c.root.scale[0] *= 1 + .10 * k * (not pop); BM[i].wag(w, -w)
    [q.at(X + x, 1.9, .05, f, B, 1, 1.15) for q, x in zip((XS, *TG), (-2.1, -.72, .72, 2.1))]
    if not pop: j = .03 + .05 * k; BTN.location = (X + .02 + j * sin(f * 4.1), -2.0, .44 + .10 * k + j * cos(f * 5.3)); BTN.scale = (.82 + .30 * k,) * 3; BTN.rotation_euler = (0, .2 * sin(f * 3), 0)
    else: q = (f - POP) / 9; BTN.location = (X + .5 * sin(q * 5), lerp(-2.0, -7.3, q ** .8), lerp(.45, 1.75, q) + .5 * sin(pi * q)); BTN.rotation_euler = (0, q * 9, 0); BTN.scale = (1.3,) * 3
    K.aim(f, (X + .25 * s, lerp(-7.6, -6.7, ease(g / 36)) - (.9 * over(f - POP + 1, 5) if pop else 0) + .6 * pu, 1.55), (X, 0, 1.38), 41, .03 * s)


def street(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f, 2); g = f - OUT; COL = [((1, .6, .85), (.5, .7, 1)), ((1, .85, .45), (.6, .6, 1)), ((1, .6, .7), (.5, .9, 1))]; ST.moon.location = (EX + 3.4, 26, 21); ST.moon.rotation_euler = (0, .25 * s, 0); [q.location.__setitem__(2, -20) for i, q in enumerate(ST.tree)]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
    if f >= WIN:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); [q.wag() for q in RR]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); GM.at(EX, y, lerp(-2.8, 0, u), f, B, .7, .98, wide=.16 + .16 * sin(2 * pi * f / P)); [bum.rump(C, c, BM[i], f, EX + x, y - .7, 0, .86, "twerk", i, turn=pi if (g // 18) % 2 == i else .0, hands=KNEE) for i, (c, x) in enumerate(((t, -1.42), (r, 1.42)))]
        HALO[0].location = (EX, y + 1.0, 1.5 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(6.0, 7.2, u) + pu, 1.55), (EX, y, 1.75), 36, .03 * s); return
    D = [(0, 0), (-4.9, .6), (4.9, .6)] + [((i - 2) * 4.9 , 8.5 + i % 2) for i in range(5)]; j = f - JUMP; v = clamp(j / 9); air = 0 <= j < 9; hh = 4 * v * (1 - v)
    for i, (h, (x, y)) in enumerate(zip(BLD, D)):
        col = round((x + 9.8) / 4.9); ph = f - 1.1 * col if f < JUMP else f; dr = clamp((g - 2 * col) / 5) if f < JUMP else 1; deep = .82 + .10 * sin(4 * pi * (ph / 2) / P); sq = lerp(1, deep, dr) * (1 + .22 * hh)
        bum.heave(h, RR[i], ph, P, x, y, (4.0 if i < 3 else 2.6) * hh, "twerk", i, 0, sq, ((.15, .15) if (f // 18) % 2 == 0 else (1.2, 1.2)) if not air else (1.3, 1.3), 1.05 if i < 3 else 1.5, 0 if air else 1); w = sin(2 * pi * ph / P); h.o.rotation_euler[0] = 0 if air else .10 + .11 * w; [RR[i].wag(1.35 * w, 1.35 * sin(2 * pi * ph / P + .9), .2, .5 + .7 * max(0, w))] if not air else RR[i].wag(.6, .6)
        q = clamp((j - 9) / 7) if j >= 9 else 1; h.o.scale[2] *= 1 - .22 * (1 - q) * cos(q * 7) if j >= 9 else 1
    ST.hold(); jolt = exp(-max(0, j - 9) * .35) if j >= 9 else 0
    [c.at((-3.4, 3.4)[i], -4.6, B.hop(f + 3 * i, .5) + 3.2 * jolt * abs(sin((j - 9) * .5)), .5 * (-1) ** (i + 1), .1 * s + 1.2 * jolt * sin(j)) for i, c in enumerate(ST.cars)]; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
    for i, (c, d) in enumerate(((t, 1), (r, -1))): p = M @ Vector((d * .95, 0, ST.com.h + .10)); (C.act(c, f, p.x, p.y, p.z + 1.4 * hh, 0, 1.55, i=i, yaw=pi, hands=WOO) if air else bum.rump(C, c, BM[i], f, p.x, p.y, p.z, 1.55, "twerk", i, hands=KNEE if (f // 18) % 2 == 0 else HEAD))
    q = f - OUT
    if q < 16: BTN.location = (EX + lerp(-1, 3.4, q / 16), lerp(-14, 24, q / 16), lerp(3, 21, q / 16)); BTN.scale = (3.4,) * 3; BTN.rotation_euler = (0, q * .9, 0)
    C.light(f, "night", (EX, -3, 3), 2.7, COL, pu=pu); w = ease((g - 14) / 26); K.aim(f, (EX + lerp(-4.6, 0, w) + (lerp(0, 2.5, ease((g - 45) / 60))), lerp(-15.0, -20.6, w) + 1.5 * pu, lerp(2.4, 4.4, w)), (EX + lerp(-3.4, 0, w), 0, lerp(3.4, 4.9, w)), lerp(38, 35, w), .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
