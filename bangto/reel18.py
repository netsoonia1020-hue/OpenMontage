"""EP18, rock paper scissors. "가위바위보~!!" Lost. Lost. Lost. Then it looks at its own hand: a tomato has no fingers, so it is always rock. 90 to look at, 180 to listen to (P=10), 24 s. Drum and bass.
First verse: with the whole body, one throw a beat, so you can play along. Second: the squeaky hammer. Third: whack-a-mole, and we are the moles, until somebody lets go of the hammer."""
import studio
from studio import *
P, END = 10, 340
L1, L2, L3, WHY, SAD, WORD, BUILD, DROP, V2, OUT, TURN, WIN = 21, 31, 41, 51, 68, 90, 101, 110, 170, 220, 270, 300
SHOTS = {0, L1, L2, L3, WHY, SAD, WORD, BUILD, DROP, V2, OUT, TURN, WIN, END}
SUBS = []
CALL = ("바위!", "가위!", "보!")
CAPTIONS = [(0, L1, "너도 내!!", 132, WH), (0, L1, "가위바위보~!!", 176, WH), (L1, L2, "(1패)", 124, Y), (L2, L3, "(2패)", 124, Y), (L3, WHY, "(3패)", 124, Y), (WHY, SAD, "(손가락이 없음)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 1, "춤을 춰!!!", 124, Y), (DROP + 2, V2 - 1, "(온몸으로 내는 중)", 124, Y), *[(DROP + 10 * i + 1, DROP + 10 * i + 10, CALL[i % 3], 172, WH) for i in range(6)], (V2 + 1, V2 + 32, "(지면 망치로 한 대)", 124, Y), (OUT + 1, OUT + 26, "(다음 벌칙: 두더지)", 124, Y), (TURN + 1, WIN - 1, "(망치 내놔)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "망치", 170, Y)]
SAYS = [(L2 + 3, L3, "또 주먹? ㅋㅋ", "h_paper", 2.2), (WHY + 5, SAD, "난 5개 ㅋㅋ", "h_paper", 1.55), (V2 + 8, V2 + 28, "개꿀잼 ㅋㅋ", "h_paper", 2.9), (V2 + 33, OUT - 1, "납작해짐 ㅋㅋ", "tori_mesh", 1.5), (OUT + 3, OUT + 20, "개꿀잼 ㅋㅋ", "h_paper", 6.0), (OUT + 41, TURN, "잡았다 ㅋㅋ", "tori_mesh", -1.2), (TURN + 6, WIN - 1, "아 미안 ㅋㅋ", "h_paper", 2.7), (WIN + 12, END, "님 이제 그만..", "h_paper", 2.75)]
CUT = dict(hook=(240, 258, "가위바위보", "지면 벌칙 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("suit", "gingham"), arm=.42)
party = lambda f: f >= DROP
HITS = [(V2 + 10 * i, (0,) if i % 2 == 0 else (1,)) for i in range(4)] + [(V2 + 40, (0, 1))]


def hud(d, f, font):
    """The record. It only goes one way."""
    from PIL import ImageFont
    n = 0 if f < L1 + 3 else 1 if f < L2 + 3 else 2 if f < L3 + 3 else 3 if f < DROP else 4 + int((f - DROP) // P) * 5 if f < OUT else 34 + int((f - OUT) // P) * 9 if f < TURN else 70; m = 0 if f < TURN else int((f - TURN) // 5) * 100 if f < WIN else 999; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(50, 20, 130)); d.fontmode = "1"
    d.text((64, 276), "전적", fill=(255, 255, 255), **k); d.text((64 + d.textlength("전적", font=ft) + 32, 276), f"{m}승 {n}패", fill=(255, 226, 70) if n else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if WHY <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={14: 4, L1 + 3: 5, L2 + 3: 6, L3 + 3: 8, DROP: 5, DROP + 1: 3, **{q: 7 for q, _ in HITS}, **{q + 1: 4 for q, _ in HITS}, V2 + 40: 10, OUT: 5, OUT + 10: 8, OUT + 20: 8, OUT + 30: 9, OUT + 40: 5, TURN + 5: 7, TURN + 10: 7, TURN + 15: 7, TURN + 20: 7, TURN + 25: 10, WIN: 4}, flash={WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, OUT: .55, TURN: .4, WIN: .3})
RA, RB = ((-.5, -1.3, 1.5), (1.2, -.7, .4)), ((-1.2, -.7, .4), (.5, -1.3, 1.5)); CA, CB = ((-1.3, -.5, 1.7), (1.3, -.5, 1.7)), ((-1.4, -.6, 1.0), (1.4, -.6, 1.0))
JAN = [RA, RB, CA, CB]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
KIND = ("rock", "scissors", "paper")
#        squash, hop, hands, feet
BODY = dict(rock=(.70, 0, ((-.30, -1.5, .62), (.30, -1.5, .62)), (0, 0)), scissors=(1.12, .10, ((-.95, -.3, 2.2), (.95, -.3, 2.2)), (.20, .02)), paper=(1.02, .42, ((-1.9, -.2, .95), (1.9, -.2, .95)), (.26, .10)))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, RG, CO, HD, BH, HM, MA, MX, QX
    import janken, cast, arcade
    QX = janken.QX; B = K.beat; C = cast.Cast(K, P, JAN, DROP); RG, CO = janken.Ring(K.font), janken.Court(K.font); HD = {k: janken.Hand("h_" + k, k, c) for k, c in (("rock", (255, 150, 70)), ("scissors", (90, 200, 255)), ("paper", (255, 214, 90)))}
    HM = [janken.Hammer("hm0", 1), janken.Hammer("hm1", -1)]; MA = arcade.Machine(K.font); MX = arcade.MX
    for o in [o for h in (*HD.values(), *HM) for o in (h.o, *h.o.children_recursive)]: o["far"] = 9.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 9.0


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    [h.at(70, 0, -60, 0, B, 0) for h in HD.values()]; [h.at(70, 0, -60, 0) for h in HM]; CO.burst(70, 0, -60, 2)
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


def mole(f, runs):
    """(from, to, hole, 1 if it ends badly). Returns where, how far out, and how long since the hammer."""
    from arcade import HOLES, DOWN
    for a, b, h, bad in runs:
        if a <= f < b + (7 if bad else 3):
            q = f - b if bad and f >= b else -1; out = DOWN + ((-.25 - DOWN) * over(f - a + 1, 4)) if f < b else (-.25 - .45 * min(1, q / 2) - 2.2 * ease((q - 3) / 3) if bad else lerp(-.25, DOWN, clamp((f - b + 1) / 3))); return (*HOLES[h], out, q)
    return 0, 0, -9, -1
def street(f, pu):
    """Everybody has hit one. Nobody has asked."""
    t, r = K.two; X = MX; s = B.sway(f, 2); g = f - OUT; COL = [((.6, .9, 1), (.95, 1, .4)), ((1, .6, .8), (.5, .9, 1)), ((.7, 1, .7), (1, .8, .4))]; MA.pose(f, B); ST_ = ((-.5, -1.3, 1.0), (.5, -1.3, 1.0)); big = HD["paper"]; near = lambda a: exp(-a * .55) if a >= 0 else 0
    if f >= WIN:                                                         # it still has not got tired of it
        g = f - WIN; q = g % P; a = q; up = 1.0 * ease((q - 2) / 4) if q < 7 else 1.0 * clamp((P - q) / 3) ** .7; fl = 1 - .60 * exp(-a * .35); big.at(X, -1.5, .02, f, B, 0, 1.35); big.o.scale = (1.35 * (1.18 - .18 * fl), 1.35, 1.35 * fl); HM[1].at(X + 2.0 * 1.45, -1.75, 1.35 * 1.5 * fl + .62, up, 1.45, near(a)); CO.burst(X, -2.2, 1.35 * 1.4 * fl, a / 9, 1.35)
        C.act(t, f, X - 1.70, -1.7, 0, 1, 1.15, i=0, hands=WOO); r.expr("laugh" if q < 6 else "proud"); r.pose(x=X + 2.35, y=-1.35, z=.10 * B.hop(f, 1), scale=1.15, squash=B.sq(f, 1), yaw=.25, lean=-.14 * (1 - up), hands=((-.5, -1.35, .7 + 1.0 * up), (.2, -1.45, .6 + 1.0 * up)), crown=f * .5)
        for k, h, o in (("rock", "bl", 1), ("scissors", "br", 2)): from arcade import HOLES; HD[k].at(X + HOLES[h][0] * .8, HOLES[h][1], -.35 + .5 * hop(f + 4 * o, P), f, B, .6, 1.35, ph=o)
        C.light(f, "night", (X, -1.5, .6), 1.6, COL, pu=pu); K.aim(f, (X, -lerp(10.6, 12.4, over(g + 1, 7)) + .7 * pu, 3.4), (X, -1.2, 1.55), 38, .03 * s); return
    if f < TURN:
        TR_ = [(-6, 10, "fl", 1), (15, 23, "bc", 0), (25, 30, "fl", 1), (34, 60, "fc", 0)]; RR = [(-4, 8, "br", 0), (12, 20, "fr", 1), (24, 41, "bl", 0), (45, 60, "br", 0)]; k = 1.75; caught = g >= 40
        for i, (c, L) in enumerate(((t, TR_), (r, RR))):
            x, y, z, q = mole(g, L); c.expr("wince" if q >= 0 else "smug" if caught and i == 0 else ("laugh", "tongue")[(g // 5 + i) % 2]); c.pose(x=X + x, y=y, z=z + .12 * B.hop(f, 1) * (q < 0), scale=k, squash=(.62 if q >= 0 else 1) * (B.sq(f, .8) if q < 0 else 1), lean=(.22 * B.sway(f, 1, i) if q < 0 and not (caught and i == 0) else 0), hands=((-1.5, -.3, .5), (1.5, -.3, .5)) if q >= 0 else ((-.55, -.75, 2.05), (.55, -.75, 2.05)) if caught and i == 0 else WOO, crown=f * .5 * FL[i])
        kh = 1.75; EVS = {0: [(10, "fl"), (30, "fl")], 1: [(20, "fr"), (40, "fc")]}; from arcade import HOLES
        for i, d in enumerate((-1, 1)):
            past = [e for e in EVS[i] if e[0] <= g]; nx = [e for e in EVS[i] if e[0] > g]; a = g - past[-1][0] if past else 99; b = nx[0][0] - g if nx else 99; hold = i == 1 and a < 40 and past and past[-1][0] == 40; e = past[-1] if past and (a < 6 or not nx) else nx[0]; hx, hy = HOLES[e[1]]; tz = -.25 + .98 * k + .62 * kh * .8
            if hold: up, z = .10 + .10 * abs(sin(g * 1.7)) * exp(-a * .25), tz + .55
            elif a < 6: up, z = .16 * a, tz - .75 + .2 * a
            else: up, z = 1.15 * clamp(b / 3.0) ** .7, tz - (.75 if b <= 1 else 0) + .25 * hop(b, 5) * (3 < b < 14)
            away = 0 if a < 7 or b < 12 or hold else 3.0 * clamp((b - 12) / 5) if nx else 3.0 * ease((a - 7) / 5); HM[i].at(X + hx + d * (2.0 * kh + away), hy - .25 + (.03 * sin(g * 5) if hold else 0), z, up, kh, near(a) if not hold else .25 * near(a))
            if a < 9 and not hold: CO.burst(X + hx, hy - .9, 1.0, a / 9, 1.9)
        big.at(X, 5.2, -.2, f, B, 1, 3.3); w = ease(g / 50); K.aim(f, (X + lerp(-1.0, 1.0, w), -15.6 + 1.0 * pu + 1.8 * ease((g - 39) / 6), 6.4), (X, 0, 1.55 + .1 * s), 40, .03 * s)
    else:                                                                # and now you
        g = f - TURN; EV = [(5, 0), (10, 1), (15, 0), (20, 1), (25, 0), (25, 1)]; k = 1.55; kh = 1.225; from arcade import HOLES; best = None
        for i, (c, d, o, h) in enumerate(((t, -1, "paper", "bc"), (r, 1, "scissors", "fc"))):
            past = [q for q, w in EV if w == i and q <= g]; nx = [q for q, w in EV if w == i and q > g]; a = g - past[-1] if past else 99; b = nx[0] - g if nx else 99; hx, hy = HOLES[h]; fl = 1 - .62 * exp(-a * .40) if past else 1; pop = 1 if not past else ease((a - 1) / 3); zo = -.35 * pop - .75 * (1 - pop); K_ = 1.75; HD[o].at(X + hx, hy, zo, f, B, .5 if a > 4 else 0, K_); HD[o].o.scale = (K_ * (1.25 - .25 * fl), K_, K_ * fl)
            up = 1.15 * clamp(b / 3.0) ** .7 if b < 4 else 1.15 * ease((a - 1) / 3) if past else 1.15; HM[i].at(X + hx + d * 2.0 * kh, hy - .35, zo + 1.5 * K_ * fl + .50, up, kh, near(a) if past else 0); c.expr("laugh" if a < 3 else ("proud", "tongue")[i]); c.pose(x=X + hx + d * 2.35, y=hy + .10, z=.10 + .35 * hop(a, 5) * (a < 5), scale=k, squash=1 + .14 * up - .12, yaw=d * .28, lean=d * -.20 * (1 - up / 1.15), hands=((-.45, -1.3, .55 + 1.0 * up), (.45, -1.3, .55 + 1.0 * up)), crown=f * .7 * FL[i], crown_lift=.05)
            if a < 5 and (best is None or a <= best[0]): best = (a, X + hx, hy - 1.0, zo + 1.4 * K_ * fl)
        if best: CO.burst(best[1], best[2], best[3], best[0] / 5, 1.6)
        for h, o in (("fl", 0), ("br", 4)): x, y = HOLES[h]; (HD["rock"].at(X + x, y, -2.4 + 2.0 * hop(g + o, 9), f, B, 0, 1.45) if (g + o) // 9 % 2 == (o > 0) else None)
        K.aim(f, (X + .5 * s, -13.9 + 1.0 * pu, 5.9), (X, 0, 1.25), 40, -.035 * s)
    C.light(f, "night", (X, -1, .5), 2.5, COL, pu=pu)
if __name__ == "__main__": main(sys.modules["__main__"])
