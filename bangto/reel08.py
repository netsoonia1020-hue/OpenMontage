"""EP08, the hairdresser. "조금만 다듬어 주세요~!!" 129 BPM (P=7), 532 poses = 35.5 s. Disco, on pump-up chairs.
Verse one: the thing that was cut off dances better than what is left. Verse two: everybody gets a perm. Verse three: the whole street gets a perm.
The mirrors join in when they have seen enough."""
import studio
from studio import *
P, END = 7, 532
WISH, TRUST, SNIP, CUT, FALL, BALD, STARE, CRY, SAD, WORD, BUILD, DROP, BOTT, SOLO, BARB, MIRR, HOOD, C2, CURL, NOTME, LINE, OUT, WIN, HOME = 16, 30, 44, 53, 60, 74, 86, 98, 107, 130, 140, 161, 189, 203, 231, 245, 273, 287, 315, 329, 357, 399, 469, 518
SHOTS = {0, WISH, TRUST, SNIP, FALL, BALD, STARE, CRY, WORD, BUILD, DROP, BOTT, SOLO, BARB, MIRR, HOOD, C2, CURL, NOTME, LINE, OUT, WIN, HOME, END}
SUBS = [(0, 14, "미용실 (예약함)", 88)]
CAPTIONS = [(0, WISH, "조금만 다듬어 주세요~!!", 118, WH), (WISH, TRUST, "(딱 1센치만)", 104, WH), (FALL + 2, BALD, "(전부 자름)", 104, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD + 2, "춤을 춰!!!", 104, Y), (DROP + 1, DROP + 20, "(현실 도피)", 104, Y), (SOLO + 1, SOLO + 22, "(꼭지 독립)", 104, Y), (MIRR + 1, HOOD, "(거울이 더 잘 춤)", 104, WH), (HOOD, C2, "(온 김에)", 104, WH), (C2 + 1, C2 + 22, "(전원 파마)", 104, Y), (OUT + 1, OUT + 24, "(동네 전체 파마)", 104, Y), (WIN + 1, HOME, "오늘의 1등", 104, WH), (WIN + 8, HOME, "잘린 꼭지", 150, Y), (HOME, END, "(테이프로 붙임)", 104, WH)]
SAYS = [(32, SNIP, "나만 믿어 ㅋㅋ", "broc", 1.35), (64, BALD, "어? 나 왜 바닥임", "sprig", .95), (STARE + 1, CRY, "시원하지? ㅋㅋ", "broc", 1.35), (BOTT + 1, BOTT + 13, "우리 다 재고임 ㅋㅋ", "bot1", .85), (SOLO + 9, SOLO + 25, "몸 없으니까 개편함", "sprig", 1.5), (BARB + 1, BARB + 13, "컴플레인 안 받음", "broc", 1.35), (MIRR + 11, MIRR + 26, "야 내가 진짜임 ㅋㅋ", "mtori", 1.35), (CURL + 1, CURL + 13, "나 개이쁨 ㅇㅈ?", "rella", 1.62), (NOTME + 3, NOTME + 17, "3시간째 이러고 있음", "shd1", .95), (LINE + 5, LINE + 22, "다 내 동생 같음 ㅋㅋ", "broc", 1.55), (OUT + 14, OUT + 30, "내 지붕 돌려줘", "hchk", 4.9), (OUT + 34, OUT + 50, "얼굴형에 안 맞음", "hcu", 4.6), (OUT + 53, WIN - 1, "이 동네 다 똑같네 ㅋㅋ", "hsal", 7.6), (WIN + 14, HOME - 6, "나 안 돌아감 ㅅㄱ", "sprig", 2.55)]
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: DROP <= f < HOOD or C2 <= f < HOME
LOOK = dict(mood=lambda f: "cold" if FALL + 2 <= f < CRY else "sad" if CRY <= f < WORD else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if party(f) else "day", haze=lambda f: .30 if CRY <= f < WORD else .05,
            shake={CUT: 7, CUT + 1: 4, DROP: 5, DROP + 1: 3, SOLO: 3, MIRR: 3, C2: 6, C2 + 1: 4, OUT: 5, OUT + 1: 3, WIN: 3}, flash={CUT: .6, WORD: .3, DROP: .55, DROP + 1: .2, C2 - 1: .5, C2: .8, C2 + 1: .35, OUT: .5, WIN: .3, HOME: .5})
