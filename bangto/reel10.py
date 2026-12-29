"""EP10, home time. "먼저 들어가 보겠습니다~!!" Backwards, waving, into the boss. 150 BPM (P=6), 546 poses = 36.4 s. 뽕짝, and the dance people do standing up in a moving coach.
First verse: a singing room. The machine gives them two more hours. Second verse: the room was a coach. Third verse: the coach has legs, and everybody who ever won is on the road."""
import studio
from studio import *
P, END = 6, 546
BUMP, HOLD, FACE, SEEN, SPLIT, CRY, SAD, WORD, BUILD, DROP, MIC, TAMB, SVC, C2, PRZ, CLAP, OUT, WIN, HOME = 28, 40, 56, 66, 80, 92, 99, 122, 131, 144, 192, 216, 240, 264, 312, 336, 360, 456, 510
SHOTS = {0, BUMP, HOLD, FACE, SEEN, SPLIT, CRY, WORD, BUILD, DROP, MIC, TAMB, SVC, C2, PRZ, CLAP, OUT, WIN, HOME, END}
SUBS = [(0, 26, "오후 6시 (칼퇴각)", 88)]
CAPTIONS = [(0, BUMP, "먼저 들어가", 124, WH), (0, BUMP, "보겠습니다~!!", 168, WH), (FACE + 1, SEEN + 3, "(전원 참석)", 104, Y), (SPLIT + 2, CRY, "(N빵임)", 104, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD + 3, "춤을 춰!!!", 104, Y), (DROP + 1, DROP + 24, "(일단 1차)", 104, Y), (C2 + 1, C2 + 26, "(2차 가는 중)", 104, Y), (OUT + 1, OUT + 28, "(3차는 고속도로)", 104, Y), (WIN + 1, HOME, "오늘의 1등", 104, WH), (WIN + 10, HOME, "막차", 150, Y), (HOME + 1, END, "(3시간 뒤 출근)", 104, WH)]
SAYS = [(BUMP + 2, HOLD, "어디 가? ㅋㅋ", "pump", 1.42), (SEEN + 3, SPLIT, "나도 약속 있는데", "leek", 1.35), (SPLIT + 1, CRY, "2차도 있음 ㅋㅋ", "pump", 1.25), (DROP + 28, DROP + 46, "이거 내 심정임", "ntv", 1.22), (MIC + 1, TAMB, "한 곡만 더 ㅋㅋ", "pump", 1.25), (TAMB + 2, SVC, "나 팔 빠짐 ㅋㅋ", "tamb0", .5), (SVC + 6, C2, "집에 못 감 ㅋㅋ", "sofa1", 1.12), (C2 + 28, PRZ - 1, "나 멀미남 ㅋㅋ", "bst0", 1.7), (PRZ + 2, CLAP, "우리 다 1등 출신임", "cbtn", 1.15), (CLAP + 2, OUT, "이불도 옴 ㅋㅋ", "duv_f", .95), (OUT + 14, OUT + 32, "기름 없음 ㅋㅋ", "hbus", 3.1), (OUT + 36, OUT + 54, "나도 회식임?", "hcu", 4.1), (OUT + 58, OUT + 76, "대리 부를게 ㅋㅋ", "hchk", 4.3), (OUT + 79, WIN - 1, "나 아직도 1임 ㅋㅋ", "one", 1.35), (WIN + 16, HOME - 4, "나 방금 떠남 ㅋㅋ", "htrn", 3.45), (HOME + 8, END, "출근 ㅋㅋ", "alm", 1.15)]
KIT = dict(looks=("suit", "black"), arm=.42)
party = lambda f: DROP <= f < SVC or C2 <= f < HOME
LOOK = dict(mood=lambda f: "cold" if FACE <= f < CRY or SVC <= f < C2 else "sad" if CRY <= f < WORD else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if party(f) else "day", haze=lambda f: .30 if CRY <= f < WORD else .05,
            shake={BUMP: 8, BUMP + 1: 5, HOLD + 2: 5, DROP: 5, DROP + 1: 3, SVC: 5, C2: 6, C2 + 1: 3, OUT: 6, OUT + 1: 3, WIN: 4, HOME: 4}, flash={BUMP: .35, HOLD + 2: .3, WORD: .3, DROP: .55, DROP + 1: .2, SVC: .4, C2: .6, C2 + 1: .2, OUT: .5, WIN: .3, HOME: .5})
