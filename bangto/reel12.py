"""EP12, the stock market. "떡상 가즈아~!!" and it turns blue the moment they buy. 129 BPM (P=7), 532 poses = 35.5 s. Phonk: a cowbell that sounds like bad news, and a dance that goes up, up, up, down.
First verse: on the chart itself. Second: through the floor, and the next one, and the next one; people live there. Third: the chart was a roller coaster and the buildings had tickets."""
import studio
from studio import *
P, END = 7, 532
BUY, FALL, BOT, FACES, CRY, SAD, WORD, BUILD, DROP, EQ, V2, OUT, TOP, WIN, HOME = 27, 41, 57, 71, 84, 91, 114, 123, 136, 192, 248, 332, 374, 444, 496
SHOTS = {0, BUY, FALL, BOT, FACES, CRY, WORD, BUILD, DROP, EQ, V2, OUT, WIN, HOME, END}
SUBS = []
CAPTIONS = [(0, BUY, "떡상", 132, WH), (0, BUY, "가즈아~!!", 176, WH), (BUY + 1, FALL, "(방금 삼)", 124, Y), (FALL + 1, BOT, "(사자마자)", 124, Y), (BOT + 1, FACES, "(여기가 바닥인 듯)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD + 3, "춤을 춰!!!", 124, Y), (DROP + 1, DROP + 28, "(물타는 중)", 124, Y), (V2 + 1, V2 + 26, "(지하실 입장)", 124, Y), (OUT + 1, OUT + 28, "(건물도 물림)", 124, Y), (WIN + 1, HOME, "오늘의 1등", 124, WH), (WIN + 11, HOME, "지하실", 170, Y), (HOME + 1, END, "(팔자마자 오름)", 124, WH)]
SAYS = [(BUY + 2, FALL, "나만 믿어 ㅋㅋ", "cd3", .6), (FALL + 5, BOT, "잘 가 ㅋㅋ", "cd4", .3), (BOT + 3, FACES, "거기 바닥임? ㅋㅋ", "cd1", .5), (DROP + 24, DROP + 48, "더 부어 ㅋㅋ", "wcan", .75), (EQ + 2, EQ + 26, "곧 오름 ㅋㅋ", "cd1", .5), (EQ + 29, V2 - 1, "3년째 곧임", "cd5", .5), (V2 + 8, V2 + 26, "어서 와 ㅋㅋ", "leek", 1.5), (V2 + 34, V2 + 52, "나 3년째 여기 삼", "egg", 1.35), (V2 + 62, OUT - 1, "나도 물림 ㅋㅋ", "pump", 1.45), (OUT + 8, OUT + 30, "안전바 없음?", "hcom", 6.6), (TOP + 4, TOP + 22, "내려줘 ㅋㅋ", "hcu", 3.8), (TOP + 28, TOP + 48, "본전 오면 내림", "hchk", 4.2), (WIN + 16, HOME - 4, "밑에 더 있음 ㅋㅋ", "bsm", 2.0), (HOME + 9, END, "어디 감? ㅋㅋ", "cd3", .5)]
KIT = dict(looks=("suit", "polka"), arm=.42)
CUT = dict(hook=(378, 399, "내가 사면", "무조건 떨어짐"), seg=[(0, 27), (41, 57), (91, 130), (140, 189), (252, 301), (336, 434), (448, 490)])
party = lambda f: DROP <= f < HOME
RATE = [(0, 1.2), (20, 30.0), (BUY, 30.0), (FALL - 1, 30.0), (FALL + 4, -12.0), (BOT, -47.0), (CRY, -47.2), (DROP, -48), (DROP + 30, -39), (EQ, -58), (V2, -61), (V2 + 28, -74), (V2 + 56, -88), (OUT, -96), (TOP, -9.0), (TOP + 26, -83), (TOP + 40, -60), (TOP + 55, -92), (WIN, -99.0), (WIN + 20, -99.9), (HOME, -99.9)]


def rate(f):
    if f >= HOME: return lerp(0, 300.0, ease((f - HOME - 6) / 20))
    for (a, u), (b, v) in zip(RATE, RATE[1:]):
        if a <= f <= b: return lerp(u, v, (f - a) / max(1, b - a)) + (.4 * sin(f * 7.3) if DROP <= f else 0)
    return -99.9


def hud(d, f, font):
    """What they are down. It does not care that this is a comedy."""
    from PIL import ImageFont
    v = rate(f); up = v >= 0; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(20, 16, 50)); d.fontmode = "1"; x = 64 + (8 * sin(f * 5) if FALL <= f < FALL + 9 else 0); t = "팔고 나서" if f >= HOME else "수익률"
    d.text((x, 276), t, fill=(255, 255, 255), **k); d.text((x + d.textlength(t, font=ft) + 36, 276), f"{v:+.1f}%", fill=(255, 84, 100) if up else (110, 170, 255), **k)


LOOK = dict(mood=lambda f: "cold" if FALL + 3 <= f < CRY else "sad" if CRY <= f < WORD else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if party(f) else "day", haze=lambda f: .30 if CRY <= f < WORD else .05, hud=hud,
            shake={BUY: 4, FALL + 3: 8, FALL + 4: 6, FALL + 5: 4, BOT: 8, BOT + 1: 5, DROP: 5, DROP + 1: 3, V2: 8, V2 + 1: 5, V2 + 28: 7, V2 + 56: 8, OUT: 5, TOP: 6, TOP + 1: 5, TOP + 2: 4, WIN: 4, HOME: 3}, flash={BUY: .25, FALL + 3: .3, BOT: .25, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, V2 + 28: .35, V2 + 56: .35, OUT: .55, WIN: .3, HOME: .5})
# the chart: up a bit, up a bit more, right to the top, and down
U1, U2, U3, DN = ((-1.2, -.9, .15), (1.0, -.9, .75)), ((-1.1, -.9, .35), (1.1, -.8, 1.35)), ((-.8, -.9, .8), (.7, -.4, 2.2)), ((-1.0, -1.0, .0), (1.0, -1.0, .0)); mir = lambda q: ((-q[1][0], *q[1][1:]), (-q[0][0], *q[0][1:])); RA, RB = ((-.5, -1.35, .95), (.4, -1.35, .45)), ((-.4, -1.35, .45), (.5, -1.35, .95))
CHRT = [U1, U2, U3, DN, mir(U1), mir(U2), mir(U3), DN, RA, RB, RA, RB, U3, mir(U3), U3, DN]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))