UR, UL = ((-1.5, -.5, .02), (1.35, -.3, 1.95)), ((-1.35, -.3, 1.95), (1.5, -.5, .02)); DL, DR = ((-1.5, -.5, .1), (-.5, -1.4, .15)), ((.5, -1.4, .15), (1.5, -.5, .1))
RA, RB = ((-.5, -1.4, 1.05), (.5, -1.4, .35)), ((-.5, -1.4, .35), (.5, -1.4, 1.05)); SO, SC = ((-1.3, -.3, 1.7), (1.3, -.3, 1.7)), ((-.18, -.3, 1.95), (.18, -.3, 1.95))
DISCO = [UR, DL, UR, DL, UL, DR, UL, DR, RA, RB, RA, RB, SO, SC, SO, SC]        # point, point, roll, and the scissors
REST = ((-1.2, -.9, .30), (1.2, -.9, .30))


def build(K):
    global S, B, ST, EX, broc, mt, mr, SH, TAPE, GL, PM, HP, peas, HALO
    import salon, town, foods, retro, outfit, office; from street import EX; from outfit import cloth
    B = K.beat; S = salon.Salon(K.font); broc = foods.Food("broc", "broc"); salon.barber(broc); mt, mr = retro.Toy("tori", "mtori"), retro.Toy("rella", "mrella"); outfit.suit(mt); outfit.roller(mr); outfit.gingham(mr); mt.ARM = mr.ARM = .42; peas = [office.Staff("pea", f"pea{i}") for i in range(6)]
    for c, a, b in ((K.two[0], (255, 250, 236), salon.VIO), (K.two[1], (255, 250, 236), (255, 92, 130)), (mt, salon.VIO, (255, 250, 236)), (mr, (255, 120, 160), (255, 250, 236))): salon.cape(c, a, b)
    PM = [salon.perm(c.name + "_pm", c.body, c.R * .80, col, .92, c.H * .84) for c, col in ((K.two[0], (92, 56, 48)), (K.two[1], (232, 120, 48)), (mt, (92, 56, 48)), (mr, (232, 120, 48)))] + [salon.perm(p.name + "_pm", p.body, p.R * .85, col, .9, p.H * .86) for p, col in zip(peas, ((92, 56, 48), (232, 120, 48), (112, 78, 226)) * 2)]
    ST = town.Town(K.font); SH = salon.shop(K.font); ST.com.o.location = (EX, 0, -60); ST.gym = ST.com; SH.pose(60, 40); HP = []
    for h, col in ((SH, (112, 78, 226)), (ST.chick, (150, 60, 50)), (ST.cu, (255, 104, 150)), *zip(ST.flats, ((92, 56, 48), (232, 120, 48), (112, 78, 226), (92, 56, 48), (255, 104, 150)))): q = salon.perm(h.n + "_pm", h.o, h.w * .60, col, .85, h.h + .05); q.scale = (1, 1, 1); HP.append(q)
    sky(K.bpy.data.objects["st_sky"], [(0, (64, 190, 255)), (.5, (140, 226, 255)), (.8, (255, 246, 190)), (1, (255, 214, 120))], 26, (255, 255, 255), 31)
    HALO = halo(K, "halo", 1.42, (255, 206, 60), (255, 92, 130)); t = K.two[0]; TAPE = K.retro.empty("tape", t.body); TAPE.location = (0, -.10, t.H - .015); w = cloth("tapem", (255, 240, 190))
    for i in (-1, 1): o = K.retro.box(f"tape{i}", (.36, .10, .02), (0, -.03, .035), w, 1, TAPE); o.rotation_euler = (.35, 0, i * .7)
    GL = K.retro.empty("glint"); wh = K.retro.material("m_glint", K.retro.to_image("glint", __import__("numpy").full((4, 4, 3), 255, "uint8")), emit=True, haze=0)
    for i, r in enumerate(((.17, .01, .022), (.022, .01, .17))): K.retro.ball(f"gl{i}", r, wh, GL, (0, 0, 0), 12, 8)


