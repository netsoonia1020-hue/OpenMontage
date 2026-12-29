"""EP04 music: euro disco, 180 BPM, F sharp minor, the chords everybody's older sister danced to (VI VII v i). An alarm clock plays the riff; then a machine does.
Seven o' five: it stops. Snooze. Up a tone. Outside: up again, and the brass is running too."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(5, 480, 80, [(30, 0, 76), (264, 0, 9)]); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]; globals().update(gm=band.gm)
Fs, Gs, A4, B4, Cs, D5, E5, F5, G5, A5, B5 = 66, 68, 69, 71, 73, 74, 76, 78, 80, 81, 83
# the riff: gallop, gallop, leap
R1 = [(0, F5, .5), (.75, F5, .25), (1, F5, .5), (1.5, E5, .5), (2, Cs, .5), (2.75, E5, .25), (3, F5, 1), (4, E5, .5), (4.75, E5, .25), (5, E5, .5), (5.5, Cs, .5), (6, B4, .5), (6.75, Cs, .25), (7, E5, 1)]
R2 = [(0, Cs, .5), (.75, Cs, .25), (1, Cs, .5), (1.5, B4, .5), (2, A4, .5), (2.75, B4, .25), (3, Cs, 1), (4, A4, .5), (4.5, B4, .5), (5, Cs, .5), (5.5, E5, .5), (6, F5, 1), (7, Cs, .25), (7.25, E5, .25), (7.5, F5, .25), (7.75, G5, .25)]
V1 = [(0, A5, 1.5), (1.5, G5, .5), (2, F5, 1), (3, E5, 1), (4, G5, 1.5), (5.5, F5, .5), (6, E5, 1), (7, Cs, 1)]; V2 = [(0, F5, 1.5), (1.5, E5, .5), (2, Cs, 1), (3, B4, .5), (3.5, Cs, .5), (4, E5, .5), (4.5, F5, .5), (5, G5, .5), (5.5, A5, .5), (6, G5, .5), (6.5, F5, .5), (7, E5, .5), (7.5, F5, .5)]
C1, C2 = ("D", "D", "D", "D", "E", "E", "E", "E"), ("Cm", "Cm", "Cm", "Cm", "Fm", "Fm", "Fm", "Fm"); ROOT = dict(D=38, E=40, Cm=37, Fm=42); TRI = dict(D=(62, 66, 69), E=(64, 68, 71), Cm=(61, 64, 68), Fm=(61, 66, 69))
PLAN = [(0, R1, C1, 0), (8, R2, C2, 0), (16, V1, C1, 0), (24, V2, C2, 0), (38, R1[:9], C1, 2), (44, R1, C1, 4), (52, R2, C2, 4), (60, V1, C1, 4), (68, R2, C2, 4), (76, [q for q in R1 if q[0] < 4], C1, 4)]
BEATS = [*range(32), *range(38, 80)]; full = [(b + t, m + u, d) for b, n, _, u in PLAN for t, m, d in n]
def at(b): b0, _, c, u = [p for p in PLAN if p[0] <= b][-1]; return c[int(b - b0) % 8], u
# the alarm: two bells, and then the same thing with a tune
def ring(a, b, g):
    for i, t in enumerate(np.arange(F(a), F(b), .055)): put(fx, t, ding(88 + 3 * (i % 2), .10), g)
ring(0, 22, .13); put(fx, F(22), kick(), .7); put(fx, F(22), nz(.05, 800, 8), .4); put(fx, F(22), ding(76, .5), .3)
fx += norm(gm(10, [(F(30) + t, m, d, 92) for t, m, d in ((0, F5, .3), (.33, F5, .15), (.45, F5, .25), (.68, E5, .25), (.9, Cs, .4))] + [(F(30), 54, 1.4, 60), (F(30), 61, 1.4, 60)])) * .22 * np.where(tl < F(51), 1, 0)
put(fx, F(51), kick(), .5); L = F(80) - F(60)
for i in range(16): put(fx, F(60) + L * i / 16, nz(.10, 1100, 8, 7000), .05 + .020 * i); put(fx, F(60) + L * i / 16, pulse(54 + i, .10, .25, 0, 9), .06 + .012 * i)
put(fx, F(60), rise(L), .28); ring(66, 80, .10)
# Sunday. No it is not. Four seconds in which nobody says anything
fx += norm(gm(10, [(R(30, 1) + t, m, d, 70) for t, m, d in ((0, A5, .5), (.33, F5, .5), (.66, Cs + 12, .7), (1.0, B5, .3))])) * .16
put(fx, R(30, 27), whoosh(.35), .40); put(fx, R(30, 29), nz(.09, 700, 7, 5000), .30); put(fx, R(30, 36), boing(26, .7), .30)
for i in range(6): put(fx, R(30, 41 + 5 * i), tock(80 - 5 * (i % 2), .05), .20)
put(fx, R(30, 63), tock(66, .04), .14); put(fx, R(30, 68), slide(74, 62, .5, 3), .10); put(fx, R(264, 1), tock(74, .05), .2)
# the machine
for t, m, d in full:
    x = saw(m, d * B * .92, .16, 8000, 1.5); put(song, T(t), x, .40); put(song, T(t), saw(m + 12, d * B * .8, .10, 9000, 3), .10); put(song, T(t), pulse(m, d * B * .9, .5, 0, 3), .14)
song += play(62, [q for q in full if q[0] >= 16], 0, 112, .8) * .18 + play(80, [q for q in full if q[0] >= 38], 12, 96, .8) * .10
stab = [(b + o, m + 12 + at(b)[1], d) for b in BEATS for o, d in (((.5, .3),) if b % 4 != 3 else ((.25, .2), (.5, .2), (.75, .2))) for m in TRI[at(b)[0]]]; song += play(62, stab, 0, 104, .9) * .20 + play(48, [(b, m + 12 + at(b)[1], 2) for b in BEATS if b % 2 == 0 and b != 36 for m in TRI[at(b)[0]]], 0, 84, 1) * .16
arp = [(b + q / 4, TRI[at(b)[0]][(q + b) % 3] + 24 + at(b)[1], .2) for b in BEATS if b >= 16 for q in range(4)]; song += play(81, arp, 0, 90, .8) * .10
for b in BEATS:
    c, u = at(b); r = ROOT[c] + u
    for q in range(4): put(low, T(b + q / 4), saw(r + (12 if q % 2 else 0), B / 4 * .92, .06, 1400, 4, 2, .006), (.34, .30, .40, .30)[q]); put(low, T(b + q / 4), boing(r + (12 if q % 2 else 0), B / 4), .22)
# four on the floor, and then some
K_, cl, hat, oh, cr = kick(52, 150, .26, 13), norm(sum(np.pad(nz(.12, 700, 9, 5000), (o, 1323 - o)) for o in (0, 441, 926))), nz(.03, 6000, 7, 13000), nz(.11, 5000, 5, 12000), nz(1.2, 2500, 6, 9000)
for b in BEATS:
    put(drum, T(b), K_, 1.0); put(drum, T(b + .5), oh, .26); [put(drum, T(b + q / 4), hat, .07) for q in range(4)]
    if b % 2: put(drum, T(b), cl, .42)
for z in (0, 16, 38, 44, 60): [put(drum, T(z - 1 + q / 8), nz(.09, 1100, 8, 7000), .06 + .035 * q) for q in range(8)]
for z, g in ((0, .30), (8, .14), (16, .26), (24, .14), (38, .3), (44, .34), (52, .2), (60, .3), (68, .2), (76, .3)): put(drum, T(z), cr, g)
for b in (7, 15, 23, 51, 59, 67, 75): [put(drum, T(b + q / 4), slide(62 - 5 * q, 50 - 5 * q, .16, 10), .36) for q in range(4)]
# the rest of the morning
ring(HALT := 240, 261, .17); put(fx, F(261), kick(), .9); put(fx, F(261), nz(.05, 800, 8), .5); put(fx, F(261), ding(76, .5), .35)
for i in range(5): put(fx, F(263.5) + i * .085, ding((66, 69, 73, 78, 80)[i], .3), .22)
put(fx, F(270), whoosh(.5), .3); put(fx, F(275), boing(33, .8), .5); put(fx, F(296), rise(F(4)), .4)
for b in range(44, 76): put(fx, T(b), boing(28 + 3 * (b % 2), .25), .26); put(fx, T(b), nz(.08, 200, 7, 900), .22)
put(fx, F(435), whoosh(.4), .3); ring(468, 480, .12)
voices([(V_OFF, .6, 1.75, .95), (V_SAD, 30.5, F(51) - F(30.5), .85), (V_DANCE, 51, 1.2, .98)])
duck = ducker(BEATS, .42, .15); master((filt(song, 110) * duck * .92 + low * duck * .80 + drum * .85), [(240, 270, .33)], 1.3, (("alarm", 0, 22), ("sad", 31, 50), ("dance", 51, 58), ("build", 60, 80), ("1", 80, 160), ("2", 160, 240), ("off", 243, 262), ("bed", 270, 300), ("run", 300, 435), ("end", 435, 480)))
