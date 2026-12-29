"""EP07, payday. "월급 들어왔다~!!" 112 BPM (P=8), 448 poses = 29.9 s. A side scroller with a balance in the corner and a chip samba. You run on the spot, the money runs properly.
Thirty seven won are left, and since that is nothing, nothing can happen to them: carnival."""
import studio
from studio import *
P, END = 8, 448
RENT, WORD, BUILD, DROP, NEAR1, W2, NEAR2, W3, CARD, HALT, AGAIN, CARN2, OUT, RIDE2, WIN, LAST = 30, 51, 60, 80, 112, 144, 168, 192, 208, 224, 240, 272, 296, 352, 408, 432
SHOTS = {0, RENT, WORD, BUILD, DROP, NEAR1, 128, W2, NEAR2, 184, W3, CARD, HALT, AGAIN, CARN2, OUT, RIDE2, WIN, LAST, END}
CAPTIONS = [(0, 26, "월급 들어왔다~!!", 122, WH), (31, WORD, "난 슬플 때...", 472, WH), (WORD, 62, "춤을 춰!!!", 122, Y), (BUILD + 3, DROP, "(다들 찾아옴)", 122, WH), (DROP + 1, 102, "(월급 지키는 중)", 122, Y), (W2 + 1, W2 + 20, "(실패하는 중)", 122, Y), (W3 + 1, CARD + 13, "(보스 등장)", 122, Y), (HALT + 6, AGAIN - 1, "(잔액 37원)", 122, WH), (AGAIN + 1, AGAIN + 24, "(해탈)", 122, Y), (OUT + 1, OUT + 22, "(은행도 달림)", 122, Y), (WIN + 1, LAST, "오늘의 1등", 122, WH), (WIN + 8, LAST, "37원", 168, Y), (LAST + 1, END, "(다음 월급까지 29일)", 122, WH)]
SUBS = []
SAYS = [(11, 26, "나 왔음 ㅋㅋ", "pay", .75), (66, 79, "줄 서 줄 ㅋㅋ", "umb", 1.2), (106, 112, "언젠간 도움됨", "umb", 1.0), (114, 127, "언제? ㅋㅋ", "rella", .95), (131, 143, "약정 3년 남음", "fon", 1.0), (158, 167, "배달비만 4천원 ㅋㅋ", "box", .95), (186, 192, "안 보는데 결제됨", "tv", 1.0), (209, 222, "저번 달의 너임 ㅋㅋ", "card", 2.6), (229, 239, "나 혼자 남음...", "lst", 1.05), (252, 270, "어차피 없는 거 놀자", "rent", 1.0), (276, 293, "나 할부로 추는 중", "card", 1.1), (308, 326, "분명 줬는데 ㅋㅋ", "hcom", 5.4), (334, 351, "대출 ㄱㄱ?", "hbank", 4.4), (384, 402, "야 치킨 시켰다", "hchk", 3.9), (418, LAST, "저축 완료 ㅋㅋ", "lst", 1.1)]
EATS = [(RENT, 750000), (104, 180000), (130, 79000), (156, 312000), (174, 96000), (186, 54900), (199, 200000), (222, 678100)]
PAY = 2350037
party = lambda f: DROP <= f < HALT or AGAIN <= f < LAST
KIT = dict(looks=("suit", "black"), arm=.42)


def hud(d, f, font):
    """The only thing on the screen that tells the truth."""
    from PIL import ImageFont
    g = 37 if f < 7 or f >= LAST else int(lerp(37, PAY, (f - 7) / 7)); hit = None
    for a, v in EATS:
        if 14 < f and f >= a and f < LAST: g -= int(v * (clamp((f - a + 1) / 4) if a != RENT else 1)); hit = (a, v) if f < a + (12 if a < CARD else 8) and a != RENT else hit
    if f >= EATS[-1][0] + 4: g = 37
    ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(26, 14, 40)); x = 64 + (8 * sin(f * 5) if hit and f < hit[0] + 5 else 0); d.fontmode = "1"
    d.text((x, 276), "잔액", fill=(255, 226, 60), **k); d.text((x + 148, 276), f"{g:,}원", fill=(255, 90, 90) if hit or g == 37 and int(f * .5) % 2 == 0 and f > HALT else (255, 255, 255), **k)
    w = "1-1" if f < W2 or f >= LAST else "1-2" if f < W3 else "1-3" if f < AGAIN else "1-4" if f < OUT else "???"; d.text((1080 - 64 - d.textlength(w, font=ft), 276), w, fill=(150, 240, 255), **k)
    if hit: pop(d, hit[1], f - hit[0], font, 900 if hit[0] < CARD else 440)