# the coach dance: poke the roof, poke the roof, clap low, clap high, and wind the wool
PL, PR = ((-.60, -.7, 2.0), (1.2, -.6, .35)), ((-1.2, -.6, .35), (.60, -.7, 2.0)); CL, CH = ((-.26, -1.45, .45), (.26, -1.45, .45)), ((-.24, -.9, 1.95), (.24, -.9, 1.95)); RA, RB = ((-.5, -1.35, .95), (.4, -1.35, .45)), ((-.4, -1.35, .45), (.5, -1.35, .95)); BYE, REST = ((-1.2, -.5, .3), (1.1, -.7, 1.7)), ((-1.25, -.7, .25), (1.25, -.7, .25))
PONG = [PL, PR, PL, PR, CL, CH, CL, CH, RA, RB, RA, RB, PR, PL, PR, PL]


def build(K):
    global B, OF, NB, CO, HM, BUS, TRN, ST, EX, chief, staff, leek, egg, onion, peas, sheep, cav, one, sprig, duv, btn, won, HALO, FL2, NX, BX, HX, nota
    import feast, town, office, reel08, chat, salon, dental, bedroom; from street import EX, sign
    NX, BX, HX = feast.NX, feast.BX, feast.HX; B = K.beat; chief = K.boss(); OF = office.Office(K.font); OF.park(); OF.screen.location.x = 60; OF.table.location.x = 60; OF.door.location = (0, -.07, 0); OF.door.scale = (1.5, 1, 1.05); OF.plant.location = (-1.62, 1.9, 0); OF.water.location.x = 1.66
    for i, c in enumerate(OF.chairs): c.at(60 + i, 0)
    sign("exit", "퇴근", .40, (0, -.08, 2.68), (40, 190, 110), (255, 255, 255), K.font, OF.back); nota = K.retro.empty("nota"); sign("nota_a", "오늘 회식", .62, (0, 0, 0), (244, 54, 76), (255, 240, 120), K.font, nota); K.smile.put("nota", 0, -.06, .52, .01, nota)
    NB, CO, HM = feast.Room(K.font), feast.Coach(K.font), feast.Home(K.font); BUS, TRN = feast.coach(K.font), feast.last(K.font); BUS.pose(60, 40); TRN.pose(60, 40)
    leek, egg, onion = office.Staff("leek", "leek", (255, 116, 92)), office.Staff("egg", "egg", (255, 202, 64)), office.Staff("onion2", "onion2", (72, 132, 240)); peas = [office.Staff("pea", f"pea{i}") for i in range(4)]; sheep, cav = bedroom.Sheep(0), dental.Tooth(0, True); staff = [leek, egg, onion, *peas]
    for c in (*staff, sheep, cav, chief): c.ARM = .36
    one, sprig, duv = chat.One(), salon.Sprig(), bedroom.Duvet(); btn, won = feast.Prize("cbtn", "닫힘", (255, 90, 110), (255, 255, 255), K.font), feast.Prize("won", "37원", (255, 206, 70), (150, 80, 20), K.font)
    ST = town.Town(K.font); feast.road(); ST.com.o.location = (EX, 0, -60); HALO = reel08.halo(K, "halo", 1.62, (255, 90, 150), (255, 220, 90))
    sky(K.bpy.data.objects["st_sky"], [(0, (52, 40, 150)), (.45, (124, 70, 220)), (.75, (255, 110, 180)), (1, (255, 190, 130))], 20, (190, 140, 250), 53)


def act(c, f, x, y, z=0.0, amt=1.0, scale=1.0, e=("laugh", "tongue"), i=0, yaw=0.0, lean=0.0, hands=None, feet=None, T=PONG):
    c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); s = B.sway(f, 2); u = max(0, s), max(0, -s)
    c.pose(x=x + .05 * amt * s, y=y, z=z + amt * B.hop(f, .7), yaw=yaw, scale=scale, squash=B.sq(f, amt * 1.1), lean=lean + amt * .16 * s, twist=.12 * amt * s, hands=hands or moves(f, P, T), feet=feet or ((0, 0, .15 * amt * u[0], 0), (0, 0, .15 * amt * u[1], 0)), crown=f * .7 * FL[i % 2] if amt and i < 2 else 0, crown_lift=.05 * bool(amt and i < 2))


