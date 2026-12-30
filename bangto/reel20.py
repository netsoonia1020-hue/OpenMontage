"""EP20, one seat. The one in front of us is getting off. No. Yes! "자리 났다아~!!" and it lasted 0.3 seconds. 150 BPM (P=6), 24 s. Balkan brass that keeps stopping, on the train from the first episode.
First verse: chairs that are not there. Second: musical chairs, one stool, five people. Third: the chairs go on strike, and then they sit down."""
import studio
from studio import *
P, END = 6, 360
FREE, GONE, HMM, SAD, WORD, BUILD, DROP, V2, STOP, GO, OUT, S1, R2, S2, G2, WIN = 22, 40, 56, 70, 92, 103, 108, 156, 180, 192, 216, 240, 252, 288, 300, 318
SHOTS = {0, FREE, GONE, HMM, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, 13, "내리나..?", 124, WH), (13, FREE, "(안 내림)", 124, Y), (FREE, GONE, "자리 났다~!!", 132, WH), (GONE, HMM, "(0.3초 컷)", 124, Y), (HMM, SAD, "(아직 30분 남음)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 3, "춤을 춰!!!", 124, Y), (DROP + 4, V2 - 2, "(투명의자 앉는 중)", 124, Y), (V2 + 1, STOP, "(음악 멈추면 앉기)", 124, Y), (STOP + 6, OUT - 1, "(다 앉았음)", 124, Y), (OUT + 1, S1, "(의자들 파업함)", 124, Y), (R2 + 1, S2 - 1, "(이제 의자가 앉음)", 124, Y), (S2 + 7, WIN - 1, "(사장님 의자까지)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "의자", 170, Y)]
SAYS = [(3, 13, "가방 챙기는 중", "onion2_mesh", 1.4), (GONE + 5, HMM, "선착순 ㅋㅋ", "leek_mesh", 1.5), (DROP + 8, V2 - 3, "의자 어디 감 ㅋㅋ", "leek_mesh", 1.5), (V2 + 5, STOP - 1, "나 하나인데?", "stl", -.95), (GO + 3, OUT - 1, "나 죽음 ㅋㅋ", "tori_mesh", -1.35), (OUT + 4, S1 - 1, "우리도 좀 앉자", "chr1", 2.75), (S1 + 3, R2, "어 나??", "tori_mesh", 1.5), (R2 + 8, R2 + 30, "오 편함 ㅋㅋ", "chr2", 1.8), (S2 + 8, WIN - 1, "자리 좋네 ㅋㅋ", "chrb", 4.6), (WIN + 12, END, "출발 ㅋㅋ", "chr2", 2.35)]
CUT = dict(hook=(300, 318, "지하철", "빈자리 특 ㅋㅋ"), y=150, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP
still = lambda f: STOP <= f < GO or S1 <= f < R2 or S2 <= f < G2             # no music


def hud(d, f, font):
    """Seats available. It has gone below nothing before."""
    from PIL import ImageFont
    n = 0 if f < FREE else 1 if f < GONE + 3 else 0 if f < DROP else -1 - int((f - DROP) // (2 * P)) if f < OUT else -10 - 5 * int((f - OUT) // (2 * P)) if f < WIN else -99; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(0, 80, 50)); d.fontmode = "1"
    d.text((64, 276), "빈자리", fill=(255, 255, 255), **k); d.text((64 + d.textlength("빈자리", font=ft) + 32, 276), f"{n}개", fill=(255, 226, 70) if n < 1 else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if HMM <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={GONE + 2: 8, GONE + 3: 5, DROP: 5, DROP + 1: 3, DROP + 25: 7, DROP + 26: 4, V2: 5, STOP + 4: 6, STOP + 6: 7, STOP + 8: 5, OUT: 5, S1: 5, S2 + 5: 10, S2 + 6: 6, S2 + 9: 6, WIN: 4}, flash={FREE + 3: .3, GONE + 2: .35, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, WIN: .3})
HA, HB = ((-1.3, -.4, 1.5), (.8, -1.2, .3)), ((-.8, -1.2, .3), (1.3, -.4, 1.5)); KA, KB = ((-1.35, -.5, .9), (1.35, -.5, .9)), ((-1.2, -.6, 1.6), (1.2, -.6, 1.6))
SIT = [HA, HA, HB, HB, KA, KB, KA, KB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1)); LAP = ((-.5, -1.3, .3), (.5, -1.3, .3)); RUN = [((-.9, -1.1, .9), (1.1, .4, .5)), ((-1.1, .4, .5), (.9, -1.1, .9))]
UPF = ((0, -.34, .04, 0), (0, -.34, .04, 0))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, TR, GM, AR, strike, SQ, CH, BIG, TOPS, seat, FOLK, chief, SEATS
    import seat, cast, office, strike; from metro import SEATS
    B = K.beat; C = cast.Cast(K, P, SIT, DROP); TR = seat.Car(K.font, morning=True); GM = seat.Game(K.font); AR = [seat.Air(f"air{i}") for i in range(3)]; chief = K.boss(); chief.ARM = .36; FOLK = {k: office.Staff(k, k, c) for k, c in (("leek", (255, 206, 84)), ("onion2", (90, 160, 255)), ("egg", (255, 130, 178)))}
    for c in FOLK.values(): c.ARM = .36
    SQ = strike.Square(); CH = [strike.Chair(f"chr{i}", c, w, K.font, d) for i, (c, w, d) in enumerate((((255, 206, 70), "허리 아픔", 1), ((90, 160, 255), "우리도 앉자", 1), ((40, 200, 120), "무겁다", 1), ((255, 130, 178), "휴가 내놔", -1), ((150, 110, 240), "나 의자임", -1)))]; BIG = strike.Chair("chrb", (70, 50, 80)); BIG.o["far"] = 30.0
    TOPS = {c: max(v[2] for v in K.bpy.data.objects[c.name + "_mesh"].bound_box) * K.bpy.data.objects[c.name + "_mesh"].scale[2] for c in (*K.two, *FOLK.values(), chief)}
    for c in (*K.two, *FOLK.values(), chief):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 12.0


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a and not still(f) else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a * (not still(f))
    C.gone(*FOLK.values(), chief); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); [c.at(70, 0, -60, 0, B, 0) for c in (*CH, BIG)]; [q.at(70, 0, -60) for q in AR]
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