def pop(d, v, q, font, y=620):
    from PIL import ImageFont
    t = f"-{v:,}"; fs = ImageFont.truetype(font, 84); d.text((540 - d.textlength(t, font=fs) / 2, y - 9 * q * (y > 500)), t, font=fs, fill=(255, 70, 80), stroke_width=12, stroke_fill=(255, 255, 255))


LOOK = dict(mood=lambda f: "sad" if RENT <= f < WORD else "build" if BUILD <= f < DROP else "cold" if HALT <= f < AGAIN else "big" if OUT <= f < LAST or AGAIN <= f < AGAIN + 16 else "party" if party(f) else "day", haze=lambda f: .35 if RENT <= f < WORD else .03, hud=hud,
            shake={6: 3, DROP: 4, 104: 5, 130: 5, 156: 5, 174: 5, 186: 5, 199: 5, CARD: 5, CARD + 1: 3, 222: 8, 223: 5, AGAIN: 5, OUT: 5, OUT + 1: 3}, flash={6: .4, WORD: .3, DROP: .5, W2: .6, W3: .6, CARD: .3, 222: .35, AGAIN: .6, AGAIN + 1: .25, OUT: .6, WIN: .3, LAST: .7, LAST + 1: .3})
a_, b_, c_, d_ = (.9, -1.2, 1.25), (1.35, -.2, .25), (1.7, -.4, 1.2), (.7, -.4, 1.95); m_ = lambda p: (-p[0], p[1], p[2])
RUNH = [(m_(a_), b_), (m_(b_), a_), (m_(a_), b_), (m_(b_), a_), (m_(c_), c_), (m_(b_), b_), (m_(d_), d_), (m_(b_), b_)]


def build(K):
    global G, B, ST, EX, bank
    import game, town; from street import EX, House, sign
    B = K.beat; G = game.Game(K.font); ST = town.Town(K.font); ST.gym = ST.com; sky(K.bpy.data.objects["st_sky"], [(0, (60, 170, 255)), (.45, (120, 220, 250)), (.7, (255, 236, 150)), (1, (255, 170, 110))], 26, (255, 255, 255), 41)
    h = bank = House("hbank", 3.6, 4.6, (255, 214, 90), lit=(255, 255, 230), rows=5, cols=4, face=(0, .70, .55), limb=(80, 200, 130)); sign("bk1", "방토은행", .56, (0, -1.26, 1.55), (30, 120, 90), (255, 255, 255), K.font, h.o); sign("bk2", "대출 즉시", .36, (0, -1.26, 1.02), (236, 52, 70), (255, 240, 170), K.font, h.o); w = game.cloth("bkc", (255, 250, 236)); [game.lathe(f"bk_c{i}", [(.17, 0), (.14, .06), (.14, .80), (.18, .86)], w, h.o, 14).__setattr__("location", (x, -1.28, .02)) for i, x in enumerate((-1.5, 1.5))]; h.pose(-60, 40)


