"""EP14 music: surf rock. 180 BPM, E with the wrong second. One wet guitar that never lets go of a note, a bass on the run, a snare that comes in twos, and the phone, in the same key."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(5, 315, 75); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(40, (64, 68, 71)), (40, (64, 68, 71)), (41, (65, 69, 72)), (40, (64, 68, 71)), (45, (64, 69, 72)), (43, (62, 67, 71)), (41, (65, 69, 72)), (40, (64, 68, 71))]
A_ = [(0, 64, 1), (1, 65, .5), (1.5, 68, 1), (2.5, 69, .5), (3, 71, 1), (4, 72, .5), (4.5, 71, .5), (5, 69, .5), (5.5, 68, .5), (6, 65, .5), (6.5, 68, .5), (7, 64, 1), (8, 76, 1), (9, 77, .5), (9.5, 76, .5), (10, 74, .5), (10.5, 72, .5), (11, 71, 1), (12, 72, .5), (12.5, 71, .5), (13, 69, .5), (13.5, 68, .5), (14, 71, 1), (15, 76, 1)]
C_ = [(0, 76, 1.5), (1.5, 77, .5), (2, 80, 1), (3, 81, 1), (4, 83, 1.5), (5.5, 81, .5), (6, 80, .5), (6.5, 77, .5), (7, 76, 1), (8, 81, 1), (9, 84, .5), (9.5, 83, .5), (10, 81, 1), (11, 79, 1), (12, 77, .5), (12.5, 81, .5), (13, 80, .5), (13.5, 77, .5), (14, 76, 2)]
PLAN = [(0, 10, A_, 0), (10, 20, C_, -12), (20, 31, C_, 0), (31, 40, C_, 2), (40, 48, A_, 14)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; u = u if abs(u) < 5 else (2 if u > 5 else 0); r, t = CH[int((b - a) % 16) // 2]; return r + u, [x + u for x in t]
def wet(x, k=.33):
    """A spring in a box, kicked now and then."""
    y = x.copy(); d = .037
    for i in range(1, 9): n = int(d * i * (1 + .07 * (i % 3)) * SR); y[n:] += x[:-n] * k * .72 ** i * (-1) ** i
    return filt(y, 170, 6200)
KK = kick(54, 150, .16, 18); SN = norm(mixdown((nz(.13, 1300, 24, 9500), 1), (tock(57, .08), .7))); HT, cr = nz(.05, 7200, 46, 14000), nz(1.3, 2400, 5, 9000); TOM = [kick(m, m * 1.7, .22, 12) for m in (70, 90, 115)]
def ringing(f, n=2):                                                     # the phone
    for i in range(n * 6): put(fx, F(f) + i * .055 + (i // 6) * .14, ding(88 if i % 2 else 92, .07), .20)
# before
q = norm(gm(24, [(i * .12, m, .5, 88) for i, m in enumerate((52, 59, 64, 68, 71, 76, 80, 83))])) * .15; q[int(F(22) * SR):] = 0; fx += q; put(fx, F(0), nz(1.4, 300, 2.2, 2600), .10)
put(fx, F(22), nz(.20, 300, 14, 3000), .26); put(fx, F(22), kick(40, 100, .4, 7), .6); ringing(23); ringing(31, 1); thud(33, fx, .7)
signature(fx, 37, 60, 70, 75, (76, 77, 80, 71), (40, 56, 64), SN, (64, 65, 68, 71, 76), 5)
pk = []
for t, m, d in tune:                                                     # tremolo picking: four to the beat, and it hurts
    for i in range(max(1, round(d * 4))): pk.append((T(t + i / 4), m, B * .26, 112 if i % 4 == 0 else 88 + 8 * (i % 2 == 0)))
g1 = norm(gm(27, pk)) + .5 * norm(gm(28, pk)); song += norm(wet(g1)) * .46
song += wet(norm(gm(26, [(T(b + .5), m, .10, 96) for b in BEATS for m in at(b)[1]]))) * .16; song += norm(gm(18, [(T(b), m + 12, B * 1.9, 70) for b in BEATS if b % 2 == 0 and b >= 20 for m in at(b)[1]])) * .13
for b in BEATS:
    r, tri = at(b); w = (0, 7, 12, 7) if b % 4 < 3 else (0, 4, 7, 12); [put(low, T(b + k / 2), np.tanh(1.8 * saw(r + w[(2 * (b % 2) + k) % 4], B * .46, .05, 900, 1.5)), .50) for k in (0, 1)]
    put(drum, T(b), KK, .80 if b % 2 == 0 else .42); [put(drum, T(b + k / 2), HT, (.15, .10)[k]) for k in (0, 1)]
    if b % 2: put(drum, T(b), SN, .50); (put(drum, T(b + .5), SN, .40) if b % 4 == 1 else None)
    if b in (9, 19, 30, 39): [put(drum, T(b + k / 4), TOM[2 - k % 3], .5) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .30)
ringing(100, 1); ringing(127, 1)
# in we go
put(fx, F(125), nz(.5, 200, 7, 2400), .34); put(fx, F(125), slide(74, 40, .4, 3), .16); [put(fx, F(130 + 4 * i), slide(62 + 5 * (i % 3), 80 + 5 * (i % 3), .09, 8), .10) for i in range(11)]; thud(150, fx, .7)
put(fx, F(205), nz(.45, 400, 8, 5000), .30); put(fx, F(230), nz(.6, 300, 6, 6000), .36); put(fx, F(230), slide(52, 88, .7, 1.6), .14); put(fx, F(256), nz(.6, 200, 7, 4000), .34); put(fx, F(256), kick(34, 110, .5, 6), .8)
for f in (100, 175, 275): put(fx, F(f) - .3, whoosh(.32), .24)
put(fx, F(284), ding(92, .7), .20)
voices([(V_OFF, 1, 1.4, .95), (V_SAD, 37, F(60) - F(37), .85), (V_DANCE, 60, 1.05, .98)])
master((song * ducker(BEATS, .16, .08) + low * .60 + drum * .85), [], 1.75, (("open", 0, 22), ("ring", 22, 37), ("sad", 37, 60), ("dance", 60, 75), ("v1", 75, 125), ("v2", 125, 175), ("v3", 175, 275), ("win", 275, 315)))
