"""EP10 music: 뽕짝. 150 BPM, A minor, for a coach that is not going home. Accordion and a lead that slides into every note, a bass that only knows two words (쿵 짝), a tambourine that never gets a rest.
Third verse goes up two semitones, because it always does."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(6, 546, 144); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(45, (57, 60, 64)), (45, (57, 60, 64)), (50, (57, 62, 65)), (45, (57, 60, 64)), (41, (57, 60, 65)), (43, (59, 62, 67)), (40, (56, 59, 64)), (45, (57, 60, 64))]                  # Am Am Dm Am F G E7 Am, two beats each
A_ = [(0, 76, .75), (.75, 74, .25), (1, 72, .5), (1.5, 74, .5), (2, 76, 1), (3, 69, .75), (4, 77, .75), (4.75, 76, .25), (5, 74, .5), (5.5, 72, .5), (6, 76, 1.5), (8, 81, .75), (8.75, 79, .25), (9, 77, .5), (9.5, 76, .5), (10, 79, .75), (10.75, 77, .25), (11, 74, .5), (11.5, 71, .5), (12, 76, .5), (12.5, 74, .5), (13, 71, .5), (13.5, 68, .5), (14, 69, 1.5)]
B_ = [(0, 81, .5), (.5, 81, .5), (1, 84, .5), (1.5, 81, .5), (2, 79, .5), (2.5, 76, .5), (3, 79, .75), (4, 77, .5), (4.5, 77, .5), (5, 81, .5), (5.5, 77, .5), (6, 76, .5), (6.5, 72, .5), (7, 76, .75), (8, 77, .25), (8.25, 79, .25), (8.5, 81, .5), (9, 84, .75), (10, 83, .25), (10.25, 81, .25), (10.5, 79, .5), (11, 83, .75), (12, 80, .5), (12.5, 83, .5), (13, 86, .5), (13.5, 83, .5), (14, 81, .5), (14.5, 84, .5), (15, 88, .75)]
PLAN = [(0, 16, A_, 0), (20, 36, B_, 0), (36, 52, A_, 2), (52, 61, B_, 2)]
tune = [(a + t, m + u, min(d, e - a - t)) for a, e, n, u in PLAN for t, m, d in n if t < e - a]; BEATS = [b for a, e, *_ in PLAN for b in range(a, e)]
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 16) // 2]; return r + u, [x + u for x in t]
def lead(m, d):
    """Every note arrives from underneath and leaves wobbling."""
    t = tt(d + .05); f = hz(m) * 2 ** ((-1.6 * np.exp(-t * 34) + .28 * np.sin(2 * np.pi * 6.2 * t) * np.clip((t - .10) * 8, 0, 1)) / 12); ph = 2 * np.pi * np.cumsum(f) / SR; return np.tanh(1.5 * sum(np.sin(k * ph) / k ** 1.15 for k in range(1, 9))) * np.minimum(1, t / .008) * np.clip((d + .05 - t) / .05, 0, 1)
KK, SN, HT, OH = np.tanh(kick(50, 170, .22, 14) * 1.8), norm(mixdown((nz(.14, 1400, 24, 9000), 1), (tock(55, .06), .5))), nz(.04, 7000, 70, 14000), nz(.12, 6000, 18, 13000); TB = norm(nz(.07, 5200, 34, 15000)); cr = nz(1.2, 2500, 6, 9000); clap = norm(sum(np.pad(nz(.12, 900, 26, 5200), (o, 1400 - o)) for o in (0, 420, 860)))
def ping(a, b, g=1.0): return norm(mixdown((ding(a, .5), 1), (np.pad(ding(b, .5), (int(.09 * SR), 0)), 1))) * g
# before: six o'clock. A whistle, and a spring in the step
hap = [(0, 76, .5), (.5, 79, .5), (1, 84, .75), (2, 83, .25), (2.5, 81, .5), (3, 79, .5), (3.5, 76, .5), (4, 77, .5), (4.5, 81, .5)]; q = norm(gm(78, [(t * B, m, d * B, 84) for t, m, d in hap])) * .16 + norm(gm(21, [((i + o) * B, m, .16, 70) for i in range(5) for o in (.5,) for m in (60, 64, 67)] + [(i * B, (48, 43)[i % 2], .2, 82) for i in range(5)])) * .18; q[int(F(28) * SR):] = 0; fx += q
for i in range(5): put(fx, F(6 * i + 3), TB, .10)
put(fx, F(28), kick(38, 80, .45, 8), .9); put(fx, F(28), boing(38, .4), .32); put(fx, F(33), slide(62, 50, .5, 2), .14); put(fx, F(40), whoosh(.22), .26); put(fx, F(42), kick(34, 90, .5, 6), .75); put(fx, F(42), norm(gm(57, [(0, m, .5, 100) for m in (45, 51, 57)])), .26) if False else None
fx += norm(gm(57, [(F(42), m, .45, 104) for m in (45, 51, 57)] + [(F(47), m, .7, 104) for m in (44, 50, 56)])) * .24
put(fx, F(57), tock(60, .08), .16)
for i in range(5): put(fx, F(66 + i), tock(70 + 3 * i, .05), .12)
put(fx, F(72), nz(.10, 2500, 20, 9000), .14); put(fx, F(82), ping(72, 79), .20); [put(fx, F(84 + 2 * i), boing(36 + (i % 2) * 3, .16), .16) for i in range(4)]; put(fx, F(93), slide(74, 62, .5, 3), .10)
fx += norm(gm(21, [(F(99) + t, m, d, 72) for t, m, d in ((0, 76, .42), (.32, 74, .4), (.62, 72, .34), (.88, 69, .6))] + [(F(99), 45, 1.4, 54), (F(107), 60, 1.0, 46), (F(114), 64, .7, 44)])) * .20 * np.where(tl < F(122), 1, 0)
put(fx, F(122), kick(), .5); L = F(144) - F(131)
for i in range(12): put(fx, F(131) + L * i / 12, SN, .10 + .02 * i); put(fx, F(131) + L * i / 12, TB, .10 + .008 * i)
fx += norm(gm(21, [(F(131) + L * i / 8, (64, 66, 68, 69, 71, 72, 74, 75)[i], .10, 96) for i in range(8)])) * .16; put(fx, F(131), rise(L), .22)
# 쿵 짝 쿵 짝
for t, m, d in tune: put(song, T(t), lead(m, d * B * .92), .27); (put(song, T(t), saw(m + 12, d * B * .7, .10, 6500, 5), .07) if t >= 20 else None)
song += play(21, [q for q in tune], 0, 104, .92) * .26 + play(61, [q for q in tune if q[0] >= 20 and q[0] % 1 == 0], -12, 100, .5) * .14
ch, br = [], []
for b in BEATS:
    r, tri = at(b); put(low, T(b), saw(r if b % 2 == 0 else r + (7 if r < 45 else -5), B * .42, .04, 900, 5), .50); put(low, T(b), kick(48, 80, .18, 14), .22); put(low, T(b + .5), saw(r + 12, B * .30, .03, 1400, 7), .24)
    ch += [(b + .5, m + 12, .22) for m in tri] + ([(b + .75, m + 12, .16) for m in tri] if b % 4 == 3 else [])
    put(drum, T(b), KK, .95); put(drum, T(b + .5), SN, .34); put(drum, T(b + .5), clap, .16); [put(drum, T(b + k / 4), TB, (.10, .07, .19, .08)[k]) for k in range(4)]; put(drum, T(b + .5), OH, .10); put(drum, T(b), HT, .08)
    if b % 8 == 7: [put(drum, T(b + k / 4), tock(64 - 5 * k, .10), .30) for k in range(4)]; [put(drum, T(b + .5 + k / 8), SN, .20 + .04 * k) for k in range(4)]
    if b % 4 == 3: br += [(b, m + 12, .22) for m in tri] + [(b + .5, m + 12, .40) for m in tri]
song += play(21, ch, 0, 92, .8) * .22 + play(27, ch, 0, 88, .6) * .12 + play(61, br, 0, 108, .9) * .16
for a, *_ in PLAN: put(drum, T(a), cr, .30)
# the machine is generous. And off we go
put(fx, F(240), kick(36, 80, .5, 6), .8); put(fx, F(242), ping(79, 84), .22); [put(fx, F(244 + 2 * i), ding(72 + 4 * i, .3), .12) for i in range(4)]; put(fx, F(254), slide(60, 46, .4, 2), .16); fx += norm(gm(56, [(F(258), 65, .16, 110), (F(258), 69, .16, 110), (F(261), 65, .22, 110), (F(261), 69, .22, 110)])) * .26
for f in (264, 360, 456): put(fx, F(f) - .3, whoosh(.32), .28)
for i in range(5): put(fx, F(314 + 4 * i), ding(76 + (0, 4, 7, 12, 16)[i], .3), .10)
fx += norm(gm(56, [(F(p), m, .28, 112) for p in (366, 414) for m in (67, 71)])) * .16                                    # coach horn
put(fx, F(456), norm(gm(56, [(0, m, .6, 110) for m in (62, 66, 69)]))[:int(.8 * SR)], .20)
# three hours later
put(fx, F(510), kick(38, 60, .4, 8), .5); [put(fx, F(517 + 1.5 * i), ding(93 if i % 2 else 89, .10), .22) for i in range(17)]
voices([(V_OFF, 1, 1.8, .95), (V_SAD, 99, F(122) - F(99), .85), (V_DANCE, 122, 1.05, .98)])
master((filt(song, 120) * ducker(BEATS, .26, .12) * .95 + low * ducker(BEATS, .2, .06) * .84 + drum * .9), [], 1.6, (("six", 0, 28), ("bump", 28, 56), ("silent", 56, 92), ("sad", 99, 122), ("dance", 122, 130), ("build", 131, 144), ("v1", 144, 240), ("svc", 240, 264), ("v2", 264, 360), ("v3", 360, 456), ("win", 456, 510), ("home", 510, 544)))