def runner(c, f, x, y, z=0.0, side=1, scale=1.0, amt=1.0, e=None, yaw=.42, spin=0.0):
    """달리기춤: knees up, arms pumping, no distance covered."""
    h = moves(f, P, RUNH, 2); w = 2 * pi * f / P + (0 if side > 0 else pi); c.expr(e or ("laugh", "tongue", "proud", "laugh")[(B.n(f) // 2 + (side < 0)) % 4])
    c.pose(x=x, y=y, z=z, yaw=yaw + spin, scale=scale, squash=B.sq(f, 1.0), hop=B.hop(f, .9), lean=.12 + .10 * B.sway(f, 2), hands=h, feet=[(.26 * cos(w + pi * j) * amt, 0, .22 * max(0, sin(w + pi * j)) * amt, 0) for j in (0, 1)], crown=f * .7 * side * party(f), crown_lift=.07 * party(f))


SEAT = dict(rent=(-1.72, 2.02), umb=(-1.02, 2.02), fon=(-.32, 2.02), box=(.28, 3.02), cof=(.98, 3.02), tv=(1.68, 3.02), env=(-1.75, 0.0))
WHO = ["rent", "umb", "fon", "box", "cof", "tv", "env"]


def mobs(f, X, only=None, chase=True):
    """Before: coming at you. During: in your pocket. After: dancing on your savings."""
    for n, (a, _) in zip(WHO, EATS):
        m = G.m[n]; sx, sz = SEAT[n]; sy = .75 if sz else 1.0
        if only and n not in only: m.o.location = (0, 0, -70); continue
        g = f - a
        if f >= AGAIN or g >= 10: m.at(X + sx, sy, sz + .35 * B.hop(f, 1) * bool(sz), f, B, 1, .78)
        elif g >= 0: u = g / 10; m.at(X + lerp(-.1, sx, u), lerp(-.5, sy, u), lerp(.95, sz, u) + 2.6 * u * (1 - u), f, B, 1, lerp(1.05, .78, u), lean=-2 * pi * ease(u))
        elif g >= -16 and chase: u = 1 + g / 16; m.at(X + lerp(3.4, .1, u ** 1.4), lerp(-.3, -.5, u), .95 * u ** 3 + abs(sin(u * pi * 2)) * .5 * (1 - u), f, B, 1, 1.05, run=1)
        else: m.o.location = (0, 0, -70)


def boss(f, X, x, y, z, k, amt=1.0):
    m = G.m["card"]; m.at(X + x, y, z, f, B, amt, k); s = B.sway(f, 2) * amt; o = f % P
    for i, (t, h) in enumerate(G.arm): q = (-1, 1)[i]; e = (q * .82, -.10, .40 + .34 * s * q); K.retro.set_tube(t, [(q * .58, 0, .36), (q * .76, -.04, .26), e]); h.location = e


def pose(f):
    t, r = K.two; p = party(f); a = 1.0 if p else 0.0; pu = B.pump(f) * a; s = B.sway(f); K.smile.set_all("party" if p else "shock" if HALT <= f < AGAIN else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(DROP <= f < LAST)
    X = .2 * max(0, f - DROP) if f < HALT else .2 * (HALT - DROP) if f < AGAIN else .2 * (f - AGAIN + HALT - DROP); X = 0 if f >= LAST else X
    for q in (G.pay, G.last, G.blk): q.location = (0, 0, -70)
    G.burst(-99, 0, 0, 0, 0); [setattr(m.o, "location", (0, 0, -70)) for m in G.m.values()]; [c.pose(x=70, y=0, z=-30) for c in K.two]
    if OUT <= f < LAST: return out(f)
    w = 0 if f < W2 or f >= LAST else 1 if f < W3 else 2 if f < AGAIN else 3; G.world(w, X, f if not HALT <= f < AGAIN else HALT, B, a, plat=0 if f < BUILD or f >= LAST else snap(f - BUILD + 1, 8) if f < DROP else 1)
    c1 = (((1, .75, .35), (.4, .85, 1)), ((1, .35, .8), (.35, .8, 1)), ((1, .45, .2), (1, .7, .3)), ((1, .4, .6), (.3, 1, .85)))[w]
    amb, sun = (((.86, .95, 1), .85), ((1, .96, .86), 2.1)) if w in (0, 3) else (((.72, .60, 1), .70), ((1, .82, .95), 1.3)) if w == 1 else (((1, .68, .66), .62), ((1, .82, .66), 1.4)); rims, pin = (*c1, .6 + 1.4 * pu), ((1, .95, .88), .55)
    if RENT <= f < WORD: amb, sun, rims, pin = ((.50, .60, 1), .50), ((.8, .86, 1), .5), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .85), .8)
    elif BUILD <= f < DROP: q = (f - BUILD) / 20; amb, sun = ((.70, .66, 1), .56), ((1, .84, .8), .8); rims = (*c1, .4 + 1.5 * q * (f % 3 == 0))
    elif HALT <= f < AGAIN: amb, sun, rims, pin = ((.56, .60, .95), .46), ((.9, .9, 1), .4), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .96, .88), 1.1)
    K.light(amb, sun, rims, pin, (X, -.2, .6), 1.3)
    if f < RENT or f >= LAST:                                            # payday, one second past midnight
        g = f if f < LAST else f - LAST - 16; j = max(0, sin(pi * clamp((g - 2) / 7))) if g >= 2 else 0; bump = exp(-.6 * max(0, g - 5)) * (g >= 5); G.blk.location = (X - .45, 0, 2.02 + .35 * bump); G.blk.scale = (1, 1, 1 - .2 * bump)
        t.expr("blank" if g < 2 else "laugh"); t.pose(x=X - .45, y=0, z=.98 * j, yaw=.2, squash=.80 if g in (1, 2) else 1 + .12 * j, hands=((-1.2, -.3, .2 + 1.7 * (j > .1)), (1.2, -.3, .2 + 1.7 * (j > .1))) if g < 10 else ((-1.2, -.3, 1.6 + .3 * sin(f)), (1.2, -.3, 1.6 - .3 * sin(f)))); r.expr("blank" if g < 6 else "laugh"); r.pose(x=X + .75, y=.1, z=.18 * abs(sin(g * .5)) * (g > 7), yaw=-.25, hands=((-1.2, -.3, .2 + 1.5 * (g > 7)), (1.2, -.3, .2 + 1.5 * (g > 7))))
        if g >= 5: u = over(g - 5, 7); G.pay.location = (X + lerp(-.45, .10, u), -.5, lerp(2.2, 3.55, u) + .10 * sin(g * .5)); G.pay.rotation_euler = (0, .12 * sin(g * .5), 2 * pi * ease((g - 5) / 9)); G.pay.scale = (lerp(.5, 1.25, u),) * 3; G.burst(g, 5, X - .45, 0, 2.9)
        u = over(g - 5, 7) if g >= 5 else 0; K.aim(f, (X + .05, lerp(-9.4, -11.2, u), lerp(1.65, 2.05, u)), (X + .05, 0, lerp(1.65, 2.05, u)), 55, 0, .4)
    elif f < WORD:
        g = f - RENT; t.expr("sorry"); t.pose(x=X, y=0, z=0, squash=.88 + .015 * sin(f), hands=DOWN, lean=.05 * sin(f * .2)); G.m["rent"].at(X, 0, .76, f, B, 0, .80, lean=-.06); K.aim(f, (X + .02 * g, -5.6 + .04 * g, .98), (X + .02, 0, .92), 55, -.04)
    elif f < BUILD: g = f - WORD; r.expr("laugh" if f % 4 < 3 else "smug"); r.pose(x=X, y=-.2, z=0, squash={0: .84, 1: 1.13, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .1), (.8, -.3, 1.9)) if g > 1 else DOWN, lean=.07 * sin(g)); K.aim(f, (X + .3, lerp(-7.4, -5.4, over(g, 4)), .82), (X, 0, .80), 55, .06)
    elif f < DROP:
        g = f - BUILD; q = g / 20; j = .03 * q * (1 if f % 2 else -1); mobs(DROP, X, ["rent"])
        for i, (c, x) in enumerate(zip(K.two, (-.55, .55))): c.expr("side" if g < 9 else "smug" if f % 4 < 2 else "laugh"); c.pose(x=X + x + j, y=-.2, z=0, yaw=.42, squash=1 - .14 * q * (1 + .3 * (f % 2)), lean=-.15 * q, hands=((-1.0, -1.0, .9), (1.3, .2, .4)), crown=g * g * .02 * FL[i], crown_lift=.05 * q)
        for i, n in enumerate(("umb", "fon", "box", "cof")): u = over(g - i * 3, 6) if g >= i * 3 else 0; G.m[n].at(X + (1.55, -1.45, 1.0, -.85)[i] + 2.6 * (1 - u) * (1, -1)[i % 2], (-1.2, -1.2, 1.2, 1.2)[i], (0, 0, 1.05, 1.05)[i], f, B, .7, .95 if i < 2 else 1.1)
        K.aim(f, (X, lerp(-11.4, -9.8, q), 1.75), (X, 0, 1.75), 55, .03 * (1 if f % 2 else -1) * q)
    elif f < HALT:
        sp = 2 * pi * ease(((f - DROP) % 64 - 48) / 14) if (f - DROP) % 64 >= 48 else 0; runner(t, f, X - .62, -.2, 0, 1, spin=sp); runner(r, f, X + .58, -.1, 0, -1, spin=sp); mobs(f, X); near = [(a_, x) for a_, _ in EATS[1:7] if 0 <= f - a_ < 11 for x in (0,)]
        if near: G.burst(f, near[0][0], X, 0, .8, 10)
        if NEAR1 <= f < 128: u = over(f - NEAR1 + 1, 6); [setattr(t.root, "location", (90, 0, -30))]; K.aim(f, (X + .58 + .8 - .05 * (f - NEAR1), lerp(-7.6, -5.8, u) + pu, .95), (X + .60, 0, .86), 52, .05 * s)
        elif NEAR2 <= f < 184: u = over(f - NEAR2 + 1, 6); K.aim(f, (X - .62 - .8 + .05 * (f - NEAR2), lerp(-8.0, -6.6, u) + pu, 1.0), (X - .50, 0, 1.0), 52, -.05 * s)
        elif f >= CARD:
            g = f - CARD; u = over(g + 1, 7); boss(f, X, 0, 2.2, lerp(6.5, .95, u), 3.0); G.sets[2][3][0].location.z = G.sets[2][3][1].location.z = 30; [setattr(G.m[n].o, "location", (0, 0, -70)) for n in WHO if SEAT[n][1]]
            if f >= 222: G.burst(f, 222, X, -.5, 1.2, 14, 1.5)
            K.aim(f, (X + .2 * s, -10.8 + pu, 1.3), (X, 0, 1.85), 52, .04 * s)
        else: u = over(min(f - q0 for q0 in (DROP, 128, W2, 184, W3) if f >= q0) + 1, 6); K.aim(f, (X + .1, lerp(-9.0, -11.6, u) + pu, 2.05), (X + .1, 0, lerp(1.8, 2.12, u)), 54, .025 * s)
    elif f < AGAIN:                                                      # 0 1 2 3 4 5 6 ... 37
        g = f - HALT; boss(HALT, X, 0, 2.6, .95, 3.0, 0); G.sets[2][3][0].location.z = G.sets[2][3][1].location.z = 30; u = min(1, g / 5); b = abs(sin(g * .8)) * exp(-.35 * g); G.last.location = (X, -1.2, lerp(3.4, .66, u) + 1.0 * b * (g > 5)); G.last.scale = (.95,) * 3; G.crown.scale = (.001,) * 3; G.last.rotation_euler = (0, .1 * sin(g), 4 * pi * ease(g / 7))
        for i, (c, x) in enumerate(zip(K.two, (-1.0, 1.0))): c.expr("blank" if g < 11 else "side" if g < 14 else "smug"); c.pose(x=X + x, y=-.5, z=0, yaw=(.5, -.5)[i], squash=.92, hands=DOWN)
        K.aim(f, (X, lerp(-9.6, -8.0, g / 15), 1.25), (X, 0, 1.30), 52, 0, .4)
    else:                                                                # nothing left to lose
        g = f - AGAIN; G.crown.scale = (1,) * 3; mobs(f, X); boss(f, X, 1.72, 1.0, 0, .85); sp = 2 * pi * ease((g % 32 - 22) / 9) if g % 32 >= 22 else 0; runner(t, f, X - .82, -.4, 0, 1, spin=sp); runner(r, f, X + .82, -.4, 0, -1, spin=sp); G.last.location = (X, -.7, 1.55 + .35 * B.hop(f, 2)); G.last.scale = (.72 * (2 - B.sq(f)), .72, .72 * B.sq(f)); G.last.rotation_euler = (0, .2 * s, 0)
        if f >= CARN2: h = f - CARN2; u = h / 24; K.aim(f, (X + lerp(-3.2, 3.2, ease(u)), -9.8 + pu, 1.9), (X, .3, 2.0), 52, .04 * s)
        else: u = over(g + 1, 7); K.aim(f, (X, lerp(-7.5, -11.6, u) + pu, 2.05), (X, 0, lerp(1.4, 2.12, u)), 54, .03 * s)