def champs(f, spots, k=1.0, yaw=0.0):
    """Everybody who has ever won. spots: seven places."""
    s = B.sway(f, 2); q, h = B.sq(f, 1.1), B.hop(f, 1.2); P_ = dict(zip(("duv", "cav", "btn", "won", "sprig", "one", "sheep"), spots))
    if P_["duv"]: x, y, z = P_["duv"]; duv.at((x, y, z + 1.45 * k + h), 0, None, .95 * k, .45, f * 2 * pi / 12, 0, yaw)
    if P_["cav"]: x, y, z = P_["cav"]; act(cav, f, x, y, z, 1, k, i=2, yaw=yaw)
    if P_["btn"]: x, y, z = P_["btn"]; btn.pose(x, y, z + h, k, .16 * s, q, yaw, s)
    if P_["won"]: x, y, z = P_["won"]; won.pose(x, y, z + h, k, -.16 * s, q, yaw, -s)
    if P_["sprig"]: x, y, z = P_["sprig"]; sprig.pose(x, y, z, hop=h, lean=.2 * s, squash=q, yaw=yaw, k=1.15 * k, step=s)
    if P_["one"]: x, y, z = P_["one"]; one.pose(x, y, z, .95 * k, hop=h, lean=.18 * s, squash=q, step=s, arms=B.sway(f), yaw=yaw)
    if P_["sheep"]: x, y, z = P_["sheep"]; act(sheep, f, x, y, z, 1, k, i=3, yaw=yaw)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "side" if BUMP <= f < CRY else "shock" if SVC <= f < C2 else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(DROP <= f < END); pu = B.pump(f) * a
    for c in (chief, *staff, sheep, cav): c.pose(x=70, y=0, z=-30)
    K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); champs(f, [(70 + i, 0, -40) for i in range(7)]); nota.location = HALO[0].location = (70, 0, -30); [m.at(70, 0, -30) for m in (*NB.tamb, NB.mic)]; HM.alarm.at(70, 0, -30)
    in1, in2, st = DROP <= f < C2, C2 <= f < OUT, OUT <= f < HOME; OF.dance(f, 0); NB.pose(f, B, a * in1, 3 if f >= SVC else (B.n(max(0, f - DROP)) // 4) % 3); CO.pose(f, B, a * in2)
    c1 = [((1, .30, .75), (.30, .85, 1)), ((1, .85, .30), (.60, .40, 1)), ((.35, 1, .85), (1, .40, .60))][(B.n(f) // 4) % 3]
    amb, sun, rims, pin, at, k = ((1, .96, .92), .95), ((1, .90, .78), 1.5), ((1, .8, .6), (.8, .9, 1), .5), ((1, .97, .92), .5), (0, -1, 0), 1.15
    if FACE <= f < CRY: amb, sun, rims, pin = ((.76, .84, 1.0), .80), ((.9, .95, 1), .7), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .98, .94), .9)
    elif CRY <= f < WORD: amb, sun, rims, pin = ((.46, .54, 1.0), .50), ((.7, .8, 1), .28), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .84), 1.0)
    elif BUILD <= f < DROP: q = (f - BUILD) / 13; amb, sun, rims, pin = ((.62, .64, 1.0), .55), ((1, .8, .9), .5), (*c1, .4 + 1.6 * q * (f % 2)), ((1, .95, .9), .5 + .6 * q)
    elif in1: amb, sun, rims, pin, at = ((.92, .84, 1), .86 if a else .62), ((1, .90, .92), .9 if a else .5), (*c1, 1.2 + 2.2 * pu), ((1, .94, .92), .85), (NX, -.6, 0)
    elif in2: amb, sun, rims, pin, at = ((1, .94, .96), .95), ((1, .92, .84), 1.1), (*c1, .8 + 1.6 * pu), ((1, .96, .92), .7), (BX, -.8, 0)
    elif st: amb, sun, rims, pin, at, k = ((.86, .80, 1), .84), ((1, .86, .84), 1.7), (*c1, .9), ((1, .94, .92), 1.1), (EX + max(0, f - OUT) * .30, -6.0, 1.6), 2.2
    elif f >= HOME: amb, sun, rims, pin, at = ((.80, .86, 1), .85), ((1, .84, .74), 1.1), ((1, .7, .5), (.6, .7, 1), .5), ((1, .95, .9), .6), (HX, -.8, 0)
    K.light(amb, sun, rims, pin, at, k); (story if f < DROP else room if in1 else coach_ if in2 else outside if st else home)(f, a, pu)


