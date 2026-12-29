"""EP09, the group chat. "부장님 진짜 별로지 않냐~?" Sent to the group the boss is in. 112 BPM (P=8), 544 poses = 36.3 s. Amapiano, played on notifications.
The first verse is one shot: the camera scrolls, and they climb it by hopping on what people wrote. Second verse: the boss has come to look. Third verse: the phone leaves."""
import studio
from studio import *
P, END = 8, 544
SENT, HEAD, FACE, SEEN, TYPE, CRY, SAD, WORD, BUILD, DROP, JOIN, BOSS, C2, AGREE, PEAS, TILES, OUT, WIN, HOME = 34, 48, 66, 78, 94, 106, 115, 138, 147, 160, 288, 296, 312, 344, 360, 376, 408, 480, 530
SHOTS = {0, SENT, HEAD, FACE, SEEN, TYPE, CRY, WORD, BUILD, DROP, JOIN, BOSS, C2, AGREE, PEAS, TILES, OUT, WIN, HOME, END}
SUBS = [(0, 30, "단톡방 (친구방인 줄)", 88)]
CAPTIONS = [(0, SENT, "부장님 진짜", 124, WH), (0, SENT, "별로지 않냐~?", 168, WH), (SENT, HEAD, "(전송 완료)", 104, WH), (HEAD + 3, FACE, "(친구방 아님)", 104, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD + 3, "춤을 춰!!!", 104, Y), (DROP + 1, DROP + 22, "(채팅으로 덮는 중)", 104, Y), (JOIN + 1, C2, "(부장님 등장)", 104, WH), (C2 + 1, C2 + 24, "(부장님도 인정)", 104, Y), (TILES + 1, OUT, "(이모티콘 출시)", 104, Y), (OUT + 1, OUT + 24, "(폰이 먼저 도망감)", 104, Y), (WIN + 1, HOME, "오늘의 1등", 104, WH), (WIN + 8, HOME, "안 사라지는 1", 150, Y), (HOME, END, "(방금 사라짐)", 104, WH)]
SAYS = [(HEAD + 5, FACE, "다 보고있음 ㅋㅋ", "hdr", .85), (SEEN + 4, TYPE, "헐 ㅋㅋㅋ", "leek", 1.35), (DROP + 26, DROP + 44, "나 아직 안 없어짐 ㅋㅋ", "one", 1.35), (DROP + 58, DROP + 76, "이거 캡처각인데", "pea1", .95), (DROP + 90, DROP + 108, "더 올려 더 ㅋㅋ", "tori", 1.25), (C2 + 8, AGREE - 2, "내 얘기임? ㅋㅋ", "pump", 1.35), (AGREE + 1, PEAS, "솔직히 나도 별로임", "pump", 1.12), (PEAS + 1, TILES, "우린 못 봤음 ㅋㅋ", "pea2", .95), (TILES + 10, OUT, "이거 개비쌈 ㅋㅋ", "til4", .95), (OUT + 14, OUT + 30, "알림 좀 꺼라", "hchk", 4.3), (OUT + 33, OUT + 50, "나 배터리 3%임", "hpho", 9.7), (OUT + 53, WIN - 1, "아 읽씹당함 ㅋㅋ", "hcu", 4.1), (WIN + 14, HOME - 8, "한 명이 안 읽음 ㅋㅋ", "one", 3.1)]
KIT = dict(looks=("suit", "black"), arm=.42)
party = lambda f: DROP <= f < JOIN or C2 <= f < HOME
LOOK = dict(mood=lambda f: "cold" if FACE <= f < CRY or JOIN <= f < C2 else "sad" if CRY <= f < WORD else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if party(f) else "day", haze=lambda f: .30 if CRY <= f < WORD else .05,
            shake={HEAD: 5, HEAD + 1: 3, DROP: 5, DROP + 1: 3, BOSS + 3: 8, BOSS + 4: 5, C2: 6, C2 + 1: 3, OUT: 5, OUT + 1: 3, WIN: 3}, flash={SENT: .25, HEAD: .4, WORD: .3, DROP: .55, DROP + 1: .2, BOSS + 3: .4, C2: .6, C2 + 1: .2, TILES: .35, OUT: .5, WIN: .3, HOME: .5})