def out(f):
    """The street has read your statement and is coming along anyway."""
    g = f - OUT; s = B.sway(f); pu = B.pump(f) * 1.2; X = g * .30; win = f >= WIN; tw = snap(f - 336, 11) if 336 <= f < 347 else snap(f - 392, 11) if 392 <= f < 403 else 0; K.light(((.94, .95, 1), .82), ((1, .94, .80), 2.2), ((1, .6, .4), (.4, .8, 1), .7), ((1, .95, .88), .7), (EX + X, -4.8, 1.2), 2.0); [setattr(q, "hide_render", True) for q in G.skies]; [setattr(q[0], "location", (0, 0, -90)) for q in G.sets]
    parade(ST, f, B, X, 0, .8, tw); ph = pi * f / P; arms = (.62 + .38 * s, .62 - .38 * s); q = B.sq(f, .8); A = P * .8 / pi * 1.55
    bank.pose(X - 4.5, 1.2, 1, B.hop(f, 3.0), q, .14 * s + .05, .42, arms, 0, 1.9, None, (ph, 1, 0, A * .9, 1.1)); ST.chick.pose(X + 4.7, 1.2, 1, B.hop(f, 3.0), q, .14 * s + .05, .42, arms, 0, 1.3, None, (ph, 1, 0, A * .8, .9)); ST.cu.pose(-60, 40); ST.hold()
    G.crown.scale = (1,) * 3; y0 = -5.6; k = 1.35
    for i, c in enumerate(K.two): runner(c, f, EX + X + (-1.35, 1.35)[i], y0, B.hop(f, 1.2), FL[i], k, yaw=.42)
    for i, n in enumerate(WHO): G.m[n].at(EX + X + (-3.0, -2.3, 2.4, 3.1, -3.9, 4.0, -4.8)[i], y0 + .5 + .4 * (i % 3), 0, f, B, 2.0, 1.25, run=1, yaw=.3)
    m = G.m["card"]; boss(f, EX + X, 4.9, y0 + .6, 0, 1.3); u = over(f - WIN + 1, 7) if win else 0; G.last.location = (EX + X, y0 - .3, lerp(1.5, 1.45, u) + B.hop(f, 1.8)); kk = lerp(1.0, 1.55, u); G.last.scale = (kk * (2 - B.sq(f)), kk, kk * B.sq(f)); G.last.rotation_euler = (0, .18 * s, 2 * pi * ease((f - WIN) / 9) if win else 0)
    if win: u = over(f - WIN + 1, 8); K.aim(f, (EX + X, lerp(-16.6, -15.4, u) + pu, 1.75), (EX + X, 0, 2.05), 48, .04 * s)
    elif f < RIDE2: u = over(g + 1, 8); w = lerp(-.05, .30, g / 56); K.aim(f, (EX + X + 21 * sin(w), lerp(-13, -21, u) * cos(w) + pu, 1.7), (EX + X - .6, 0, lerp(3.4, 4.6, u)), 42, .05 * s)
    else: w = lerp(.34, -.34, ease((f - RIDE2) / 56)); K.aim(f, (EX + X + 21 * sin(w), -20 * cos(w) + pu, 1.3 + 1.8 * sin(pi * (f - RIDE2) / 56)), (EX + X, 0, 4.4), 41, .05 * s)


