"""EP18, rock paper scissors. "가위바위보~!!" Lost. Lost. Lost. Then it looks at its own hand: a tomato has no fingers, so it is always rock. 90 to look at, 180 to listen to (P=10), 24 s. Drum and bass.
First verse: with the whole body, one throw a beat, so you can play along. Second: the squeaky hammer. Third: the buildings play, and the moon holds the hammer."""
import studio
from studio import *
P, END = 10, 340
L1, L2, L3, WHY, SAD, WORD, BUILD, DROP, V2, OUT, WIN = 21, 31, 41, 51, 68, 90, 101, 110, 170, 220, 300
SHOTS = {0, L1, L2, L3, WHY, SAD, WORD, BUILD, DROP, V2, OUT, WIN, END}
SUBS = []
CALL = ("바위!", "가위!", "보!")
CAPTIONS = [(0, L1, "너도 내!!", 132, WH), (0, L1, "가위바위보~!!", 176, WH), (L1, L2, "(1패)", 124, Y), (L2, L3, "(2패)", 124, Y), (L3, WHY, "(3패)", 124, Y), (WHY, SAD, "(손가락이 없음)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 1, "춤을 춰!!!", 124, Y), (DROP + 2, V2 - 1, "(온몸으로 내는 중)", 124, Y), *[(DROP + 10 * i + 1, DROP + 10 * i + 10, CALL[i % 3], 172, WH) for i in range(6)], (V2 + 1, V2 + 32, "(지면 망치로 한 대)", 124, Y), (OUT + 1, OUT + 26, "(건물도 한판)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "보 낸 사람", 170, Y)]
SAYS = [(L2 + 3, L3, "또 주먹? ㅋㅋ", "h_paper", 2.2), (WHY + 5, SAD, "난 5개 ㅋㅋ", "h_paper", 1.55), (V2 + 8, V2 + 28, "개꿀잼 ㅋㅋ", "h_paper", 2.9), (V2 + 33, OUT - 1, "납작해짐 ㅋㅋ", "tori_mesh", 1.5), (OUT + 32, OUT + 50, "나 왜 때림", "hcom", 7.4), (OUT + 62, WIN - 1, "나는 이겼는데?", "hchk", 4.6), (WIN + 12, END, "너였냐 ㅋㅋ", "h_paper", 2.1)]
CUT = dict(hook=(240, 258, "가위바위보", "지면 벌칙 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP
HITS = [(V2 + 10 * i, (0,) if i % 2 == 0 else (1,)) for i in range(4)] + [(V2 + 40, (0, 1))]


def hud(d, f, font):
    """The record. It only goes one way."""
    from PIL import ImageFont
    n = 0 if f < L1 + 3 else 1 if f < L2 + 3 else 2 if f < L3 + 3 else 3 if f < DROP else 4 + int((f - DROP) // P) * 5 if f < OUT else 100 + int((f - OUT) // P) * 110 if f < WIN else 999; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(50, 20, 130)); d.fontmode = "1"
    d.text((64, 276), "전적", fill=(255, 255, 255), **k); d.text((64 + d.textlength("전적", font=ft) + 32, 276), f"0승 {n}패", fill=(255, 226, 70) if n else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if WHY <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={14: 4, L1 + 3: 5, L2 + 3: 6, L3 + 3: 8, DROP: 5, DROP + 1: 3, **{q: 7 for q, _ in HITS}, **{q + 1: 4 for q, _ in HITS}, V2 + 40: 10, OUT: 5, OUT + 30: 11, OUT + 31: 6, OUT + 60: 9, OUT + 65: 9, OUT + 70: 11, WIN: 4}, flash={WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, OUT + 30: .35, WIN: .3})
RA, RB = ((-.5, -1.3, 1.5), (1.2, -.7, .4)), ((-1.2, -.7, .4), (.5, -1.3, 1.5)); CA, CB = ((-1.3, -.5, 1.7), (1.3, -.5, 1.7)), ((-1.4, -.6, 1.0), (1.4, -.6, 1.0))
JAN = [RA, RB, CA, CB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
KIND = ("rock", "scissors", "paper")
#        squash, hop, hands, feet
BODY = dict(rock=(.70, 0, ((-.30, -1.5, .62), (.30, -1.5, .62)), (0, 0)), scissors=(1.12, .10, ((-.95, -.3, 2.2), (.95, -.3, 2.2)), (.20, .02)), paper=(1.02, .42, ((-1.9, -.2, .95), (1.9, -.2, .95)), (.26, .10)))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RG, CO, HD, BH, HM, MH, ST, HALO, EX, QX
    import janken, town, cast, feast; from street import EX
    QX = janken.QX; B = K.beat; C = cast.Cast(K, P, JAN, DROP); RG, CO = janken.Ring(K.font), janken.Court(K.font); HD = {k: janken.Hand("h_" + k, k, c) for k, c in (("rock", (255, 150, 70)), ("scissors", (90, 200, 255)), ("paper", (255, 214, 90)))}
    BH = [janken.Hand(f"bh{i}", k, c) for i, (k, c) in enumerate((("paper", (255, 214, 90)), ("rock", (255, 150, 70)), ("paper", (255, 170, 210))))]; HM = [janken.Hammer("hm0", 1), janken.Hammer("hm1", -1)]; MH = janken.Hammer("hm2", -1)
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.65, (112, 70, 236), (196, 244, 70))
    for h in (ST.com, ST.chick, ST.cu):
        for o in (h.o, *h.o.children_recursive): o["far"] = 9.0
    for o in (ST.moon, *[o for h in BH for o in (h.o, *h.o.children_recursive)]): o["far"] = 14.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 9.0
    sky(K.bpy.data.objects["st_sky"], [(0, (40, 20, 120)), (.5, (92, 50, 200)), (.8, (190, 90, 230)), (1, (255, 160, 200))], 14, (170, 120, 250), 31)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    HALO[0].location = (70, 0, -30); [h.at(70, 0, -60, 0, B, 0) for h in (*HD.values(), *BH)]; [h.at(70, 0, -60, 0) for h in (*HM, MH)]; CO.burst(70, 0, -60, 2)
    RG.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((.8, .6, 1), (.85, 1, .4))] * 3, pu=pu); throw(f, pu)
    elif f < OUT: ppyong(f, pu)
    else: street(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < WHY else "cold" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1)
    if f < L1:                                                           # ga. wi. ba. wi. bo
        g = f; u = (g % 5) / 5 if g < 15 else 1; up = sin(pi * u) if g < 15 else 0; th = over(g - 14, 5) if g >= 14 else 0
        for i, (c, d) in enumerate(((t, -1), (r, 1))): C.put(c, d * .78, "laugh" if g % 4 < 2 else "proud", z=.12 * up, yaw=-d * .35, squash=1 + .10 * up - .10 * th * (g < 17), lean=-d * .12 * th, hands=(((-1.1, -.6, .3), (.2, -1.45, .5 + 1.3 * up)) if d < 0 else ((-.2, -1.45, .5 + 1.3 * up), (1.1, -.6, .3))))
        HD["paper"].at(0, 1.3, .15 * up, 0, B, 0, 1.25); HD["scissors"].at(-1.6, 1.7, .15 * up, 0, B, 0, 1.0); HD["rock"].at(1.6, 1.7, .15 * up, 0, B, 0, 1.0); A(f, (0, lerp(-7.6, -6.3, ease(g / 21)), 1.7), (0, 0, 1.40), 42, .03)
    elif f < WHY:                                                        # fist. fist. fist. And somebody with fingers, bigger every time
        n, g = divmod(f - L1, 10); up = sin(pi * g / 3) if g < 3 else 0; u = over(g - 2, 4) if g >= 3 else 0; HD["paper"].at(0, .6 - .3 * u, .05 + .25 * up, 0, B, 0, (1.0 + .16 * n) * (.72 + .45 * u)); q = exp(-max(0, g - 3) * .5) * (g >= 3)
        for i, (c, x) in enumerate(((t, -.80), (r, .84))): h = .5 + 1.1 * up; C.put(c, x, ("proud", "blank", "sorry")[n] if g >= 3 else ("laugh", "proud", "blank")[n], y=-1.35, z=.10 * up, scale=.98, squash=1 + .08 * up - .10 * q - .05 * n, hands=((-1.2, -.7, .3), (.1, -1.5, h)) if i == 0 else ((-.1, -1.5, h), (1.2, -.7, .3)))
        A(f, (0, -7.2 + .3 * n, 1.65), (0, 0, 1.38 + .03 * n), 41, (.03, -.03, .05)[n])
    elif f < SAD:                                                        # wait
        g = f - WHY; u = ease(g / 4); HD["paper"].at(1.02, .9, 0, f, B, 1 if g > 4 else 0, 1.0); C.gone(r); w = .10 * sin(g * 1.3) * (4 < g < 13); C.put(t, -.28, "blank" if g < 5 or g == 10 else "side" if g < 13 else "sorry", y=-.9, scale=1.15, squash=1 - .04 * ease((g - 12) / 4), yaw=.05, hands=((-1.2, -.8, .2 + 1.3 * u + w), (1.2, -.8, .2 + 1.3 * u - w))); A(f, (.05, -5.2 + .016 * g, 1.15), (.05, -.6, .98), 42, 0)
    elif f < WORD: HD["paper"].at(1.0, 1.6, 0, 0, B, 0, 1.0); C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 12)


