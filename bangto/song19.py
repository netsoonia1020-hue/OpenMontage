"""EP19 music: bounce. 100 BPM, B flat minor. Bells going round and round, a clap that will not let anybody stand up straight, a tuba underneath, and denim under stress."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(9, 306, 81); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(34, (65, 70, 73)), (34, (65, 70, 73)), (39, (63, 66, 70)), (41, (65, 69, 72))]
A_ = [(0, 82, .25), (.5, 82, .25), (.75, 85, .25), (1.25, 82, .25), (1.5, 80, .25), (1.75, 77, .25), (2, 82, .25), (2.5, 82, .25), (2.75, 85, .25), (3.25, 87, .25), (3.5, 85, .5), (4, 78, .25), (4.5, 78, .25), (4.75, 82, .25), (5.25, 78, .25), (5.5, 75, .5), (6, 77, .25), (6.5, 81, .25), (6.75, 84, .25), (7.25, 81, .25), (7.5, 77, .5)]
C_ = [(0, 89, .25), (.25, 89, .25), (.75, 87, .25), (1, 85, .5), (1.5, 82, .5), (2, 85, .25), (2.25, 85, .25), (2.75, 87, .25), (3, 89, .75), (4, 90, .25), (4.25, 90, .25), (4.75, 87, .25), (5, 85, .5), (5.5, 82, .5), (6, 81, .25), (6.25, 84, .25), (6.75, 87, .25), (7, 89, .5), (7.5, 88, .5)]
PLAN = [(0, 4, A_, 0), (4, 9, A_, 0), (9, 16, C_, 0), (16, 21, C_, 2), (21, 25, A_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 8) // 2]; return r + u, [x + u for x in t]
KK = kick(44, 170, .30, 9); CL = norm(sum(np.pad(nz(.09, 1300, 36, 7000), (int(o * SR), int((.03 - o) * SR)))[:int(.115 * SR)] for o in (0, .011, .022))); SN = norm(mixdown((nz(.10, 1500, 32, 9000), 1), (tock(64, .08), .8))); TM = [kick(m, m * 1.5, .16, 16) for m in (110, 140, 180)]; HT, cr = nz(.03, 8000, 90, 15000), nz(1.2, 2500, 5, 9000)
def rip(d, up=1.0): t = tt(d); return norm(nz(d, 1200, 1.0, 9000) * (np.sin(2 * np.pi * np.cumsum(28 + 60 * up * t / d) / SR) > .2) * np.clip(t / .02, 0, 1))
squeak = lambda a, z, d: slide(a, z, d, 2)
# the doorbell of the soul
q = norm(gm(14, [(0, 82, .5, 100), (.26, 77, .8, 100)] + [(.62 + i * .14, m, .14, 92) for i, m in enumerate((77, 82, 85, 89))])) * .18; q[int(F(23) * SR):] = 0; fx += q; put(fx, F(2), rip(.30), .10); put(fx, F(8), rip(.22), .08)
put(fx, F(23), whoosh(.24), .22); put(fx, F(26), ding(94, .3), .20); put(fx, F(31), squeak(70, 78, .18), .18); put(fx, F(35), squeak(72, 81, .20), .18); thud(27, fx, .5)
signature(fx, 41, 63, 74, 81, (77, 75, 73, 70), (46, 61, 65), SN, (70, 73, 77, 82), 2)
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
# up, up, down again
UP = [0, 1, 1, 2, 1, 2, 3, 2]
for i, v in enumerate(UP): d = v - (UP[i - 1] if i else 0); (put(fx, F(81 + 4.5 * i), squeak(64 + 3 * v, 71 + 3 * v, .16) if d > 0 else squeak(74, 62, .24), .18) if d else None)
put(fx, F(118), rise(.9, 200, 3000), .10); put(fx, F(135), squeak(74, 82, .3), .16); put(fx, F(140), rise(.85), .22); [put(fx, F(141 + 2 * k), tock(60 + 2 * k, .05), .20) for k in range(6)]
put(fx, F(153), norm(mixdown((nz(.16, 900, 24, 9000), 1), (ding(96, .5), .7))), .50); put(fx, F(153), slide(74, 98, .55, 1.4), .14); put(fx, F(172), rip(.5), .20)
put(fx, F(225), whoosh(.5), .26); put(fx, F(234), kick(28, 90, .9, 4), 1.0); put(fx, F(234), nz(.5, 80, 7, 900), .5)
for f in (117, 162, 270): put(fx, F(f) - .3, whoosh(.32), .22)
put(fx, F(281), squeak(60, 79, .4), .18); put(fx, F(287), squeak(79, 60, .4), .16)
voices([(V_OFF, 2, 1.3, .95), (V_SAD, 41, F(63) - F(41), .85), (V_DANCE, 63, 1.08, .98)])
master((song * ducker(BEATS, .24, .12) + low * .74 + drum * .9), [], 1.5, (("open", 0, 23), ("tiny", 23, 41), ("sad", 41, 63), ("dance", 63, 81), ("v1", 81, 117), ("v2", 117, 162), ("v3", 162, 270), ("win", 270, 306)))
