"""EP08 music: disco, because of the ball. 129 BPM, F minor going major when nobody is looking. Four on the floor, octaves in the bass, a guitar that only scratches, strings that only answer.
The hi-hat is a pair of scissors."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(7, 532, 161); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(41, (65, 68, 72)), (46, (65, 70, 73)), (39, (63, 67, 70)), (44, (63, 68, 72))]                                          # Fm Bbm Eb Ab, a bar... two beats each
CH3 = [(37, (65, 68, 73)), (39, (63, 67, 70)), (41, (65, 68, 72)), (44, (63, 68, 72))]
A_ = [(0, 77, .5), (.75, 77, .25), (1, 80, .5), (1.75, 77, .25), (2, 75, .5), (2.75, 73, .25), (3, 72, .75), (4, 75, .5), (4.75, 75, .25), (5, 79, .5), (5.75, 75, .25), (6, 72, .5), (6.5, 75, .5), (7, 77, .75)]
B_ = [(0, 80, .75), (1, 82, .5), (1.5, 80, .5), (2, 77, .75), (3, 80, .5), (3.5, 82, .5), (4, 84, .75), (5, 82, .5), (5.5, 80, .5), (6, 79, .5), (6.5, 77, .5), (7, 75, .5), (7.5, 79, .5)]
C_ = [(0, 84, .5), (.5, 85, .5), (1, 84, .5), (1.5, 80, .5), (2, 82, .75), (3, 80, .5), (3.5, 77, .5), (4, 80, .5), (4.5, 82, .5), (5, 84, .5), (5.5, 87, .5), (6, 84, .75), (7, 82, .5), (7.5, 84, .5)]
PLAN = [(0, 8, A_, 0, CH), (8, 16, B_, 0, CH), (18, 26, A_, 0, CH), (26, 34, C_, 0, CH), (34, 42, B_, 2, CH3), (42, 44, A_, 2, CH3), (44, 51, C_, 2, CH3)]
tune = [(a + t, m + u, min(d, e - a - t)) for a, e, n, u, c in PLAN for t, m, d in n if t < e - a]; BEATS = [b for a, e, *_ in PLAN for b in range(a, e)]
def at(b): a, e, _, u, c = [p for p in PLAN if p[0] <= b][-1]; r, t = c[int((b - a) % 8) // 2]; return r + u, [x + u for x in t]
def snip(g=1.0): x = np.zeros(int(.11 * SR)); a, c = nz(.03, 5200, 9, 15000), nz(.045, 3600, 7, 12000); x[:len(a)] += a * .7; k = int(.045 * SR); x[k:k + len(c)] += c; k2 = int(.05 * SR); d = ding(98, .05); x[k2:k2 + len(d)] += d * .35; return norm(x) * g
SN = snip()
# before: the radio on the shelf, a Rhodes and a brush, minding its own business
def radio(a, b, g=1.0):
    t0, n = F(a), int((b - a) / 7); q = norm(gm(4, [(t0 + i * B * 2 + o * B, m, d * B, 60) for i in range((n + 1) // 2) for o, d in ((0, .9), (1.5, .4)) for m in (CH[i % 4][1][0], CH[i % 4][1][1] , CH[i % 4][1][2] + (3 if i % 2 else 0))])) * .20 + norm(gm(32, [(t0 + i * B, CH[(i // 2) % 4][0] + (7 if i % 2 else 0), .8 * B, 74) for i in range(n)])) * .20 + norm(gm(11, [(t0 + (t + 0) * B, m - 5 + 5, d * B, 60) for t, m, d in A_ if t < n])) * .13
    for i in range(n * 2): put(q, t0 + i * B / 2, nz(.05, 6000, 6, 12000), .035)
    return q * g
r_ = radio(0, 56, .95); i = int(F(53) * SR); r_[i:] = 0; fx += r_
for f in (3, 7, 11, 34, 38, 42): put(fx, F(f), SN, .22)
put(fx, F(44), rise(F(9) - F(0), 200, 2500), .10); put(fx, F(52.4), SN, .75); put(fx, F(53), slide(88, 52, .5, 3), .22)                             # it was only one second
put(fx, F(65), boing(36, .5), .42); put(fx, F(68), boing(43, .2), .20); put(fx, F(76.5), ding(100, 1.1), .16); put(fx, F(87), tock(78, .05), .14); put(fx, F(93), tock(74, .05), .14)
put(fx, F(98), slide(74, 62, .5, 3), .10)
fx += norm(gm(24, [(F(107) + t, m, d, 80) for t, m, d in ((0, 77, .4), (.30, 75, .4), (.60, 72, .3), (.85, 68, .5))] + [(F(107), 41, 1.4, 60), (F(113), 60, 1.2, 54), (F(119), 65, 1.1, 52)])) * .20 * np.where(tl < F(130), 1, 0)
put(fx, F(130), kick(), .5); L = F(161) - F(140)
for i in range(12): put(fx, F(140) + L * i / 12, SN, .16 + .03 * i)
put(fx, F(140), rise(L), .26); put(fx, F(140), slide(41, 65, L, 0), .15); fx += norm(gm(48, [(F(140) + L * i / 6, 65 + 2 * i, L / 6, 60 + 8 * i) for i in range(6)])) * .16
# the band
K_ = np.tanh(kick(48, 190, .28, 11) * 1.7); clap = norm(sum(np.pad(nz(.13, 900, 8, 5200), (o, 1400 - o)) for o in (0, 440, 900))); ohat, cr = nz(.16, 7000, 5, 14000), nz(1.2, 2500, 6, 9000); cow = lambda: norm(np.sign(np.sin(2 * np.pi * 562 * tt(.12))) + np.sign(np.sin(2 * np.pi * 845 * tt(.12)))) * np.exp(-tt(.12) * 26)
song += play(48, tune, 0, 104, .95) * .30 + play(61, [q for q in tune if q[0] >= 18], 0, 100, .7) * .26 + play(27, tune, -12, 96, .6) * .16
for t, m, d in tune: put(song, T(t), saw(m, d * B * .85, .14, 6500, 3), .13); (put(song, T(t), ding(m + 12, .3), .09) if t >= 34 else None)
st, gt, pn = [], [], []
for b in BEATS:
    r, tri = at(b)
    for o, m in ((0, 0), (.5, 12), (.75, 12) if b % 2 else (.5, 12)): put(low, T(b + o), saw(r - 12 + m, .20, .1, 900, 5, 2, .01), .34); put(low, T(b + o), slide(r - 12 + m, r - 12 + m, .18, 5), .42)
    gt += [(b + o, m + 12, .11) for o in ((.25, .5, .75) if b % 2 else (0, .5, .75)) for m in tri]; pn += [(b + o, m, .30) for o in ((.5,) if b % 4 != 3 else (.25, .75)) for m in tri]
    if b % 4 == 3: st += [(b + .5, m + 12, .2) for m in tri]
    put(drum, T(b), K_, 1.0); put(drum, T(b + .5), ohat, .17); [put(drum, T(b + q), SN, g) for q, g in ((0, .05), (.25, .10), (.75, .12))]
    if b % 2: put(drum, T(b), clap, .42)
    if b >= 18 and b % 2 == 0: put(drum, T(b + .75), cow(), .07)
song += play(28, gt, 0, 92, .9) * .17 + play(0, pn, 0, 96, .9) * .17 + play(61, st, 0, 116, .8) * .22
for a, e, *_ in PLAN: put(drum, T(a), cr, .30)
for a in (15, 33): [put(drum, T(a + i / 4), norm(np.sin(2 * np.pi * np.cumsum(hz(62 - 4 * i) * (1 + .5 * np.exp(-tt(.2) * 30))) / SR) * np.exp(-tt(.2) * 14)), .42) for i in range(4)]
# the hood comes down
put(fx, F(273), slide(76, 40, .45, 1), .24); put(fx, F(276), nz(.8, 1500, 3, 7000), .16); put(fx, F(280), rise(F(7)), .30); put(fx, F(287), ding(96, 1.0), .14)
for i, x in enumerate(np.arange(44, 50, .5)): put(fx, T(x), ding((89, 92, 96, 101)[i % 4], .5), .08)
for f in (245, 399, 469): put(fx, F(f) - .3, whoosh(.32), .28)
put(fx, F(203), boing(41, .35), .34); put(fx, F(518), nz(.25, 2500, 5, 9000), .30); put(fx, F(519), ding(84, .6), .16); put(fx, F(526), SN, .3)
voices([(V_OFF, 1, 2.0, .95), (V_SAD, 107, F(130) - F(107), .85), (V_DANCE, 130, 1.05, .98)])
master((filt(song, 120) * ducker(BEATS, .36, .15) * .95 + low * ducker(BEATS, .5, .12) * .85 + drum * .9), [], 1.3, (("salon", 0, 44), ("silent", 56, 98), ("sad", 107, 130), ("dance", 130, 138), ("build", 140, 161), ("v1", 161, 273), ("hood", 273, 287), ("v2", 287, 399), ("v3", 399, 469), ("win", 469, 518)))
