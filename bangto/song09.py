"""EP09 music: amapiano for eight phones on vibrate. 112 BPM, G minor. The hook is a notification, the bass is a log drum, the shaker is somebody typing.
Every bar somebody new joins the group."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(8, 544, 160); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(43, (62, 65, 70)), (39, (63, 67, 70)), (46, (62, 65, 69)), (41, (60, 65, 69))]                                          # Gm Eb Bb F, two beats each
A_ = [(0, 79, .25), (.25, 82, .25), (.5, 86, .5), (1.5, 82, .25), (1.75, 79, .5), (2.5, 77, .5), (3, 79, .75), (4, 79, .25), (4.25, 82, .25), (4.5, 86, .5), (5.5, 87, .25), (5.75, 86, .5), (6.5, 82, .5), (7, 84, .75)]
B_ = [(0, 86, .5), (.75, 84, .5), (1.5, 82, .5), (2.25, 79, .5), (3, 82, .5), (3.5, 84, .5), (4, 86, .5), (4.75, 89, .5), (5.5, 86, .5), (6, 84, .5), (6.5, 82, .5), (7, 81, .5), (7.5, 84, .5)]
C_ = [(0, 91, .5), (.5, 89, .25), (.75, 86, .5), (1.5, 87, .5), (2, 86, .5), (2.5, 82, .5), (3, 84, .75), (4, 86, .5), (4.5, 87, .25), (4.75, 89, .5), (5.5, 91, .5), (6, 89, .5), (6.5, 86, .5), (7, 87, .5), (7.5, 89, .5)]
PLAN = [(0, 8, A_, 0), (8, 16, B_, 0), (19, 27, A_, 0), (27, 31, C_, 0), (31, 39, A_, 2), (39, 46, C_, 2)]
tune = [(a + t, m + u, min(d, e - a - t)) for a, e, n, u in PLAN for t, m, d in n if t < e - a]; BEATS = [b for a, e, *_ in PLAN for b in range(a, e)]
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 8) // 2]; return r + u, [x + u for x in t]
def log(m, d=.42, g=5.5):
    """The log drum: a note that falls into its own hole and comes up smiling."""
    t = tt(d); f = hz(m) * (1 + 1.4 * np.exp(-t * 55)); ph = 2 * np.pi * np.cumsum(f) / SR; return np.tanh((np.sin(ph) + .45 * np.sin(2 * ph) * np.exp(-t * 14) + .2 * np.sin(3 * ph) * np.exp(-t * 24)) * np.exp(-t * g) * 1.9) * np.minimum(1, (d - t) / .02)
key = lambda i=0: norm(mixdown((nz(.022, 2200 + 300 * (i % 3), 9, 9000), 1), (tock(88 + i % 4, .02), .5))); KEY = [key(i) for i in range(8)]
def ping(a=79, b=86, g=1.0): x = np.zeros(int(.7 * SR)); p, q = ding(a, .5), ding(b, .6); x[:len(p)] += p; k = int(.09 * SR); x[k:k + len(q)] += q[:len(x) - k]; return norm(x) * g
# before: gossip. A ukulele that thinks it is among friends, and a lot of typing
def cosy(a, b):
    t0, n = F(a), int(np.ceil((b - a) / 8)); q = norm(gm(24, [(t0 + (i + o) * B, m + 5 - 5, .25, 66) for i in range(n) for o in (0, .5, .75) for m in CH[(i // 2) % 4][1]])) * .18 + norm(gm(32, [(t0 + i * B, CH[(i // 2) % 4][0], .7 * B, 76) for i in range(n)])) * .18 + norm(gm(13, [(t0 + t * B, m, d * B, 66) for t, m, d in A_ if t < n])) * .13; q[int(F(b) * SR):] = 0; return q
fx += cosy(0, 47)
for i in range(16): put(fx, F(2 * i + 1), KEY[i % 8], .12)
put(fx, F(34), whoosh(.25), .24); put(fx, F(36), ping(79, 86), .24)
put(fx, F(48), kick(38, 60, .4, 8), .6); put(fx, F(48), slide(67, 55, .8, 2), .20); put(fx, F(50), ding(55, 1.0), .16)
put(fx, F(67), tock(60, .08), .16)
for i in range(5): put(fx, F(78 + 3 * i), ding(86 - 3 * i, .35), .20); put(fx, F(79 + 3 * i), KEY[i], .10)
for i in range(9): put(fx, F(95 + 1.2 * i), KEY[i % 8], .20)
put(fx, F(94), ping(70, 69, .8), .16); put(fx, F(108), slide(74, 62, .5, 3), .10)
fx += norm(gm(24, [(F(115) + t, m, d, 80) for t, m, d in ((0, 79, .4), (.30, 77, .4), (.60, 74, .3), (.85, 70, .5))] + [(F(115), 43, 1.4, 60), (F(121), 62, 1.2, 54), (F(127), 67, 1.1, 52)])) * .20 * np.where(tl < F(138), 1, 0)
put(fx, F(138), kick(), .5); L = F(160) - F(147)
for i in range(16): put(fx, F(147) + L * (1 - (1 - i / 16) ** 1.0), ding(74 + i, .12), .08 + .008 * i); put(fx, F(147) + L * i / 16, KEY[i % 8], .16)
put(fx, F(147), rise(L), .26)
# the group
K_ = np.tanh(kick(46, 150, .30, 9) * 1.6); shk = [nz(.06, 5500, 5, 13000), nz(.04, 7000, 7, 14000)]; rim, cr = tock(82, .05), nz(1.2, 2500, 6, 9000); clap = norm(sum(np.pad(nz(.13, 900, 8, 5200), (o, 1400 - o)) for o in (0, 440, 900)))
for t, m, d in tune: put(song, T(t), ding(m, .55), .26); put(song, T(t), saw(m - 12, d * B * .8, .12, 5000, 4), .15); (put(song, T(t), pulse(m, d * B * .7, .5, 0, 5), .08) if t >= 19 else None)
song += play(12, tune, 0, 108, .9) * .26 + play(73, [q for q in tune if q[0] >= 19], -12, 90, .9) * .12
pn = []
for b in BEATS:
    r, tri = at(b); k = b % 4
    pn += [(b + o, m, .45) for o in {0: (.5,), 1: (0, .75), 2: (.5,), 3: (.25, .75)}[k] for m in tri + [tri[0] + 14]]
    for o, m, g in {0: ((0, 0, 1), (.75, 0, .8)), 1: ((.5, 12, .8), (.75, 7, .7)), 2: ((.25, 0, .9), (.75, 3, .8)), 3: ((0, 5, .8), (.25, 7, .8), (.5, 12, .9), (.75, 10, .7))}[k]: put(low, T(b + o), log(r - 12 + m if r - 12 + m > 28 else r + m, .42), .62 * g)
    put(drum, T(b), K_, .95); [put(drum, T(b + q / 4), shk[q % 2], (.13, .07, .15, .09)[q]) for q in range(4)]; [put(drum, T(b + q / 4), KEY[(b + q) % 8], .07) for q in range(4)]
    if b % 2: put(drum, T(b), clap, .36)
    if k in (1, 3): put(drum, T(b + .5), rim, .20); put(drum, T(b + .75), rim, .15)
    if k == 0: put(song, T(b), ping(r + 36, r + 43), .08)
song += play(4, pn, 0, 92, .8) * .24
for a, *_ in PLAN: put(drum, T(a), cr, .26)
# the boss
put(fx, F(288), ping(74, 73), .24); put(fx, F(296), slide(90, 40, .22, 2), .20); put(fx, F(299), kick(34, 90, .6, 5), .9); put(fx, F(301), boing(31, .6), .30); put(fx, F(305), tock(76, .05), .18); put(fx, F(309), nz(.12, 4000, 5, 12000), .16)
for i in range(6): put(fx, F(376 + 1.5 * i), boing(48 + 3 * i, .2), .24)
for f in (376, 408, 480): put(fx, F(f) - .3, whoosh(.32), .28)
for i, x in enumerate(np.arange(39, 45, .5)): put(fx, T(x), ding((91, 94, 98, 103)[i % 4], .5), .07)
put(fx, F(530), slide(70, 96, .25, 2), .20); put(fx, F(534), ding(98, .8), .16)
voices([(V_OFF, 1, 2.2, .95), (V_SAD, 115, F(138) - F(115), .85), (V_DANCE, 138, 1.05, .98)])
master((filt(song, 120) * ducker(BEATS, .34, .16) * .95 + low * ducker(BEATS, .3, .08) * .80 + drum * .9), [], 1.3, (("chat", 0, 47), ("oops", 48, 66), ("silent", 66, 106), ("sad", 115, 138), ("dance", 138, 146), ("build", 147, 160), ("v1", 160, 288), ("boss", 288, 312), ("v2", 312, 408), ("v3", 408, 480), ("win", 480, 528)))
