"""EP17 music: electro swing. 112 BPM, D minor. An upright bass on tiptoe, a clarinet that has seen something move, a muted trumpet, brushes, and then a kick drum pounces on all of it."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(8, 312, 80); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
SW = .17                                                                 # the off-beat arrives late, like the cat
t_ = lambda b: T(b + (SW if abs(b % 1 - .5) < .01 else 0))
CH = [(38, (62, 65, 69, 72)), (38, (62, 65, 69, 72)), (43, (58, 62, 65, 69)), (45, (61, 64, 67, 70)), (38, (62, 65, 69, 72)), (34, (62, 65, 68, 70)), (43, (58, 62, 65, 69)), (45, (61, 64, 67, 70))]
A_ = [(0, 74, .5), (.5, 77, .5), (1, 81, .5), (1.5, 80, .5), (2, 81, 1), (3, 77, .5), (3.5, 74, .5), (4, 73, .5), (4.5, 76, .5), (5, 79, .5), (5.5, 78, .5), (6, 79, .5), (6.5, 76, .5), (7, 73, .5), (7.5, 69, .5)]
C_ = [(0, 86, .5), (.5, 85, .5), (1, 86, .5), (1.5, 81, 1), (2.5, 84, .5), (3, 82, .5), (3.5, 81, .5), (4, 82, .5), (4.5, 81, .5), (5, 79, .5), (5.5, 77, .5), (6, 76, .5), (6.5, 79, .5), (7, 81, .5), (7.5, 85, .5)]
PLAN = [(0, 6, A_, 0), (6, 12, C_, 0), (12, 16, A_, 3), (16, 24, C_, 3), (24, 29, C_, 3)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int(b - a) % 8]; return r + u, [x + u for x in t]
KK = kick(46, 160, .26, 12); SN = norm(mixdown((nz(.12, 1200, 28, 8000), 1), (tock(60, .08), .7))); BR = nz(.10, 5000, 30, 13000); HT, cr = nz(.04, 7500, 70, 14000), nz(1.2, 2500, 5, 9000)
def meow(a, m, z, d): t = tt(d); f = np.interp(t, (0, d * .35, d), (hz(a), hz(m), hz(z))) * (1 + .012 * np.sin(2 * np.pi * 7 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return norm(sum(np.sin(k * p) * np.exp(-((k * f - np.interp(t, (0, d * .4, d), (700, 1500, 800))) / 620) ** 2) for k in range(1, 9))) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5
PAT = norm(mixdown((nz(.05, 500, 60, 2600), 1), (slide(58, 40, .10, 9), .9)))
# presents
q = norm(gm(71, [(i * .19, m, .16, 96) for i, m in enumerate((74, 77, 81, 80, 81, 77, 74, 81))])) * .15; q[int(F(24) * SR):] = 0; fx += q; [put(fx, F(5 * i), tock(72, .05), .12) for i in range(5)]
put(fx, F(24), whoosh(.24), .24); put(fx, F(28), norm(mixdown((nz(.22, 250, 14, 1800), 1), (slide(48, 34, .16, 6), .8))), .55); thud(29, fx, .4); put(fx, F(33), meow(74, 81, 72, .50), .26)
signature(fx, 41, 63, 74, 80, (74, 72, 70, 69), (38, 57, 65), SN, (69, 73, 76, 81), 3)
song += norm(gm(71, [(t_(t), m, d * B * .8, 112) for t, m, d in tune])) * .30; song += norm(gm(59, [(t_(t), m - 12, d * B * .7, 110) for t, m, d in tune])) * .26
for t, m, d in tune: put(song, t_(t), saw(m - 12, d * B * .6, .07, 3600, 3), .10)
song += norm(gm(3, [(t_(b + .5), m, .10, 104) for b in BEATS for m in at(b)[1]])) * .22; song += norm(gm(24, [(T(b), m - 12, .08, 90) for b in BEATS for m in at(b)[1]])) * .10
song += norm(gm(61, [(T(b), m, .16, 110) for b in BEATS if b % 4 == 3 for m in at(b)[1]] + [(t_(b + .5), m, .12, 110) for b in BEATS if b % 4 == 3 for m in at(b)[1]])) * .17
L = []
for b in BEATS: r, c = at(b); L += [(T(b), r, B * .9, 112), (t_(b + .5), r + (7 if b % 2 == 0 else 12), B * .35, 92)]
low += norm(gm(32, L)) * .60
for b in BEATS:
    r = at(b)[0]; put(low, T(b), np.sin(2 * np.pi * hz(r - 12 if r > 40 else r) * tt(B * .5)) * np.exp(-tt(B * .5) * 5), .34); put(drum, T(b), KK, .84)
    if b % 2: put(drum, T(b), SN, .44); put(drum, T(b), nz(.10, 1000, 26, 4000), .20)
    put(drum, T(b), BR, .10); put(drum, t_(b + .5), HT, .19); put(drum, T(b + .84), BR, .07)
    if b % 8 == 7 or b in (3, 15): [put(drum, T(b + k / 3), SN, .16 + .08 * k) for k in range(3)]
for a, *_ in PLAN: put(drum, T(a), cr, .26)
# the wiggle, the jump, the job
for f in range(84, 112, 4): put(fx, F(f), tock(66 + (f // 4) % 2 * 5, .05), .13)
put(fx, F(112), whoosh(.5), .28); put(fx, F(113), meow(76, 88, 79, .55), .24); put(fx, F(124), kick(36, 100, .4, 8), .7)
for i in range(6): put(fx, F(128 + 8 * i), PAT, .62); put(fx, F(132 + 8 * i), PAT, .30)
put(fx, F(152), meow(69, 72, 67, .9), .20)
for f in range(180, 208, 4): put(fx, F(f), slide(40, 46, .12, 8), .22)
for f in (208, 248): put(fx, F(f), whoosh(.6), .30); put(fx, F(f + 1), slide(45, 69, .5, 2), .16); put(fx, F(f + 7), ding(89, .8), .34); put(fx, F(f + 15), kick(30, 90, .6, 5), .9)
put(fx, F(209), meow(64, 76, 67, .8), .26)
for f in (128, 176, 272): put(fx, F(f) - .3, whoosh(.32), .22)
put(fx, F(284), meow(79, 84, 76, .4), .22)
voices([(V_OFF, 1, 1.55, .95), (V_SAD, 41, F(63) - F(41), .85), (V_DANCE, 63, 1.08, .98)])
master((song * ducker(BEATS, .28, .12) + low * .74 + drum * .9), [], 1.75, (("open", 0, 24), ("box", 24, 41), ("sad", 41, 63), ("dance", 63, 80), ("v1", 80, 128), ("v2", 128, 176), ("v3", 176, 272), ("win", 272, 312)))