def rich_hud(d, g, font, h0): h0(d, RENT - 1 if g < 42 else RENT, font); 42 <= g < 54 and pop(d, 750000, g - 42, font)


@scene(cuts=(18, 34, 42, 54, 63), captions=[(2, 18, "(나 이제 부자임)", 122, WH), (43, 54, "(월세 나감)", 122, Y)], says=[(21, 34, "안녕 ㅋㅋ 오늘 1일임", "rent", 1.15)], shake={44: 6, 45: 4}, flash={44: .22}, hud=rich_hud)
def rich(g):
    """Fourteen poses of being rich, one of not."""
    pose(RENT - 1); t, r = K.two; m = G.m["rent"]; [c.pose(x=70, y=0, z=-30) for c in K.two]; G.burst(-99, 0, 0, 0, 0); G.blk.location = (0, 0, -70); G.pay.rotation_euler = (0, .10 * sin(g * .5), 0); G.pay.scale = (.78,) * 3; G.pay.location = (.62, -.30, .62 + .03 * sin(g * .8)); K.smile.set_all("smile" if g < 54 else "side"); hug = ((-1.2, -.5, .4), (1.0, -1.0, .75))
    K.light(((.86, .95, 1), .85) if g < 42 else ((.52, .62, 1), .52), ((1, .96, .86), 2.0 if g < 42 else .6), ((1, .75, .35), (.4, .85, 1), .5), ((1, .95, .88), .6 if g < 54 else .85), (0, -.2, .6), 1.3); b = g >= 44; br = .015 * sin(g * .5)
    t.expr("laugh" if g < 34 else "blank"); t.pose(x=-.35, y=0, z=0, squash=(1 + br) if not b else .86 + .10 * exp(-.5 * (g - 44)) * cos(g * 2), lean=.08 * sin(g * .5) * (g < 18), yaw=.12, hands=hug if not b else DOWN)
    if g < 18: K.aim(0, (.10, -6.2 + .02 * g, .95), (.10, 0, .86), 50, .03, 0)
    elif g < 34: h = g - 18; u = ease(h / 9); m.at(lerp(3.2, 1.75, u), -.2, 0, g, B, 0, 1.15, lean=.08 * sin(h * .9) * (h > 8), run=1 if h < 9 else 0); m.o.location.z += .20 * abs(sin(h * .8)) * (h < 10); K.aim(0, (1.45, -5.8, 1.05), (1.45, 0, 1.0), 50, -.03, 0)
    elif g < 42: m.at(1.75, -.2, 0, g, B, 0, 1.15); K.aim(0, (.0, -5.0, .95), (-.08, 0, .82), 50, .02, 0)
    elif g < 54:
        h = g - 42; u = clamp(h / 2); m.at(lerp(1.75, -.35, u), 0, lerp(0, .72, u) + 1.6 * u * (1 - u), g, B, 0, .95, lean=-.08 * b)
        if b: G.burst(g, 44, -.35, 0, .8); G.pay.location = (.62 + .10 * (h - 2), -.3, .62 + .22 * (h - 2) - .035 * (h - 2) ** 2); G.pay.rotation_euler = (0, .5 * (h - 2), 0)
        K.aim(0, (.05, -7.4, 1.10), (.05, 0, 1.12), 50, 0, 0)
    else:
        h = g - 54; G.pay.location = (0, 0, -70); m.at(-.35, 0, .74, g, B, 0, .80, lean=-.06)
        if g < 63: r.expr("side"); r.pose(x=1.0, y=.1, z=0, yaw=-.35, hands=DOWN); K.aim(0, (.2, -12.0, 1.9), (.2, 0, 1.9), 55, 0, 0)
        else: h = g - 63; tears(t, h); t.pose(x=-.35, y=0, z=0, squash=.88 - .04 * ease((h - 5) / 6), yaw=.06, hands=DOWN); K.aim(0, (-.20, -5.0 + .02 * h, .90), (-.32, 0, .84), 55, .04, 0)


INS = [(RENT, 0, 78, rich, lambda g: "day" if g < 42 else "cold" if g < 63 else "sad")]


if __name__ == "__main__": main(sys.modules["__main__"])