# thumbs. Left, right, left-left, send
TL, TR = ((-.55, -1.4, 1.25), (.55, -1.4, .45)), ((-.55, -1.4, .45), (.55, -1.4, 1.25)); SND, BCK = ((-1.4, -.5, .15), (.6, -1.6, 1.0)), ((-.6, -1.6, 1.0), (1.4, -.5, .15)); HA, HB = ((-1.3, -.3, 1.8), (1.3, -.3, 1.8)), ((-1.4, -.6, .5), (1.4, -.6, .5))
THUMB = [TL, TR, TL, SND, TR, TL, TR, BCK, HA, HB, HA, HB, TL, TR, SND, BCK]
HOLD = ((-.45, -1.35, .55), (.45, -1.35, .55))


def build(K):
    global C, B, ST, EX, chief, leek, egg, onion, peas, PH, BD, HALO
    import chat, town, office, reel08; from street import EX
    B = K.beat; C = chat.Chat(K.font); chief = K.boss(); leek, egg, onion = office.Staff("leek", "leek", (255, 116, 92)), office.Staff("egg", "egg", (255, 202, 64)), office.Staff("onion2", "onion2", (72, 132, 240)); peas = [office.Staff("pea", f"pea{i}") for i in range(6)]
    for c in (leek, egg, onion, *peas, chief): c.ARM = .36
    ST = town.Town(K.font); ST.com.o.location = (EX, 0, -60); PH = chat.phonehouse(K.font); PH.pose(60, 40); BD = [chat.badge(K.font, h, t) for h, t in ((ST.chick, "99+"), (ST.cu, "42"), *zip(ST.flats, ("7", "99+", "300", "99+", "12")), (PH, "1"))]; HALO = reel08.halo(K, "halo", 1.42, (110, 90, 240), (255, 110, 160))
    sky(K.bpy.data.objects["st_sky"], [(0, (255, 120, 170)), (.5, (255, 164, 170)), (.8, (255, 214, 170)), (1, (255, 236, 170))], 26, (255, 246, 240), 41)


def act(c, f, x, y, z=0.0, amt=1.0, scale=1.0, e=("laugh", "tongue"), i=0, yaw=0.0, lean=0.0, hands=None, feet=None, spin=True):
    c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); s = B.sway(f, 2); k = dict(feet=feet) if feet else {}
    c.pose(x=x, y=y, z=z + amt * B.hop(f, .8), yaw=yaw, scale=scale, squash=B.sq(f, amt * 1.1), lean=lean + amt * .15 * s, hands=hands or moves(f, P, THUMB), crown=f * .7 * FL[i % 2] if amt and spin and i < 2 else 0, crown_lift=.05 * bool(amt and i < 2), **k)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "side" if HEAD <= f < CRY else "shock" if JOIN <= f < C2 else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(DROP <= f < HOME); pu = B.pump(f) * a
    for c in (chief, leek, egg, onion, *peas): c.pose(x=70, y=0, z=-30)
    K.hair.set((0,) * 4); C.park(); HALO[0].location = (70, 0, -30); inside = DROP <= f < OUT
    for i, w in enumerate(C.rows): w.o.location = (w.x, 0, w.z if inside else -40 - 2 * i); w.pose(f, B, a, over(f - DROP - (i - 3) * 6 + 1, 5) if i > 3 else 1)
    c1 = [((1, .45, .75), (.45, .85, 1)), ((1, .85, .30), (.60, .50, 1)), ((.45, 1, .80), (1, .50, .60))][(B.n(f) // 8) % 3]; z0 = climb(f)[2] if DROP <= f < JOIN else C.top if JOIN <= f < OUT else 0
    amb, sun, rims, pin, at, k = ((1, .98, .95), 1.0), ((1, .96, .90), 1.5), ((1, .9, .8), (.8, .9, 1), .4), ((1, .97, .92), .5), (0, -.4, z0 + .5), 1.15
    if FACE <= f < CRY or JOIN <= f < C2: amb, sun, rims, pin = ((.76, .84, 1.0), .82), ((.9, .95, 1), .8), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .98, .94), .9)
    elif CRY <= f < WORD: amb, sun, rims, pin = ((.46, .54, 1.0), .52), ((.7, .8, 1), .30), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .84), 1.0)
    elif BUILD <= f < DROP: q = (f - BUILD) / 13; amb, sun, rims, pin = ((.62, .64, 1.0), .55), ((1, .8, .9), .5), (*c1, .4 + 1.6 * q * (f % 2)), ((1, .95, .9), .5 + .6 * q)
    elif OUT <= f < HOME: amb, sun, rims, pin, at, k = ((1, .92, .94), .84), ((1, .92, .80), 2.0), (*c1, .7), ((1, .95, .90), .8), (EX + max(0, f - OUT) * .30, -4.5, 1.6), 2.2
    elif a: amb, sun, rims, pin = ((.95, .92, 1), .92), ((1, .95, .90), 1.25), (*c1, 1.0 + 2.0 * pu), ((1, .96, .92), .6)
    K.light(amb, sun, rims, pin, at, k)
    if f < DROP or f >= HOME: story(f)
    elif f < JOIN: scroll(f, pu)
    elif f < OUT: party_(f, a, pu)
    else: outside(f, pu)


