"""EP16, fish bread. "붕어빵 천 원어치 주세요~!!" and it is one fish. 129 BPM (P=7), 21 s. Baile funk, and the first of the five bum dances: the tail.
First verse: they wag like the bread does. Second: head first or tail first, and nobody has ever changed their mind. Third: the buildings go through the iron and come out as fish."""
import studio
from studio import *
P, END = 7, 315
ONE, SAD, WORD, BUILD, DROP, TURN, V2, OUT, BAKE, SCH, WIN = 28, 44, 67, 78, 84, 112, 140, 182, 196, 210, 273
SHOTS = {0, ONE, SAD, WORD, BUILD, DROP, TURN, V2, OUT, SCH, WIN, END}
SUBS = []
CAPTIONS = [(0, ONE, "붕어빵 천 원어치", 132, WH), (0, ONE, "주세요~!!", 176, WH), (ONE, SAD, "(한 마리 줌)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, TURN, "(꼬리 터는 중)", 124, Y), (V2 + 1, V2 + 24, "(인류 최대 난제)", 124, Y), (OUT + 1, OUT + 27, "(건물 굽는 중)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "종이봉투", 170, Y)]
SAYS = [(3, ONE - 1, "네~ ㅋㅋ", "crt", 3.3), (ONE + 6, SAD, "나 혼자임 ㅋㅋ", "fsh0_m", .75), (TURN + 2, V2 - 1, "어디부터 먹게?", "fsh0_m", 1.1), (V2 + 4, V2 + 22, "머리부터지 ㅋㅋ", "tori_mesh", 1.5), (V2 + 23, OUT - 1, "꼬리가 근본임", "rella_mesh", 1.6), (SCH + 6, SCH + 28, "나 천 원임 ㅋㅋ", "hcom", 5.6), (SCH + 32, SCH + 56, "나도 한입만", "hchk", 4.6), (WIN + 12, END, "벌써 식음 ㅋㅋ", "bag", 2.7)]
CUT = dict(hook=(231, 249, "붕어빵", "머리부터? 꼬리부터?"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """The count. It is always this close."""
    from PIL import ImageFont
    a = 50 + round(6 * sin(int(f // P) * 2.1) + 3 * sin(int(f // P) * .9)) if f >= DROP else 50; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(24, 24, 80)); d.fontmode = "1"
    d.text((64, 276), f"머리 {a}", fill=(130, 200, 255), **k); x = 64 + d.textlength("머리 00", font=ft) + 34; d.text((x, 276), ":", fill=(255, 255, 255), **k); d.text((x + 50, 276), f"{100 - a} 꼬리", fill=(255, 150, 130), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={ONE + 4: 5, DROP: 5, DROP + 1: 3, TURN: 4, V2: 5, V2 + 21: 5, OUT + 7: 7, OUT + 8: 4, BAKE: 6, SCH: 8, SCH + 1: 5, SCH + 35: 5, WIN: 4}, flash={ONE: .25, WORD: .3, DROP: .55, DROP + 1: .2, TURN: .3, V2: .5, OUT: .55, SCH: .5, WIN: .3})
FA, FB = ((-1.5, -.2, .55), (1.5, -.2, .55)), ((-1.45, -.2, .20), (1.45, -.2, .20)); GA, GB = ((-.3, -.5, 2.1), (.3, -.5, 2.1)), ((-1.3, -.4, 1.5), (1.3, -.4, 1.5))
SWIM = [FA, FB, FA, FB, GA, GB, GA, GB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, CT, FI, VS_, IR, BG, ST, FN, BM, HALO, chief, staff, EX, VX, bum
    import stall, town, cast, feast, office, bum; from street import EX; from outfit import cloth
    VX = stall.VX; B = K.beat; C = cast.Cast(K, P, SWIM, DROP); chief = K.boss(); chief.ARM = .36; CT, VS_, IR, BG = stall.Cart(K.font), stall.Versus(K.font), stall.Iron(), stall.bag(K.font); FI = [stall.Fish(f"fsh{i}") for i in range(5)]
    t, r = K.two; BM = [bum.Bum(t, cloth("bma", (255, 206, 84), (236, 56, 60), 16, 6)), bum.Bum(r, cloth("bmb", (255, 130, 170), (255, 255, 255), 16, 6), 1.08)]
    staff = [office.Staff("leek", "leek", (60, 130, 240)), office.Staff("onion2", "onion2", (60, 130, 240)), office.Staff("egg", "egg", (236, 56, 60)), chief]
    for c in staff: c.ARM = .36
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.6, (60, 130, 240), (255, 206, 84)); FN = [stall.Fin(ST.com), stall.Fin(ST.chick, -1), stall.Fin(ST.cu)] + [stall.Fin(h, (-1, 1)[i % 2]) for i, h in enumerate(ST.flats)]
    for h in (ST.com, ST.chick, ST.cu, *ST.flats):
        for o in (h.o, *h.o.children_recursive): o["far"] = 6.0
    for c in (*K.two, *staff):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 4.0
    sky(K.bpy.data.objects["st_sky"], [(0, (20, 26, 96)), (.5, (54, 52, 160)), (.8, (150, 90, 190)), (1, (255, 160, 130))], 14, (110, 110, 220), 91); BLD.extend([ST.com, ST.chick, ST.cu, *ST.flats])


BLD = []


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    C.gone(*staff); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); BG.at(70, 0, -30, 0, B, 0); [b.wag() for b in BM]; [x.at(70, 0, -30, 0, B) for x in FI]; IR.o.location.z = -30
    if f < V2: CT.pose(f, B, a); CT.snow(f, y=-3.0 if f < SAD or f >= DROP else 1.2)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.2, [((1, .7, .3), (.4, .6, 1))] * 3, pu=pu); tails(f, pu)
    elif f < OUT: versus(f, pu)
    else: bake(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.2, q=1)
    if f < ONE:
        g = f; w = sin(g * 1.2); FI[1].at(-.95, 1.35, 1.25, f, B, .8, .5); FI[2].at(.95, 1.35, 1.25, f + 3, B, .8, .5, -1)
        for i, (c, x) in enumerate(((t, -.68), (r, .72))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-8.2, -7.3, ease(g / 26)), 1.9), (0, 0, 1.75), 42, .03)
    elif f < SAD:                                                        # there it is. All of it
        g = f - ONE; u = over(g + 1, 5); FI[0].at(0, -.2, 1.0 + 1.6 * (1 - u), 0, B, .72, 0)
        C.put(t, -.66, "blank", y=-1.0, scale=.95, yaw=-.25); C.put(r, .70, "blank" if g < 9 else "side", y=-1.0, scale=.95, yaw=.25); A(f, (0, lerp(-6.4, -5.7, g / 16), 1.45), (0, 0, 1.22), 40, 0)
    elif f < WORD: FI[0].at(.9, .5, .2, 0, B, 1.0, 0); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 13)