def build(K):
    global B, C, CT, SH, CO, ST, EX, BS, HALO, chief, staff, leek, egg, onion, peas, DX, LV, S_
    import stock, town, office, cast, feast; from street import EX
    S_ = stock; DX, LV = stock.DX, stock.LV; B = K.beat; C = cast.Cast(K, P, CHRT, DROP); chief = K.boss(); CT, SH, CO, BS = stock.Chart(K.font), stock.Shaft(K.font), stock.Coaster(), stock.door(K.font)
    leek, egg, onion = office.Staff("leek", "leek", (255, 116, 92)), office.Staff("egg", "egg", (255, 202, 64)), office.Staff("onion2", "onion2", (72, 132, 240)); peas = [office.Staff("pea", f"pea{i}") for i in range(4)]; staff = [leek, egg, onion, *peas]
    for c in (*staff, chief): c.ARM = .36
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.55, (246, 54, 74), (255, 216, 62))
    for h in (ST.com, ST.chick, ST.cu):
        for o in (h.o, *h.o.children_recursive): o["far"] = 4.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 3.0
    sky(K.bpy.data.objects["st_sky"], [(0, (40, 34, 130)), (.5, (96, 70, 220)), (.8, (150, 130, 255)), (1, (255, 190, 170))], 22, (150, 130, 250), 61)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "side" if FALL <= f < CRY else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(DROP <= f < HOME); pu = B.pump(f) * a
    C.gone(chief, *staff); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); BS.at(70, 0, -30, 0, B, 0); [c.at(i * 1.4 - 30, 0, 1) for i, c in enumerate(CT.c)]; CT.pour(f, 0, 0, -40, False)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), cols=[((1, .30, .4), (.35, .6, 1))] * 3, pu=pu); chart(f, pu)
    elif f < OUT: shaft(f, pu)
    elif f < HOME: outside(f, pu)
    else: home(f)