def halo(K, name, r, col, ray):
    """A gold disc with a skirt of rays. For whoever wins."""
    from outfit import cloth
    q = K.retro.empty(name); w = K.retro.empty(name + "_w", q); K.retro.ball(name + "_d", (r, .05, r), cloth(name + "_dm", col), q, (0, 0, 0), 40, 20)
    for i in range(12): e = K.retro.empty(f"{name}_e{i}", w); e.rotation_euler = (0, i * pi / 6, 0); K.retro.ball(f"{name}_r{i}", (r * .17, .04, r * .24), cloth(name + "_rm", ray), e, (0, .02, r * 1.05), 14, 8)
    q.location = (70, 0, -30); return q, w


def act(c, f, x, y, z=0.0, amt=1.0, scale=1.0, e=("laugh", "tongue"), i=0, yaw=0.0, lean=0.0, hands=None, flip=False, spin=True, feet=None):
    """One disco for everybody. flip: seen in a mirror."""
    c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); s = B.sway(f, 2) * (-1 if flip else 1); h = hands or moves(f, P, DISCO)
    if flip and not hands: a, b = h; h = ((-b[0], b[1], b[2]), (-a[0], a[1], a[2]))
    k = dict(feet=feet) if feet else {}; c.pose(x=x, y=y, z=z + amt * B.hop(f, .8), yaw=yaw, scale=scale, squash=B.sq(f, amt * 1.05), lean=lean + amt * .15 * s, hands=h, crown=f * .7 * FL[i % 2] if amt and spin else 0, crown_lift=.05 * bool(amt), **k)


def hair(on, leaf=True):
    """0 what he came with, 1 a perm."""
    for q in PM: q.scale = (max(.001, on),) * 3
    for c in (*K.two, mt, mr): c.crown.scale = (.001,) * 3 if on > .3 else (1, 1, 1)
    if not leaf: K.two[0].crown.scale = (.001,) * 3


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "shock" if FALL + 8 <= f < CRY else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(False); pu = B.pump(f) * a
    for c in (broc, mt, mr, *peas): c.pose(x=70, y=0, z=-30)
    S.sprig.pose(70, 0, -30); S.sci.pose(70, 0, -30); GL.location = HALO[0].location = (70, 0, -30); S.puff(f, None); TAPE.scale = (1, 1, 1) if f >= HOME else (.001,) * 3
    hair(0 if f < C2 or f >= HOME else over(f - C2 + 1, 5), f < CUT or f >= HOME)
    c1 = [((1, .40, .75), (.40, .95, 1)), ((1, .80, .30), (.75, .45, 1)), ((.40, 1, .80), (1, .45, .70))][(B.n(f) // 8) % 3]; amb, sun, rims, pin, at = ((1, .98, .95), 1.05), ((1, .96, .90), 1.45), ((1, .9, .8), (.8, .9, 1), .5), ((1, .97, .92), .6), (0, -.2, .8)
    if FALL + 6 <= f < CRY: amb, sun, rims, pin = ((.74, .82, 1.0), .82), ((.9, .95, 1), .75), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .98, .94), .9)
    elif CRY <= f < WORD: amb, sun, rims, pin = ((.46, .54, 1.0), .44), ((.7, .8, 1), .25), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .84), 1.0)
    elif BUILD <= f < DROP: q = (f - BUILD) / 21; amb, sun, rims, pin = ((.60, .62, 1.0), .42), ((1, .8, .9), .4), (*c1, .4 + 1.6 * q * (f % 2)), ((1, .95, .9), .5 + .6 * q)
    elif OUT <= f < HOME: amb, sun, rims, pin, at = ((.94, .94, 1), .82), ((1, .94, .82), 2.0), (*c1, .7), ((1, .95, .90), .8), (EX + max(0, f - OUT) * .30, -4.5, 1.6)
    elif a: amb, sun, rims, pin = ((.92, .88, 1), .92), ((1, .94, .90), 1.15), (*c1, 1.3 + 2.4 * pu), ((1, .96, .92), .65)
    K.light(amb, sun, rims, pin, at, 2.2 if OUT <= f < HOME else 1.15)
    if f < DROP: story(f)
    elif f < OUT or f >= HOME: room(f, a, pu)
    else: outside(f, pu)