def tails(f, pu):
    t, r = K.two; s = B.sway(f)
    if f < TURN:
        g = f - DROP; [x.at(*p, f, B, k, 1, fl, ph=i) for i, (x, p, k, fl) in enumerate(zip(FI, ((0, .4, 0), (-.95, 1.35, 1.25), (.95, 1.35, 1.25), (-2.0, .2, 0), (2.0, .2, 0)), (1.0, .85, .85, 1.15, 1.15), (1, 1, -1, 1, -1)))]
        back = g >= 14; [bum.rump(C, c, BM[i], f, x, -1.0, 0, 1.08, "tail", i, turn=pi if back else 0) for i, (c, x) in enumerate(((t, -.68), (r, .72)))]; K.aim(f, (lerp(-.8, .8, ease(g / 28)), -7.8 + pu, 1.7), (0, 0, 1.55), 41, .04 * s)
    else:                                                                # close. You asked for this
        g = f - TURN; FI[0].at(0, .55, .75, f, B, 1.6); [x.at(*p, f, B, 1.1, 1, fl, ph=i) for i, (x, p, fl) in enumerate(zip(FI[1:3], ((-1.9, .5, 0), (1.9, .5, 0)), (1, -1)))]
        [bum.rump(C, c, BM[i], f, x, -1.5, 0, 1.1, "tail", i, turn=pi + (.35, -.35)[i] * s) for i, (c, x) in enumerate(((t, -.62), (r, .66)))]; K.aim(f, (.4 * s, -5.9 + pu, 1.15), (0, 0, 1.12), 42, -.05 * s)


def versus(f, pu):
    t, r = K.two; X = VX; g = f - V2; s = B.sway(f, 2); C.light(f, "party", (X, -1, .6), 1.35, [((.4, .6, 1), (1, .45, .4))] * 3, pu=pu); VS_.pose(f, B); FI[0].at(X, .9, .15, f, B, 2.1); w = g >= 21
    for i, (c, x) in enumerate(((t, -.95), (r, .98))):                   # whoever is talking faces us, the other one answers with the other end
        if (i == 1) == w: C.act(c, f, X + x, -1.2, 0, 1, 1.12, i=i)
        else: bum.rump(C, c, BM[i], f, X + x, -1.2, 0, 1.12, "tail", i, turn=pi)
    [C.act(c, f, X + x, y, 0, 1, sc, i=i + 2) for i, (c, x, y, sc) in enumerate(zip(staff, (-2.5, -1.75, 2.45, 1.8), (.2, 1.3, .2, 1.4), (1.1, 1.0, 1.0, 1.0)))]; K.aim(f, (X + lerp(-1.0, 1.0, ease((g - 15) / 12)), -8.6 + pu, 2.1), (X, 0, 2.3), 40, .04 * s)


