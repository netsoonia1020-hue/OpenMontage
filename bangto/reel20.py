"""EP20, one seat. The one in front of us is getting off. No. Yes! "자리 났다아~!!" and it lasted 0.3 seconds. 150 BPM (P=6), 24 s. Balkan brass that keeps stopping, on the train from the first episode.
First verse: chairs that are not there. Second: musical chairs, one stool, five people. Third: the buildings play, and the last one standing has learned something from the first verse."""
import studio
from studio import *
P, END = 6, 360
FREE, GONE, HMM, SAD, WORD, BUILD, DROP, V2, STOP, GO, OUT, S1, R2, S2, G2, WIN = 22, 40, 56, 70, 92, 103, 108, 156, 180, 192, 216, 240, 252, 288, 300, 318
SHOTS = {0, FREE, GONE, HMM, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, 13, "내리나..?", 124, WH), (13, FREE, "(안 내림)", 124, Y), (FREE, GONE, "자리 났다~!!", 132, WH), (GONE, HMM, "(0.3초 컷)", 124, Y), (HMM, SAD, "(아직 30분 남음)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 3, "춤을 춰!!!", 124, Y), (DROP + 4, V2 - 2, "(투명의자 앉는 중)", 124, Y), (V2 + 1, STOP, "(음악 멈추면 앉기)", 124, Y), (STOP + 6, OUT - 1, "(다 앉았음)", 124, Y), (OUT + 1, S1, "(건물도 한판)", 124, Y), (S2 + 7, WIN - 1, "(투명의자 있음)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "바닥", 170, Y)]
SAYS = [(3, 13, "가방 챙기는 중", "onion2_mesh", 1.4), (GONE + 5, HMM, "선착순 ㅋㅋ", "leek_mesh", 1.5), (DROP + 8, V2 - 3, "의자 어디 감 ㅋㅋ", "leek_mesh", 1.5), (V2 + 5, STOP - 1, "나 하나인데?", "stl", -.95), (GO + 3, OUT - 1, "나 죽음 ㅋㅋ", "tori_mesh", -1.35), (S1 + 3, R2, "어 나는?", "hchk", 4.6), (G2 + 1, WIN, "완전 편함 ㅋㅋ", "hcom", 7.4), (WIN + 12, END, "자리 많음 ㅋㅋ", "flr", 2.75)]
CUT = dict(hook=(300, 318, "지하철", "빈자리 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP
still = lambda f: STOP <= f < GO or S1 <= f < R2 or S2 <= f < G2             # no music


def hud(d, f, font):
    """Seats available. It has gone below nothing before."""
    from PIL import ImageFont
    n = 0 if f < FREE else 1 if f < GONE + 3 else 0 if f < DROP else -1 - int((f - DROP) // (2 * P)) if f < OUT else -10 - 5 * int((f - OUT) // (2 * P)) if f < WIN else -99; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(0, 80, 50)); d.fontmode = "1"
    d.text((64, 276), "빈자리", fill=(255, 255, 255), **k); d.text((64 + d.textlength("빈자리", font=ft) + 32, 276), f"{n}개", fill=(255, 226, 70) if n < 1 else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if HMM <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={GONE + 2: 8, GONE + 3: 5, DROP: 5, DROP + 1: 3, DROP + 25: 7, DROP + 26: 4, V2: 5, STOP + 4: 6, STOP + 6: 7, STOP + 8: 5, OUT: 5, S1 + 5: 10, S1 + 6: 6, S2 + 5: 10, S2 + 6: 6, S2 + 9: 6, WIN: 4}, flash={FREE + 3: .3, GONE + 2: .35, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, WIN: .3})
HA, HB = ((-1.3, -.4, 1.5), (.8, -1.2, .3)), ((-.8, -1.2, .3), (1.3, -.4, 1.5)); KA, KB = ((-1.35, -.5, .9), (1.35, -.5, .9)), ((-1.2, -.6, 1.6), (1.2, -.6, 1.6))
SIT = [HA, HA, HB, HB, KA, KB, KA, KB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1)); LAP = ((-.5, -1.3, .3), (.5, -1.3, .3)); RUN = [((-.9, -1.1, .9), (1.1, .4, .5)), ((-1.1, .4, .5), (.9, -1.1, .9))]
UPF = ((0, -.34, .04, 0), (0, -.34, .04, 0))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, TR, BN, GM, AR, FL_, ST, HALO, EX, seat, BLD, FOLK, chief, SEATS
    import seat, town, cast, feast, office; from street import EX; from metro import SEATS
    B = K.beat; C = cast.Cast(K, P, SIT, DROP); TR = seat.Car(K.font, morning=True); BN, GM, FL_ = seat.Bench(), seat.Game(K.font), seat.tile(K.font); AR = [seat.Air(f"air{i}") for i in range(3)]; AR[2].o["far"] = 20.0; chief = K.boss(); chief.ARM = .36; FOLK = {k: office.Staff(k, k, c) for k, c in (("leek", (255, 206, 84)), ("onion2", (90, 160, 255)), ("egg", (255, 130, 178)))}
    for c in FOLK.values(): c.ARM = .36
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.75, (0, 176, 92), (255, 206, 84)); BLD = [ST.chick, ST.com, ST.cu, ST.flats[0]]
    for h in BLD:
        for o in (h.o, *h.o.children_recursive): o["far"] = 14.0
    for c in (*K.two, *FOLK.values(), chief):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 12.0
    sky(K.bpy.data.objects["st_sky"], [(0, (0, 110, 130)), (.5, (40, 180, 160)), (.8, (255, 190, 120)), (1, (255, 140, 100))], 16, (220, 250, 230), 57)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a and not still(f) else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a * (not still(f))
    C.gone(*FOLK.values(), chief); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); FL_.at(70, 0, -30, 0, B, 0); [q.at(70, 0, -60) for q in AR]; [e.location.__setitem__(2, -40) for e in BN.r]      # those are for buildings
    if f < V2: TR.dance(f - DROP if a else 0, a * .8, f / 15); TR.lamps((1, .97, .92), 1.0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((.5, 1, .75), (1, .7, .4))] * 3, pu=pu); air(f, pu)
    elif f < OUT: stool(f, pu)
    else: street(f, pu)


