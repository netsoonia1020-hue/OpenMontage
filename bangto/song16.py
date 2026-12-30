"""EP16 music: baile funk. 129 BPM, G minor. The drum pattern that means the police are on their way, a brass section of one, a whistle, and a fish hitting a counter."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(7, 315, 84); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
RT = [31, 31, 34, 34, 36, 36, 38, 38]; CHD = {31: (67, 70, 74), 34: (65, 70, 74), 36: (67, 72, 75), 38: (66, 69, 74)}
A_ = [(0, 74, .75), (.75, 74, .75), (1.5, 74, .5), (2, 77, .5), (2.5, 74, .5), (3, 72, .75), (3.75, 70, .25), (4, 72, .75), (4.75, 72, .75), (5.5, 70, .5), (6, 69, .5), (6.5, 70, .5), (7, 67, 1)]
C_ = [(0, 79, .75), (.75, 82, .75), (1.5, 86, .5), (2, 84, .5), (2.5, 82, .5), (3, 79, .75), (3.75, 81, .25), (4, 82, .75), (4.75, 82, .75), (5.5, 81, .5), (6, 78, .5), (6.5, 81, .5), (7, 86, .5), (7.5, 85, .5)]
PLAN = [(0, 8, A_, 0), (8, 14, C_, -12), (14, 18, A_, 2), (18, 27, C_, 2), (27, 33, A_, 14)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; u = 2 if u in (2, 14) else 0; r = RT[int(b - a) % 8]; return r + u, [x + u for x in CHD[r]]
KK = kick(46, 190, .30, 10); SN = norm(mixdown((nz(.10, 1400, 34, 9000), 1), (tock(64, .10), .9))); TM = [kick(m, m * 1.4, .18, 15) for m in (100, 130, 165)]; HT, cr = nz(.04, 7500, 70, 14000), nz(1.2, 2500, 5, 9000); FLAP = norm(mixdown((nz(.05, 900, 55, 5000), 1), (tock(50, .08), .8)))
# a cart in the snow, and arithmetic
q = norm(gm(11, [(i * .28, m, .5, 90) for i, m in enumerate((74, 79, 82, 86, 82, 79, 86))])) * .15; q[int(F(28) * SR):] = 0; fx += q; put(fx, F(0), nz(1.8, 300, 1.4, 1600), .08); [put(fx, F(4 * i + 1), nz(.09, 4000, 26, 11000), .06) for i in range(6)]
put(fx, F(28), slide(84, 60, .34, 3), .20); put(fx, F(32), FLAP, .55); put(fx, F(34), FLAP, .28); thud(33, fx, .5); fx += norm(gm(58, [(F(37), 50, .22, 100), (F(40), 49, .4, 100)])) * .16
signature(fx, 44, 67, 78, 84, (74, 72, 70, 67), (43, 58, 62), SN, (67, 70, 74, 79), 3)
song += norm(gm(61, [(T(t), m, d * B * .8, 116) for t, m, d in tune])) * .34; song += norm(gm(62, [(T(t), m - 12, d * B * .7, 110) for t, m, d in tune])) * .18
for t, m, d in tune: put(song, T(t), saw(m, d * B * .7, .10, 5200, 2.0), .13)
song += norm(gm(78, [(T(a + 7 + k * .25), 98 + (k % 2) * 2, .10, 110) for a, e, *_ in PLAN if e - a >= 8 for k in range(4)])) * .10
song += norm(gm(5, [(T(b + o), m, .12, 96) for b in BEATS for o in ((.75, .25)[int(b) % 2],) for m in at(b)[1]])) * .16
for b in BEATS:
    r = at(b)[0]; n = b % 4; t = tt(B * .7)
    for k in {0: (0,), 1: (), 2: (0, .5), 3: ()}[n]: put(drum, T(b + k), KK, .86); put(low, T(b + k), np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(hz(r) * (1 + 1.4 * np.exp(-t * 32))) / SR) * np.exp(-t * 2.4)) * np.clip((B * .7 - t) / .03, 0, 1), .68)
    for k in {0: (.75,), 1: (.5,), 2: (), 3: (0, .5)}[n]: put(drum, T(b + k), SN, .48)
    for k, w in {0: ((.5, 0),), 1: ((0, 1), (.75, 0)), 2: ((.75, 2),), 3: ((.25, 1), (.75, 0))}[n]: put(drum, T(b + k), TM[w], .34)
    if n in (1, 3): put(low, T(b), saw(r + 12, B * .4, .05, 1100, 3), .30)
    [put(drum, T(b + k / 4), HT, (.13, .07, .11, .07)[k]) for k in range(4)]; put(fx, T(b), FLAP, .16); put(fx, T(b + .5), FLAP, .11)
for a, *_ in PLAN: put(drum, T(a), cr, .28)
# the iron
put(fx, F(182), whoosh(.3), .22); put(fx, F(189), kick(34, 90, .6, 5), .9); put(fx, F(189), norm(sum(np.sin(2 * np.pi * f * tt(1.0)) * np.exp(-tt(1.0) * k) for f, k in ((310, 5), (742, 7), (1190, 9)))), .20); put(fx, F(190), nz(1.1, 3000, 1.6, 12000), .12); put(fx, F(201), rise(.5), .24); put(fx, F(209), ding(91, .8), .26)
for f in (112, 140, 210, 273): put(fx, F(f) - .3, whoosh(.32), .24)
put(fx, F(281), nz(.5, 2500, 8, 9000), .16)
voices([(V_OFF, 1, 1.8, .95), (V_SAD, 44, F(67) - F(44), .85), (V_DANCE, 67, 1.08, .98)])
master((song * ducker(BEATS, .24, .12) + low * .74 + drum * .9), [], 1.2, (("open", 0, 28), ("one", 28, 44), ("sad", 44, 67), ("dance", 67, 84), ("v1", 84, 140), ("v2", 140, 182), ("v3", 182, 273), ("win", 273, 315)))
