"""EP11 music: hardstyle with a temple bell. 150 BPM, D minor. A kick that has been shouted at, a bass that answers it backwards, and one big old bell at the top of every phrase."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(6, 548, 144); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(38, (62, 65, 69)), (38, (62, 65, 69)), (34, (58, 62, 65)), (34, (58, 62, 65)), (41, (60, 65, 69)), (41, (60, 65, 69)), (36, (60, 64, 67)), (36, (60, 64, 67))]
A_ = [(0, 74, .75), (.75, 74, .25), (1, 77, .5), (1.5, 74, .5), (2, 81, .75), (2.75, 79, .25), (3, 77, .5), (3.5, 76, .5), (4, 74, .75), (4.75, 74, .25), (5, 77, .5), (5.5, 82, .5), (6, 81, 1), (7, 77, .5), (7.5, 79, .5), (8, 81, .75), (8.75, 81, .25), (9, 84, .5), (9.5, 81, .5), (10, 79, .75), (10.75, 77, .25), (11, 79, .5), (11.5, 81, .5), (12, 79, .5), (12.5, 76, .5), (13, 72, .5), (13.5, 76, .5), (14, 79, .5), (14.5, 77, .5), (15, 76, .75)]
S_ = [(0, 86, 1.5), (1.5, 84, .5), (2, 81, 1), (3, 84, .5), (3.5, 86, .5), (4, 89, 1.5), (5.5, 86, .5), (6, 82, 1), (7, 81, .5), (7.5, 82, .5), (8, 84, 1.5), (9.5, 81, .5), (10, 77, 1), (11, 81, .5), (11.5, 84, .5), (12, 88, 1), (13, 84, 1)]
PLAN = [(0, 16, A_, 0), (16, 20, A_, 0), (24, 32, S_, 0), (32, 39, A_, 0), (40, 53, S_, 2), (53, 62, A_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 16) // 2]; return r + u, [x + u for x in t]
def bell(m=50, d=2.6): t = tt(d); f = hz(m); return norm(sum(g * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t * k) for r, g, k in ((1, 1, 1.4), (1.006, .6, 1.4), (2.02, .7, 2.2), (2.74, .5, 3), (3.76, .3, 4.5), (5.4, .2, 7))) * np.minimum(1, t / .002))
def hard(r):
    """A kick through a very small door: click, then a howling tail on the root."""
    t = tt(B * .62); f = hz(r + 12) + 260 * np.exp(-t * 46); x = np.sin(2 * np.pi * np.cumsum(f) / SR); x = np.tanh(6 * x * np.exp(-t * 3)); return norm(filt(x, 45, 4200)) * np.minimum(1, (B * .62 - t) / .03) * np.exp(-t * 2.2)
KK = {}; BASS = {}; clap = norm(sum(np.pad(nz(.13, 900, 24, 6500), (o, 1400 - o)) for o in (0, 420, 860))); HT, cr = nz(.05, 7000, 55, 14000), nz(1.4, 2500, 5, 9000); BG = {m: bell(m) for m in (50, 52)}
# before: the first of January
put(fx, F(0), bell(50, 2.0), .30); q = norm(gm(12, [(i * B, m, .4, 90) for i, m in enumerate((74, 77, 81, 86, 81))])) * .14; q[int(F(27) * SR):] = 0; fx += q; put(fx, F(27), ding(86, .5), .24); [put(fx, F(29 + 3 * i), tock(72 + 4 * i, .08), .20) for i in range(4)]
put(fx, F(42), whoosh(.24), .24); thud(46, fx, .7); put(fx, F(47), slide(60, 48, .3, 3), .12); put(fx, F(55), whoosh(.24), .24); thud(58, fx, .7); thud(60, fx, .85); brass(fx, 62, (45, 51, 57)); [put(fx, F(74 + 4 * i), tock(60 - i, .05), .13) for i in range(3)]; put(fx, F(89), slide(74, 62, .5, 3), .10)
signature(fx, 95, 118, 127, 144, (77, 76, 74, 69), (38, 62, 65), clap, (62, 65, 69, 74, 77, 81, 86, 89))
br, pd = [], []
for t, m, d in tune: put(song, T(t), sup(m, d * B * .94, 8000), .27); put(song, T(t), saw(m - 12, d * B * .9, .1, 5000, 0), .10)
for b in BEATS:
    r, tri = at(b); KK.setdefault(r, hard(r)); put(drum, T(b), KK[r], .80); put(low, T(b), kick(46, 120, .2, 14), .5)
    for k in (.25, .5, .75): put(low, T(b + k), saw(r + 12, B * .22, .05, 1500, 4), (.30, .52, .34)[int(k * 4) - 1])
    put(drum, T(b + .5), HT, .22); (put(drum, T(b), clap, .34) if b % 2 else None); [put(drum, T(b + k / 4), HT, .07) for k in (1, 3)]; pd += [(b + .5, m + 12, .3) for m in tri]
    if b % 8 == 7: [put(drum, T(b + k / 6), clap, .12 + .04 * k) for k in range(6)]
song += play(81, pd, 0, 92, .8) * .20
for a, *_ in PLAN: put(drum, T(a), cr, .30); put(fx, T(a), BG[50 if a < 40 else 52], .34)
# nobody told the sun
put(fx, F(260), slide(70, 46, .5, 2), .22); [put(fx, F(264 + 5 * i), slide(50, 55, .35, 4), .10) for i in range(4)]; put(fx, F(264), norm(gm(43, [(0, 38, 1.2, 60)]))[:int(1.2 * SR)], .16); put(fx, F(284) - .5, rise(.5), .24)
# fuse, whistle, bang
for t0 in (12, 14, 16, 18, 20, 24, 30, 42): f0 = 332 + t0; big = t0 == 42; put(fx, F(f0), slide(70 + t0 % 7, 98 + t0 % 5, .8, 1.2), .07 if not big else .12); put(fx, F(f0 + 12), nz(.7, 300, 7, 7000), .16); put(fx, F(f0 + 12), kick(44, 90, .4, 8), .3)
put(fx, F(374) - .9, rise(.9, 200, 8000), .34); put(fx, F(374), nz(1.6, 60, 3.4, 5000), .34); put(fx, F(374), kick(30, 120, .9, 4), .9)
for i in range(9): f0 = 388 + 8 * i; put(fx, F(f0), nz(.6, 500, 8, 9000), .13); [put(fx, F(f0) + .12 + .05 * j, nz(.04, 5000, 40, 14000), .05) for j in range(8)]
for f in (236, 332, 458): put(fx, F(f) - .3, whoosh(.32), .26)
thud(463, fx, .5); thud(512, fx, .5); put(fx, F(518), tock(60, .08), .16); [put(fx, F(520 + 6 * i), tock(72 - 2 * i, .06), .10) for i in range(4)]
voices([(V_OFF, 1, 1.8, .95), (V_SAD, 95, F(118) - F(95), .85), (V_DANCE, 118, 1.05, .98)])
master((filt(song, 130) * ducker(BEATS, .42, .14) * .95 + low * .8 + drum * .9), [], 1.2, (("open", 0, 27), ("days", 42, 72), ("silent", 72, 88), ("sad", 95, 118), ("dance", 118, 126), ("build", 127, 140), ("v1", 140, 236), ("zz", 260, 284), ("v2", 284, 332), ("v3", 386, 458), ("win", 458, 512), ("home", 512, 546)))