def story(f, a, pu):
    t, r = K.two; A = K.aim; br = 1 + .010 * sin(f * .5); hop = lambda g, n=5: abs(sin(pi * g / n)); put = lambda c, x, e, **k: (c.expr(e), c.pose(**{**dict(x=x, y=-.9, z=0, scale=1.1, squash=br, hands=REST), **k})); gone = lambda *L: [c.pose(x=70, z=-30) for c in L]
    if f < BUMP:                                                         # out, backwards, waving
        g = f; y = lerp(-2.0, .35, ease(g / 28)); w = sin(g * 1.1); bye = lambda s: ((-1.2, -.5, .35), (1.05 + .22 * w * s, -.7, 1.75)); put(t, -.58, "laugh" if g % 6 < 4 else "proud", y=y, z=.13 * hop(g), lean=.09 * sin(g * .63), hands=bye(1)); put(r, .62, "laugh", y=y + .1, z=.13 * hop(g + 2), lean=-.09 * sin(g * .63), hands=((-1.05 + .22 * w, -.7, 1.75), (1.2, -.5, .35)))
        if g > 14: chief.expr("blank"); chief.pose(x=0, y=lerp(2.25, 1.55, ease((g - 14) / 14)), scale=1.55, hands=REST)
        A(f, (0, lerp(-6.4, -5.0, g / 28), 1.45), (0, .2, 1.28), 42, 0)
    elif f < HOLD: g = f - BUMP; q = {0: .74, 1: 1.14, 2: .95}.get(g, 1); put(t, -.58, "wince" if g < 4 else "blank", y=.30, squash=q); put(r, .62, "wince" if g < 4 else "blank", y=.34, squash=q); chief.expr("blank" if g < 5 else "smug"); chief.pose(x=0, y=1.35, z=.42, scale=1.70, squash=2 - q, hands=REST); A(f, (0, lerp(-4.9, -4.3, over(g + 1, 6)), 1.55), (0, .4, 1.22), 42, .03)
    elif f < FACE: g = f - HOLD; u = over(g - 1, 4) if g > 1 else 0; chief.expr("laugh" if g % 5 < 3 else "smug"); chief.pose(x=0, y=1.0, z=.22, scale=1.60, squash=1 + .05 * sin(g), hands=((-1.05, -.6, 1.55), (1.05, -.6, 1.55))); nota.location = (0, .25, lerp(.6, 2.55, u)); nota.rotation_euler = (0, .05 * sin(g * .8), 0); put(t, -.62, "blank", y=-.35, squash=1, scale=.95); put(r, .64, "blank", y=-.32, squash=1, scale=.95); A(f, (0, -4.7 + .01 * g, 1.50), (0, .4, 1.48), 42, -.02)
    elif f < SEEN: gone(r); put(t, 0, "blank", squash=1); A(f, (0, -4.0, 1.05), (0, -.9, .72), 46, 0)
    elif f < SPLIT:                                                      # they had all been about to go
        g = f - SEEN; put(t, 0, "blank", y=-1.1, scale=1.0, squash=1); gone(r)
        for i, (c, x, y, k) in enumerate(((leek, -1.22, .3, 1.2), (egg, 1.18, .35, 1.05), (onion, -.55, .75, 1.0), (peas[0], .55, .7, .95), (peas[1], 1.55, -.45, .9), (peas[2], -1.58, -.5, .9))): c.expr("side" if g > 5 else "laugh"); d = max(0, 1 - g / 5); c.pose(x=x * (1 - .25 * d), y=y, z=.12 * hop(g + i) * (g < 5), scale=k, yaw=-.5 * (1 if x > 0 else -1) * (g > 5), hands=BYE if g < 5 else REST)
        A(f, (0, -6.0, 1.45), (0, -.2, 1.12), 42, 0)
    elif f < CRY: g = f - SPLIT; gone(t, r); chief.expr("laugh" if g % 4 < 3 else "smug"); chief.pose(x=0, y=-.6, scale=1.25, squash=1 + .06 * sin(g * 1.4), lean=.07 * sin(g), hands=((-1.2, -.6, .3), (.95, -.9, 1.35))); OF.card.location = (.66, -1.95, 1.62); OF.card.scale = (.46,) * 3; OF.card.rotation_euler = (0, .12 * sin(g * .8), 0); A(f, (.12, -4.9 + .02 * g, 1.25), (.10, -.6, 1.02), 42, .04)
    elif f < WORD: g = f - CRY; q = ease((g - 5) / 6); gone(r); put(t, -.2, "blank"); tears(t, g); t.pose(x=-.2, y=-.9, z=0, scale=1.1, squash=1 - .06 * q, hands=REST, lean=.03 * sin(g * .25)); A(f, (-.02, -3.65 + .012 * g, .72), (-.18, -.9, .56), 48, .04)
    elif f < BUILD: g = f - WORD; u = over(g + 1, 4); gone(t); r.expr("laugh" if g % 4 < 3 else "smug"); h = sin(pi * clamp(g / 7)); r.pose(x=.10, y=-.9, z=.55 * h, scale=1.15, squash={0: .84, 1: 1.14, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .2), (1.1, -.3, 1.9)), lean=.10 * sin(g)); A(f, (0, lerp(-4.3, -3.9, u), .95), (.10, -.9, .74 + .25 * h), 42, -.07)
    else: q = (f - BUILD) / 13; j = .025 * q * (1 if f % 2 else -1); [(c.expr("smug" if f % 4 < 2 else "laugh"), c.pose(x=x + j, y=-.9, z=0, scale=1.1, squash=1 - .28 * q, hands=CL)) for c, x in ((t, -.62), (r, .66))]; A(f, (0, lerp(-5.2, -6.6, q), 1.25), (0, -.7, lerp(.9, 1.3, q)), 42, 0)