def street(f, pu):
    """Fifty years of this."""
    t, r = K.two; X = strike.QX; s = B.sway(f, 2); g = f - OUT; no = still(f); COL = [((1, .85, .5), (.5, 1, .75)), ((1, .65, .6), (.7, 1, .7)), ((1, .9, .6), (1, .6, .7))]; a = 0 if no else 1; SQ.pose(f)
    if f >= WIN:                                                         # it has never been carried before
        g = f - WIN; u = over(g + 1, 7); h = .16 * B.hop(f, 1.2); z = 1.32 + h; SQ.pose(f, True, (-1.0, z)); ln = .05 * s; CH[2].at(X, -.95, lerp(5.0, z + .05, u), f, B, .5, 1.62, ln, 1, ph=0, kick=1); CH[2].p.scale = (.001,) * 3
        for i, (c, d) in enumerate(((t, -1), (r, 1))): c.expr(("laugh", "tongue")[(B.n(f) // 2 + i) % 2]); c.pose(x=X + d * 1.62, y=-1.0, z=h, scale=1.18, squash=B.sq(f, .9), lean=.08 * s, hands=((-.85, -.5, 1.5), (.85, -.5, 1.5)), feet=((0, 0, .16 * max(0, s), 0), (0, 0, .16 * max(0, -s), 0)), crown=f * .5 * d)
        for i, (c, x) in enumerate(zip((FOLK["leek"], FOLK["onion2"], FOLK["egg"], chief), (-2.5, -1.0, 1.0, 2.5))): C.act(c, f, X + x, 2.2, 0, 1, 1.05, i=i, hands=WOO if (B.n(f) + i) % 2 else ((-1.2, -.4, 1.2), (1.2, -.4, 1.2)))
        C.light(f, "night", (X, -1, .5), 1.7, COL, pu=pu); K.aim(f, (X, -lerp(9.8, 11.6, u) + .7 * pu, 2.3), (X, -.8, 2.05), 38, .03 * s); return
    if f < R2:                                                           # left, right, left, right. Then they see us
        v = clamp(g / 24); y0 = lerp(3.0, .2, v)
        for i, c in enumerate(CH): row = i > 2; x = (-1.95, 0, 1.95, -1.1, 1.1)[i]; c.at(X + x, y0 + 2.2 * row, 0, f, B, a, 1.30, march=a, ph=i * 0, lean=.07 * sin((f - S1) * 1.5) * exp(-(f - S1) * .3) if no else 0); c.p.scale = (1,) * 3
        for i, (c, d) in enumerate(((t, -1), (r, 1))): n = f - S1; c.expr("blank" if no and n > 3 else "wince" if no else ("side", "laugh")[(g // 6 + i) % 2]); c.pose(x=X + d * .98, y=-2.7, z=0 if no else .12 * hop(g + 3 * i, 6), scale=1.15, squash=B.sq(f, .6) if a else 1 - .06 * clamp((n - 5) / 4), yaw=0, lean=.10 * s * a, hands=((-1.1, -.6, .3), (1.1, -.6, .3)) if no else SIT[(B.n(f) + i) % 8], crown=0)
        C.light(f, "night", (X, -1.2, .4), 2.0, COL, pu=pu); K.aim(f, (X, -12.9 + 1.0 * pu + 1.2 * ease((f - S1) / 8), 3.0), (X, 0, 1.85), 40, .03 * s * a); return
    q = f - S2; big = q >= 0; ld = exp(-max(0, q - 5) * .28) if q >= 5 else 0; L = [(t, -1.25, -1.5, 1.62, 0), (r, 1.25, -1.5, 1.62, 1), (FOLK["onion2"], 0, .9, 1.55, 2), (FOLK["egg"], -2.55, .9, 1.45, 3), (chief, 2.55, .9, 1.30, 4)]
    for i, (c, x, y, k, j) in enumerate(L):                              # and now it is their turn
        w = max(0, B.sway(f, 2, pi * (i % 2))); u = clamp((f - R2 - 1.0 * i) / 5); sq = 1 - (.13 + .15 * w * a) * (u >= 1) - (.20 * (q >= 5) + .22 * ld); sq = max(.42, sq); c.expr("blank" if no and q < 5 else "wince" if (B.n(f) + i) % 3 == 0 or no or u < 1 else ("tongue", "laugh")[(B.n(f) // 2 + i) % 2]); c.pose(x=X + x, y=y, z=0, scale=k, squash=sq, lean=.06 * s * a, hands=((-1.45, -.4, .45), (1.45, -.4, .45)), crown=0)
        top = TOPS[c] * k * sq - .02; hp = .22 * w * a * (u >= 1); CH[j].at(X + lerp(x * 1.2, x, u), lerp(y + 2.4, y + .42, u), lerp(0, top, u) + 2.0 * sin(pi * u) + hp, f, B, 0, 1.12, .10 * s * a, u, ph=pi * (i % 2), kick=a, sq=1 - .10 * w * a - .16 * ld); CH[j].p.scale = (1 - u if u < 1 else .001,) * 3
    if big: v = clamp((q - 1) / 4); BIG.at(X, .1, lerp(15, 3.02, v * v) - .25 * ld + (.40 * B.hop(f, 1) if a else 0), f, B, 0, 3.3, .05 * s * a, 1, kick=a, sq=(1 - .22 * ld) * (B.sq(f, .8) if a else 1))
    C.light(f, "night", (X, -1.2, .4), 2.0 + .9 * big, COL, pu=pu); z = ease(q / 6) if big else 0; K.aim(f, (X + lerp(.9, -.9, ease((f - R2) / 36)) * (1 - z), lerp(-12.9, -20.6, z) + 1.0 * pu * a, lerp(3.4, 4.8, z)), (X, 0, lerp(1.75, 4.0, z)), 40, .03 * s * a)
if __name__ == "__main__": main(sys.modules["__main__"])