def body(c, i, f, x, y, z, k, e=("laugh", "tongue"), yaw=0.0):
    """Rock is a ball. Scissors is two legs and two arms. Paper is all of you."""
    n = B.n(f - DROP); a, b = BODY[KIND[(n - 1) % 3]], BODY[KIND[n % 3]]; g = f % P; u = over(g + 1, 4); m = lambda p, q: p + (q - p) * u; H = tuple(tuple(m(p, q) for p, q in zip(p_, q_)) for p_, q_ in zip(a[2], b[2])); ft = m(a[3][0], b[3][0]); lf = m(a[3][1], b[3][1]); air = b[1] * sin(pi * clamp(g / 8)) + .04
    c.expr(e[(n + i) % 2]); c.pose(x=x, y=y, z=z + air * k, scale=k, yaw=yaw, squash=m(a[0], b[0]) * (1 + .03 * sin(g * 1.2)), lean=.10 * sin(pi * g / 10) * FL[(n + i) % 2], hands=H, feet=((-ft, 0, lf, 0), (ft, 0, lf, 0)), crown=f * .5 * FL[i])


def throw(f, pu):
    t, r = K.two; g = f - DROP; n = B.n(g); s = B.sway(f, 2); u = over(g % P + 1, 4); body(t, 0, f, -.95, -1.1, 0, 1.08); body(r, 1, f, .98, -1.1, 0, 1.08)
    for j, k in enumerate(KIND):
        on = j == n % 3; was = j == (n - 1) % 3 and g >= P; v = u if on else 1 - u if was else 0; bx = (-1.75, 1.75, 0)[j]; HD[k].at(lerp(bx, 0, v), lerp(2.1, .5, v), .55 * v, f, B, 1, lerp(.95, 1.55, v), ph=j)
    w = ease(g / 60); K.aim(f, (lerp(.6, -.6, w), lerp(-8.2, -7.4, w) + .7 * pu, 1.75), (0, 0, 1.62), 41, .03 * s)