def room(f, a, pu):
    t, r = K.two; A = K.aim; s = B.sway(f); X = NX; gone = lambda *L: [c.pose(x=70, z=-30) for c in L]; far = (f - DROP) % (2 * P) < P
    if f >= SVC:                                                         # two more hours, on the house
        g = f - SVC; [(c.expr("blank" if g < 14 else "side"), c.pose(x=X + x, y=y, scale=k, squash=1, hands=h)) for c, x, y, k, h in ((t, -.72, -.9, 1.0, PL), (r, .74, -.9, 1.0, PR), (leek, -1.42, .1, 1.1, CL), (egg, 1.40, .1, 1.0, CH), (chief, 0, .15, 1.30, CH))]; NB.tv.scale = (over(g + 1, 5) * .15 + .9,) * 3; A(f, (X, lerp(-6.4, -5.6, ease(g / 24)), 1.75), (X, .5, 1.36), 42, 0); return
    if f < MIC:
        g = f - DROP; act(t, f, X - .72, -1.0, 0, 1, 1.05, i=0); act(r, f, X + .74, -1.0, 0, 1, 1.05, i=1); act(chief, f, X, .25, 0, 1, 1.40, i=2, hands=((-.95, -.5, 1.6 + .2 * s), (.28, -1.25, .62))); NB.mic.at(X + .40, -1.60, 1.02 + B.hop(f, .8), 1.0, -.5)
        for i, (c, x, y, k) in enumerate(((leek, -1.40, .45, 1.1), (egg, 1.40, .45, 1.0), (peas[0], -1.45, -.6, .85), (peas[1], 1.48, -.6, .85))): act(c, f, X + x, y, 0, 1, k, i=i + 2)
        for i, m in enumerate(NB.tamb[:2]): m.at(X + (-1.28, 1.28)[i], -.6, 1.78 + .22 * sin(f * pi / 6 + i * pi), .8, .7 * B.sway(f, 1, i * pi))
        u = ease(g / 48); A(f, (X + lerp(-.9, .9, u), lerp(-7.4, -6.0, over(g + 1, 10)) + pu, 1.60), (X, .3, 1.30), 40, .05 * s)
    elif f < TAMB: g = f - MIC; gone(t, r); act(chief, f, X, -.8, 0, 1, 1.30, ("laugh", "tongue"), 2, .18 * s, hands=((-.95, -.5, 1.5 + .4 * s), (.15, -1.30, .55))); NB.mic.at(X + .28, -2.30, 1.00 + B.hop(f, .8), 1.0, -.45); act(peas[0], f, X - 1.25, .3, 0, 1, .95, i=3); act(peas[1], f, X + 1.25, .3, 0, 1, .95, i=4); A(f, (X + .5 * s, -5.0 + pu, 1.05), (X, -.6, .92), 42, .10 * s)
    else:
        g = f - TAMB; gone(chief)
        for i, (c, x) in enumerate(((leek, -1.05), (r, 0), (egg, 1.05))): act(c, f, X + x, -.6 + .3 * abs(x), 0, 1, 1.0, i=i, hands=PL if far == (i % 2 == 0) else PR)
        gone(t); [m.at(X + (-.9, 0, .9)[i], -1.75, 1.72 + .22 * sin(f * pi / P + i * pi), 1.0, .6 * B.sway(f, 1, i * pi)) for i, m in enumerate(NB.tamb)]; A(f, (X - .3 * s, -5.8 + pu, 1.25), (X, -.6, 1.12), 42, -.06 * s)


