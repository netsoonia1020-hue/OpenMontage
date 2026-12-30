"""EP17, the cat. "츄르 사 왔다아~!!" and the cat gets into the box it came in. 112 BPM (P=8), 21 s. Electro swing, and the second bum dance: the wiggle before the jump.
First verse: down in front, up at the back, wait for it. Second: 궁디팡팡, a service industry. Third: the buildings grow ears and go for the moon."""
import studio
from studio import *
P, END = 8, 312
BOX, SAD, WORD, BUILD, DROP, LEAP, V2, OUT, JA, JB, WIN = 24, 41, 63, 74, 80, 112, 128, 176, 208, 248, 272
SHOTS = {0, BOX, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CAPTIONS = [(0, BOX, "고양이", 132, WH), (0, BOX, "츄르 사 왔다~!!", 176, WH), (BOX, SAD, "(상자만 좋아함)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, LEAP - 1, "(사냥 직전 엉덩이)", 124, Y), (V2 + 1, V2 + 26, "(궁디팡팡 중)", 124, Y), (OUT + 1, OUT + 28, "(건물 사냥 직전)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "상자", 170, Y)]
SAYS = [(3, BOX - 1, "나 비싼 거임 ㅋㅋ", "chu", 2.3), (BOX + 5, SAD, "상자 개꿀 ㅋㅋ", "ctn", 2.35), (DROP + 12, LEAP - 2, "움직이면 문다", "cat0_h", .95), (V2 + 5, V2 + 24, "더 세게", "cat0_h", 1.0), (V2 + 27, OUT - 1, "손 멈추지 마", "cat0_h", 1.0), (OUT + 8, JA - 2, "나 츄르 아님 ㅋㅋ", "st_moon", 3.2), (JA + 18, JB - 2, "살려줘 ㅋㅋ", "st_moon", 3.2), (WIN + 12, END, "집사야 수고했다", "ctn", 2.2)]
CUT = dict(hook=(202, 220, "고양이", "키우는 집 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP


def hud(d, f, font):
    """Where you stand in your own house."""
    from PIL import ImageFont
    t = "1위" if f < BOX else "2위" if f < SAD else "3위" if f < DROP else f"{4 + int((f - DROP) // P) * 3}위" if f < OUT else "상자 밑"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(20, 90, 90)); d.fontmode = "1"
    d.text((64, 276), "집사 서열", fill=(255, 255, 255), **k); d.text((64 + d.textlength("집사 서열", font=ft) + 32, 276), t, fill=(255, 226, 70) if f >= BOX else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={BOX + 4: 6, BOX + 5: 3, DROP: 5, DROP + 1: 3, LEAP: 5, V2: 5, **{V2 + 8 * i: 4 for i in range(1, 6)}, OUT: 5, JA: 7, JA + 1: 4, JA + 14: 8, JB: 8, JB + 1: 5, WIN: 4}, flash={BOX: .25, WORD: .3, DROP: .55, DROP + 1: .2, LEAP: .3, V2: .5, OUT: .55, JA + 7: .4, JB + 7: .4, WIN: .3})
PA, PB = ((-.5, -1.4, 1.1), (.7, -.9, .5)), ((-.7, -.9, .5), (.5, -1.4, 1.1)); CA, CB = ((-.9, -.9, 1.7), (.9, -.9, 1.7)), ((-1.1, -1.0, 1.3), (1.1, -1.0, 1.3))
PAWS = [PA, PB, PA, PB, CA, CB, CA, CB]
CREEP = ((-.55, -1.4, .12), (.55, -1.4, .12))
FLY = ((-.6, -1.2, 1.7), (.6, -1.2, 1.7))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RM, CT, CC, CH, SP, ST, KT, RR, BM, HALO, EX, PX, bum, BLD
    import cats, town, cast, feast, bum; from street import EX; from outfit import cloth
    PX = cats.PX; B = K.beat; C = cast.Cast(K, P, PAWS, DROP); RM, CC, CH, SP = cats.Room(K.font), cats.Carton(), cats.churu(K.font), cats.Spa(K.font); CT = [cats.Cat("cat0"), cats.Cat("cat1", (250, 246, 240), None, (250, 246, 240)), cats.Cat("cat2", (70, 64, 92), None)]
    t, r = K.two; BM = [bum.Bum(t, cloth("bma", (255, 206, 84), (255, 120, 60), 16, 6)), bum.Bum(r, cloth("bmb", (255, 130, 170), (255, 255, 255), 16, 6), 1.08)]
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.7, (110, 220, 200), (255, 160, 64)); BLD = [ST.com, ST.chick, ST.cu, *ST.flats]; pk = cloth("catp", (255, 140, 170)); cols = ((40, 160, 170), (240, 140, 60), (120, 210, 190), (190, 130, 210), (120, 140, 230), (236, 130, 150), (140, 170, 230), (210, 160, 230))
    KT = [cats.Kitty(h, cloth(h.n + "_km", c), pk) for h, c in zip(BLD, cols)]; RR = [bum.Rear(h, cloth(h.n + "_rm", c), k) for h, c, k in zip(BLD[:3], ((255, 176, 84), (255, 120, 90), (255, 140, 170)), (1.05, 1.0, 1.0))]
    for h in BLD:
        for o in (h.o, *h.o.children_recursive): o["far"] = 8.0
    ST.moon["far"] = 8.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 7.0
    sky(K.bpy.data.objects["st_sky"], [(0, (14, 90, 130)), (.5, (40, 160, 170)), (.8, (150, 220, 190)), (1, (255, 214, 140))], 16, (130, 226, 210), 23)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); [b.wag() for b in BM]; CH.at(70, 0, -30, 0, B, 0); CC.at(70, 0, -30, 0, B, amt=0); [c.at(70, 0, -30, 0, B) for c in CT]
    RM.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.2, [((1, .7, .3), (.4, 1, .85))] * 3, pu=pu); hunt(f, pu)
    elif f < OUT: pat(f, pu)
    else: moon(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.2, q=1); c0 = CT[0]
    if f < BOX:
        g = f; w = sin(g * 1.2); CH.at(0, -.2, .42 + .2 * hop(g, 5), 0, B, 0, .95); CH.arm.at(1.0 + .5 * w, 1.0 - .5 * w); CC.at(-1.15, 1.35, 0, 0, B, .85, 0); c0.at(1.0, 1.4, 0, g, B, .95, .15, amt=.4)
        for i, (c, x) in enumerate(((t, -.86), (r, .90))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.4, -6.5, ease(g / 24)), 1.6), (0, 0, 1.40), 42, .03)
    elif f < SAD:                                                        # thank you for the box
        g = f - BOX; u = clamp((g - 1) / 4); CC.at(0, .5, 0, 0, B, 1.15, 0); z = lerp(1.5, .22, u * u) if u < 1 else .22; q = .06 * sin((g - 5) * 1.6) * exp(-(g - 5) * .3) if g >= 5 else 0; c0.at(0, .42, z + q, g * 1.2, B, .92, pi, amt=.35, tail=1.05, wig=.45 if g > 6 else 0)
        CH.at(-1.45, .9, 0, 0, B, 0, .7, lean=-.25); CH.arm.at(-1.0, -1.0); C.put(t, -.95, "blank", y=-1.3, scale=.9, yaw=-.2); C.put(r, .98, "blank" if g < 9 else "side", y=-1.3, scale=.9, yaw=.2); A(f, (0, lerp(-7.0, -6.3, g / 17), 1.75), (0, 0, 1.18), 42, 0)
    elif f < WORD: CC.at(1.0, 1.5, 0, 0, B, .9, 0); c0.at(1.0, 1.45, .2, 0, B, .72, pi, amt=0); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 12, hands=CREEP)