def ppyong(f, pu):
    """Somebody has to."""
    t, r = K.two; X = QX; g = f - V2; s = B.sway(f, 2); C.light(f, "party", (X, -1, .8), 1.35, [((1, .5, .7), (.85, 1, .4))] * 3, pu=pu); CO.pose(f, B); last = f >= V2 + 40; best = None
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        T_ = [q for q, w in HITS if i in w]; past = [q for q in T_ if q <= f]; nx = [q for q in T_ if q > f]; a = f - past[-1] if past else 99; b = nx[0] - f if nx else 99
        flat = exp(-a * (.10 if last else .30)); n = len(past); sq = (1 - .62 * flat) * (1 - .05 * n); top = (.98 * 1.08 * sq + .22)
        up = 1.05 * ease((a - 3) / 5) if b > 4 else 1.05 * clamp(b / 4) ** .6; up = max(up, 0) if a >= 0 else up; hz_ = top + .56 * 1.05 * (1 - .4 * exp(-a * .6)); HM[0 if d < 0 else 1].at(X + d * .92 - d * 2.1 if False else X + d * (.92 + 2.1), -1.0, hz_, up if not last or b < 99 else 1.05 * ease((a - 5) / 5), 1.05, exp(-a * .55))
        c.expr("wince" if a < 4 else ("tongue", "laugh")[(n + i) % 2] if not last else "blank"); c.pose(x=X + d * .92, y=-1.0, z=.22 + (.30 * hop(a - 4, 6) if 4 <= a < 10 and not last else 0), scale=1.08, squash=sq * (B.sq(f, .5) if a > 5 else 1), lean=.10 * s * (a > 5), hands=((-1.6, -.4, .4), (1.6, -.4, .4)) if a < 4 else WOO if not last else ((-1.7, -.3, .2), (1.7, -.3, .2)), crown=f * .5 * FL[i])
        if a < 8 and (best is None or a <= best[0]): best = (a, X + d * .92 if not last else X, top)
    if best: CO.burst(best[1], -1.35, best[2] - .1, best[0] / 8, 1.0 if not last else 1.5)
    HD["paper"].at(X, 1.2, 0, f, B, 1, 1.65); HD["scissors"].at(X - 1.8, 2.4, 0, f, B, 1, 1.1, ph=1); HD["rock"].at(X + 1.8, 2.4, 0, f, B, 1, 1.1, ph=2); K.aim(f, (X + .2 * s, lerp(-8.4, -7.4, ease(g / 50)) + .7 * pu, 1.9), (X, 0, 1.62), 41, .035 * s)