def story(f):
    """A wish, a promise, a noise. Then nobody says anything for a while."""
    [o.location.__setitem__(2, 0) for o, _ in S.chair]; t, r = K.two; up = .62; X = -.86; S.pose(f, B, 0); br = 1 + .010 * sin(f * .5); hz = lambda c, z=.30: ((-1.2, -.9, z), (1.2, -.9, z)); sit = lambda c, x, e, **k: (c.expr(e), c.pose(**{**dict(x=x, y=-.02, z=up, squash=br, hands=REST), **k}))
    talk = "laugh" if f % 5 < 3 else "smug"; sit(r, .86, "smug"); broc.expr("smug"); broc.pose(x=X - .02, y=1.05, z=.55, scale=1.12, hands=((-1.4, -.5, .4), (1.2, -.6, 1.3))); A = K.aim
    if f < WISH: g = f; sit(t, X, talk, lean=.04 * sin(g * .8), hands=((-1.2, -.9, .3), (1.1, -.8, 1.15 + .12 * sin(g * 1.1)))); S.sci.pose(X + .82, .50, 1.95, .28 + .20 * (g % 4 < 2), .25, .55); A(f, (lerp(.05, -.15, g / 16), -5.0, 1.50), (-.36, .2, 1.36), 40, .02)
    elif f < TRUST: g = f - WISH; sit(t, X, "laugh" if g % 6 < 4 else "smug", hands=((-1.2, -.9, .3), (.75, -1.3, 1.02)), lean=.05); A(f, (X + .25, -3.0 + .02 * g, 1.12), (X + .05, -.1, 1.02), 46, -.04)
    elif f < SNIP: g = f - TRUST; sit(t, X, "smug"); broc.expr("smug" if g < 4 or g % 6 > 3 else "laugh"); broc.pose(x=X - .02, y=1.05, z=.95, scale=1.12, lean=.08 * sin(g * .6), hands=((-1.4, -.5, .4), (1.2, -.6, 1.4))); S.sci.pose(X + .72, .55, 1.95, .12 + .30 * (g % 4 < 2), .12, .50); A(f, (X + .35, -2.9, 1.95), (X + .06, .9, 1.62), 40, .05)
    elif f < FALL:                                                       # the part that cannot be undone
        g = f - SNIP; sit(t, X, "smug" if f < CUT else "blank", squash=1 if f < CUT else {0: .90, 1: 1.06}.get(f - CUT, 1)); op = .46 if f < CUT - 1 else lerp(.46, .02, f - CUT + 2); u = ease(g / 6); S.sci.pose(X + lerp(1.35, .62, u), -.15, up + t.LEG + .80, op, -pi / 2 + .04, .62); broc.pose(x=70, y=0, z=-30)
        if f >= CUT: h = f - CUT; S.sprig.pose(X + .02 + .07 * h, -.12, up + .72 + .34 * h - .035 * h * h, spin=.5 * h, k=.85, legs=False)
        A(f, (X + .12, -2.55, 1.62), (X + .10, -.1, 1.46), 46, 0)
    elif f < BALD:                                                       # hello
        g = f - FALL; h = max(0, 2.2 - .42 * g) if g < 5 else max(0, .22 * sin(pi * (g - 5) / 3)) if g < 8 else 0; S.sprig.pose(X + 1.0, -1.35, 0, hop=h, squash=.72 if g in (5, 8) else 1, spin=.9 * (5 - g) if g < 5 else 0, lean=0 if g < 9 else .10 * sin(g), k=1.1, legs=g > 8); sit(t, X, "blank"); A(f, (X + 1.0, -3.6, .62), (X + 1.0, -1.35, .55), 42, .03)
    elif f < STARE: g = f - BALD; sit(t, X, "blank" if g != 6 else "wince", squash=1); u = clamp(g / 8); k = sin(pi * u) if 0 < u < 1 else 0; GL.location = (X + .14, -.42, up + .84); GL.scale = (max(.001, 1.5 * k),) * 3; GL.rotation_euler = (0, g * .18, 0); broc.pose(x=70, y=0, z=-30); A(f, (X, -2.75, 1.22), (X, -.1, 1.06), 46, 0)
    elif f < CRY: g = f - STARE; sit(t, X, "blank"); broc.expr("side" if g < 5 else "laugh"); sit(r, .86, "side", yaw=-.75); broc.pose(x=X + .62, y=.98, z=.72, scale=1.12, yaw=.2, hands=((-1.4, -.5, 1.2), (1.3, -.5, .3))); S.sprig.pose(X + 1.0, -1.35, 0, k=1.0, yaw=-.7); A(f, (0, -6.7, 1.75), (0, 0, 1.55), 42, 0)
    elif f < WORD: g = f - CRY; q = ease((g - 5) / 6); sit(t, X, "blank"); tears(t, g); t.pose(x=X, y=-.02, z=up, squash=1 - .06 * q, hands=REST, lean=.03 * sin(g * .25)); broc.pose(x=70, y=0, z=-30); A(f, (X + .20, -2.55 + .012 * g, 1.05), (X + .02, -.1, 1.00), 48, .04)
    elif f < BUILD: g = f - WORD; u = over(g + 1, 4); r.expr("laugh" if g % 4 < 3 else "smug"); r.pose(x=.86, y=-.35, z=up + .55 * sin(pi * clamp(g / 7)), scale=1.05, squash={0: .84, 1: 1.14, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .2), (1.1, -.3, 1.9)), lean=.10 * sin(g)); sit(t, X, "side", yaw=.6); A(f, (.62, lerp(-3.7, -3.3, u), 1.42), (.82, -.2, 1.40 + .25 * sin(pi * clamp(g / 7))), 42, -.07)
    else:
        q = (f - BUILD) / 21; j = .025 * q * (1 if f % 2 else -1); S.pose(f, B, 0, ball_=ease(q * 1.3), up=(.30 * q, .30 * q)); [(c.expr("side" if f < BUILD + 8 else "smug" if f % 4 < 2 else "laugh"), c.pose(x=x + j, y=-.02, z=up + .30 * q, squash=1 - .22 * q, yaw=(.4, -.4)[i] * (f < BUILD + 8), hands=REST)) for i, (c, x) in enumerate(((t, X), (r, .86)))]
        broc.pose(x=0, y=1.1, z=.55, scale=1.1, squash=1 - .18 * q, hands=REST); S.sprig.pose(0, -1.1, 0, squash=1 - .28 * q, k=1.05); A(f, (0, lerp(-6.0, -7.4, q), 1.7), (0, 0, lerp(1.35, 1.72, q)), 42, 0)


