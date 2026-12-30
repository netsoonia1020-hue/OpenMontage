"""EP15, the family holiday. "저희 왔어요~!!" and three questions land on them. 112 BPM (P=8), 22 s. Jajinmori with a kick drum under it: janggu, kkwaenggwari, taepyeongso.
First verse: they cannot hear a thing. Second: yut, loser does the dishes. Third: the buildings hold hands and run in a circle under the moon, and the company has a ribbon hat."""
import studio
from studio import *
P, END = 8, 312
ASK, SAD, WORD, BUILD, DROP, V2, OUT, IN_, FAST, WIN = 20, 38, 61, 72, 80, 128, 176, 208, 240, 272
SHOTS = {0, ASK, SAD, WORD, BUILD, DROP, 104, V2, OUT, IN_, FAST, WIN, END}
SUBS = []
CAPTIONS = [(0, ASK, "저희", 132, WH), (0, ASK, "왔어요~!!", 176, WH), (ASK, SAD, "(3초 만에)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, 104, "(안 들림)", 124, Y), (V2 + 1, V2 + 22, "(설거지 내기)", 124, Y), (OUT + 1, OUT + 28, "(건물도 명절임)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 9, END, "잔소리 메뉴판", 170, Y)]
SAYS = [(3, ASK - 1, "어 왔어? ㅋㅋ", "pump", 1.5), (ASK + 7, SAD, "그래서 언제? ㅋㅋ", "ask1", 2.1), (106, V2 - 1, "한 살 더 먹음 ㅋㅋ", "tgk", .9), (V2 + 24, V2 + 34, "아 ㅋㅋ", "yut1", 1.5), (V2 + 40, OUT - 1, "설거지 ㅅㄱ", "yut2", 1.6), (OUT + 8, OUT + 30, "손에 땀 뭐임 ㅋㅋ", "hap1", 4.6), (IN_ + 4, IN_ + 26, "나 어지러움 ㅋㅋ", "hap1", 5.2), (WIN + 13, END, "선불임 ㅋㅋ", "mnu", 3.0)]
CUT = dict(hook=(248, 264, "명절에", "집 가면 특"), y=404, seg=[(0, END)])
KIT = dict(looks=("hanbok", "hanbok"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """How many times they have been asked."""
    from PIL import ImageFont
    v = 0 if f < ASK else 1 + (f - ASK) // 4 if f < SAD else 5 if f < DROP else 5 + (f - DROP) // 4 if f < WIN else 0; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(90, 14, 40)); d.fontmode = "1"
    d.text((64, 276), "잔소리", fill=(255, 255, 255), **k); d.text((64 + d.textlength("잔소리", font=ft) + 36, 276), f"{int(v)}콤보" if f < WIN else "완납", fill=(255, 216, 80) if v or f >= WIN else (190, 255, 210), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={ASK + 2: 6, ASK + 6: 6, ASK + 10: 7, DROP: 5, DROP + 1: 3, 104: 4, V2 + 8: 6, V2 + 24: 6, V2 + 40: 8, V2 + 41: 5, OUT: 6, IN_: 5, FAST: 7, FAST + 1: 4, WIN: 4}, flash={ASK: .25, WORD: .3, DROP: .55, DROP + 1: .2, 104: .3, V2: .5, OUT: .55, IN_: .3, FAST: .4, WIN: .3})
# shoulders, mostly. Then the arm goes over the head, slowly for once
SA, SB = ((-1.35, -.4, 1.05), (.95, -.9, .35)), ((-.95, -.9, .35), (1.35, -.4, 1.05)); OA, OB = ((-.30, -.4, 2.15), (1.5, -.3, .95)), ((-1.5, -.3, .95), (.30, -.4, 2.15)); W1, W2 = ((-1.5, -.3, 1.25), (1.5, -.3, 1.25)), ((-1.5, -.3, .75), (1.5, -.3, .75))
DEONG = [SA, SB, SA, SB, OA, OA, OB, OB, W1, W2, W1, W2, OA, OB, W1, W1]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
REST = ((-1.25, -.7, .25), (1.25, -.7, .25))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RM, YT, GR, AK, MN, ST, HALO, chief, staff, EX, YX, tube_
    import holiday, town, cast, feast, office; from street import EX
    YX = holiday.YX; tube_ = K.retro.set_tube; B = K.beat; C = cast.Cast(K, P, DEONG, DROP); chief = K.boss(); chief.ARM = .36; RM, YT, GR, MN = holiday.Room(K.font), holiday.Yut(K.font), holiday.Green(), holiday.menu(K.font); GR.pose(0, B); AK = [holiday.ask(i, t, c, K.font) for i, (t, c) in enumerate((("취업은?", (32, 178, 160)), ("결혼은?", (232, 44, 70)), ("연봉은?", (110, 80, 230))))]
    g = K.retro.empty("gat", chief.body); g.location = (0, .05, .70); bk = holiday.cloth("tyre", (54, 46, 78)); K.retro.lathe("gat_a", [(.74, 0), (.72, .03), (.32, .05), (.27, .42), (.001, .44)], bk, g, 40)
    staff = [office.Staff("leek", "leek", (255, 116, 150)), office.Staff("onion2", "onion2", (255, 206, 84)), office.Staff("egg", "egg", (32, 178, 160))]
    for c in staff: c.ARM = .36
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.75, (232, 44, 70), (255, 206, 84))
    for h in (ST.com, ST.chick, ST.cu, *ST.flats):
        for o in (h.o, *h.o.children_recursive): o["far"] = 6.0
    for c in (*K.two, chief):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 4.0
    sky(K.bpy.data.objects["st_sky"], [(0, (20, 22, 90)), (.5, (44, 50, 160)), (.8, (110, 80, 200)), (1, (240, 130, 150))], 14, (90, 96, 210), 51)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    C.gone(chief, *staff); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); MN.at(70, 0, -30, 0, B, 0); [m.at(70 + 2 * i, 0, -30, 0, B, 0) for i, m in enumerate(AK)]; [m.arm.at(.4, .4) for m in AK]
    if f < V2: RM.pose(f, B, a)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.2, [((1, .4, .4), (.4, 1, .85))] * 3, pu=pu); deaf(f, pu)
    elif f < OUT: yut(f, pu)
    else: ring(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.2, q=1)
    if f < SAD: C.put(chief, 0, "smug" if f >= ASK else "laugh", y=2.35, z=.55 + .10 * hop(f, 5), scale=1.05, hands=WOO if f < ASK else REST)
    if f < ASK:
        g = f; w = sin(g * 1.2)
        for i, (c, x) in enumerate(((t, -.72), (r, .76))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.34 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.2, -6.2, ease(g / 19)), 1.6), (0, 0, 1.42), 42, .03)
    elif f < SAD:                                                        # one, two, three
        g = f - ASK; n = 0
        for i, (m, x) in enumerate(zip(AK, (-1.32, 1.32, 0))):
            q = g - 4 * i + 2
            if q > 0: z = 5.0 * (1 - ease(q / 3)) if q < 3 else .16 * hop(q - 3, 5); n = i + 1; k = (0, 1, 2)[i]; m.at(x, (.9, .85, 1.3)[i], (.75, .75, 2.15)[i] + z, 0, B, 0, (1.05, 1.05, 1.2)[i], .05 * sin(q), 1 - .25 * exp(-(q - 3) * .5) if q >= 3 else 1.1); m.arm.at(.5 + .7 * sin(g * .9 + i), .5 - .7 * sin(g * .9 + i))
        s_ = {0: 1.08, 1: .9}.get((g + 2) % 4, 1) if g < 12 else 1; [C.put(c, x, "blank" if g < 11 + i * 2 else "side", y=-1.1, scale=1.0, squash=s_) for i, (c, x) in enumerate(((t, -.66), (r, .70)))]; A(f, (0, lerp(-8.3, -7.7, g / 18), 1.9), (0, 0, 1.78), 40, 0)
    elif f < WORD: C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + (f - BUILD), 13, hands=W2)


