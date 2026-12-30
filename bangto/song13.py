"""EP13 music: dembow. 100 BPM, A minor with a sweet tooth. The kick that never moves, the snare that always does, a marimba having seconds, and a bass that sits down on every three."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(9, 315, 81); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(45, (60, 64, 69)), (41, (60, 65, 69)), (36, (60, 64, 67)), (43, (59, 62, 67))]
A_ = [(0, 81, .5), (.5, 81, .25), (.75, 84, .5), (1.25, 83, .25), (1.5, 81, .5), (2, 77, .5), (2.5, 77, .25), (2.75, 81, .5), (3.25, 79, .25), (3.5, 77, .5), (4, 79, .5), (4.5, 79, .25), (4.75, 84, .5), (5.25, 83, .25), (5.5, 79, .5), (6, 83, .5), (6.5, 86, .5), (7, 83, .25), (7.25, 81, .25), (7.5, 79, .5)]
C_ = [(0, 88, .5), (.5, 88, .25), (.75, 86, .5), (1.25, 84, .25), (1.5, 81, .5), (2, 84, .5), (2.5, 84, .25), (2.75, 86, .5), (3.25, 88, .25), (3.5, 89, .5), (4, 91, .5), (4.5, 88, .25), (4.75, 84, .5), (5.25, 88, .25), (5.5, 91, .5), (6, 86, .75), (6.75, 83, .25), (7, 86, .5), (7.5, 87, .5)]
PLAN = [(0, 6, A_, 0), (6, 12, C_, 0), (12, 22, C_, 2), (20, 26, A_, 2)]; PLAN[2] = (12, 20, C_, 2); tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) % 8) // 2]; return r + u, [x + u for x in t]
def tub(r, d): t = tt(d); return np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(hz(r) * (1 + .9 * np.exp(-t * 40))) / SR) * np.exp(-t * 2.2)) * np.clip((d - t) / .03, 0, 1)
KK = kick(50, 150, .22, 13); SN = norm(mixdown((nz(.14, 1500, 24, 9000), 1), (tock(62, .07), .8))); RIM = tock(79, .03); HT, cr = nz(.04, 7500, 70, 14000), nz(1.3, 2500, 5, 9000); boing = lambda a, b, d=.28: slide(a, b, d, 6) * np.exp(-tt(d) * 5)
# before: a speech, and a doorbell
q = norm(gm(12, [(i * .3, m, .25, 92) for i, m in enumerate((69, 72, 76, 81, 76, 84))])) * .15; q[int(F(27) * SR):] = 0; fx += q; [put(fx, F(5 * i), tock(70, .05), .12) for i in range(5)]
put(fx, F(27), ding(88, .5), .34); put(fx, F(30), ding(84, .8), .34); put(fx, F(29), nz(.10, 500, 20, 3000), .20); thud(34, fx, .7); [put(fx, F(35 + 3 * i), boing(50, 62, .16), .12) for i in range(3)]
signature(fx, 43, 66, 76, 81, (76, 74, 72, 69), (45, 60, 64), SN, (69, 72, 76, 81), 2)
song += norm(gm(12, [(T(t), m - 12, d * B, 104) for t, m, d in tune] + [(T(t), m, d * B, 70) for t, m, d in tune])) * .34
for t, m, d in tune: put(song, T(t), saw(m - 12, d * B * .85, .08, 3800, 1.2), .15)
song += play(27, [(b + o, m, .16) for b in BEATS for o in (.5, .75) for m in at(b)[1]], 0, 84, .8) * .13; song += norm(gm(61, [(T(b), m, .22, 100) for b in BEATS if b % 4 == 3 for m in at(b)[1]])) * .15
for b in BEATS:
    r = at(b)[0]; put(low, T(b), tub(r - 12, B * .62), .70); put(low, T(b + .75), tub(r - 12 + (7 if b % 2 else 0), B * .24), .56); put(drum, T(b), KK, .85)
    put(drum, T(b + .375 * 0 + (.75 if b % 2 == 0 else .5)), SN, .46); (put(drum, T(b + .25), SN, .26) if b % 2 else None); [put(drum, T(b + k / 4), HT, (.08, .13, .09, .13)[k]) for k in range(4)]; put(drum, T(b + .25 * (b % 3)), RIM, .16)
    if b % 8 == 7 or b in (5, 11): [put(drum, T(b + .5 + k / 8), SN, .16 + .05 * k) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .28)
# chewing, growing, stacking
for i in range(6): put(fx, F(84 + 9 * i // 2), nz(.05, 1800, 60, 7000), .13)
for f in (153, 171): put(fx, F(f), slide(48, 72, .34, 4), .22); put(fx, F(f), kick(34, 110, .4, 7), .7)
for f, m in ((193, 60), (198, 62), (202, 64), (207, 65), (211, 67), (216, 69), (225, 72), (234, 76)): put(fx, F(f), kick(38, 100, .3, 9), .6); put(fx, F(f), boing(m - 12, m, .3), .20)
put(fx, F(249), whoosh(.6), .22)
for f in (135, 189, 279): put(fx, F(f) - .3, whoosh(.32), .24)
put(fx, F(285), ding(93, .7), .20)
voices([(V_OFF, 1, 1.75, .95), (V_SAD, 43, F(66) - F(43), .85), (V_DANCE, 66, 1.05, .98)])
master((song * ducker(BEATS, .3, .12) + low * .74 + drum * .9), [], 1.15, (("open", 0, 27), ("door", 27, 43), ("sad", 43, 66), ("dance", 66, 81), ("v1", 81, 135), ("v2", 135, 189), ("v3", 189, 279), ("win", 279, 315)))
