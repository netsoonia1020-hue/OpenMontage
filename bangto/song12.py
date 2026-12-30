"""EP12 music: phonk. 129 BPM, F sharp minor going on worse. A cowbell with bad news, an 808 with a hole in the cone, and a chain-lift that clicks all the way to the top."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(7, 532, 136); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
RT = [30, 30, 30, 30, 26, 26, 28, 28]
A_ = [(0, 78, .5), (.75, 78, .25), (1, 81, .5), (1.5, 78, .5), (2.25, 76, .25), (2.5, 73, .5), (3, 76, .5), (3.5, 78, .5), (4, 78, .5), (4.75, 78, .25), (5, 81, .5), (5.5, 85, .5), (6.25, 83, .25), (6.5, 81, .5), (7, 80, .5), (7.5, 76, .5), (8, 78, .5), (8.75, 78, .25), (9, 81, .5), (9.5, 78, .5), (10.25, 76, .25), (10.5, 73, .5), (11, 76, .5), (11.5, 78, .5), (12, 74, .5), (12.5, 78, .5), (13, 81, .5), (13.5, 85, .5), (14, 83, .5), (14.5, 80, .5), (15, 76, .5), (15.5, 77, .5)]
B_ = [(0, 90, .25), (.25, 90, .25), (.75, 88, .25), (1, 85, .5), (1.5, 88, .5), (2, 90, .5), (2.75, 85, .25), (3, 81, .5), (3.5, 83, .5), (4, 85, .25), (4.25, 85, .25), (4.75, 83, .25), (5, 81, .5), (5.5, 83, .5), (6, 85, .5), (6.5, 78, 1), (8, 90, .25), (8.25, 90, .25), (8.75, 88, .25), (9, 85, .5), (9.5, 93, .5), (10, 92, .5), (10.75, 90, .25), (11, 88, .5), (11.5, 85, .5)]
PLAN = [(0, 16, A_, 0), (16, 28, B_, 0), (34, 44, B_, 1), (44, 51, A_, 1)]; tune, BEATS = grid(PLAN); LIFT = list(range(28, 34))
def cow(m, d):
    """Two bad squares a fifth apart, which is all a cowbell ever was."""
    t = tt(max(d, .12) + .08); f = hz(m); sq = lambda g: sum(np.sin(2 * np.pi * g * k * t) / k for k in (1, 3, 5, 7) if g * k < 15000); return np.tanh(1.6 * (sq(f) + .8 * sq(f * 1.4983)) * np.exp(-t * 11)) * np.minimum(1, t / .001) * np.clip((t[-1] - t) / .02, 0, 1)
def sub(r, d): t = tt(d); return np.tanh(3.4 * np.sin(2 * np.pi * np.cumsum(hz(r) * (1 + 1.8 * np.exp(-t * 32))) / SR) * np.exp(-t * 1.6)) * np.clip((d - t) / .03, 0, 1)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; return RT[int((b - a) % 16) // 2] + u
KK = np.tanh(kick(48, 160, .24, 13) * 2.4); SN = norm(mixdown((nz(.20, 1300, 16, 9000), 1), (tock(52, .10), .7))); HT, OH, cr = nz(.035, 8000, 80, 14000), nz(.14, 6500, 16, 13000), nz(1.4, 2500, 5, 9000); click = norm(mixdown((nz(.03, 2500, 60, 9000), 1), (tock(84, .03), .6)))
# before: thirty per cent up
q = norm(gm(80, [(i * .115, m, .10, 96) for i, m in enumerate((66, 69, 73, 78, 69, 73, 78, 81, 73, 78, 81, 85, 78, 81, 85, 90))])) * .13; q[int(F(27) * SR):] = 0; fx += q; put(fx, F(27), ding(90, .4), .26); put(fx, F(29), ding(95, .5), .22); [put(fx, F(31 + 3 * i), tock(78, .05), .12) for i in range(3)]
put(fx, F(41), nz(.05, 900, 20), .22); thud(44, fx, .9); put(fx, F(45), slide(80, 32, .85, .4), .26); put(fx, F(57), kick(30, 110, .7, 5), 1.0); put(fx, F(57), nz(.5, 80, 8, 2500), .26); [put(fx, F(62 + 3 * i), tock(66 - i, .05), .12) for i in range(3)]; put(fx, F(73), tock(58, .06), .13); put(fx, F(79), tock(55, .06), .13); put(fx, F(85), slide(73, 61, .5, 3), .10)
signature(fx, 91, 114, 123, 136, (76, 73, 71, 69), (42, 61, 64), SN, (66, 69, 73, 76, 78, 81, 85, 88))
for t, m, d in tune: put(song, T(t), cow(m - 12, d * B), .36); (put(song, T(t), cow(m, d * B * .6), .10) if t >= 16 else None)
song += play(38, [(b + o, at(b) + 24, .22) for b in BEATS for o in (0, .75)], 0, 88, .8) * .10
for b in BEATS:
    r = at(b); n = b % 4
    for o, d in ({0: ((0, .75), (.75, .25)), 1: ((.5, .5),), 2: ((0, .5), (.5, .45)), 3: ((.25, .7),)}[n]): put(low, T(b + o), sub(r + 12 * (n == 2 and o > 0), d * B), .72)
    put(drum, T(b), KK, .85 if n in (0, 2) else .55); (put(drum, T(b), SN, .50) if n % 2 else None); (put(drum, T(b + .75), KK, .55) if n == 1 else None)
    [put(drum, T(b + k / 4), HT, (.10, .07, .13, .07)[k]) for k in range(4)]; put(drum, T(b + .5), OH, .13)
    if b % 4 == 3: [put(drum, T(b + .5 + k / 12), HT, .12 + .01 * k) for k in range(6)]
    if b % 8 == 7: [put(drum, T(b + .5 + k / 8), SN, .18 + .05 * k) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .30)
# the water going in, the floor going out
for i in range(9): put(fx, F(140 + 5.5 * i), slide(82 + i % 3, 74, .06, 8), .07)
for f in (248, 276, 304): put(fx, F(f), slide(56, 26, .42, .8), .24); put(fx, F(f + 6), kick(32, 120, .5, 6), .9); put(fx, F(f + 6), nz(.35, 90, 9, 3000), .24)
# up. click click click
for i in range(42): put(fx, F(332 + i), click, .20 + .003 * i)
for b in LIFT: put(drum, T(b), KK, .5); put(low, T(b), sub(30 + (b - 28), B * .8), .34); put(drum, T(b + .5), OH, .10); [put(song, T(b + k / 2), cow(66 + 2 * (b - 28) + k, .2), .24) for k in range(2)]
put(fx, F(332), rise(F(374) - F(332), 200, 6000), .30); put(fx, F(374), kick(30, 130, .9, 4), .8); put(fx, F(375), whoosh(1.1), .34); put(fx, F(404), whoosh(.6), .22); put(fx, F(422), whoosh(.6), .20); put(fx, F(376), slide(90, 60, .9, .6), .07)
for f in (248, 332, 444): put(fx, F(f) - .3, whoosh(.32), .24)
# sold
thud(496, fx, .4); fx += norm(gm(80, [(F(502) + .06 * i, m, .07, 100) for i, m in enumerate((66, 69, 73, 78, 81, 85, 90, 93, 97))])) * .15; put(fx, F(511), ding(97, .7), .22); put(fx, F(518), tock(58, .06), .13)
voices([(V_OFF, 1, 1.8, .95), (V_SAD, 91, F(114) - F(91), .85), (V_DANCE, 114, 1.05, .98)])
master((filt(song, 160) * ducker(BEATS, .25, .10) * .95 + low * .74 + drum * .9), [], 1.0, (("open", 0, 27), ("fall", 41, 71), ("silent", 71, 84), ("sad", 91, 114), ("dance", 114, 122), ("build", 123, 136), ("v1", 136, 248), ("v2", 248, 332), ("lift", 332, 374), ("v3", 374, 444), ("win", 444, 496), ("home", 496, 530)))