def deaf(f, pu):
    t, r = K.two; s = B.sway(f)
    if f < 104:                                                          # a wall of questions, and not one of them heard
        for i, (m, x) in enumerate(zip(AK, (-1.55, 1.55, 0))): m.at(x, (.7, .7, 1.2)[i], (.85, .85, 2.35)[i], f, B, 1.1, (1.05, 1.05, 1.2)[i]); m.arm.at(.6 + .7 * B.sway(f, 1, i), .6 - .7 * B.sway(f, 1, i))
        [C.act(c, f, x, -.95, 0, 1, 1.08, i=i) for i, (c, x) in enumerate(((t, -.72), (r, .74)))]; K.aim(f, (lerp(-.9, .9, ease((f - DROP) / 24)), -8.2 + pu, 1.9), (0, 0, 1.80), 41, .04 * s)
    else:                                                                # the table has got up as well
        [C.act(c, f, x, y, 0, 1, sc, i=i + 2) for i, (c, x, y, sc) in enumerate(((staff[0], -2.0, .5, 1.1), (staff[1], 2.0, .5, 1.1), (chief, 0, 2.5, 1.35)))]; [C.act(c, f, x, -1.15, 0, 1, 1.05, i=i) for i, (c, x) in enumerate(((t, -.80), (r, .82)))]; K.aim(f, (.5 * s, -8.0 + pu, 2.4), (0, 0, 1.42), 41, -.05 * s)


