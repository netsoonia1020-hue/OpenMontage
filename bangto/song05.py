"""EP05 music: drill techno, 129 BPM, D phrygian. The drill plays the tune (it bends, it whines, it enjoys this). Half time gets in through the mouth: a fat bass, claps from thirty two teeth.
Somebody pulls the tooth and the music goes with it. Then it comes back a minor third up, because now it is outside."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(7, 448, 84, [(30, 0, 76)]); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
D, Eb, F4, G, A, Bb, C5, D5, Eb5, F5 = 62, 63, 65, 67, 69, 70, 72, 74, 75, 77
# "zzzt": four notes up, one long complaint
H1 = [(0, D5, .25), (.5, D5, .25), (.75, Eb5, .25), (1, D5, .5), (1.5, Bb, .5), (2, A, .25), (2.5, Bb, .25), (2.75, C5, .25), (3, D5, .9)]
H2 = [(0, F5, .25), (.5, F5, .25), (.75, Eb5, .25), (1, D5, .5), (1.5, C5, .5), (2, Bb, .25), (2.5, A, .25), (2.75, Bb, .25), (3, G, .9)]
H3 = [(0, D5, .25), (.5, D5, .25), (.75, Eb5, .25), (1, D5, .5), (1.5, Bb, .5), (2, A, .5), (2.5, F4, .5), (3, D, .9)]
M1 = [(0, D, .5), (.75, F4, .25), (1.25, G, .25), (1.5, A, .75), (2.5, Bb, .25), (2.75, A, .25), (3, G, .25), (3.5, F4, .5)]; M2 = [(0, D, .5), (.75, F4, .25), (1.25, G, .25), (1.5, A, .5), (2, C5, .5), (2.5, Bb, .25), (2.75, A, .25), (3, D5, .9)]
KEYS = [(i * .25, m, .25) for i, m in enumerate((D, F4, A, D5, F5, D5, A, F4, D, Eb, G, Bb))]                # nine teeth, one glissando
PLAN = [(0, H1, 0), (4, H2, 0), (8, H1, 0), (12, H1[:7], 0), (14, M1, 0), (18, KEYS[:8], 0), (20, M2, 0), (22, M1, 0), (30, H1, 3), (36, H1, 3), (40, H2, 3), (44, H1, 3), (48, H3, 3)]
PLAN = [(b, [q for q in n if b + q[0] < e], u) for (b, n, u), e in zip(PLAN, (4, 8, 12, 14, 18, 20, 22, 26, 34, 40, 44, 48, 52))]
drill = [(b + t, m + u, d) for b, n, u in PLAN if b < 14 or b >= 30 for t, m, d in n]; mouth = [(b + t, m, d) for b, n, u in PLAN if 14 <= b < 26 for t, m, d in n]
MOUTH, RET = range(14, 26), [*range(30, 34), *range(36, 52)]; BEATS = [*range(14), *MOUTH, *RET]; up = lambda b: 3 if b >= 30 else 0


def zzz(m, d, bend=2.0, g=1.0):
    """The drill: two square-ish waves that slide up into the note and shake."""
    t = tt(d); mm = m - bend * np.exp(-t * 38) + .10 * np.sin(2 * np.pi * 11 * t); ph = 2 * np.pi * np.cumsum(hz(mm)) / SR; y = sum(np.sin(ph * k) / k * (1 if k % 2 else .55) for k in range(1, 16)); y2 = sum(np.sin(ph * 1.007 * k + k) / k for k in range(1, 12)); return norm(np.tanh((y + .7 * y2) * 1.2)) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .012) * g


def whirr(a, b, d, g=1.0): t = tt(d); m = a + (b - a) * (t / d); ph = 2 * np.pi * np.cumsum(hz(m + .25 * np.sin(2 * np.pi * 23 * t))) / SR; return norm(np.sin(ph) + .5 * np.sin(ph * 2.01) + .35 * np.sin(ph * 3.03) + .1 * rng.standard_normal(len(t))) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .04) * g


# the surgery: a mask, a hum, a machine that is warming up
put(fx, F(2), whirr(60, 67, 1.0), .05); put(fx, F(16), whirr(66, 84, .85), .13); put(fx, F(24), whirr(84, 84.5, .38), .09); put(fx, F(29), whirr(84, 60, .35), .07)
fx += norm(gm(12, [(F(31) + t, m, d, 88) for t, m, d in ((0, D5, .3), (.34, D5, .15), (.46, Eb5, .3), (.74, D5, .2), (.95, A, .4))] + [(F(31), 50, 1.3, 58), (F(31), 57, 1.3, 58)])) * .20 * np.where(tl < F(51), 1, 0)
put(fx, F(51), kick(), .5); L = F(84) - F(63)
for i in range(16): put(fx, F(63) + L * i / 16, nz(.09, 1300, 9, 8000), .04 + .022 * i)
put(fx, F(63), whirr(62, 86, L), .20); put(fx, F(63), rise(L), .22); [put(fx, F(63) + i * L / 6, kick(48, 100, .25, 12), .25 + .09 * i) for i in range(6)]
# he put his hand up. Listen how much that helped
put(fx, R(30, 0), whirr(72, 72.5, F(1) * 17), .05); put(fx, R(30, 4), slide(64, 81, .22, 4), .26); put(fx, R(30, 6), ding(86, .4), .16)
put(fx, R(30, 25), tock(62, .06), .24); put(fx, R(30, 27), tock(66, .06), .24); put(fx, R(30, 36), whirr(70, 88, .72), .26); put(fx, R(30, 47), boing(26, .7), .26)
for i in range(4): put(fx, R(30, 50 + 6 * i), tock(80 - 5 * (i % 2), .05), .18)
put(fx, R(30, 65), slide(74, 60, .55, 3), .10)
# the drill has the tune
for t, m, d in drill: put(song, T(t), zzz(m, d * B * .95), .36); put(song, T(t), saw(m - 12, d * B * .85, .14, 5000, 3), .20); put(song, T(t), ding(m + 12, .25), .08)
# in there it's the bass that sings; the teeth are a xylophone, obviously
for t, m, d in mouth: put(song, T(t), saw(m - 12, d * B * .95, .18, 3200, 1.2, 4), .42); put(song, T(t), ding(m + 24, .35), .17); put(song, T(t), pulse(m, d * B * .8, .25, 0, 5), .10)
song += play(13, [(t, m, d) for t, m, d in mouth], 24, 110, .8) * .22
for b in BEATS:
    if b in MOUTH:
        for q, o in ((0, 0), (.75, 0), (1.5, 0) if b % 2 == 0 else (.5, 12)): put(low, T(b + q), slide(31 + (0 if b % 4 < 2 else -2) + o + 7, 31 + (0 if b % 4 < 2 else -2) + o, .32, 4), .55)
    else:
        for q in range(4): put(low, T(b + q / 4), saw(26 + up(b) + (1 if b % 8 == 7 else 0) + (12 if q == 2 else 0), B / 4 * .85, .08, 700 + 500 * (b % 4), 6, 2, .005), .16 if q == 0 else .34)      # the rumble lives between the kicks
    if b % 2: put(song, T(b + .5), pulse(62 + up(b), .10, .25, 0, 12), .12); put(song, T(b + .5), pulse(65 + up(b), .10, .25, 0, 12), .10); put(song, T(b + .5), pulse(69 + up(b), .10, .25, 0, 12), .10)
K_, clap, hat, oh, cr = np.tanh(kick(47, 190, .34, 9) * 1.9), norm(sum(np.pad(nz(.14, 800, 9, 5200), (o, 1600 - o)) for o in (0, 480, 1000, 1500))), nz(.03, 6500, 7, 14000), nz(.12, 5000, 5, 12000), nz(1.3, 2500, 6, 9000)
for b in BEATS:
    if b in MOUTH and b < 22: (put(drum, T(b), K_, .95) if b % 2 == 0 else (put(drum, T(b), clap, .62), put(drum, T(b), nz(.18, 180, 7, 2400), .4))); [put(drum, T(b + q / 4), hat, .10 if q % 2 else .06) for q in range(4)]; put(drum, T(b + .75), tock(74 + 3 * (b % 2)), .16)
    else: put(drum, T(b), K_, 1.0); put(drum, T(b + .5), oh, .26); [put(drum, T(b + q / 4), hat, .07) for q in (1, 3)]; (put(drum, T(b), clap, .40) if b % 2 else None)
for z in (4, 8, 14, 22, 30, 36, 44): [put(drum, T(z - 1 + q / 4), nz(.10, 900, 8, 6000), .10 + .07 * q) for q in range(4)] if z not in (30, 36) else None
for z, g in ((0, .3), (8, .16), (14, .28), (22, .16), (30, .32), (36, .32), (44, .2), (48, .28)): put(drum, T(z), cr, g)
put(fx, F(168), rise(F(14)), .30); put(fx, F(181), boing(30, .7), .4)
# caught
put(fx, F(268), whoosh(.45), .35); put(fx, F(273), ding(86, .5), .25); [put(fx, F(280 + 2 * i), tock(62 + i), .28) for i in range(3)]; put(fx, F(287), slide(50, 74, .45, 0) * .8, .34); put(fx, F(294), kick(55, 260, .35, 9), .9); put(fx, F(294), slide(74, 50, .3, 5), .3)
put(fx, F(323), ding(79, .6), .28); put(fx, F(324.5), ding(83, .8), .28); put(fx, F(329), whirr(70, 86, .45), .24); put(fx, F(334), boing(33, .3), .4)
for b in range(38, 50): put(fx, T(b), boing(27 + 3 * (b % 2), .28), .28); put(fx, T(b), nz(.09, 180, 7, 800), .24)
put(fx, F(392), whoosh(.6), .28); put(fx, F(420), whoosh(.4), .3)
voices([(V_OFF, 1, 1.6, .95), (V_SAD, 30.5, F(51) - F(30.5), .85), (V_DANCE, 51, .95, .98)])
duck = ducker([b for b in BEATS if b not in MOUTH or b % 2 == 0], .50, .17); master((filt(song, 110) * duck * .95 + low * duck * .85 + drum * .88), [(266, 294), (322, 336)], 1.3, (("chair", 0, 29), ("sad", 31, 50), ("dance", 51, 62), ("build", 63, 84), ("1", 84, 182), ("mouth", 182, 266), ("caught", 271, 293), ("pulled", 294, 322), ("oh", 326, 335), ("street", 336, 420), ("end", 420, 448)))
