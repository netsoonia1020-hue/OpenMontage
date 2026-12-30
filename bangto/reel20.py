"""EP20, one seat. "자리 났다아~!!" and it lasted 0.3 seconds. 150 BPM (P=6), 20 s. Balkan brass, on the train from the first episode, and the fifth bum dance: the shove.
First verse: hip to hip in the aisle. Second: five on a bench for four. Third: the buildings do it. The last one off comes round again, which is what a loop is."""
import studio
from studio import *
P, END = 6, 306
GONE, SAD, WORD, BUILD, DROP, BACK, V2, OUT, TURN, WIN = 19, 34, 56, 67, 72, 84, 120, 168, 216, 264
SHOTS = {0, GONE, SAD, WORD, BUILD, DROP, V2, OUT, TURN, WIN, END}
SUBS = []
CAPTIONS = [(0, GONE, "자리 났다~!!", 132, WH), (GONE, SAD, "(0.3초 컷)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 3, "춤을 춰!!!", 124, Y), (DROP + 4, V2 - 2, "(엉덩이 밀치기)", 124, Y), (V2 + 1, V2 + 26, "(한 자리에 다섯 명)", 124, Y), (OUT + 1, OUT + 30, "(건물도 앉고 싶음)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "바닥", 170, Y)]
SAYS = [(3, GONE - 1, "나 비었음 ㅋㅋ", "seat3", 1.15), (GONE + 4, SAD, "선착순 ㅋㅋ", "leek_mesh", 1.5), (DROP + 14, V2 - 2, "나 내릴 때 됨?", "leek_mesh", 1.5), (V2 + 6, V2 + 24, "좀 더 들어가라", "egg_mesh", 1.4), (V2 + 28, OUT - 1, "허벅지 닿음 ㅋㅋ", "onion2_mesh", 1.4), (OUT + 26, OUT + 46, "밀지 마라 ㅋㅋ", "hcom", 7.0), (TURN + 26, TURN + 46, "다음 역 언제임", "hng2", -8.4), (WIN + 12, END, "자리 많음 ㅋㅋ", "flr", 2.75)]
CUT = dict(hook=(220, 238, "지하철", "빈자리 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """Seats available. It has gone below nothing before."""
    from PIL import ImageFont
    n = 1 if f < GONE + 3 else 0 if f < DROP else -1 - int((f - DROP) // (2 * P)) if f < OUT else -10 - 5 * int((f - OUT) // (2 * P)) if f < WIN else -99; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(0, 80, 50)); d.fontmode = "1"
    d.text((64, 276), "빈자리", fill=(255, 255, 255), **k); d.text((64 + d.textlength("빈자리", font=ft) + 32, 276), f"{n}개", fill=(255, 226, 70) if n < 1 else (190, 255, 190), **k)


_hit = {q: 4 for a in (DROP, V2) for q in range(a + 12, a + 48, 12)}
LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={**_hit, GONE + 2: 7, GONE + 3: 4, DROP: 5, DROP + 1: 3, V2: 5, OUT: 5, **{OUT + 24 * i + 6: 6 for i in range(4)}, **{OUT + 24 * i + 22: 7 for i in range(4)}, WIN: 4}, flash={GONE + 2: .35, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, TURN: .4, WIN: .3})
HA, HB = ((-1.3, -.4, 1.5), (.8, -1.2, .3)), ((-.8, -1.2, .3), (1.3, -.4, 1.5)); KA, KB = ((-1.35, -.5, .9), (1.35, -.5, .9)), ((-1.2, -.6, 1.6), (1.2, -.6, 1.6))
SHOVE = [HA, HA, HB, HB, KA, KB, KA, KB]
HIPS = ((-1.1, -.5, .45), (1.1, -.5, .45)); WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1)); LAP = ((-.5, -1.3, .3), (.5, -1.3, .3))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, TR, BN, FL_, ST, RR, BM, HALO, EX, bum, seat, BLD, FOLK, chief, SEATS
    import seat, town, cast, feast, office, bum; from street import EX; from outfit import cloth; from metro import SEATS
    B = K.beat; C = cast.Cast(K, P, SHOVE, DROP); TR = seat.Car(K.font, morning=True); BN, FL_ = seat.Bench(), seat.tile(K.font); chief = K.boss(); chief.ARM = .36; FOLK = {k: office.Staff(k, k, c) for k, c in (("leek", (255, 206, 84)), ("onion2", (90, 160, 255)), ("egg", (255, 130, 178)))}
    for c in FOLK.values(): c.ARM = .36
    t, r = K.two; BM = [bum.Bum(t, cloth("bma", (255, 206, 84), (0, 176, 92), 16, 6)), bum.Bum(r, cloth("bmb", (255, 130, 170), (255, 255, 255), 16, 6), 1.08)]
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.75, (0, 176, 92), (255, 206, 84)); BLD = [ST.chick, ST.com, ST.cu, ST.flats[0]]; RR = [bum.Rear(h, cloth(h.n + "_rm", c)) for h, c in zip(BLD, ((255, 120, 90), (255, 206, 84), (255, 140, 190), (120, 210, 255)))]
    for h in BLD:
        for o in (h.o, *h.o.children_recursive): o["far"] = 14.0
    for c in (*K.two, *FOLK.values(), chief):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 12.0
    sky(K.bpy.data.objects["st_sky"], [(0, (0, 110, 130)), (.5, (40, 180, 160)), (.8, (255, 190, 120)), (1, (255, 140, 100))], 16, (220, 250, 230), 57)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    C.gone(*FOLK.values(), chief); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); [b.wag() for b in BM]; FL_.at(70, 0, -30, 0, B, 0)
    if f < OUT: TR.dance(f - DROP if a else 0, a * .8, f / 15); TR.lamps((1, .97, .92), 1.0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((.5, 1, .75), (1, .7, .4))] * 3, pu=pu); aisle(f, pu)
    elif f < OUT: row(f, pu)
    else: street(f, pu)


def seated(c, f, x, e, k=.80, amt=0.0, i=0, dx=0.0, z=0.0, lean=0.0, hands=LAP): c.expr(e); s = B.sway(f, 2, i); c.pose(x=x + dx, y=1.12, z=.44 + z + .05 * amt * B.hop(f, 1), scale=k, squash=B.sq(f, amt * .8), lean=lean + .08 * s * amt, hands=hands, feet=((0, -.30, .02, 0), (0, -.30, .02, 0)), crown=0)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1); lk, on, eg = (FOLK[k] for k in ("leek", "onion2", "egg")); seated(on, f, SEATS[1], "blank"); seated(eg, f, SEATS[5], "blank")
    if f < GONE:                                                         # the most beautiful thing in the city
        g = f; q = TR.seats[3]; q.scale = (1 + .10 * hop(g, 4), 1, 1 + .16 * hop(g, 4)); q.location.z = .06 * hop(g, 4)
        for i, (c, x) in enumerate(((t, -.80), (r, .84))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", y=-.8, z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), yaw=(.35, -.35)[i], hands=((-1.0, -.5, 1.75), (.3, -1.3, 1.0)) if i == 0 else ((-.3, -1.3, 1.0), (1.0, -.5, 1.75)))
        A(f, (0, lerp(-7.0, -5.8, ease(g / 19)), 1.5), (0, .4, 1.22), 42, .03)
    elif f < SAD:                                                        # 0.3 seconds, officially
        g = f - GONE; u = clamp(g / 2); [seated(lk, f, lerp(3.4, 0, u), "smug" if g > 3 else "blank", .92, z=.30 * sin(pi * u) + .10 * exp(-(g - 2) * .5) * abs(sin(g * 1.4)) * (g > 2), lean=-.5 * (1 - u))]; [C.put(c, x, "blank" if g < 9 else e, y=-.95, scale=1.0, yaw=y_, hands=((-1.1, -.7, .2), (1.1, -.7, .2))) for c, x, y_, e in ((t, -.86, .30, "blank"), (r, .90, -.30, "side"))]; A(f, (0, lerp(-6.2, -5.4, g / 15), 1.5), (0, .4, 1.15), 40, 0)
    elif f < WORD: seated(lk, f, 0, "smug", .92); C.cry(f, f - SAD + 6)
    elif f < BUILD: seated(lk, f, 0, "smug", .92); C.shout(f, f - WORD)
    else: seated(lk, f, 0, "smug", .92); C.wind(f, 6 + 2 * (f - BUILD), 12, hands=HIPS)


def aisle(f, pu):
    """A disagreement, conducted entirely from the back."""
    t, r = K.two; s = B.sway(f, 4); g = f - DROP; back = f >= BACK; m = (g % 12) / 12; ap = .5 - .5 * cos(2 * pi * m); k = exp(-5 * ((g % 12) / 6)) if g >= 12 else 0; lk, on, eg = (FOLK[q] for q in ("leek", "onion2", "egg"))
    seated(lk, f, 0, ("laugh", "blank")[B.n(f) // 4 % 2], .92, 1); seated(on, f, SEATS[1], "laugh", .80, 1, 1); seated(eg, f, SEATS[5], "tongue", .80, 1, 2)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        x = d * (.57 + .31 * ap + .08 * k)
        if not back: C.act(c, f, x, -1.0, 0, 1, 1.12, i=i, lean=-d * .22 * (1 - ap), hands=HIPS)
        else: bum.rump(C, c, BM[i], f, x, -1.0, .16 * sin(pi * m), 1.14, "roll", i, hands=HIPS, amt=.6, add=d * (.30 * k - .16 * (1 - ap))); BM[i].wag(.4 * s, -.4 * s, d * (1.2 * k - .8 * (1 - ap)), .5 + .6 * k)
    w = ease((g - 14) / 26); K.aim(f, (.35 * s, lerp(-7.0, -6.1, w) + .6 * pu, 1.35), (0, 0, lerp(1.28, 1.10, w)), 41, .035 * s)


def row(f, pu):
    """The first one breathes in, and the last one is on the floor."""
    t, r = K.two; g = f - V2; s = B.sway(f, 2); n, p = divmod(g, 24); L = [t, FOLK["onion2"], FOLK["leek"], FOLK["egg"], r]; C.light(f, "party", (0, .4, .9), 1.35, [((.5, 1, .75), (1, .7, .4))] * 3, pu=pu); d = 1 if n % 2 == 0 else -1; O = L if d > 0 else L[::-1]
    for j, c in enumerate(O):
        x0 = d * (j - 2) * .54; q = p - 4 - 1.4 * j; sh = .20 * math.exp(-max(0, q) * .28) * min(1, max(0, q)) * 1.6 if q > 0 else 0; pre = -.16 * sin(pi * clamp(p / 5)) if j == 0 else 0; k = .70 if c not in (t, r) else .72; e = ("laugh", "tongue")[(j + B.n(f) // 4) % 2]
        if j == 4 and p >= 10:                                           # bye. And hello
            v = clamp((p - 10) / 13); x = x0 + d * (1.9 * sin(pi * v)); z = 1.25 * sin(pi * v); c.expr("wince" if v < .5 else "laugh"); c.pose(x=x, y=1.12 - 1.5 * sin(pi * v), z=.44 + z, scale=k, lean=d * 2 * pi * ease(v), squash=1.08, hands=WOO)
        else: seated(c, f, x0, e if j != 4 or q < 0 else "wince", k, 1, j, dx=d * (sh + pre), lean=d * (.9 * sh + 1.2 * pre), hands=HIPS if j == 0 else LAP)
    K.aim(f, (lerp(-.5, .5, ease(g / 48)), -5.0 + .6 * pu, 1.70), (0, 1.0, 1.36), 40, .035 * s)


def xs(O):
    W_ = [BLD[i].w + .12 for i in O]; x = -sum(W_) / 2; out = {}
    for i, w in zip(O, W_): out[i] = x + w / 2; x += w
    return out


def street(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f, 4); g = f - OUT; COL = [((.5, 1, .75), (1, .7, .4)), ((1, .85, .45), (.5, .9, 1)), ((.6, 1, .7), (1, .6, .7))]; ST.moon.location = (EX + 4.4, 26, 23); ST.moon.rotation_euler = (0, .25 * s, 0); [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
    if f >= WIN:
        BN.pose(f, B, 60); BN.o.location.z = -40; g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); [q.wag() for q in RR]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); FL_.at(EX, y, lerp(-2.8, 0, u), f, B, .8, 1.08); FL_.arm.at(.6 + .8 * B.sway(f, 2), .6 - .8 * B.sway(f, 2)); [bum.rump(C, c, BM[i], f, EX + x, y - .7, 0, .88, "bump", i, turn=pi if (g // 12) % 2 == i else 0, hands=HIPS) for i, (c, x) in enumerate(((t, -1.36), (r, 1.36)))]
        HALO[0].location = (EX, y + 1.0, 1.5 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.9, 7.1, u) + pu, 1.55), (EX, y, 1.75), 36, .03 * s); return
    n, p = divmod(g, 24); n = int(n); O = [0, 1, 2, 3]; O = O[-(n % 4):] + O[:-(n % 4)] if n % 4 else O; N = O[-1:] + O[:-1]; X0, X1 = xs(O), xs(N); m = ease((p - 13) / 9); back = f >= TURN; hit = math.exp(-abs(p - 6) * .5); BN.o.location.z = 0; BN.pose(f, B, 21.0, 4.4, hit)
    for j, i in enumerate(O):
        h = BLD[i]; q = p - 5 - 1.2 * j; sh = .95 * min(1, max(0, q)) * math.exp(-max(0, q) * .26); pre = -.7 * sin(pi * clamp(p / 6)) if j == 0 else 0; ln = .16 * sh + .20 * pre; ar = (.5 + .4 * B.sway(f, 2, j), .5 - .4 * B.sway(f, 2, j)); y, z = (.6, 1.62) if not back else (-2.6, 0)
        if j == 3 and p >= 9:                                            # off the end, over the top, and in again at the front
            v = clamp((p - 9) / 13); x = lerp(X0[i] + 1.0, X1[i], ease(v)); zz = 9.5 * sin(pi * v) + z; h.pose(x, y - 1.6 * sin(pi * v), 1, 0, 1 + .10 * sin(pi * v), 2 * pi * ease(v) * -1, pi if back else 0, (1.2, 1.2), 0, 1.3); h.o.location.z = zz + (1.3 if back else 0); RR[i].wag(.5, .5, 0, .4); continue
        x = lerp(X0[i], X1[i], m) + sh + pre
        if back: bum.heave(h, RR[i], f, P * 2, x, y, 0, "roll", j, B.hop(f + j, 1.0), B.sq(f, .8), ar, 1.3, .8, add=ln); RR[i].wag(.5 * s, -.5 * s, 1.4 * (sh - pre) if j else 1.6 * pre, .4 + .5 * sh)
        else: seat.sit(h, x, y, z + .5 * B.hop(f + j, .9), B, f, ln + .05 * s, B.sq(f, .9), ar, j); RR[i].wag()
    for i, h in enumerate(ST.flats[1:]): h.pose((i - 1.5) * 5.4, 11.5 + i % 2, 1, B.hop(f + i, 1.6), B.sq(f, .8), .07 * s * (1 - 2 * (i % 2)), 0, (.9, .9), 0, 1.6)
    ST.hold(); [c.at((-6.4, 6.4)[i], -6.2, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); fly = O[-1] == 1 and p >= 9; bk = cos(o.rotation_euler[2]) < 0
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        v = M @ Vector(((-d if bk else d) * .95, 0, ST.com.h + .10))
        if fly: C.act(c, f, v.x, v.y, v.z, 0, 1.55, i=i, hands=WOO, e="wince", lean=o.rotation_euler[1])
        else: bum.rump(C, c, BM[i], f, v.x, v.y, v.z, 1.55, "bump", i, turn=pi if bk else 0, hands=HIPS)
    C.light(f, "night", (EX, -3, 4), 2.9, COL, pu=pu); K.aim(f, (EX + lerp(-2.6, 2.6, ease((g % 48) / 48)), -24.5 + 1.6 * pu, 5.6 if not back else 4.4), (EX, 0, 6.6 if not back else 6.2), 34, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