def stairs(f, tops, ups, amt=0.0, back=True):
    """The seven candles: two to stand on, five behind."""
    for i, c in enumerate(CT.c): x, y = ((-2.0, 1.5), (-1.05, 1.5), (-.62, -.9), (.66, -.9), (.10, 1.5), (1.15, 1.5), (2.1, 1.5))[i]; c.at(x, tops[i], 7, ups[i], y + .09 * (i % 2) * (y > 0) - .05 * (i == 4), 0, y > 0)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < FALL + 3 else "cold" if f < CRY else "sad" if f < WORD else "day" if f < BUILD else "build", q=(f - BUILD) / 13)
    if f < BUY:                                                          # everything is red. Red is good
        g = f; u = g / 26; w = sin(g * 1.2); T_ = [-1.4 + 1.1 * u, -.7 + 1.4 * u, .5 * u, .15 + .5 * u, .1 + 1.6 * u, .8 + 1.8 * u, 1.5 + 2.0 * u]; stairs(f, T_, [1] * 7)
        for i, (c, x) in enumerate(((t, -.62), (r, .66))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=T_[2 + i] + .22 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), scale=1.05, hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.4, -6.3, ease(u)), 1.25 + .5 * u), (0, 0, 1.15 + .55 * u), 42, .03)
    elif f < BOT:
        g = f - (BUY if f < FALL else FALL)
        if f < FALL:
            C.gone(t, r); CT.c[3].at(0, 1.55 + .10 * hop(g, 6), 5, 1, 0, .05 * sin(g * .8), True, (1.0 + .5 * sin(g), 1.0 - .5 * sin(g)), 1.5); [CT.c[i].at(x, z, 7, 1, 1.9) for i, x, z in ((1, -1.5, .7), (5, 1.6, 2.4))]; A(f, (0, lerp(-5.6, -5.0, g / 14), 1.15), (0, 0, 1.18), 42, 0)
        else:                                                            # it turns, and takes them along
            q = 0 if g < 3 else ease((g - 3) / 12); z = 1.0 - 4.6 * q; up = g < 3; stairs(f, [2.0, 2.6, -9, -9, 2.9, 3.2, 3.6], [1] * 7); CT.c[3].at(0, z, 9, up, -.9, 0, False, None, 2.0)
            [C.put(c, x, "blank" if g < 9 else "wince", y=-1.1, z=z + (.16 if 3 < g < 8 else 0), scale=1.0, hands=REST if g < 3 else WOO) for c, x in ((t, -.52), (r, .54))]; CT.c[3].at(0, z, 9, up, -.55, 0, False, None, 2.2); A(f, (0, -6.4, 1.6 - 3.9 * ease((g - 5) / 11)), (0, 0, 1.45 - 4.2 * ease((g - 5) / 11)), 42, 0)
    elif f < CRY:
        bot(f); g = f - (BOT if f < FACES else FACES)
        if f < FACES: q = {0: .7, 1: 1.14, 2: .95}.get(g, 1); [C.put(c, x, "wince" if g < 3 else "blank", scale=.95, squash=q) for c, x in ((t, -.56), (r, .58))]; A(f, (0, -6.7, 1.5), (0, 0, 1.55), 41, 0)
        else: [C.put(c, x, "blank" if g < 5 + 3 * i else "side") for i, (c, x) in enumerate(((t, -.60), (r, .64)))]; A(f, (0, -5.5 + .01 * g, 1.10), (0, -.9, .84), 42, 0)
    elif f < WORD: bot(f); C.cry(f, f - CRY)
    elif f < BUILD: bot(f); C.shout(f, f - WORD)
    else: bot(f); C.wind(f, f - BUILD, 13, hands=DN)


REST = ((-1.25, -.7, .25), (1.25, -.7, .25))
hop = lambda g, n=5: abs(sin(pi * g / n))
def bot(f): stairs(f, [2.5, 2.2, 0, 0, 2.9, 2.0, 2.7], [1, 1, 0, 0, 1, 1, 1])