def bake(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .6, .3), (.4, .6, 1)), ((1, .85, .30), (.6, .5, 1)), ((1, .5, .4), (.4, .8, 1))]; ST.moon.location.z = 21; ST.moon.location.x = EX + 3.0; [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); [c.at(0, 0, -40) for c in ST.cars]; CT.snow(f, EX, 30, 18, -8, 2.4); com = ST.com; fish = f >= SCH; [n.bake(fish) for n in FN]; w = B.sway(f, 2)
    if f < WIN and not fish:                                             # in, shut, count to seven
        h = g; IR.o.location.z = 0; k = 0 if g < 5 else 1; u = 1 if g < 4 else 1 - ease((g - 4) / 3) if g < BAKE - OUT + 5 else ease((g - (BAKE - OUT + 5)) / 9); IR.shut(max(0, u)); j = .10 * sin(g * 2.6) if 7 <= g < 19 else 0; IR.o.rotation_euler = (0, j, 0)
        z = 1.05 + max(0, 9 - g * 3.2) if g < 7 else 1.05; q = 1 if g < 4 else .12; com.pose(0, 0, 1, 0, q, 0, 0, (1.2, 1.2), 0, .02); com.o.location.z = z; com.o.scale = (1.0, 1.0, q); [setattr(o, "hide_render", True) for o in (*com.legs, *com.feet)]
        if 6 <= g: com.o.location.z = -30
        for i, h_ in enumerate((ST.chick, ST.cu)): h_.pose((-5.4, 5.4)[i], 1.5, 1, B.hop(f + 3 * i, 1.4), B.sq(f, .8), .10 * w, 0, (.9, .9), 0, 1.3)
        for i, h_ in enumerate(ST.flats): h_.pose((i - 2) * 4.5, 9.5, .6, B.hop(f + i, 1.2), B.sq(f, .8), .05 * w, 0, (.9, .9), 0, 1.4)
        for i, (c, x) in enumerate(((t, -1.5), (r, 1.5))): C.act(c, f, EX + x, -4.4, .1, 1, 1.5, i=i, hands=WOO, e=("laugh", "tongue"))
        ST.hold(); C.light(f, "night", (EX, -2, 3), 2.6, COL, pu=pu); K.aim(f, (EX + lerp(-2, 2, g / 28), -21 + 2 * pu, 5.6), (EX, 0, 4.4), 35, .03 * s); return
    if f < WIN:                                                          # a school of buildings
        g = f - SCH; v = sin(2 * pi * f / P); D = [(0, 0), (-5.0, 1.6), (5.0, 1.6)] + [((i - 2) * 4.7, 8.5 + i % 2) for i in range(5)]; e = over(g + 2, 7)
        for i, (h, (x, y)) in enumerate(zip(BLD, D)):
            d = -1 if i % 2 else 1; j = 2.0 * B.hop(f + (i % 3), 1); h.pose(x + .5 * d * w, y, 1, j + (3.0 * sin(pi * clamp(g / 9)) if i == 0 else 0), B.sq(f, .9) * (e if i == 0 else 1), .16 * v * d * .6, .22 * v * d, (.75 + .5 * w * d, .75 - .5 * w * d), 0, 1.4); FN[i].wag(v * d)
        ST.hold(); M = Matrix.LocRotScale(com.o.location, com.o.rotation_euler, com.o.scale); FN[0].t.hide_render = True
        for i, (c, d) in enumerate(((t, -1.0), (r, 1.0))): v_ = M @ Vector((d, -.5, com.h + .10)); bum.rump(C, c, BM[i], f, v_.x, v_.y, v_.z, 1.6, "tail", i, turn=pi if (g // 14) % 2 else 0)
        C.light(f, "night", (EX, -1, 4), 2.7, COL, pu=pu); u = ease(g / 63); K.aim(f, (EX + lerp(4, -4, u), lerp(-24, -20, u) + 2 * pu, 5.0), (EX + .5 * w, 0, 5.6), 34, .04 * s)
    else:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); [n.wag(sin(2 * pi * f / P)) for n in FN]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); BG.at(EX, y, lerp(-2.6, 0, u), f, B, 1.0, 1.08); BG.arm.at(.7 + .8 * w, .7 - .8 * w); FI[0].at(EX, y + .1, 1.75 + .1 * B.hop(f, 1) + lerp(-2.6, 0, u), f, B, .75)
        [bum.rump(C, c, BM[i], f, EX + x, y - .5, 0, .9, "tail", i, turn=pi if (g // 14) % 2 == i else 0) for i, (c, x) in enumerate(((t, -1.22), (r, 1.22)))]; HALO[0].location = (EX, y + 1.0, 1.5 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.8, 6.9, u) + pu, 1.5), (EX, y, 1.72), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
