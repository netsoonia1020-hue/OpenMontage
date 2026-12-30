"""EP15 music: jajinmori, with the neighbours complaining. 112 BPM, twelve to the bar, G minor pentatonic. Janggu left and right, a kkwaenggwari that has never been quiet, one jing, a taepyeongso on the tune, and a kick drum for the young people."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(8, 312, 80); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]; t3 = 1 / 3
RT = [31, 31, 36, 34, 31, 29, 34, 31]
A_ = [(0, 74, 1), (1, 77, 2 * t3), (1 + 2 * t3, 79, t3), (2, 82, 1), (3, 79, 2 * t3), (3 + 2 * t3, 77, t3), (4, 74, 2 * t3), (4 + 2 * t3, 72, t3), (5, 74, 2 * t3), (5 + 2 * t3, 77, t3), (6, 72, t3), (6 + t3, 70, t3), (6 + 2 * t3, 72, t3), (7, 67, 1)]
C_ = [(0, 86, 2 * t3), (2 * t3, 84, t3), (1, 86, 2 * t3), (1 + 2 * t3, 89, t3), (2, 91, 1), (3, 89, t3), (3 + t3, 86, t3), (3 + 2 * t3, 84, t3), (4, 86, 2 * t3), (4 + 2 * t3, 84, t3), (5, 82, 2 * t3), (5 + 2 * t3, 79, t3), (6, 82, t3), (6 + t3, 84, t3), (6 + 2 * t3, 86, t3), (7, 91, 1)]
PLAN = [(0, 6, A_, 0), (6, 12, C_, -12), (12, 20, C_, 0), (20, 29, C_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; return RT[int(b - a) % 8] + (u if u > 0 else 0)
def pipe(m, d):
    """Taepyeongso: a reed, a bell and no volume control. It leans into every note from below."""
    t = tt(d * .97); f = hz(m) * 2 ** ((-1.1 * np.exp(-t * 26) + .28 * np.sin(2 * np.pi * 6.2 * t) * np.clip((t - .10) * 6, 0, 1)) / 12); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(g * np.sin(k * ph) for k, g in ((1, .7), (2, 1), (3, .8), (4, .55), (5, .4), (6, .25), (7, .16))); return np.tanh(1.3 * x) * np.minimum(1, t / .012) * np.clip((d * .97 - t) / .03, 0, 1)
def brassy(fs, d, dec): t = tt(d); return norm(sum(g * np.sin(2 * np.pi * f * t + i) * np.exp(-t * dec * (1 + .35 * i)) for i, (f, g) in enumerate(fs)) * np.minimum(1, t / .001))
KG = brassy([(1020, 1), (1555, .9), (2310, .8), (3120, .7), (4420, .5), (5860, .35)], .22, 15); KM = KG[:int(.05 * SR)] * np.linspace(1, 0, int(.05 * SR)); JG = brassy([(98, 1), (147, .5), (201, .6), (262, .35), (355, .25)], 2.4, 1.4)
KUNG = kick(62, 120, .30, 9); DEOK = norm(mixdown((tock(76, .06), 1), (nz(.05, 2600, 60, 9000), .6))); KK = kick(48, 150, .20, 14); cr = nz(1.4, 2500, 5, 9000)
# before: the door, and then the questions
q = norm(gm(107, [(i * .14, m, .5, 100) for i, m in enumerate((67, 70, 72, 74, 77, 79, 82, 86))])) * .17; q[int(F(20) * SR):] = 0; fx += q
for f, m in ((21, 52), (25, 50), (29, 45)): put(fx, F(f), kick(38, 110, .4, 7), .75); fx += norm(gm(107, [(F(f), m, .6, 118), (F(f), m + 6, .6, 110)])) * .20
put(fx, F(33), KM, .16); put(fx, F(35), KM, .16)
signature(fx, 38, 61, 72, 80, (74, 72, 70, 67), (43, 58, 62), DEOK, (67, 70, 72, 74, 77, 79), 9); put(fx, F(76), JG[:int(.3 * SR)], .2)
for t, m, d in tune: put(song, T(t), pipe(m, d * B), .27); put(song, T(t), saw(m - 12, d * B * .85, .08, 3000, 1.5), .13)
song += norm(gm(107, [(T(b + k * t3), at(b) + (24, 31, 36)[k] + 12 * (b % 2), .30, 104 - 14 * (k > 0)) for b in BEATS for k in range(3)])) * .24
for b in BEATS:
    r = at(b); n = b % 4; t = tt(B * .60); put(low, T(b), np.tanh(2.4 * np.sin(2 * np.pi * np.cumsum(hz(r) * (1 + 1.2 * np.exp(-t * 36))) / SR) * np.exp(-t * 2)) * np.clip((B * .6 - t) / .03, 0, 1), .66); put(low, T(b + 2 * t3), saw(r + 12, B * .28, .05, 1200, 3), .34); put(drum, T(b), KK, .80)
    for k, w in {0: ((0, "kd"), (2, "d")), 1: ((0, "k"), (2, "d")), 2: ((0, "k"), (1, "d"), (2, "k")), 3: ((0, "d"), (1, "d"), (2, "d"))}[n]:
        if "k" in w: put(drum, T(b + k * t3), KUNG, .50)
        if "d" in w: put(drum, T(b + k * t3), DEOK, .36)
    for k, g in {0: ((0, .30), (2, .16)), 1: ((0, .22), (1, .10), (2, .20)), 2: ((0, .28), (2, .16)), 3: ((0, .20), (1, .20), (2, .24))}[n]: put(drum, T(b + k * t3), KG if k != 1 else KM, g * .72)
    if n == 0: put(fx, T(b), JG, .26)
for a, *_ in PLAN: put(drum, T(a), cr, .26)
# four sticks, three times
for i in range(3): put(fx, F(128 + 16 * i), whoosh(.30), .20); [put(fx, F(136 + 16 * i) + .022 * k * (1 + k % 2), tock(64 + 3 * k, .10), .34) for k in range(4)]; put(fx, F(137 + 16 * i), ding(79 + 5 * i, .4), .16)
for f in (208, 240): put(fx, F(f) - .4, rise(.4), .22)
for i in range(4): put(fx, F(242 + 8 * i), whoosh(.42), .13)
for f in (104, 176, 272): put(fx, F(f) - .3, whoosh(.32), .24)
put(fx, F(284), ding(91, .7), .20)
voices([(V_OFF, 1, 1.35, .95), (V_SAD, 38, F(61) - F(38), .85), (V_DANCE, 61, 1.2, .98)])
master((song * ducker(BEATS, .25, .10) + low * .74 + drum * .9), [], 1.25, (("open", 0, 20), ("ask", 20, 38), ("sad", 38, 61), ("dance", 61, 80), ("v1", 80, 128), ("v2", 128, 176), ("v3", 176, 272), ("win", 272, 312)))