def hunt(f, pu):
    """Everybody's front end is on the floor. Nobody's back end is."""
    t, r = K.two; s = B.sway(f); g = f - DROP
    if f < LEAP:
        u = ease(g / 5); CT[0].at(0, .75, 0, f, B, 1.45, pi, u, 1, .3, 1.0); CT[1].at(-2.0, 2.1, 0, f, B, .85, pi, u, 1, .3, ph=.6); CT[2].at(1.75, 1.6, 0, f, B, .85, pi, u, 1, .3, ph=1.2)
        for i, (c, x) in enumerate(((t, -.92), (r, .96))): bum.rump(C, c, BM[i], f, x, -1.15, 0, 1.08, "cat", i, turn=pi, hands=CREEP, sq=.86)
        K.aim(f, (lerp(-.7, .7, ease(g / 32)), lerp(-7.2, -6.3, g / 32) + .6 * pu, 1.45), (0, 0, 1.12), 41, .03 * s)
    else:                                                                # now
        g = f - LEAP; v = clamp(g / 12); h = 4 * v * (1 - v); land = g >= 12; CT[0].at(0, lerp(.9, -1.0, v), 1.5 * h, f, B, 1.3, 0, 0, 0, 1 if land else 0, 1, pitch=None if land else -.35 + .7 * v, fly=0 if land else 1)
        for i, (c, x) in enumerate(((t, -.98), (r, 1.02))): j = clamp((g - 1 - i) / 11); C.act(c, f, x, lerp(-.4, -1.7, j), 1.3 * 4 * j * (1 - j), 0 if j < 1 else 1, 1.08, i=i, hands=FLY if j < 1 else CA, pitch=.25 if j < 1 else 0)
        CT[1].at(-1.9, 1.9, 0, f, B, .85, 0, amt=1); CT[2].at(1.9, 1.9, 0, f, B, .85, 0, amt=1); K.aim(f, (.3 * s, -7.8 + pu, 1.2), (0, 0, 1.45), 42, -.04 * s)