def room(f, a, pu):
    t, r = K.two; A = K.aim; s = B.sway(f)
    if f >= HOME: S.pose(f, B, 0); [o.location.__setitem__(2, 0) for o, _ in S.chair]; [(c.expr(e), c.pose(x=x, y=-.02, z=.62, hands=REST)) for c, x, e in ((t, -.86, "smug"), (r, .86, "side"))]; t.crown.rotation_euler = (.30, .26, 0); broc.expr("laugh"); broc.pose(x=-.88, y=1.05, z=.62, scale=1.12, hands=((-1.4, -.5, .4), (1.2, -.6, 1.3))); g = f - HOME; A(f, (-.60, -3.3, 1.35), (-.82, 0, 1.16), 42, .02); return
    n = B.n(f) - DROP // P; w = over((f % (2 * P)) + 1, 6); lift = [lerp(*((.0, .46) if (n // 2 + i) % 2 == 0 else (.46, .0)), clamp(w, 0, 1.08)) for i in (0, 1)]; k = (f - DROP) % (8 * P); turn = 2 * pi * ease((k - 6 * P) / (2 * P - 2)) if f < HOOD else 0; hood = 1.0
    if HOOD <= f < C2: g = f - HOOD; hood = 1 - over(g + 1, 6) if g < 8 else 0; hood = clamp(hood, 0, 1); lift = [.1, .1]; S.puff(f, g / 14, ((-.86, -.4, 1.5), (.86, -.4, 1.5)))
    elif C2 <= f < C2 + 8: hood = ease((f - C2) / 6); S.puff(f, .5 + (f - C2) / 16, ((-.86, -.4, 1.4), (.86, -.4, 1.4)))
    if NOTME <= f < LINE: hood = .0; lift = [0, 0]
    [o.location.__setitem__(0, x) for o, x in zip(S.bot, (-2.02, -.17, .17, 2.02, -2.32, 2.32))]; S.pose(f, B, a, hood, 1.0, lift, (turn, -turn), "bot" if BOTT <= f < SOLO else None); chairs = not (LINE <= f < OUT)
    if HOOD <= f < C2: g = f - HOOD; j = .02 * (1 if f % 2 else -1); [(c.expr("side" if g < 6 else "wince"), c.pose(x=x + j, y=-.02, z=.72, squash=.94, hands=REST)) for c, x in ((t, -.86), (r, .86))]; S.sprig.pose(0, -1.15, 0, k=1.0, squash=.92); broc.expr("laugh"); broc.pose(x=0, y=1.1, z=.55, scale=1.12, hands=((-1.3, -.5, 1.5), (1.3, -.5, 1.5))); A(f, (0, -6.7, 1.75), (0, 0, 1.62), 42, 0); return
    # who stands where
    if chairs:
        act(t, f, -.86, -.02, .62 + lift[0], 1, 1, ("laugh", "tongue"), 0, turn); act(r, f, .86, -.02, .62 + lift[1], 1, 1, ("laugh", "tongue"), 1, -turn, flip=True)
        act(broc, f, 0, 1.15, .62, 1, 1.12, ("tongue", "laugh"), 2, spin=False)
    if f < HOOD: S.sprig.pose(0, -1.15, 0, hop=B.hop(f, 1.6), lean=.24 * B.sway(f, 2), squash=B.sq(f, 1.2), k=1.0, step=B.sway(f, 2))
    out = f >= C2; m = ease((f - MIRR) / 6)
    if MIRR <= f < HOOD or out:
        for i, (c, x) in enumerate(((mt, -1), (mr, 1))):
            if not out: act(c, f, x * 1.02, 2.40 - .55 * ease((f - MIRR - 14) / 8), 1.60, 1, 1.22, ("tongue", "laugh"), i, flip=i == 0, lean=.12 * x * m)
            elif chairs: act(c, f, x * .52, -1.45, 0, 1, .92, ("tongue", "laugh"), i, flip=i == 0)
    if out and chairs: [act(p, f, x, 2.36, 1.57, 1, .80, ("laugh", "tongue"), i) for i, (p, x) in enumerate(zip(peas, (-2.0, -1.45, -.62, .62, 1.45, 2.0)))]; S.sprig.pose(0, -.55, 1.55 + .25 * sin(f * .2), hop=B.hop(f, 1), lean=.3 * s, squash=B.sq(f), k=.8, step=s)
    away = BOTT <= f < SOLO or BARB <= f < HOOD
    if away: [c.pose(x=70, y=0, z=-30) for c in (t, r, broc)]; S.sprig.pose(70, 0, -30)
    [o.location.__setitem__(2, -20 if away or LINE <= f < OUT else 0) for o, _ in S.chair]
    if f < BOTT: g = f - DROP; u = over(g + 1, 7); A(f, (.10 * sin(g * .1), lerp(-8.0, -6.5, u) + pu, 1.75), (0, 0, 1.62), 42, .03 * s)
    elif f < SOLO: g = f - BOTT; [(o.location.__setitem__(0, (i - 2.5) * .37), o.scale.__setitem__(slice(0, 3), [1.25 * v for v in o.scale])) for i, o in enumerate(S.bot)]; A(f, (lerp(-.35, .35, g / 14), -1.9 + pu * .5, 2.15), (lerp(-.16, .16, g / 14), 2.3, 1.80), 40, .05 * s)
    elif f < BARB: g = f - SOLO; u = over(g + 1, 7); K.light(((.70, .66, 1), .66), ((1, .92, .88), .7), ((1, .4, .75), (.4, .95, 1), 1.2 + 2 * pu), ((1, .97, .85), 1.5), (0, -1.1, .3), 1.0); S.sprig.pose(.10 * s, -1.6, 0, hop=B.hop(f, 2.4), lean=.30 * B.sway(f, 2), squash=B.sq(f, 1.3), k=1.45, step=B.sway(f, 2), yaw=2 * pi * ease((g - 14) / 8)); A(f, (lerp(.7, -.5, g / 28), lerp(-5.6, -5.0, u) + pu, .72), (0, -1.4, 1.02), 38, .05 * s)
    elif f < MIRR: g = f - BARB; act(broc, f, -.12, .2, 0, 1, 1.35, "laugh" if g % 8 < 5 else "tongue", 2, spin=False, hands=((-1.35, -.4, 1.3), (1.35, -.4, 1.3))); [S.sci.pose(.78, -.05, 1.30 + B.hop(f, .6), .10 + .36 * (f % P < 3), .20, .52)]; A(f, (.05, -4.1 + pu, 1.25), (.10, .2, .98), 40, -.05)
    elif f < HOOD: g = f - MIRR; u = over(g - 13, 7) if g > 13 else 0; A(f, (.05 * sin(g * .1), lerp(-5.2, -4.3, g / 28) + pu, 2.35), (0, 2.0, 2.35), 38, .04 * s)
    elif f < CURL: g = f - C2; u = over(g + 1, 8); A(f, (.08 * s, lerp(-8.6, -6.7, u) + pu, 1.85), (0, 0, 1.52), 40, .03 * s)
    elif f < NOTME: g = f - CURL; act(r, f, .86, -.4, .75, 1, 1.05, "laugh" if g % 8 < 5 else "tongue", 1, .35 * s, hands=((-.9, -.5, 1.55), (.9 + .3 * s, -.5, 1.55))); [c.pose(x=70, y=0, z=-30) for c in (mt, mr)]; S.sprig.pose(70, 0, -30); A(f, (.55, -3.35 + pu, 1.55), (.84, -.2, 1.48), 40, .07 * s)
    elif f < LINE:
        g = f - NOTME; [c.pose(x=70, y=0, z=-30) for c in (mt, mr)]; S.sprig.pose(70, 0, -30); [(o.location.__setitem__(2, .62 + .60 + .05 * sin(f * 2) + (.16 * abs(sin(pi * f / P)))), setattr(o, "rotation_euler", (0, .10 * s, 0))) for o in S.hood]; S.puff(f, (g % 14) / 14, ((-.86, -.2, 1.9), (.86, -.2, 1.9)))
        act(t, f, -.86, -.02, .62, 1, 1, "wince", 0, hands=RA if B.n(f) % 2 else RB); act(r, f, .86, -.02, .62, 1, 1, "tongue", 1, hands=RB if B.n(f) % 2 else RA); PM[0].scale = PM[1].scale = (.001,) * 3; A(f, (.45, -5.2 + pu, 1.55), (.12, 0, 1.50), 42, .05 * s)
    else:                                                               # a line of people who all asked for something else
        g = f - LINE; X = -1.5 + g * .075; ph = pi * f / P; L = [broc, t, r, mt, mr]
        for i, c in enumerate(L): x = X + 1.75 - i * .84; w = ph + pi * (i % 2); act(c, f, x, -.9, 0, 1, 1.12 if c is broc else 1.0, ("laugh", "tongue"), i, .62, .06, ((-.4, -1.35, .9 + .2 * s), (.9, -1.25, .9 - .2 * s)), spin=False, feet=[(-.16 * cos(w + pi * j), 0, .20 * max(0, sin(w + pi * j)), 0) for j in (0, 1)])
        [act(p, f, x, 2.36, 1.57, 1, .80, ("laugh", "tongue"), i) for i, (p, x) in enumerate(zip(peas, (-2.0, -1.45, -.62, .62, 1.45, 2.0)))]; S.sprig.pose(X + 2.45, -1.5, 0, hop=B.hop(f, 1.8), lean=.2 * s, squash=B.sq(f, 1.2), k=1.1, step=B.sway(f, 2), yaw=.5); A(f, (X + .55, -8.4 + pu, 1.55), (X + .32, -.9, 1.08), 42, .04 * s)


