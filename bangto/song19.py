"""EP19 music: bounce. 100 BPM, B flat minor. Bells going round and round, a clap that will not let anybody stand up straight, a tuba underneath, and denim under stress."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(9, 333, 117); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(34, (65, 70, 73)), (34, (65, 70, 73)), (39, (63, 66, 70)), (41, (65, 69, 72))]
A_ = [(0, 82, .25), (.5, 82, .25), (.75, 85, .25), (1.25, 82, .25), (1.5, 80, .25), (1.75, 77, .25), (2, 82, .25), (2.5, 82, .25), (2.75, 85, .25), (3.25, 87, .25), (3.5, 85, .5), (4, 78, .25), (4.5, 78, .25), (4.75, 82, .25), (5.25, 78, .25), (5.5, 75, .5), (6, 77, .25), (6.5, 81, .25), (6.75, 84, .25), (7.25, 81, .25), (7.5, 77, .5)]
C_ = [(0, 89, .25), (.25, 89, .25), (.75, 87, .25), (1, 85, .5), (1.5, 82, .5), (2, 85, .25), (2.25, 85, .25), (2.75, 87, .25), (3, 89, .75), (4, 90, .25), (4.25, 90, .25), (4.75, 87, .25), (5, 85, .5), (5.5, 82, .5), (6, 81, .25), (6.25, 84, .25), (6.75, 87, .25), (7, 89, .5), (7.5, 88, .5)]
PLAN = [(0, 5, A_, 0), (5, 10, C_, 0), (10, 14, A_, 0), (14, 20, C_, 2), (20, 24, A_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 8) // 2]; return r + u, [x + u for x in t]
KK = kick(44, 170, .30, 9); CL = norm(sum(np.pad(nz(.09, 1300, 36, 7000), (int(o * SR), int((.03 - o) * SR)))[:int(.115 * SR)] for o in (0, .011, .022))); SN = norm(mixdown((nz(.10, 1500, 32, 9000), 1), (tock(64, .08), .8))); TM = [kick(m, m * 1.5, .16, 16) for m in (110, 140, 180)]; HT, cr = nz(.03, 8000, 90, 15000), nz(1.2, 2500, 5, 9000)
def rip(d, up=1.0): t = tt(d); return norm(nz(d, 1200, 1.0, 9000) * (np.sin(2 * np.pi * np.cumsum(28 + 60 * up * t / d) / SR) > .2) * np.clip(t / .02, 0, 1))
squeak = lambda a, z, d: slide(a, z, d, 2)
# the doorbell of the soul
q = norm(gm(14, [(0, 82, .5, 100), (.26, 77, .8, 100)] + [(.62 + i * .14, m, .14, 92) for i, m in enumerate((77, 82, 85, 89))])) * .18; q[int(F(23) * SR):] = 0; fx += q; put(fx, F(2), rip(.30), .10); put(fx, F(8), rip(.22), .08)
put(fx, F(23), rip(.30), .16); put(fx, F(26), whoosh(.24), .22); fx += norm(gm(14, [(F(27 + 2 * i), m, .25, 100) for i, m in enumerate((82, 85, 89, 94))])) * .16
put(fx, F(40), whoosh(.24), .20); put(fx, F(44), ding(94, .3), .20); put(fx, F(48), slide(70, 52, .45, 2), .14)      # XS
for i in range(2): put(fx, F(57 + 6 * i), squeak(66 + 3 * i, 76 + 3 * i, .20), .20); put(fx, F(62 + 6 * i), tock(50, .1), .24)
put(fx, F(70), norm(mixdown((nz(.18, 250, 16, 1800), 1), (slide(48, 34, .16, 6), .8))), .5); thud(70, fx, .5); put(fx, F(72), squeak(78, 60, .4), .10)      # that is as far as it goes
signature(fx, 76, 98, 109, 117, (77, 75, 73, 70), (46, 61, 65), SN, (70, 73, 77, 82), 2)
song += norm(gm(14, [(T(t), m, d * B, 108) for t, m, d in tune])) * .24; song += norm(gm(9, [(T(t), m + 12 if m < 84 else m, d * B, 90) for t, m, d in tune])) * .12
for t, m, d in tune: put(song, T(t), saw(m - 12, d * B * .8, .10, 4600, 4), .16)
song += norm(gm(61, [(T(b + o), m, .13, 114) for b in BEATS if b % 2 for o in (0, .75) for m in at(b)[1]])) * .20
low += norm(gm(58, [(T(b + o), r_, B * .34, 118) for b in BEATS for r_, o in ((at(b)[0], 0), (at(b)[0] + (7 if b % 2 else 0), .75))])) * .42
for b in BEATS:
    r = at(b)[0]; t = tt(B * .72); put(low, T(b), np.tanh(1.8 * np.sin(2 * np.pi * np.cumsum(hz(r - 12 if r > 38 else r) * (1 + .8 * np.exp(-t * 30))) / SR)) * np.exp(-t * 2.2) * np.clip((B * .72 - t) / .03, 0, 1), .56)
    put(drum, T(b), KK, .84); put(drum, T(b + (.75 if b % 2 == 0 else .5)), KK, .62)
    for k in (.25, .5, 1.0 - .25) if b % 2 == 0 else (.25, .75): put(drum, T(b + k), CL, .34)
    put(drum, T(b + .5), SN, .34) if b % 2 else put(drum, T(b), SN, .20)
    for k, w in (((.375, 0), (.875, 1)) if b % 2 == 0 else ((.125, 2), (.625, 1), (.875, 0))): put(drum, T(b + k), TM[w], .24)
    for k in range(8): put(drum, T(b + k / 8), HT, .11 if k % 2 == 0 else .07)
    if b % 4 == 3: [put(drum, T(b + .5 + k / 8), CL, .16 + .07 * k) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .26)
# hop, pull, dry
for i in range(10): put(fx, F(117 + 4.5 * i), tock((52, 57)[i % 2], .10), .26); (put(fx, F(118 + 4.5 * i), squeak(66 + 2 * (i % 4), 73 + 2 * (i % 4), .14), .13) if i % 2 else None)
for i in range(4): put(fx, F(162 + 9 * i), squeak(60 + 4 * i, 70 + 5 * i, .34), .20)
put(fx, F(189), rise(.6), .20); put(fx, F(198), norm(mixdown((nz(.16, 900, 24, 9000), 1), (kick(40, 120, .2, 9), .9))), .62); [put(fx, F(198 + 1.4 * i), slide(76 - 3 * i, 60, .12, 3), .20 * .75 ** i) for i in range(6)]
for i, f in enumerate((216, 222, 228)): put(fx, F(f - 2), whoosh(.3), .22); put(fx, F(f + 5), ding(79 + 4 * i, .3), .12)      # one, two, three in
put(fx, F(235), kick(40, 110, .3, 8), .8); [put(fx, F(243 + 9 * i), nz(.42, 300, 5, 1500), .14) for i in range(3)]; [put(fx, F(270 + 4.5 * i), nz(.20, 500, 9, 2600), .12) for i in range(6)]; put(fx, F(270), slide(45, 69, 1.6, 1.0), .12)      # and round
for f in (162, 207, 297): put(fx, F(f) - .3, whoosh(.32), .22)
put(fx, F(308), squeak(60, 79, .4), .18); put(fx, F(314), squeak(79, 60, .4), .16)
voices([(V_OFF, 2, 1.3, .95), (V_SAD, 76, F(98) - F(76), .85), (V_DANCE, 98, 1.08, .98)])
master((song * ducker(BEATS, .24, .12) + low * .74 + drum * .9), [], 1.5, (("open", 0, 23), ("wow", 23, 40), ("tiny", 40, 57), ("stuck", 57, 76), ("sad", 76, 98), ("dance", 98, 117), ("v1", 117, 162), ("v2", 162, 207), ("v3", 207, 297), ("win", 297, 333)))
