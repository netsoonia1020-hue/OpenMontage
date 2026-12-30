"""EP20 music: a Balkan wedding on line 2. 150 BPM, D with the second one flattened. Tuba on the floor, horns on the off-beat, two trumpets that cannot agree, a clarinet under everybody's arm, and a door chime of our own."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(6, 306, 72); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(38, (62, 66, 69)), (38, (62, 66, 69)), (43, (62, 67, 70)), (38, (62, 66, 69)), (39, (63, 67, 70)), (39, (63, 67, 70)), (36, (60, 63, 67)), (38, (62, 66, 69))]
A_ = [(0, 74, .5), (.5, 75, .25), (.75, 74, .25), (1, 78, .5), (1.5, 79, .5), (2, 81, .75), (2.75, 82, .25), (3, 81, .5), (3.5, 79, .5), (4, 82, .5), (4.5, 81, .25), (4.75, 79, .25), (5, 78, .5), (5.5, 75, .5), (6, 78, .25), (6.25, 79, .25), (6.5, 78, .25), (6.75, 75, .25), (7, 74, 1)]
C_ = [(0, 86, .5), (.5, 86, .5), (1, 87, .25), (1.25, 86, .25), (1.5, 84, .5), (2, 86, .75), (2.75, 84, .25), (3, 82, .5), (3.5, 81, .5), (4, 82, .25), (4.25, 84, .25), (4.5, 82, .25), (4.75, 81, .25), (5, 79, .5), (5.5, 78, .5), (6, 79, .25), (6.25, 81, .25), (6.5, 79, .25), (6.75, 78, .25), (7, 75, .5), (7.5, 78, .5)]
PLAN = [(0, 8, A_, 0), (8, 16, C_, 0), (16, 24, A_, 0), (24, 32, C_, 0), (32, 39, C_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int(b - a) % 8]; return r + u, [x + u for x in t]
KK = kick(50, 130, .28, 12); SN = norm(mixdown((nz(.10, 1500, 32, 9000), 1), (tock(62, .08), .7))); DUM, TEK = norm(mixdown((kick(80, 60, .22, 14), 1), (nz(.03, 600, 80, 3000), .3))), norm(mixdown((nz(.05, 3000, 60, 11000), 1), (tock(84, .04), .6))); cr = nz(1.2, 2500, 5, 9000)
shove = norm(mixdown((nz(.07, 300, 40, 2000), 1), (slide(52, 36, .14, 8), .9))); chime = lambda g: [put(fx, g + i * .17, ding(m, .7), .20) for i, m in enumerate((79, 83, 86, 91))]
# the train, and one empty seat
put(fx, 0, nz(4.6, 60, .10, 420), .10); [put(fx, F(5 * i + 2), norm(mixdown((nz(.05, 200, 50, 900), 1),)), .16) for i in range(10)]; chime(.02)
put(fx, F(19), whoosh(.16), .34); put(fx, F(21), shove, .8); put(fx, F(22), ding(96, .4), .16); thud(23, fx, .5); fx += norm(gm(58, [(F(27), 45, .20, 100), (F(30), 44, .34, 100)])) * .16
signature(fx, 34, 56, 67, 72, (74, 72, 70, 69), (38, 57, 62), SN, (66, 69, 74, 78), 3)
song += norm(gm(56, [(T(t), m, d * B * .85, 118) for t, m, d in tune] + [(T(t) + .012, m - 4 if m % 12 in (2, 9) else m - 3, d * B * .8, 96) for t, m, d in tune])) * .34
song += norm(gm(71, [(T(t) - .01, m, d * B, 100) for t, m, d in tune] + [(T(t) + d * B * .5, m + 1, .05, 90) for t, m, d in tune if d >= .5])) * .14
for t, m, d in tune: put(song, T(t), saw(m - 12, d * B * .7, .08, 4200, 2.4), .10)
song += norm(gm(60, [(T(b + .5), m, .10, 112) for b in BEATS for m in at(b)[1]] + [(T(b + .5), m, .10, 104) for b in BEATS for m in [at(b)[1][0] - 12]])) * .22; song += norm(gm(21, [(T(b + o), m, .09, 96) for b in BEATS for o in (.5, .75) for m in at(b)[1]])) * .10
low += norm(gm(58, [(T(b), (at(b)[0] if b % 2 == 0 else at(b)[0] - 5 + 12 * (at(b)[0] < 40)), B * .55, 120) for b in BEATS])) * .62
for b in BEATS:
    r = at(b)[0]; put(low, T(b), np.sin(2 * np.pi * hz(r) * tt(B * .5)) * np.exp(-tt(B * .5) * 4), .34); put(drum, T(b), KK, .82)
    for k, x, g in ((0, DUM, .5), (.25, TEK, .2), (.5, TEK, .36), (.75, TEK if b % 2 else DUM, .28)): put(drum, T(b + k), x, g)
    put(drum, T(b + .5), SN, .32); (put(drum, T(b + .5), nz(.16, 5000, 18, 13000), .12) if b % 2 else None)
    if b % 8 == 7: [put(drum, T(b + k / 4), SN, .22 + .08 * k) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .28)
# hip, hip, and off
for f in range(84, 120, 12): put(fx, F(f), shove, .60)
for f in (124, 148): put(fx, F(f), shove, .6); put(fx, F(f + 6), slide(62, 86, .30, 2), .16); put(fx, F(f + 19), shove, .45)
for i in range(4): f = 168 + 24 * i; put(fx, F(f + 5), shove, .8); put(fx, F(f + 9), slide(50, 80, .42, 1.6), .18); put(fx, F(f + 9), whoosh(.7), .18); put(fx, F(f + 22), kick(30, 90, .5, 6), .85)
for f in (120, 168, 216, 264): put(fx, F(f) - .3, whoosh(.32), .20)
chime(F(276))
voices([(V_OFF, 2, 1.2, .95), (V_SAD, 34, F(56) - F(34), .85), (V_DANCE, 56, 1.06, .98)])
master((song * ducker(BEATS, .20, .10) + low * .74 + drum * .9), [], 1.45, (("open", 0, 19), ("gone", 19, 34), ("sad", 34, 56), ("dance", 56, 72), ("v1", 72, 120), ("v2", 120, 168), ("v3", 168, 264), ("win", 264, 306)))