def outside(f, pu):
    """Nobody on this street asked for anything either."""
    [t_.location.__setitem__(2, 0) for t_ in ST.tree]
    t, r = K.two; g = f - OUT; X = g * .30; s = B.sway(f); win = f >= WIN; tw = snap(f - OUT - 42, 12) if OUT + 42 <= f < OUT + 56 else 0; ph = pi * f / P; parade(ST, f, B, X, 0, .8, tw, SH); ST.com.pose(X - 60, 40); ST.hold(); [setattr(o, "hide_render", True) for o in ST.case.children_recursive]
    for i, q in enumerate(HP): k = B.sq(f, 1.6); q.scale = (2 - k, 2 - k, k); q.rotation_euler = (0, .10 * B.sway(f, 2), 0)
    if not win:
        for i, (c, x, y) in enumerate(((t, -1.0, -7.2), (r, 1.0, -7.2), (mt, -2.7, -6.2), (mr, 2.7, -6.2), (broc, 0, -5.9))): w = ph + pi * (i % 2); act(c, f, EX + X + x, y, B.hop(f, 1.4), 1, 1.15, ("laugh", "tongue"), i, .35, flip=i in (1, 3), spin=False, feet=[(-.18 * cos(w + pi * j), 0, .24 * max(0, sin(w + pi * j)), 0) for j in (0, 1)])
        S.sprig.pose(EX + X, -8.6, 0, hop=B.hop(f, 3), lean=.25 * s, squash=B.sq(f, 1.2), k=1.15, step=B.sway(f, 2), yaw=.4)
        u = ease(g / 70); w = lerp(-.26, .26, u); K.aim(f, (EX + X + 17.5 * sin(w), -17.5 * cos(w) + pu, 1.1 + 1.3 * sin(pi * u)), (EX + X, 0, 4.6), 33, .04 * s)
    else:
        g = f - WIN; u = over(g + 1, 8); y = -9.0; S.sprig.pose(EX + X, y, .10, hop=B.hop(f, 2.2), lean=.16 * B.sway(f, 2), squash=B.sq(f, 1.2), k=2.3, step=B.sway(f, 2)); [act(c, f, EX + X + x, y + .5, 0, 1, 1.12, ("laugh", "tongue"), i, flip=i == 1, spin=False) for i, (c, x) in enumerate(((t, -1.18), (r, 1.18)))]; [act(c, f, EX + X + x, y + 1.6, .2, 1, 1.05, ("tongue", "laugh"), i, spin=False) for i, (c, x) in enumerate(((mt, -1.9), (mr, 1.9)))]
        [t_.location.__setitem__(2, -20) for t_ in ST.tree]; HALO[0].location = (EX + X, y + .35, 1.52 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5),) * 3
        K.aim(f, (EX + X, y - lerp(5.6, 6.6, u) + pu, 1.45), (EX + X, y, 1.75), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