def yut(f, pu):
    t, r = K.two; X = YX; g = f - V2; s = B.sway(f); u = (g % 16) / 16; C.light(f, "party", (X, -1, .6), 1.3, [((1, .7, .3), (1, .4, .5))] * 3, pu=pu); YT.pose(f, B, g, P)
    for i, (c, x) in enumerate(((t, -.80), (r, .82))): C.act(c, f, X + x, -1.2, 0, 1, 1.05, i=i, hands=WOO if u < .4 else None, e="blank" if u < .4 and g < 32 else ("laugh", "tongue"))
    [C.act(c, f, X + x, .9, 0, 1, sc, i=i + 2) for i, (c, x, sc) in enumerate(((staff[2], -2.75, 1.0), (chief, 2.75, 1.15)))]; K.aim(f, (X + .5 * s, -8.8 + pu, 2.35), (X, 0, 2.55), 40, .04 * s)


def ring(f, pu):
    """Ganggangsullae. Hold hands, do not let go, and somebody has to be in the middle."""
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .45, .4), (1, .85, .4)), ((1, .85, .30), (.4, .7, 1)), ((1, .4, .55), (.4, 1, .9))]; ST.moon.location.z = -60; [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); [c.at(0, 0, -40) for c in ST.cars]; GR.pose(f, B)
    H = [ST.chick, ST.flats[0], ST.cu, ST.flats[1], ST.flats[3], ST.flats[4]]; Kk = [.95, .56, .95, .56, .56, .56]; ST.flats[2].pose(0, 60)
    if f < WIN:
        th = (g * .035 if g < 32 else 1.12 - (g - 32) * .035 if g < 64 else (g - 64) * .085) + .5; inn = (.5 - .5 * cos(2 * pi * (g - 32) / (P * 2))) if 32 <= g < 64 else 0; R = 9.6 - 2.6 * inn; d = -1 if 32 <= g < 64 else 1; Z0 = .55; Pz = []
        for i, (h, k) in enumerate(zip(H, Kk)):
            a = th + i * pi / 3; x, y = R * cos(a), 2 + R * .82 * sin(a); ph = 2 * pi * f / (P * 2) + i * pi; hp = 1.3 * B.hop(f, 1); h.pose(x, y, 1, hp, B.sq(f, .8), -.12 * d * sin(a), 0, (.8, .8), 0, 1.5, None, (ph, -d * sin(a), d * cos(a) * .8, .8, .8)); S = h.o.scale.copy(); h.o.scale = S * k; h.o.location = (EX + x, y, Z0 + (1.5 + hp) * k); Pz.append((h, k, Vector((EX + x, y, h.o.location.z + h.h * k * .52))))
        for i, (h, k, p) in enumerate(Pz):                               # hands meet half way, and everybody's go up together
            M = Matrix.LocRotScale(h.o.location, h.o.rotation_euler, h.o.scale).inverted(); up = .9 * (.5 + .5 * B.sway(f, 2)) + 1.4 * inn; nb = sorted((Pz[i - 1][2], Pz[(i + 1) % 6][2]), key=lambda q: q.x)
            for j, q in enumerate(nb):
                w = (p + q) / 2 + Vector((0, 0, up)); e = M @ w; sd = (-1, 1)[j]; a_ = (sd * h.w * .49, -.3, h.h * .52); tube_(h.arms[j], [a_, tuple((u + v) / 2 for u, v in zip(a_, e)), tuple(e)]); h.hands[j].location = e
        com = ST.com; sw = B.sway(f, 2); com.pose(0, 2, 1, 0, B.sq(f, .8), .10 * sw, .25 * s, (.55 + .5 * sw, .55 - .5 * sw), 0, .9); com.o.scale = com.o.scale * .80; com.o.location = (EX, 2, 4.1 + (.9 + .8 * B.hop(f, 1)) * .80); ST.hold(); M = Matrix.LocRotScale(com.o.location, com.o.rotation_euler, com.o.scale); top = M @ Vector((0, 0, com.h + .1)); GR.ribbon(f, top.x, top.y + .5, top.z, 5.6 if g >= 64 else 4.2, 2 * pi * f / (P * 1.0) * (1 if g >= 64 else .5) * d)
        for i, (c, dx) in enumerate(((t, -1.35), (r, 1.35))): v = M @ Vector((dx, -.75, com.h + .1)); C.act(c, f, v.x, v.y, v.z, 1, 1.45, i=i)
        C.light(f, "night", (EX, -1, 5), 2.9, COL, pu=pu)
        if g < 32: K.aim(f, (EX + lerp(-5, 3, ease(g / 32)), -26 + 2 * pu, 13.5), (EX, 2, 6.2), 33, .03 * s)
        elif g < 64: K.aim(f, (EX + 3 * s, -24 + 2 * pu, 18.0 - 2 * inn), (EX, 2, 5.0), 33, -.03 * s)
        else: u = ease((g - 64) / 30); K.aim(f, (EX + lerp(-2, 2, u), lerp(-23, -17.5, u) + 2 * pu, lerp(11, 9.5, u)), (EX, 2, lerp(7.6, 9.4, u)), 33, .04 * s)
    else:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; [h.pose(60, 40) for h in H]; GR.rb.location.z = -80; GR.hat.location.z = -80; GR.tb.location.z = -20; ST.dance(f, 1); [setattr(h.o.location, "z", h.o.location.z + .5) for h in (ST.com, ST.chick, ST.cu)]; ST.hold(); ST.moon.location.z = -60; Z = .55; C.light(f, "night", (EX, y, .5), 1.3, COL, pu=pu)
        [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); MN.at(EX, y, Z + lerp(-2.8, 0, u), f, B, 1.0, 1.08); MN.arm.at(.7 + .8 * s, .7 - .8 * s); [C.act(c, f, EX + x, y - .6, Z, 1, .86, i=i) for i, (c, x) in enumerate(((t, -1.25), (r, 1.25)))]
        HALO[0].location = (EX, y + .8, Z + 1.5 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(6.0, 7.1, u) + pu, Z + 1.55), (EX, y, Z + 1.62), 36, .03 * s); return
    GR.rb.location.z = 0; GR.tb.location.z = .5


if __name__ == "__main__": main(sys.modules["__main__"])
