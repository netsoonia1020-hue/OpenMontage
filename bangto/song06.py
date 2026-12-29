"""EP06 music: one tune, two lives. 150 BPM, C major. Doors open: bossa nova, nylon guitar, a flute, the sound of looking at the ceiling. Doors shut: jersey club, five kicks and a squeaky spring.
It has to be the same melody, otherwise the joke is only half as embarrassing."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(6, 432, 78, [(30, 0, 76)]); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
T1 = [(0, 79, .5), (.75, 76, .5), (1.5, 79, .5), (2, 81, .75), (3, 79, .25), (3.5, 76, .5), (4, 77, .5), (4.75, 74, .5), (5.5, 77, .5), (6, 79, .75), (7, 76, .25), (7.5, 74, .5)]
T2 = [(0, 79, .5), (.75, 76, .5), (1.5, 79, .5), (2, 81, .5), (2.5, 83, .5), (3, 84, .75), (4, 86, .5), (4.75, 84, .5), (5.5, 81, .5), (6, 83, .5), (6.5, 79, .5), (7, 76, .25), (7.25, 79, .25), (7.5, 83, .5)]
T3 = [(0, 76, .5), (.75, 79, .5), (1.5, 84, .75), (2.5, 83, .5), (3, 81, .25), (3.5, 79, .5), (4, 81, .5), (4.75, 77, .5), (5.5, 74, .5), (6, 77, .25), (6.5, 79, .25), (7, 83, .25), (7.5, 86, .5)]
CH = [(48, (64, 67, 71)), (45, (61, 67, 70)), (50, (65, 69, 72)), (43, (65, 71, 76))]                                        # Cmaj7 A7 Dm7 G13, two beats each
PLAN = [(0, 8, T1, 0, 1), (8, 12, T1, 0, 0), (12, 20, T2, 0, 1), (20, 24, T1, 0, 0), (24, 32, T3, 0, 1), (32, 36, T2, 0, 0), (36, 44, T1, 2, 1), (44, 47, T2, 2, 1), (47, 52, T2, 3, 1), (52, 58, T3, 3, 1)]
notes = lambda on: [(a + t, m + u, min(d, e - a - t)) for a, e, n, u, c in PLAN if c == on for t, m, d in n if t < e - a]; club, polite = notes(1), notes(0)
def at(b): a, e, _, u, c = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 8) // 2]; return r + u, [x + u for x in t], c
CLUB = [b for a, e, _, _, c in PLAN if c for b in range(a, e)]; BOSSA = [b for a, e, _, _, c in PLAN if not c for b in range(a, e)]
nylon = lambda m, d, g=1.0: gm(24, [(0, m, d, 84)])[:int((d + .3) * SR)] * g
def lounge(a, b, tune, ch=CH, g=1.0, u=0):
    """The lift is playing it. The lift has always been playing it."""
    n = int(round((b - a) / 6)); t0 = F(a); q = np.zeros(N)
    fl = [(t0 + t * B, m, min(d, n - t) * B * .95, 80) for t, m, d in tune if t < n]; gt = [(t0 + (i + o) * B, m, .30, 66) for i in range(0, n, 2) for o in ((0, .75, 1.5) if i % 4 == 0 else (.5, 1.25)) for m in ch[(i // 2) % 4][1]]; bs = [(t0 + (i + o) * B, ch[(i // 2) % 4][0] - 12 + p, d * B, 84) for i in range(0, n, 2) for o, p, d in ((0, 0, .9), (.75, 7, .2), (1, 7, .9), (1.75, 0, .2))]
    q += norm(gm(73, fl)) * .22 + norm(gm(24, gt)) * .20 + norm(gm(32, bs)) * .24
    for i in range(n):
        for o in (0, .25, .5, .75): put(q, t0 + (i + o) * B, sh, .05 if o in (0, .5) else .03)
    for o in (0, .75, 1.5, 2.5, 3.25): put(q, t0 + o * B, tock(86, .06), .10) if o < n else None
    return q * g
sh = nz(.05, 6000, 6, 12000)
fx += lounge(0, 30, T1, g=.75)
fx += norm(gm(24, [(F(31) + t, m, d, 80) for t, m, d in ((0, 79, .4), (.30, 76, .4), (.60, 74, .3), (.85, 71, .5))] + [(F(31), 45, 1.3, 60), (F(31.4), 60, 1.2, 54), (F(31.8), 64, 1.1, 52)])) * .20 * np.where(tl < F(51), 1, 0)
put(fx, F(51), kick(), .5); L = F(78) - F(60)
for i in range(12): put(fx, F(60) + L * i / 12, tock(70 + i, .08), .10 + .012 * i); put(fx, F(60) + L * i / 12, nz(.08, 1500, 9, 8000), .03 + .02 * i)
put(fx, F(60), rise(L), .26); put(fx, F(60), slide(40, 58, L, 0), .16)
for a, e, n, u, c in PLAN:
    if not c: fx += lounge(78 + 6 * a, 78 + 6 * e, n, g=1.05)
# the longest five seconds in the building. The music carries on for a bit, then it notices as well
_g = [(R(30, 0) + (i + o) * B, m, .30, 60) for i in (0, 2) for o in (0, .75, 1.5) for m in CH[i // 2][1]]; fx += norm(gm(24, _g)) * .13
put(fx, R(30, 18), ding(79, .4), .12); put(fx, R(30, 24), slide(70, 58, .4, 3), .14); put(fx, R(30, 34), ding(72, .7), .16); put(fx, R(30, 46), boing(26, .7), .22)
for i in range(4): put(fx, R(30, 48 + 6 * i), tock(80 - 5 * (i % 2), .05), .18)
put(fx, R(30, 66), slide(74, 62, .5, 3), .10)
# doors shut
sqk = lambda m, d=.075: norm(slide(m, m + 7, d, 6) + .4 * slide(m + 12, m + 20, d, 8)); K_ = np.tanh(kick(46, 210, .30, 10) * 1.8); clap = norm(sum(np.pad(nz(.12, 900, 9, 5200), (o, 1400 - o)) for o in (0, 440, 900))); hat, cr = nz(.03, 6500, 7, 14000), nz(1.2, 2500, 6, 9000)
def chop(m, d):
    """Somebody going 'eh' on a sampler, except nobody did."""
    t = tt(d); f0 = hz(m - 12) * (1 + .03 * np.exp(-t * 40)); ph = 2 * np.pi * np.cumsum(f0 * np.ones(len(t))) / SR; y = sum(np.sin(ph * k) * (np.exp(-((k * hz(m - 12) - 650) / 260) ** 2) + .7 * np.exp(-((k * hz(m - 12) - 1850) / 380) ** 2) + .12 / k) for k in range(1, 14)); return norm(y) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .02)
for t, m, d in club:
    put(song, T(t), chop(m, d * B * .9), .36); put(song, T(t), saw(m, d * B * .7, .15, 7000, 5), .20); put(song, T(t), ding(m + 12, .3), .12)
    if t >= 24: put(song, T(t), saw(m + 12, d * B * .7, .10, 9000, 6), .10)
song += play(5, club, 0, 104, .8) * .14
for b in CLUB:
    r, tri, _ = at(b)
    if b % 2 == 0: [put(song, T(b + o), saw(m, .20, .14, 3600, 6), .12) for o in (0, .75, 1.5) for m in tri]
    put(low, T(b), slide(r - 7, r - 12, .34, 3), .50); put(low, T(b + .5), saw(r, .13, .1, 900, 8, 2, .006), .24); (put(low, T(b + .75), slide(r + 5, r, .16, 6), .30) if b % 4 in (2, 3) else None)
    [put(drum, T(b + q / 4), hat, (.05, .09, .07, .10)[q]) for q in range(4)]
    if b % 2: put(drum, T(b), clap, .44)
    for o in ((.5, .75) if b % 4 in (0, 2) else (.25, .75) if b % 4 == 3 else (.5,)): put(drum, T(b + o), sqk(76 + (3 if o == .75 else 0)), .17)
for a, e, _, _, c in PLAN:
    if c:
        for b in np.arange(a, e, 4): [put(drum, T(b + o), K_, 1.0 if o != 2.75 else .85) for o in (0, 1, 2, 2.75, 3.5) if b + o < e - .01]
        put(drum, T(a), cr, .30)
# the lift itself
for f in (126, 198, 270, 426): put(fx, F(f), ding(84, 1.0), .34); put(fx, F(f + 2.2), ding(79, 1.0), .28)
for f in (24, 150, 222, 294): put(fx, F(f) - .30, whoosh(.30), .22); put(fx, F(f), kick(40, 60, .2, 14), .55)
for p, q in ((126, 150), (198, 222), (270, 294)): [put(fx, F(f), tock(66, .05), .30) for f in range(p + 13, q, 3)]                # 닫힘 닫힘 닫힘
put(fx, F(2), tock(66, .05), .3); put(fx, F(270) + 1.0, pulse(81, .28, .5, 0, 1), .10); put(fx, F(270) + 1.33, pulse(81, .2, .5, 0, 1), .09)
put(fx, F(330), rise(F(12)), .30); put(fx, F(360), boing(30, .7), .45); put(fx, F(374), rise(F(16)), .34); put(fx, F(390), ding(96, 1.4), .18)
for i, b in enumerate(np.arange(52, 58, .5)): put(fx, T(b), ding((91, 95, 98, 102)[i % 4], .5), .09)
for b in range(44, 51): put(fx, T(b), boing(28 + 3 * (b % 2), .28), .28)
put(fx, F(402), whoosh(.35), .3); fx += lounge(426, 432, T1, g=.8)
voices([(V_OFF, 1, 1.5, .95), (V_SAD, 30.5, F(51) - F(30.5), .85), (V_DANCE, 51, 1.05, .98)])
duck = ducker([b + o for a, e, _, _, c in PLAN if c for b in range(a, e, 4) for o in (0, 1, 2, 2.75, 3.5) if b + o < e], .42, .14); master((filt(song, 120) * duck * .95 + low * duck * .85 + drum * .9), [], 1.3, (("1F", 0, 29), ("sad", 31, 50), ("dance", 51, 59), ("build", 60, 78), ("shut", 78, 126), ("open", 126, 150), ("shut", 150, 198), ("open", 198, 222), ("shut", 222, 270), ("open", 270, 294), ("full", 294, 342), ("out", 342, 390), ("space", 390, 426), ("1F", 426, 432)))