def story(f):
    t, r = K.two; A = K.aim; br = 1 + .010 * sin(f * .5); put = lambda c, x, e, **k: (c.expr(e), c.pose(**{**dict(x=x, y=-.6, z=0, scale=1.1, squash=br, hands=HOLD), **k})); X = -.62
    def phone(x, y, z, k=1.0, roll=0.0): C.phone.location = (x, y, z); C.phone.rotation_euler = (.25, roll, pi); C.phone.scale = (k,) * 3
    put(r, .66, "smug", hands=REST9)
    if f >= HOME: g = f - HOME; put(t, X, "blank"); put(r, .66, "side", yaw=-.4, hands=REST9); C.one.pose(0, -1.5, .1, 1.1 * (1 - ease((g - 2) / 6)), hop=.5 * ease((g - 1) / 6), squash=1 + .5 * ease((g - 1) / 4)); K.smile.set_all("shock"); A(f, (0, -5.6, 1.25), (0, -.5, .95), 42, 0); return
    if f < SENT:                                                         # among friends, he thinks
        g = f; w = "laugh" if g % 5 < 3 else "smug"; tap = .10 * (g % 2); put(t, X, w, lean=.08 + .03 * sin(g * .7), yaw=.25, hands=((-.45, -1.35, .55 + tap), (.45, -1.35, .65 - tap))); phone(X + .10, -1.52, .36, .46); put(r, .66, "laugh" if g % 7 < 4 else "tongue", lean=-.10 + .04 * sin(g * .9), yaw=-.25, hands=((-1.2, -.6, .6), (.4, -1.3, 1.0))); A(f, (.05, lerp(-5.4, -5.0, g / 34), 1.25), (0, -.5, .98), 42, .02)
    elif f < HEAD: g = f - SENT; u = over(g + 1, 5); C.sent.o.location = (.04, 0, lerp(.6, 1.95, u)); C.sent.o.scale = (max(.05, u),) * 3; put(t, X, "laugh", lean=.10 * sin(g * .8), hands=((-.9, -.9, .4), (.7, -1.2, 1.2))); put(r, .66, "laugh", lean=-.10 * sin(g * .8)); A(f, (0, -5.4, 1.75), (0, -.2, 1.55), 42, -.02)
    elif f < FACE: g = f - HEAD; u = over(g + 1, 6); C.head.location = (0, -.4, 2.2); C.head.rotation_euler = (0, .03 * sin(g * .5), 0); C.head.scale = (lerp(.7, 1, u),) * 3; t.pose(x=70, z=-30); r.pose(x=70, z=-30); A(f, (0, lerp(-6.6, -5.9, u) + .02 * g, 2.2), (0, 0, 2.28), 42, -.03)
    elif f < SEEN: g = f - FACE; put(t, X, "blank", squash=1); phone(X + .10, -1.52, .30, .44); put(r, 70, "smug", z=-30); A(f, (X, -3.6, 1.05), (X, -.5, .70), 46, 0)
    elif f < TYPE:                                                       # seven. six. five
        g = f - SEEN; C.sent.o.location = (.30, .2, 1.95); C.count("76531"[min(4, g // 3)]); put(t, 0, "blank", scale=1.0, squash=1, hands=REST9); r.pose(x=70, z=-30)
        for i, (c, x, y, z, k) in enumerate(((leek, -1.25, -.1, 0, 1.2), (egg, 1.15, 0, 0, 1.05), (onion, -.75, .4, 0, 1.0), (peas[0], .62, .1, 0, .9), (peas[1], 1.55, -.6, 0, .9), (peas[2], -1.6, -.7, 0, .9))): u = over(g - i * 1.2 + 1, 4) if g >= i * 1.2 else 0; c.expr("side" if i % 2 else "blank"); c.pose(x=x, y=y, z=z - 1.4 * (1 - u), scale=k, yaw=-.5 * (1 if x > 0 else -1), hands=REST9)
        A(f, (0, -5.9, 1.55), (0, -.2, 1.38), 42, 0)
    elif f < CRY: g = f - TYPE; C.typ.o.location = (.16, .1, 1.72); C.typ.pose(f, B, 0, over(g + 1, 5)); put(t, 0, "blank" if g != 7 else "wince", scale=1.0, squash=1, hands=REST9); r.pose(x=70, z=-30); A(f, (0, -4.9, 1.45), (.02, -.3, 1.28), 42, 0)
    elif f < WORD: g = f - CRY; q = ease((g - 5) / 6); put(t, X, "blank"); tears(t, g); t.pose(x=X, y=-.6, z=0, scale=1.1, squash=1 - .06 * q, hands=REST9, lean=.03 * sin(g * .25)); r.pose(x=70, z=-30); A(f, (X + .18, -3.35 + .012 * g, .72), (X + .02, -.6, .56), 48, .04)
    elif f < BUILD: g = f - WORD; u = over(g + 1, 4); r.expr("laugh" if g % 4 < 3 else "smug"); r.pose(x=.10, y=-.7, z=.55 * sin(pi * clamp(g / 7)), scale=1.15, squash={0: .84, 1: 1.14, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .2), (1.1, -.3, 1.9)), lean=.10 * sin(g)); t.pose(x=70, z=-30); A(f, (0, lerp(-4.1, -3.7, u), .95), (.10, -.6, .74 + .25 * sin(pi * clamp(g / 7))), 42, -.07)
    else: q = (f - BUILD) / 13; j = .025 * q * (1 if f % 2 else -1); [(c.expr("smug" if f % 4 < 2 else "laugh"), c.pose(x=x + j, y=-.6, z=0, scale=1.1, squash=1 - .28 * q, hands=HOLD)) for c, x in ((t, X), (r, .66))]; A(f, (0, lerp(-5.0, -6.6, q), 1.25), (0, -.5, lerp(.9, 1.6, q)), 42, 0)


REST9 = ((-1.25, -.7, .25), (1.25, -.7, .25))


def spot(i):
    """Where you stand on message i."""
    w = C.rows[min(i, len(C.rows) - 1)]; s = 1 if w.mine else -1; return (w.x + s * .18, w.z + .60) if i < len(C.rows) else (0, C.top)


def climb(f):
    """Two beats a message. n: which one they are on, u: how far into the hop, z: where the scroll has got to."""
    g = f - DROP; n = int(g // (2 * P)); u = clamp((g % (2 * P) - (2 * P - 6)) / 6); return n, u, C.rows[0].z + 1.46 * max(0, g / (2 * P) - .35)


def scroll(f, pu):
    """No cuts. You do not cut a chat, you scroll it."""
    n, u, z = climb(f); s = B.sway(f); g = f - DROP
    for i, c in enumerate(K.two):
        a, b = spot(n + i), spot(n + i + 1); v = ease(u); act(c, f, lerp(a[0], b[0], v) + (-.0 if i else 0), -.10, lerp(a[1], b[1], v) + .75 * sin(pi * u), 1, .92, ("laugh", "tongue"), i, lean=.35 * sin(pi * u) * (1 if b[0] > a[0] else -1))
    L = [None, None, C.one, onion, peas[0], leek, peas[1], egg, peas[2], onion, peas[3]]
    for j, c in enumerate(L):
        if c is None or j >= len(C.rows) or n > j - 1 + (u > .5) or j - n > 4: continue
        if j == 3 and n > 2: continue
        w = C.rows[j]; x = w.x - (.55 if w.mine else -.55) * (c is not C.one); gone = j - n <= 1 + (u > .3)
        if gone: x += (-.5 if w.mine else .5); continue
        if c is C.one: c.pose(w.x, -.05, w.z + .60, .92, hop=B.hop(f, 1.4), lean=.16 * B.sway(f, 2), squash=B.sq(f, 1.1), step=B.sway(f, 2), arms=s)
        else: act(c, f, x, -.05, w.z + .60, 1, .90, ("tongue", "laugh"), j, spin=False)
    if g > 24 and C.one.o.location.z < -20: C.one.pose(-1.30 + .06 * s, -1.0, z + 1.9 + .3 * sin(f * .07), .72, hop=B.hop(f, 1.6), lean=.2 * B.sway(f, 2), squash=B.sq(f, 1.1), step=B.sway(f, 2), arms=s)
    zoom = lerp(-8.8, -7.4, over(g + 1, 10)) + .8 * sin(pi * clamp((g - 48) / 40)); K.aim(f, (.25 * sin(g * .045), zoom + pu, z + 1.55), (0, 0, z + 1.35), 40, .035 * sin(g * .05), .5)


def party_(f, a, pu):
    t, r = K.two; A = K.aim; s = B.sway(f); T = C.top; C.stage.location = (0, 0, T); u2 = ease((f - C2 - 4) / 20); K.hair.set((u2,) * 4, B.sway(f, 2) * u2)
    if f < C2:                                                           # nobody move
        g = f - JOIN; j = f - BOSS; fall = lerp(5, 0, (j / 3)) if j < 3 else 0; [(c.expr("blank" if f < BOSS + 4 else "wince"), c.pose(x=x, y=-1.0, z=T, scale=1.0, squash=1, yaw=y_, hands=THUMB[3][0:2] if i == 0 else REST9)) for i, (c, x, y_) in enumerate(((t, -.95, .5), (r, .95, -.5)))]
        [(c.expr("blank"), c.pose(x=x, y=.45, z=T, scale=.95, hands=REST9)) for c, x in ((leek, -1.4), (onion, 1.35))]; C.pill.location = (0, -.9, T + 2.75); C.pill.scale = (clamp(over(g + 1, 5), .01, 1.2),) * 3
        if f >= BOSS: chief.expr("blank" if j < 9 else "side"); chief.pose(x=0, y=-.45, z=T + fall, scale=1.35, squash={3: .74, 4: 1.12, 5: .96}.get(j, 1), hands=REST9)
        A(f, (0, -7.0, T + 1.75), (0, -.4, T + 1.45), 42, 0); return
    f2 = [(leek, -1.38, .40, 1.1), (egg, .70, .75, 1.0), (onion, 1.40, .35, 1.0), (peas[0], -.72, .80, .85)]
    if f < TILES:
        act(chief, f, 0, -.30, T + .05, 1, 1.40, ("laugh", "tongue"), 2); act(t, f, -.95, -1.15, T, 1, 1.0, i=0); act(r, f, .95, -1.15, T, 1, 1.0, i=1); [act(c, f, x, y, T, 1, k, ("tongue", "laugh"), i + 3) for i, (c, x, y, k) in enumerate(f2)]; C.one.pose(0, -1.45, T, .72, hop=B.hop(f, 1.4), lean=.16 * B.sway(f, 2), squash=B.sq(f, 1.1), step=B.sway(f, 2), arms=s)
    if f < AGREE: g = f - C2; u = over(g + 1, 8); A(f, (.15 * sin(g * .1), lerp(-8.4, -6.8, u) + pu, T + 1.75), (0, -.4, T + 1.35), 42, .04 * s)
    elif f < PEAS: g = f - AGREE; [c.pose(x=70, z=-30) for c in (t, r)]; C.one.pose(0, 0, -40); act(chief, f, 0, -.9, T, 1, 1.35, "laugh" if g % 8 < 5 else "tongue", 2, .25 * s); A(f, (.35, -4.5 + pu, T + 1.10), (0, -.9, T + .78), 42, .08 * s)
    elif f < TILES: g = f - PEAS; [c.pose(x=70, z=-30) for c in (t, r, chief, leek, egg, onion)]; C.one.pose(0, 0, -40); v = ease((g % 8) / 4); [act(c, f, (i - 2.5) * .52, -1.2 + .15 * (i % 2), T, 1, .98, "side" if g < 8 else "laugh", i + 2, .5 * (1 if g < 8 else -1) * v, spin=False, hands=((-.42, -1.2, 1.05), (.42, -1.2, 1.05))) for i, c in enumerate(peas)]; A(f, (.1, -5.8 + pu, T + 1.0), (0, -1.1, T + .75), 42, -.05 * s)
    else:                                                               # on sale soon
        g = f - TILES; C.stage.location.z = -40; Z = T + 6; W_ = [(-.86, 1.75), (.86, 1.75), (-.86, 0), (.86, 0), (-.86, -1.75), (.86, -1.75)]; L = [t, r, chief, C.one, egg, leek]
        for i, (q, (x, z), c) in enumerate(zip(C.tile, W_, L)):
            k = over(g - i * 1.5 + 1, 5) if g >= i * 1.5 else .01; z += Z; q.location = (x, -.2, z); q.scale = (max(.01, k),) * 3; q.rotation_euler = (0, .05 * s * FL[i % 2], 0); zz = z - .74; h = [None, None, HA if B.n(f) % 2 else HB, None, SND if B.n(f) % 2 else BCK, TL if B.n(f) % 2 else TR][i]
            if c is C.one: c.pose(x, -.65, zz, 1.0 * k, hop=B.hop(f, 1.2), lean=.2 * B.sway(f, 2), squash=B.sq(f, 1.2), step=B.sway(f, 2), arms=s)
            else: act(c, f, x, -.62, zz, 1, k * [1.0, 1.0, .95, 1, .98, .98][i], ("laugh", "tongue"), i, hands=h, yaw=2 * pi * ease((g - 12) / 10) * (i == 0))
        A(f, (0, -7.6 + pu, Z + .10), (0, 0, Z + .10), 42, .03 * s, .4)


def outside(f, pu):
    t, r = K.two; g = f - OUT; X = g * .30; s = B.sway(f); win = f >= WIN; tw = snap(g - 44, 12) if 44 <= g < 58 else 0; ph = pi * f / P; [t_.location.__setitem__(2, -20 if win else 0) for t_ in ST.tree]; parade(ST, f, B, X, 0, .8, tw, PH); ST.com.pose(X - 60, 40); ST.hold(); [setattr(o, "hide_render", True) for o in ST.case.children_recursive]
    for i, q in enumerate(BD): k = B.sq(f, 1.8); q.scale = (2 - k, 1, k); q.rotation_euler = (0, .18 * B.sway(f, 2), 0)
    if not win:
        from mathutils import Matrix, Vector
        o = PH.o; M_ = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
        for i, (c, x) in enumerate(((t, -.95), (r, .95), (chief, 0))): v = M_ @ Vector((x, .0, PH.h + .10)); act(c, f, v.x, v.y, v.z, 1, 1.45 if c is chief else 1.35, ("laugh", "tongue"), i, .3)
        K.hair.set((1,) * 4, B.sway(f, 2))
        for i, (c, x, y) in enumerate(((leek, -1.9, -7.0), (onion, -.75, -7.4), (egg, 1.9, -7.0), (peas[0], .75, -7.4), (peas[1], 3.0, -6.4), (peas[2], -3.0, -6.4))): w = ph + pi * (i % 2); act(c, f, EX + X + x, y, B.hop(f, 1.4), 1, 1.2, ("laugh", "tongue"), i, .35, spin=False, feet=[(-.18 * cos(w + pi * j), 0, .24 * max(0, sin(w + pi * j)), 0) for j in (0, 1)])
        C.one.pose(EX + X + .0, -8.7, 0, 1.2, hop=B.hop(f, 2), lean=.2 * B.sway(f, 2), squash=B.sq(f, 1.1), step=B.sway(f, 2), arms=s, yaw=.4); u = ease(g / 72); w = lerp(-.24, .28, u); K.aim(f, (EX + X + 19.5 * sin(w), -19.5 * cos(w) + pu, 1.2 + 1.5 * sin(pi * u)), (EX + X, 0, 5.1), 33, .04 * s)
    else:
        g = f - WIN; u = over(g + 1, 8); y = -9.0; C.one.pose(EX + X, y, .05, 2.15, hop=B.hop(f, 1.6), lean=.14 * B.sway(f, 2), squash=B.sq(f, 1.2), step=B.sway(f, 2), arms=s); [act(c, f, EX + X + x, y + .5, 0, 1, 1.12, ("laugh", "tongue"), i) for i, (c, x) in enumerate(((t, -1.22), (r, 1.22)))]
        HALO[0].location = (EX + X, y + .40, 1.55 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5),) * 3; K.aim(f, (EX + X, y - lerp(5.6, 6.6, u) + pu, 1.45), (EX + X, y, 1.75), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