def coach_(f, a, pu):
    t, r = K.two; A = K.aim; s = B.sway(f); X = BX; R = CO.ROWS; Z = .58
    seats = lambda L: [act(c, f, X + x, y - .25, Z, 1, k, i=i + 2, hands=PL if (B.n(f) + i) % 2 else PR) for i, (c, x, y, k) in enumerate(L)]
    if f < PRZ:                                                          # all the way down the aisle
        g = f - C2; act(t, f, X - .42, -1.6, 0, 1, .92, i=0); act(r, f, X + .44, -1.1, 0, 1, .92, i=1); act(chief, f, X, .4, 0, 1, 1.10, i=2); seats(((leek, -1.42, R[0], .95), (egg, 1.42, R[0], .95), (onion, -1.42, R[1], .95), (peas[0], 1.42, R[1], .95), (peas[1], -1.42, R[2], .95), (peas[2], 1.42, R[2], .95))); champs(f, [None, (X - .3, 1.7, 0), None, None, None, (X + .35, 2.6, 0), (X, 3.6, 0)], .9); A(f, (X + .35 * sin(g * .12), lerp(-8.2, -6.4, over(g + 1, 10)) + pu, lerp(2.2, 1.75, ease(g / 40))), (X, .6, 1.62), 38, .06 * s)
    elif f < CLAP: act(t, f, 70, 0, -30); act(r, f, 70, 0, -30); champs(f, [None, (X + 1.15, -1.2, 0), (X - .52, -1.35, 0), (X + .40, -1.35, 0), (X - 1.25, -1.2, 0), (X + .82, -.5, .35), (X - .30, -.4, .45)], 1.0); act(chief, f, X + .1, 1.1, .3, 1, 1.2, i=2); A(f, (X + .25 * s, -6.6 + pu, 1.35), (X, -.6, 1.22), 40, .05 * s)
    else: g = f - CLAP; act(t, f, X - .62, -1.4, 0, 1, 1.05, i=0, yaw=2 * pi * ease((g - 12) / 8)); act(r, f, X + .64, -1.4, 0, 1, 1.05, i=1, yaw=-2 * pi * ease((g - 12) / 8)); act(chief, f, X, .1, 0, 1, 1.25, i=2); seats(((leek, -1.42, R[0], .95), (egg, 1.42, R[0], .95))); champs(f, [(X, -.9, 1.22), None, None, None, None, None, None], .85); A(f, (X, -7.0 + pu, 1.35), (X, -.5, 1.62), 40, -.06 * s)