def seated(c, f, x, e, k=.80, amt=0.0, i=0, dx=0.0, z=0.0, lean=0.0, hands=LAP): c.expr(e); s = B.sway(f, 2, i); c.pose(x=x + dx, y=1.12, z=.44 + z + .05 * amt * B.hop(f, 1), scale=k, squash=B.sq(f, amt * .8), lean=lean + .08 * s * amt, hands=hands, feet=((0, -.30, .02, 0), (0, -.30, .02, 0)), crown=0)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < HMM else "cold" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1); lk, on, eg = (FOLK[k] for k in ("leek", "onion2", "egg")); seated(chief, f, SEATS[1], "blank", .70); seated(eg, f, SEATS[5], "blank"); q3 = TR.seats[3]; q3.scale = (1, 1, 1); q3.location.z = 0
    if f < FREE:                                                         # is it? is it?? no
        g = f; up = ease((g - 3) / 4) * (1 - ease((g - 11) / 3)) + ease((g - 18) / 4); seated(on, f, 0, "smug" if g > 13 else "side", .92, z=.34 * up, lean=.10 * sin(g * .9) * (1 - up), hands=((-1.0, -.6, .3 + .5 * up), (1.0, -.6, .3 + .5 * up)))
        for i, (c, d) in enumerate(((t, -1), (r, 1))): C.put(c, d * lerp(.98, .90, up), "laugh" if up > .45 else "blank" if g >= 13 else "proud", y=-.75, z=.12 * up * hop(g + i, 3), squash=1 + .10 * up, yaw=-d * .55, lean=-d * .16 * up, hands=((-1.0, -.6, .3 + 1.3 * up), (1.0, -.6, .3 + 1.3 * up)))
        A(f, (0, lerp(-8.3, -7.5, ease(g / 22)), 1.65), (0, .4, 1.30), 42, 0)
    elif f < GONE:                                                       # the most beautiful thing in the city
        g = f - FREE; v = clamp(g / 5); on.expr("laugh"); on.pose(x=3.4 * v, y=1.12 - .5 * v, z=.44 * (1 - v) + .6 * sin(pi * v), scale=.92, yaw=.9 * v, hands=WOO, feet=((0, 0, 0, 0),) * 2, crown=0, lean=.2 * v); q3.scale = (1 + .12 * hop(g, 4), 1, 1 + .18 * hop(g, 4)); q3.location.z = .08 * hop(g, 4)
        for i, (c, x) in enumerate(((t, -.84), (r, .88))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", y=-.8, z=.26 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), yaw=(.35, -.35)[i], hands=((-1.0, -.5, 1.75), (.3, -1.3, 1.0)) if i == 0 else ((-.3, -1.3, 1.0), (1.0, -.5, 1.75)))
        A(f, (0, lerp(-8.2, -7.3, ease(g / 18)), 1.65), (0, .4, 1.30), 42, .03)
    elif f < HMM:                                                        # 0.3 seconds, officially
        g = f - GONE; u = clamp(g / 2); seated(lk, f, lerp(3.4, 0, u), "smug" if g > 3 else "blank", .92, z=.30 * sin(pi * u) + .10 * exp(-(g - 2) * .5) * abs(sin(g * 1.4)) * (g > 2), lean=-.5 * (1 - u)); [C.put(c, x, "laugh" if g < 5 else "blank", y=-.95, scale=1.0, yaw=y_, hands=((-1.1, -.7, 1.5), (1.1, -.7, 1.5)) if g < 7 else ((-1.1, -.7, .2), (1.1, -.7, .2))) for c, x, y_ in ((t, -.90, .30), (r, .94, -.30))]; A(f, (0, lerp(-7.8, -7.2, g / 15), 1.6), (0, .4, 1.22), 41, 0)
    elif f < SAD: g = f - HMM; seated(lk, f, 0, "smug", .92); [C.put(c, x, "blank" if g < 9 else e, y=-1.25, scale=1.04, squash=1 - .05 * ease((g - 8) / 4), hands=((-1.1, -.6, .15), (1.1, -.6, .15))) for c, x, e in ((t, -.76, "sorry"), (r, .80, "side"))]; A(f, (0, -7.0 + .016 * g, 1.45), (0, 0, 1.16), 41, 0)
    elif f < WORD: seated(lk, f, 0, "smug", .92); C.cry(f, f - SAD + 6)
    elif f < BUILD: seated(lk, f, 0, "smug", .92); C.shout(f, f - WORD)
    else: seated(lk, f, 0, "smug", .92); C.wind(f, 6 + 2 * (f - BUILD), 12)


def air(f, pu):
    """Thighs are a kind of furniture."""
    t, r = K.two; s = B.sway(f, 2); g = f - DROP; lk, on, eg = (FOLK[q] for q in ("leek", "onion2", "egg")); seated(lk, f, 0, "laugh", .92, 1); seated(chief, f, SEATS[1], "laugh", .70, 1, 1); seated(eg, f, SEATS[5], "tongue", .80, 1, 2)
    fall = 24 <= g < 30; k = 1.10; sw = ease((g - 30) / 14) if g >= 30 else 0
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        x = d * .80 * cos(pi * sw); y = -1.0 - .55 * d * sin(pi * sw); h = H = SIT[(B.n(g) // 1 + i) % 8]
        if fall: q = g - 24; c.expr("wince" if q < 3 else "blank"); c.pose(x=x, y=y, z=.44 * k * max(0, 1 - q / 1.5), scale=k, squash=1 - .28 * exp(-abs(q - 2) * .5), hands=((-1.4, -.4, .6), (1.4, -.4, .6)), feet=UPF, crown=0)
        else: up = ease(g / 3) if g < 24 else ease((g - 29) / 4); z = .47 * k * up + .10 * B.hop(f + 3 * i, 1); ln = .22 * B.sway(f, 2, i) * d; c.expr(("smug", "laugh", "tongue")[(B.n(f) // 2 + i) % 3]); c.pose(x=x, y=y, z=z, scale=k, squash=B.sq(f, .9), lean=ln, hands=H, feet=((0, -.34, .04 + .22 * max(0, s), 0), (0, -.34, .04 + .22 * max(0, -s), 0)), crown=f * .4 * d); AR[i].at(x, y + .15, .10 * B.hop(f + 3 * i, 1), k * (.2 + .8 * up), ln * .8)
    w = ease(g / 48); K.aim(f, (lerp(.7, -.7, w), lerp(-8.2, -7.4, w) + .6 * pu, 1.55), (0, 0, 1.30), 41, .035 * s)


def stool(f, pu):
    """The music stops, and so do our manners."""
    t, r = K.two; X = seat.SX; g = f - V2; s = B.sway(f, 2); L = [t, FOLK["onion2"], FOLK["egg"], r, FOLK["leek"]]; C.light(f, "party", (X, -.6, .9), 1.35, [((.5, 1, .75), (1, .7, .4))] * 3, pu=pu); GM.pose(f, B, 0 if still(f) else 1); k = .92 + .10 * ease((f - STOP) / 5)
    def ring(i, g): a = -pi / 2 + 2 * pi * (i / 5 + g / 20); return X + 1.42 * cos(a), -.5 + 1.0 * sin(a), a
    tall = [.60, .62, .66, .62, .6]; base = [.54 + sum(tall[:i]) for i in range(5)]
    for i, c in enumerate(L):
        if f < STOP: x, y, a = ring(i, g); c.expr(("laugh", "tongue", "proud")[(B.n(f) // 2 + i) % 3]); c.pose(x=x, y=y, z=.22 * hop(g + i, 3), scale=k, yaw=clamp(-sin(a), -1, 1) * 1.0, squash=1 + .08 * sin(g * 2 + i), lean=.12 * (-sin(a)), hands=RUN[(g // 3 + i) % 2], feet=((-.02, -.2 * sin(g * 1.05), .1 * max(0, sin(g * 1.05)), 0), (.02, .2 * sin(g * 1.05), .1 * max(0, -sin(g * 1.05)), 0)), crown=0); continue
        q = f - STOP; v = clamp((q - 1.2 * i) / 4); x0, y0, _ = ring(i, STOP - V2); hz_ = base[i]; go = 0 if still(f) else 1; sway = .10 * (i + .5) * B.sway(f, 4) * go + .035 * (i + 1) * sin(q * 1.3) * exp(-q * .15); land = exp(-max(0, q - 1.2 * i - 4) * .5) * (v >= 1); crush = .06 * sum(1 for j in range(i + 1, 5) if q >= 1.2 * j + 4)
        e = ("wince" if i == 0 else ("laugh", "tongue", "smug")[(B.n(f) // 2 + i) % 3]) if go else ("wince" if v < 1 or i == 0 else "blank"); c.expr(e); c.pose(x=lerp(x0, X + sway, v), y=lerp(y0, -.05 * i - .1, v), z=lerp(0, hz_ + (.05 * (i + 1) * B.hop(f, 1) * go), v) + 1.0 * sin(pi * v), scale=k, squash=(.80 - crush * .8 - .16 * land) * (B.sq(f, .6) if go else 1), yaw=0, lean=.10 * (i + 1) * .4 * B.sway(f, 4) * go, hands=((-1.4, -.4, .5), (1.4, -.4, .5)) if i == 0 else SIT[(B.n(f) + i) % 8] if go else LAP, feet=UPF, crown=0)
    u = ease((f - STOP) / 6) if f >= STOP else 0; K.aim(f, (X + .3 * s * (not still(f)), lerp(-8.6, -9.0, u) + .7 * pu, lerp(1.7, 2.1, u)), (X, 0, lerp(1.45, 2.15, u)), 41, .035 * s * (not still(f)))


def spot(i, f):
    """Where a building is while there is music."""
    a = 2 * pi * (i / 4 + (f - OUT) / 32) + pi * .75; return -.4 + 5.6 * cos(a), 1.7 - 5.4 * sin(a), a


CH1, CH2 = {1: 0, 2: 1, 3: 2, 0: 3}, {2: 0, 0: 1, 3: 2, 1: 3}                # who gets which seat. 3 is not a seat
def chair(j): return (-2.7 + (j - 1) * 3.9, .6, 1.62) if j < 3 else (4.9, -2.6, 0)


def street(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f, 4); g = f - OUT; COL = [((.5, 1, .75), (1, .7, .4)), ((1, .85, .45), (.5, .9, 1)), ((.6, 1, .7), (1, .6, .7))]; ST.moon.location = (EX + 4.4, 26, 23); ST.moon.rotation_euler = (0, .25 * s, 0); [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
    if f >= WIN:
        BN.pose(f, B, 60); BN.o.location.z = -40; g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); FL_.at(EX, y, lerp(-2.8, 0, u), f, B, .8, 1.08); FL_.arm.at(.6 + .8 * B.sway(f, 2), .6 - .8 * B.sway(f, 2)); [C.act(c, f, EX + x, y - .7, 0, 1, .88, i=i, hands=SIT[(B.n(f) + i) % 8]) for i, (c, x) in enumerate(((t, -1.36), (r, 1.36)))]
        HALO[0].location = (EX, y + 1.0, 1.5 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.9, 7.1, u) + pu, 1.55), (EX, y, 1.75), 36, .03 * s); return
    BN.o.location.z = 0; no = still(f); BN.pose(0 if no else f, B, 21.0, 4.4, 0)
    for i, h in enumerate(BLD):
        CHS, st = (CH1, S1) if f < R2 or f < S2 and f < R2 + 6 else (CH2, S2); j = CHS[i]; X1, Y1, Z1 = chair(j)
        if f < S1 or R2 + 6 <= f < S2: m, back = 0, 0
        elif f < R2 or f >= S2: m, back = clamp((f - st + 1) / 5), 0
        else: m, back = 1 - clamp((f - R2 + 1) / 6), 1
        fr = min(f, st) if not back else f; x0, y0, a = spot(i, fr); tw = clamp(-sin(a), -1, 1) * .55
        if m == 0: ph = 2 * pi * f / 12 + i; h.pose(x0, y0, 1, .5 * abs(sin(ph)), 1 + .06 * sin(2 * ph), .14 * tw, tw, (.7 + .6 * sin(ph), .7 - .6 * sin(ph)), 0, 1.35, None, (ph, tw * .8, 1, .9, .6)); continue
        x, y = lerp(x0, X1, m), lerp(y0, Y1, m); q = f - st - 4; land = exp(-max(0, q) * .4) * (q >= 0)
        if m < 1: h.pose(x, y, 1, 0, 1 + .14 * sin(pi * m), tw * .2, tw * (1 - m), (1.25, 1.25), 0, 1.3); h.o.location.z = Z1 * m + 3.2 * sin(pi * m)
        elif j < 3: seat.sit(h, x, y, Z1 + (0 if no else .45 * B.hop(f + 3 * j, 1)), B, 0 if no else f, 0 if no else .08 * s, 1 - .22 * land if no else B.sq(f, .9), (.3, .3) if no else (.6 + .5 * B.sway(f, 2, j), .6 - .5 * B.sway(f, 2, j)), j)
        else:                                                            # four into three
            v = over(q - 3, 4) if st == S2 and q > 3 else 0
            if v > 0: AR[2].at(EX + x, y + .2, 0, 3.24 * min(1, v), 0 if no else .05 * s); seat.sit(h, x, y, 1.62 * v + (0 if no else .45 * B.hop(f, 1)), B, 0 if no else f, 0 if no else .10 * s, 1 if no else B.sq(f, 1.0), (1.0, 1.0) if no else (.8 + .6 * B.sway(f, 2), .8 - .6 * B.sway(f, 2)), 3)
            else: h.pose(x, y, 1, 0, 1 - .16 * land, .07 * sin(q * 1.2), .35 * sin(q * .9) * (q > 2), (.15, .15), 0, 1.3)
    for i, h in enumerate(ST.flats[1:]): h.pose((i - 1.5) * 5.4, 11.5 + i % 2, 1, B.hop(f + i, 1.6), B.sq(f, .8), .07 * s * (1 - 2 * (i % 2)), 0, (.9, .9), 0, 1.6)
    ST.hold(); [c.at((-6.4, 6.4)[i], -7.2, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        v = M @ Vector((d * .95, 0, ST.com.h + .10))
        if f >= G2 or f < S1 or R2 + 6 <= f < S2: C.act(c, f, v.x, v.y - .3, v.z, 1, 1.6, i=i, hands=SIT[(B.n(f) + i) % 8])
        else: c.expr("wince" if m < 1 else "blank"); c.pose(x=v.x, y=v.y - .3, z=v.z, scale=1.6, lean=o.rotation_euler[1], hands=WOO, crown=0)
    C.light(f, "night", (EX, -3, 4), 2.9, COL, pu=pu); K.aim(f, (EX + lerp(-1.8, 1.8, ease(g / 102)), -28.6 + 1.6 * pu, 6.2), (EX, 0, 7.1), 34, .03 * s * (not no))


if __name__ == "__main__": main(sys.modules["__main__"])