def chart(f, pu):
    t, r = K.two; s = B.sway(f); n = B.n(f - DROP); L = lambda i, k=1.0: k * (.42 * sin(f * 2 * pi / (P * 4) + i * 1.05) + .30 * B.hop(f, 1))
    if f < EQ:
        g = f - DROP; T_ = [2.3 + L(0), 1.9 + L(1), .25 + L(2, .8), .25 + L(3, .8), 2.6 + L(4), 2.0 + L(5), 2.5 + L(6)]; stairs(f, T_, [(n // 2 + i) % 2 for i in range(7)]); C.act(t, f, -.62, -.9, T_[2], 1, 1.0, i=0); C.act(r, f, .66, -.9, T_[3], 1, 1.0, i=1)
        CT.pour(f, -.05 + .1 * s, -.4, 2.35 + B.hop(f, 1.2), (f // P) % 4 != 3); u = ease(g / 56); K.aim(f, (lerp(-1.1, .9, u), lerp(-7.8, -6.8, over(g + 1, 10)) + pu, 1.7), (0, 0, 1.62), 40, .05 * s)
    else:                                                                # an equaliser. They are the needle
        g = f - EQ; X = (-2.1, -1.4, -.70, 0, .70, 1.4, 2.1); H = [1.0 + .85 * abs(sin(f * pi / (P * 2) + i * .9)) + B.hop(f, 1) for i in range(7)]
        [c.at(X[i], H[i], 7, (n + i) % 3 > 0, .4, .04 * s, True, (.9 + .7 * s, .9 - .7 * s) if i % 2 else None, .60) for i, c in enumerate(CT.c)]; C.act(t, f, -.70, -1.5, 0, 1, 1.0, i=0); C.act(r, f, .72, -1.5, 0, 1, 1.0, i=1); K.aim(f, (.4 * s, -7.2 + pu, 1.35), (0, 0, 1.42), 40, -.05 * s)


def shaft(f, pu):
    """One floor every four beats. The lift is the candle they bought."""
    t, r = K.two; g = f - V2; s = B.sway(f); X = DX; k = min(2, g // (4 * P)); q = g - k * 4 * P; fall = ease(q / 6); z = -LV * (k + 1) + (LV * (1 - fall) if k else 2.6 * (1 - fall)); land = .72 if q == 6 else 1
    C.light(f, "party", (X, -1, z), 1.15, [((1, .8, .3), (.5, .9, 1))] * 3, pu=pu); SH.o.location.x = X
    CT.c[3].at(X, z, 11, False, -.6, 0, False, None, 2.2); [C.act(c, f, X + x, -1.05, z + (.35 * (1 - fall) if q < 6 else 0), 1 if q > 6 else 0, 1.0, i=i, e=("laugh", "tongue") if q > 5 else "blank", hands=None if q > 5 else WOO) for i, (c, x) in enumerate(((t, -.56), (r, .58)))]
    Z = lambda i: -LV * (i + 1); L = [(leek, -1.55, 0, 1.1), (peas[0], 1.60, 0, .9), (egg, 1.55, 1, 1.05), (onion, -1.55, 1, 1.0), (peas[1], 1.55, 2, .9), (peas[2], -1.55, 2, .9)]
    C.act(chief, f, X + .02, 1.25, Z(2) + .62, 1, 1.35, i=2, hands=WOO if B.n(f) % 2 else DN)
    for i, (c, x, j, sc) in enumerate(L): C.act(c, f, X + x, .1, Z(j), 1, sc, i=i + 2)
    for i, o in enumerate(SH.lava): o.location.z = Z(2) + .05 + B.hop(f + 2 * i, 1.6)
    K.aim(f, (X + .5 * s, -6.9 + pu, z + 1.65), (X, .2, z + 1.35), 38, .04 * s)


def ride(f):
    """How far along the track the middle cart is: it climbs like a bad idea and comes down like one."""
    g = f - OUT; n = TOP - OUT; return -14.5 + 14.0 * (g / n) if g <= n else -.5 + .80 * (g - n) - 3.6 * (1 - exp(-(g - n) / 8))


def outside(f, pu):
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .4, .45), (.4, .6, 1)), ((1, .85, .30), (.6, .4, 1)), ((1, .35, .5), (.4, .8, 1))]
    [q.location.__setitem__(2, -20) for q in ST.tree]; ST.moon.location.z = 21
    if f < WIN:
        x = ride(f); climb = f < TOP; D = (-5.5, 0, 5.5); CO.pose(f, B, [x + d for d in D]); ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); [c.at(0, 0, -40) for c in ST.cars]; [h.pose(60 + i, 30) for i, h in enumerate(ST.flats)]; from mathutils import Matrix, Vector
        for i, H in enumerate((ST.chick, ST.com, ST.cu)): v = S_.slope(x + D[i]); w = B.sway(f, 2, i); CO.seat(H, i, x + D[i], B, f, (.35 + .25 * w, .35 - .25 * w) if climb else (1.0 + .08 * w, 1.0 - .08 * w), .5 * clamp(-v * 1.2) + B.hop(f, .8), back=0 if i == 1 else .6 * ease((f - 370) / 8))
        ST.hold(); M = Matrix.LocRotScale(ST.com.o.location, ST.com.o.rotation_euler, ST.com.o.scale); a_ = ST.com.o.rotation_euler[1]
        for i, (c, d) in enumerate(((t, -1.0), (r, 1.0))): v = M @ Vector((d, -.5, ST.com.h + .10)); C.act(c, f, v.x, v.y, v.z, 1, 1.5, i=i, lean=a_ * .9, hands=None if climb else WOO, e=("laugh", "tongue") if climb or g > 60 else "wince" if i else "blank")
        z = S_.zt(x); lag = 1.6 * ease((g - 42) / 8); C.light(f, "night", (EX + x, -1, z + 4), 2.6, COL, pu=pu); u = over(g + 1, 10); K.aim(f, (EX + x + lerp(4.5, -1.5, ease(g / 60)) , -24.5 - 2 * (1 - u) + pu, max(2.4, z * .8 + 1.6)), (EX + x + lag, 0, z + 4.4), 33, .03 * s - .05 * clamp((g - 40) / 6) * clamp((62 - g) / 8))
    else:
        ST.dance(f, 1); ST.hold(); CO.pose(f, B, [30, 35, 40]); CO.o.location = (0, 0, 0); g = f - WIN; u = over(g + 1, 8); y = -8.4; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); BS.at(EX, y, lerp(-2.4, 0, u), f, B, 1.0, 1.15); S_.wave(BS, s); [C.act(c, f, EX + x, y - .4, 0, 1, .88, i=i) for i, (c, x) in enumerate(((t, -1.18), (r, 1.18)))]
        CO.o.location = (0, 0, -60); HALO[0].location = (EX, y + 1.0, 1.35 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.4, 6.4, u) + pu, 1.35), (EX, y, 1.62), 36, .03 * s); return
    CO.o.location = (0, 0, 0)


def home(f):
    """They sold. You know what happens next."""
    t, r = K.two; g = f - HOME; C.light(f, "day"); K.smile.set_all("party" if g > 5 else "smile", f // 3); stairs(f, [1.2, .9, -9, -9, 1.4, .8, 1.3], [0, 0, 1, 1, 0, 0, 0]); [c.at(20 + i, 0, 1) for i, c in enumerate(CT.c[2:3])]
    z = -1.5 + 4.4 * over(g - 5, 9) if g > 5 else -1.5; CT.c[3].at(.15, z + .06 * sin(g), 8, 1, .7, .05 * sin(g * .8), True, (1.2 + .5 * sin(g), 1.2 - .5 * sin(g)), 1.25)
    [C.put(c, x, "sorry" if g < 9 else "blank" if g < 22 else "side", y=-1.3, scale=1.0, squash=.94 + .02 * sin(g * .5 + i)) for i, (c, x) in enumerate(((t, -.62), (r, .66)))]; K.aim(f, (0, lerp(-6.8, -6.4, g / 36), 1.6), (0, -.2, 1.52), 41, 0)


if __name__ == "__main__": main(sys.modules["__main__"])