def outside(f, a, pu):
    t, r = K.two; g = f - OUT; X = g * .30; s = B.sway(f); win = f >= WIN; tw = snap(g - 48, 12) if 48 <= g < 62 else 0; ph = pi * f / P; [q.location.__setitem__(2, -20) for q in ST.tree]; parade(ST, f, B, X, 0, .8, 0, BUS); ST.com.pose(X + .2, 3.6, 1, B.hop(f, 2), B.sq(f, .8), .1 * s, .3, (.62 + .38 * s, .62 - .38 * s), 0, 3.4); ST.hold(); [setattr(o, "hide_render", True) for o in ST.case.children_recursive]
    if not win:
        H, q = B.hop(f, 1), B.sq(f, .8); A_ = P * .8 / pi * 1.55; BUS.pose(X, -3.4, 1, H * 3.0 + 1.2 * sin(pi * tw), q, .07 * s + .03, .22 + .08 * s + 2 * pi * tw, (.62 + .38 * s, .62 - .38 * s), 0, 1.25, None, None if 0 < tw < 1 else (ph, 1, 0, A_, 1.1))
        from mathutils import Matrix, Vector
        o = BUS.o; M_ = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); top = lambda x: M_ @ Vector((x, 0, BUS.h + .10))
        for i, (c, x, k) in enumerate(((t, -.95, 1.35), (r, .95, 1.35), (chief, 0, 1.5), (leek, -2.2, 1.3), (egg, 2.2, 1.3))): v = top(x); act(c, f, v.x, v.y, v.z, 1, k, i=i, yaw=.2)
        W_ = lambda j: [(-.18 * cos(ph + pi * j + pi * m), 0, .24 * max(0, sin(ph + pi * j + pi * m)), 0) for m in (0, 1)]; Y = -8.2; Q = EX + X
        champs(f, [(Q - 3.1, Y + .8, .3), (Q - 1.75, Y + .3, 0), (Q - .72, Y - .3, 0), (Q + .28, Y - .3, 0), (Q + 1.15, Y, 0), (Q + 1.95, Y + .3, 0), (Q + 2.9, Y + .8, 0)], 1.2, .3); u = ease(g / 96); w = lerp(-.24, .26, u); K.aim(f, (Q + 19.5 * sin(w), -19.5 * cos(w) + pu, 1.5 + 1.8 * sin(pi * u)), (Q, -2, 4.3), 34, .04 * s)
    else:
        g = f - WIN; u = over(g + 1, 8); y = -9.0; BUS.pose(X, -1.2, 1, B.hop(f, 2), B.sq(f, .8), .06 * s, 0, (.62 + .38 * s, .62 - .38 * s), 0, 1.25); TRN.pose(X + lerp(6, 0, u), y, 1, B.hop(f, 1.6), B.sq(f, 1.1), .10 * s, .06 * s, (.62 + .38 * s, .62 - .38 * s), 0, .55); [act(c, f, EX + X + x, y - .75, 0, 1, .98, i=i) for i, (c, x) in enumerate(((t, -1.18), (r, 1.18)))]
        HALO[0].location = (EX + X, y + 1.0, 1.75 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * 1.1,) * 3; K.aim(f, (EX + X, y - lerp(6.2, 7.4, u) + pu, 1.55), (EX + X, y, 1.95), 36, .03 * s)


def home(f, a, pu):
    t, r = K.two; g = f - HOME; X = HX; r.pose(x=70, z=-30); K.smile.set_all("party", f // 3); ring = 1.0 if g > 6 else 0
    if g < 7: t.expr("sorry"); t.pose(x=X - .45, y=-.8, z=0, scale=1.15, squash=.90 + .03 * sin(g * .6), lean=-.05, hands=REST)
    else: t.expr("blank" if g > 9 else "wince"); t.pose(x=X - .45, y=-.8, z=0, scale=1.15, squash={7: 1.16, 8: 1.06}.get(g, 1), hands=REST)
    HM.alarm.at(X + .70, -.9, 0, .95, ring, f, .10 * sin(g * .9) * ring, 1 + .05 * ring * (f % 2)); K.aim(f, (X + .06, lerp(-6.2, -5.7, g / 36), 1.25), (X + .06, -.6, .92), 42, 0)


if __name__ == "__main__": main(sys.modules["__main__"])