def pat(f, pu):
    """Both hands. Even pressure. Do not stop."""
    t, r = K.two; X = PX; g = f - V2; s = B.sway(f, 2); b = (f % P) / P; hit = exp(-5 * b); C.light(f, "party", (X, -1, .8), 1.4, [((1, .6, .7), (.4, 1, .85))] * 3, pu=pu); SP.pose(f, B); n = int(g // P); side = 1 if n % 2 else -1; k = 2.0 + .10 * hit; close = g >= 24; c0 = CT[0]
    c0.at(X, .55, .30, f, B, k, pi, .55, .35 * sin(pi * b), .2, .66 + .12 * ease(g / 40)); c0.ck[0 if side < 0 else 1].scale = (1 + .16 * hit, 1 + .1 * hit, 1 - .24 * hit); c0.r.rotation_euler[1] += .10 * side * hit; c0.h.rotation_euler = (-.2, .15 * s, .9 * s)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        me = d == -side; up = .5 + .5 * cos(2 * pi * b) if me else .5 - .5 * cos(2 * pi * b); near = ((1.35, -.3, .75), (1.2, .6, 1.7)); z = lerp(near[1][2], near[0][2], hit if me else 0); H_ = [(-d * 1.0, -.5, 1.5 + .3 * s), (0, 0, 0)]; hnd = (-d * 1.35, .1, .85 + .9 * (1 - hit if me else 1)); C.act(c, f, X + d * 1.30, -1.05, 0, 1, 1.12, i=i, yaw=-d * .35, hands=(hnd, H_[0][:1] + (-.5, 1.6)) if d > 0 else ((-1.0, -.5, 1.6), hnd), e="laugh" if me else "tongue", lean=-d * .22 * (hit if me else 0))
    CT[1].at(X - 2.7, 2.2, 0, f, B, .9, .2, amt=1, punch=(max(0, s), max(0, -s))); CT[2].at(X + 2.7, 2.2, 0, f, B, .9, -.2, amt=1, punch=(max(0, -s), max(0, s)))
    for i, o in enumerate(SP.pf): a = 2 * pi * i / 8; q = b * 1.5; o.location = (side * -.55 + (.35 + .9 * q) * cos(a), -1.75, 1.55 + (.35 + .9 * q) * sin(a)); o.scale = (.11 * max(.01, 1 - q),) * 3
    K.aim(f, (X + (.35 if close else -.35) * 2 * ease((g % 24) / 24) * (1 if close else -1), (-8.6 if not close else -7.9) + .8 * pu, 2.0), (X, 0, 1.95), 41, .035 * s)


def moon(f, pu):
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((1, .6, .3), (.4, 1, .85)), ((1, .85, .30), (.5, .8, 1)), ((1, .5, .6), (.4, 1, .85))]; w = B.sway(f, 2); [q.location.__setitem__(2, 0 if i in (0, 1, 2, 8, 9, 10) else -20) for i, q in enumerate(ST.tree)]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); wg = sin(2 * pi * f / P)
    if f >= WIN:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); ST.moon.location = (EX + 3.2, 26, 21); [k.wag(wg) for k in KT]; [q.wag() for q in RR]; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); CC.at(EX, y, lerp(-2.6, 0, u), f, B, 1.35, 1.0); CT[0].at(EX, y - .05, .35 + lerp(-2.6, 0, u) + .06 * B.hop(f, 1), f, B, 1.05, pi if (g // 16) % 2 == 0 else 0, 0, .8, .5, .85)
        [C.act(c, f, EX + x, y - .7, 0, 1, .84, i=i, hands=((-1.0, -1.2, .2), (1.0, -1.2, .2)) if (g // 8) % 2 else None) for i, (c, x) in enumerate(((t, -1.32), (r, 1.32)))]; HALO[0].location = (EX, y + 1.3, 1.65 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(6.0, 7.1, u) + pu, 1.6), (EX, y, 1.72), 36, .03 * s); return
    J = JB if f >= JB else JA; q = f - J; air = 0 <= q < 16; v = clamp(q / 16); h = 4 * v * (1 - v); wait = f < JA or JA + 16 <= f < JB; amp = clamp((g if f < JA else f - JA - 16) / 6) if wait else 0
    for i, (H, K_) in enumerate(zip(BLD, KT)):
        x, y = [(0, 0), (-5.0, 1.4), (5.0, 1.4)][i] if i < 3 else ((i - 5) * 4.7, 8.5 + i % 2); jump = air and (i == 0 or (f >= JB and i < 3)); sgn = 1 - 2 * (i % 2)
        if jump:                                                         # all of it, off the ground
            H.pose(x + (0, 1.6, -1.6)[i] * v, y + (5.0 if i == 0 else 3.0) * sin(pi * v), 1, 0, 1 + .20 * h, 0, pi, (1.25, 1.25), 0, 1.6 - .5 * h); H.o.location.z += (8.5 if i == 0 else 6.0) * h; H.o.rotation_euler[0] = .10 - .5 * v + .1; RR[i].wag(.4, .4, 0, .3); K_.wag(.25 * wg, 1.25)
        elif i < 3: bum.heave(H, RR[i], f, P, x, y, 0, "cat", i, 0, .90 + .05 * B.sq(f, .5), (.35, .35), 1.05, max(.35, amp)); H.o.rotation_euler[0] = .20 * max(.3, amp); K_.wag(1.1 * sin(2 * pi * f / P + i), 1.05)
        else: H.pose(x, y, .8, B.hop(f + i, 1.4), B.sq(f, .8), .06 * w * sgn, 0, (.9, .9), 0, 1.4); K_.wag(wg * sgn)
    ST.hold(); m = ST.moon; b1 = f - (J + 7); hitd = 0 <= b1 and True; bounce = 5.0 * (1 - exp(-b1 * .30)) * exp(-b1 * .05) if hitd and f >= JA + 7 and not (JB <= f < JB + 7) else 0; m.location = (EX + (1.2 if f < JB else -1.2) * bounce * .6, 12.5, 16.0 + .8 * bounce + .3 * w); m.rotation_euler = (0, (2 * pi * ease(b1 / 16) if bounce else 0) + .2 * s, 0); m.scale = (1.15,) * 3
    [c.at((-4.6, 4.6)[i], -4.0, B.hop(f + 3 * i, .5), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]; from mathutils import Matrix, Vector; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        p = M @ Vector((-d * .72, .30, ST.com.h + .08))
        if air: C.act(c, f, p.x, p.y, p.z + 1.2 * h, 0, 1.45, i=i, yaw=pi, hands=((-.7, -.7, 1.9), (.7, -.7, 1.9))); BM[i].wag(.5, .5)
        else: bum.rump(C, c, BM[i], f, p.x, p.y, p.z, 1.45, "cat", i, turn=pi, hands=CREEP, sq=.88)
    C.light(f, "night", (EX, -3, 3), 2.7, COL, pu=pu); up = h if air else 0; K.aim(f, (EX + lerp(-3.0, 3.0, ease(g / 96)), -21.5 + 1.5 * pu - 1.5 * up, 3.4 + .8 * up), (EX + .4 * w, 2, 6.9 + 1.6 * up), 37, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