def street(f, pu):
    from mathutils import Matrix, Vector
    t, r = K.two; s = B.sway(f, 2); g = f - OUT; COL = [((.8, .6, 1), (.85, 1, .4)), ((1, .5, .8), (.5, .8, 1)), ((.7, .6, 1), (1, .9, .4))]; [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40)
    if f >= WIN:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; ST.dance(f, 1); ST.hold(); ST.moon.location = (EX + 4.2, 26, 23.5); ST.moon.rotation_euler = (0, .25 * s, 0); ST.moon.scale = (1,) * 3; C.light(f, "night", (EX, y, 0), 1.2, COL, pu=pu); HD["paper"].at(EX, y, lerp(-2.6, .1, u), f, B, 1, 1.42); [C.act(c, f, EX + x, y - .6, 0, 1, .9, i=i, hands=((-.30, -1.5, .62), (.30, -1.5, .62)) if (g // 10) % 2 == 0 else WOO) for i, (c, x) in enumerate(((t, -1.22), (r, 1.22)))]
        HALO[0].location = (EX, y + 1.0, 1.45 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.8, 6.9, u) + pu, 1.55), (EX, y, 1.72), 36, .03 * s); return
    Hs = (ST.chick, ST.com, ST.cu); home = (-5.3, 0, 5.3); BAM = ((60,), (30, 65), (70,)); r2 = g >= 40; c0 = g - 40 if r2 else g; show = 20; bob = sin(pi * (c0 % 10) / 10) if c0 < show else 0; op = over(c0 - show + 1, 5) if c0 >= show else 0; kM = 2.7; lh = 1.5; hitnow = None
    for i, h in enumerate(Hs):
        past = [q for q in BAM[i] if q <= g]; a = g - past[-1] if past else 99; stay = r2 and past and past[-1] >= 60; fl = (exp(-a * .035) if stay else exp(-a * .22)) if a < 99 else 0; spring = .16 * sin((a - 4) * .9) * exp(-(a - 4) * .25) if 4 < a < 30 and not stay else 0; sq = (1 - .60 * fl + spring) * (B.sq(f, .7) if a > 12 else 1)
        ar = .25 + .55 * bob + .55 * op; w = min(1.0, a / 12) if a < 99 else 1; h.pose(home[i], (.6, 0, .6)[i], 1, B.hop(f, 1.0) * w * (1 - fl), sq, .08 * s * w, 0, (.1 if i else ar, ar if i else .1) if fl < .4 else (.45, .45), 0, lh * (1 - .55 * fl)); M = Matrix.LocRotScale(h.o.location, h.o.rotation_euler, h.o.scale); p = M @ Vector(h.hands[1 if i else 0].location); k = (2.0, 2.5, 2.0)[i] * (.62 + .38 * op if c0 < show + 8 else 1); BH[i].at(p.x, p.y - .5, p.z - .25 * k, f, B, .6, k, lean=(.15, -.15, -.15)[i])
        if a < 10: hitnow = (a, h.o.location.x, h.o.location.y, M @ Vector((0, 0, h.h)))
    # the moon has been waiting for this
    ev = [(30, 1), (60, 0), (65, 1), (70, 2)]; nx = [(q, i) for q, i in ev if q >= g] ; pv = [(q, i) for q, i in ev if q <= g]; tgt = lambda i, sq: (EX + home[i] + 2.0 * kM, (.6, 0, .6)[i] - .6, (lh * (.45 if sq < 1 else 1) + Hs[i].h * sq + .56 * kM)); rest = (EX + 5.6, 4.0, 15.2 + .4 * s)
    a = g - pv[-1][0] if pv else 99; b = nx[0][0] - g if nx else 99
    if b < 9 and not (a < 3): u = ease((9 - b) / 7) if a > 12 else ease((5 - b) / 4); pr = tgt(pv[-1][1], .5) if a <= 12 else rest; m = mix(pr, tgt(nx[0][1], .42 if b == 0 else 1), u); up = 1.15 * clamp(b / 3.0) ** .7
    elif a < 5: m = tgt(pv[-1][1], .42 + .05 * a); up = .10 * a
    else: u = ease((a - 5) / 8) if a < 99 else 1; m = mix(tgt(pv[-1][1], .6) if pv else rest, rest, u); up = lerp(.4, 1.15, u) + .10 * s
    if r2 and g >= 70: up = lerp(0, 1.0, ease((g - 73) / 5))
    ST.moon.location = (m[0] + .4, m[1] + .5, m[2]); ST.moon.rotation_euler = (0, .15 * s - .3 * (1 - up / 1.15), 0); ST.moon.scale = (.95,) * 3; MH.at(*m, up, kM, exp(-a * .5) if a < 99 else 0)
    if hitnow: CO.burst(hitnow[1], hitnow[2] - 2.2, hitnow[3].z - .3, hitnow[0] / 10, 3.0)
    for i, h in enumerate(ST.flats): h.pose((i - 2) * 4.6, 10.5 + i % 2, .8, B.hop(f + i, 1.4), B.sq(f, .8), .06 * s * (1 - 2 * (i % 2)), 0, (.9, .9), 0, 1.4)
    ST.hold(); [c.at((-5.6, 5.6)[i], -5.0, B.hop(f + 3 * i, .5) + 1.2 * sum(sin(pi * (g - q) / 6) for q in (30, 60, 65, 70) if 0 <= g - q < 6), .5 * (-1) ** (i + 1), .1 * s) for i, c in enumerate(ST.cars)]; o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):                       # the two on the roof leave it for a moment
        p = M @ Vector((d * 1.15, -.3, ST.com.h + .10)); a = min([g - q for q in (30, 65) if g >= q], default=99); v = clamp(a / 14); up = 5.5 * 4 * v * (1 - v) if a < 14 else 0; C.act(c, f, p.x + d * (1.1 * sin(pi * v) if a < 14 else 0), p.y - .8, p.z + up, 0 if a < 14 else 1, 1.6, i=i, hands=WOO if a < 14 else ((-.30, -1.5, .62), (.30, -1.5, .62)) if c0 >= show else None, e="wince" if a < 14 else ("laugh", "tongue"), lean=d * 2 * pi * ease(v) if a < 14 else 0)
    C.light(f, "night", (EX, -3, 5), 3.0, COL, pu=pu); K.aim(f, (EX + lerp(-2.2, 2.2, ease(g / 80)), -25.0 + 1.8 * pu, 6.0), (EX, 0, 7.7), 34, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
