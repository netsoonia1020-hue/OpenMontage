"""EP07 music: chip samba, 112 BPM, G major. A console that went to carnival once. Surdo on two, tamborim everywhere, a whistle that thinks it's in charge.
World two is the same tune in minor, at night, with a delivery app. The boss gets a tritone. Thirty seven won: silence. Then up a tone and a whole street of it."""
import band; from band import *
B, DUR, N, tl, T, tr = tempo(8, 448, 80, [(30, 0, 78)]); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
# in sixteenths: the tune skips the first one, like everybody's salary
def L_(*q): return [(a / 4, m, d / 4) for a, m, d in q]
A1 = L_((0, 74, 1), (1, 71, 1), (3, 74, 1), (4, 76, 2), (6, 74, 1), (7, 71, 1), (9, 67, 1), (10, 69, 1), (11, 71, 2), (13, 69, 1), (14, 67, 2))
A2 = L_((0, 74, 1), (1, 71, 1), (3, 74, 1), (4, 76, 2), (6, 79, 1), (7, 78, 1), (9, 76, 1), (10, 74, 1), (11, 76, 2), (13, 78, 1), (14, 79, 2))
M1 = L_((0, 76, 1), (1, 71, 1), (3, 76, 1), (4, 79, 2), (6, 78, 1), (7, 76, 1), (9, 72, 1), (10, 74, 1), (11, 75, 2), (13, 71, 1), (14, 75, 2)); M2 = L_((0, 76, 1), (1, 71, 1), (3, 76, 1), (4, 79, 1), (5, 81, 1), (6, 83, 2), (9, 81, 1), (10, 79, 1), (11, 78, 2), (13, 79, 1), (14, 76, 2))
X1 = L_((0, 64, 1), (1, 64, 1), (3, 70, 2), (6, 69, 1), (7, 67, 1), (8, 64, 1), (9, 64, 1), (11, 70, 2), (14, 71, 2))
C1 = L_((0, 79, 3), (3, 78, 1), (4, 76, 1), (6, 74, 2), (8, 76, 1), (9, 74, 1), (11, 71, 2), (13, 74, 3)); C2 = L_((0, 79, 3), (3, 81, 1), (4, 83, 1), (6, 81, 2), (8, 79, 1), (9, 78, 1), (11, 79, 2), (13, 83, 3))
MAJ, MIN, BAD = ((43, (67, 71, 74)), (48, (67, 72, 76)), (45, (69, 72, 76)), (50, (66, 72, 74))), ((40, (67, 71, 76)), (45, (69, 72, 76)), (48, (67, 72, 76)), (47, (66, 71, 75))), ((40, (64, 67, 70)), (40, (64, 67, 70)), (46, (65, 70, 74)), (47, (66, 71, 75)))
PLAN = [(0, A1, MAJ, 0), (4, A2, MAJ, 0), (8, M1, MIN, 0), (11, M2, MIN, 0), (14, X1, BAD, 0), (16, X1[:7], BAD, 1), (20, C1, MAJ, 2), (24, C2[:8], MAJ, 2), (27, A1, MAJ, 4), (31, A2, MAJ, 4), (35, C1, MAJ, 4), (39, C2[:4], MAJ, 4), (41, C2, MAJ, 4)]
ends = [4, 8, 11, 14, 16, 18, 24, 27, 31, 35, 39, 41, 46]; tune = [(b + t, m + u, d) for (b, n, _, u), e in zip(PLAN, ends) for t, m, d in n if b + t < e]
tune += [(45, 83, .25), (45.5, 83, .4)]; BEATS = [b for b in range(46) if b < 18 or b >= 20]
def at(b): b0, _, c, u = [p for p in PLAN if p[0] <= b][-1]; r, t = c[(b - b0) % 4]; return r + u, [x + u for x in t]
coin = lambda t, g=.3: (put(fx, t, pulse(83, .07, .5, 0, 2), g), put(fx, t + .07, pulse(88, .34, .5, 0, 7), g))
def down(t, m=76, n=5, g=.2): [put(fx, t + i * .055, pulse(m - 3 * i, .06, .25, 0, 4), g) for i in range(n)]
# start screen, a jump, the biggest coin of the month
put(fx, F(2), slide(60, 79, .24, 3), .3); put(fx, F(5), kick(70, 90, .12, 20), .5); [coin(F(5) + .16 * i, .22 - .03 * i) for i in range(4)]
fx += norm(gm(80, [(F(8) + i * B / 4, m, B / 4 * .9, 84) for i, m in enumerate((67, 71, 74, 79, 78, 74, 71, 74, 76, 79, 83))])) * .10
# rich. (jingle, music box, somebody at the door)
fx += norm(gm(10, [(R(30, 0) + i * B / 2, m, .5, 74) for i, m in enumerate((79, 83, 86, 83, 88))])) * .16
for i in range(4): put(fx, R(30, 18 + 3 * i), tock(60 + 2 * (i % 2), .10), .26)
for t in (28, 30): put(fx, R(30, t), ding(76 if t == 28 else 72, .5), .22)
put(fx, R(30, 42), whoosh(.14), .3); put(fx, R(30, 44), kick(50, 160, .25, 10), .8); down(R(30, 44) + .05, 88, 9, .24); put(fx, R(30, 54), boing(26, .7), .26)
for i in range(3): put(fx, R(30, 56 + 6 * i), tock(80 - 5 * (i % 2), .05), .18)
put(fx, R(30, 69), slide(74, 60, .5, 3), .10)
fx += norm(gm(80, [(F(30) + t, m, d, 80) for t, m, d in ((.1, 71, .4), (.45, 69, .3), (.72, 67, .3), (.98, 64, .4))] + [(F(30.5), 52, 1.3, 50)])) * .15 * np.where(tl < F(51), 1, 0)
put(fx, F(51), kick(), .5); L = F(80) - F(60)
for i in range(16): put(fx, F(60) + L * i / 16, nz(.07, 2500, 9, 9000), .05 + .018 * i); put(fx, F(60) + L * i / 16, pulse(55 + i, .08, .25, 0, 9), .05 + .010 * i)
put(fx, F(60), rise(L), .24)
# lead: two squares, a marimba underneath so it is not only a console
for t, m, d in tune: put(song, T(t), pulse(m, d * B * .92, .25, .5, 2.0), .40); put(song, T(t), pulse(m - 12, d * B * .8, .5, 0, 5), .16); put(song, T(t) + B * .375, pulse(m, d * B * .6, .125, 0, 6), .09)
song += play(12, tune, 0, 108, .8) * .24 + play(74, [q for q in tune if q[0] >= 20], 12, 92, .9) * .12
cav = [(b + o, m, .16) for b in BEATS for o in ((0, .5, .75) if b % 2 == 0 else (.25, .75)) for m in at(b)[1]]; song += play(24, cav, 0, 100, .9) * .22           # cavaquinho
song += play(61, [(b + o, m, .3) for b in BEATS if b >= 27 for o in ((.5, .75) if b % 4 == 3 else (.75,) if b % 2 else ()) for m in at(b)[1]], 0, 112, .9) * .22
for b in BEATS:
    r, tri = at(b)
    for o, p, d in ((0, 0, .5), (.75, 7, .22)) if b % 2 == 0 else ((0, 7, .5), (.75, 12, .22)): put(low, T(b + o), pulse(r + p, d * B * 1.2, .5, 0, 3), .26); put(low, T(b + o), boing(r + p - 12 if r > 45 else r + p, d * B * 1.4), .46)
    for q in range(4): put(song, T(b + q / 4), pulse(tri[(q + b) % 3] + 12, .05, .125, 0, 14), .055)
# bateria
surdo = lambda m, g: norm(slide(m + 5, m, .42, 7)) * g; tam = nz(.035, 1800, 8, 7000); shk = nz(.05, 6000, 6, 13000); cx = nz(.10, 1500, 8, 9000); cr = nz(1.3, 2500, 6, 9000)
PAT = (1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1); AG = ((0, 1), (2, 1), (3, 0), (5, 0), (7, 1), (8, 1), (10, 0), (11, 0), (13, 1), (14, 0))
for b in BEATS:
    put(drum, T(b), kick(52, 130, .22, 14), .85); put(drum, T(b + .75), kick(52, 100, .16, 18), .40); put(drum, T(b), surdo(33 if b % 2 else 38, .85 if b % 2 else .30), 1)
    for q in range(4):
        i = (b * 4 + q) % 16; put(drum, T(b + q / 4), shk, (.12, .06, .07, .13)[q]); PAT[i] and put(drum, T(b + q / 4), tam, .16); put(drum, T(b + q / 4), cx, (.06, .05, .08, .20)[q])
    if b % 2: put(drum, T(b), nz(.13, 900, 8, 5200), .24)
    for i, h in AG:
        if i // 4 == b % 4: put(drum, T(b + (i % 4) / 4), ding(86 if h else 81, .12), .13)
def whistle(t, d, g=.16): u = tt(d); put(fx, t, np.sin(2 * np.pi * 2350 * u + 9 * np.sin(2 * np.pi * 34 * u)) * np.minimum(1, u / .005) * np.minimum(1, (d - u) / .02), g)
for z in (0, 20, 27, 35, 41): [whistle(T(z) + B * o, B * d) for o, d in ((-.75, .15), (-.5, .15), (-.25, .3))]
for z in (4, 8, 14, 20, 27, 31, 35, 41): [put(drum, T(z - .75 + q / 8), nz(.09, 1000, 8, 6500), .10 + .035 * q) for q in range(6)] if z != 20 else None
for z, g in ((0, .3), (8, .26), (14, .28), (20, .34), (27, .34), (35, .22), (41, .3)): put(drum, T(z), cr, g)
# every direct debit has its own little noise
for f in (104, 130, 156, 174, 186, 199): put(fx, F(f), boing(38, .25), .32); down(F(f) + .03, 86, 6, .17)
put(fx, F(208), kick(40, 200, .4, 7), .8); put(fx, F(222), kick(45, 220, .4, 8), .9); down(F(222), 90, 11, .24)
coin(F(229), .22); [put(fx, F(229) + .30 * (i + 1), ding(88 - i, .25), .13 * .6 ** i) for i in range(4)]; put(fx, F(237), tock(70, .05), .3); [put(fx, F(238) + i * .045, pulse(67 + 4 * i, .06, .5, 0, 4), .2) for i in range(4)]
put(fx, F(336), whoosh(.5), .25); put(fx, F(392), whoosh(.5), .25); [put(fx, T(b), boing(28 + 3 * (b % 2), .28), .26) for b in range(27, 41)]; [coin(F(408) + .13 * i, .20) for i in range(5)]; put(fx, F(432), slide(79, 55, .5, 2), .18)
voices([(V_OFF, 7, F(30) - F(7) + 1.0, .95), (V_SAD, 30.5, F(51) - F(30.5), .85), (V_DANCE, 51, 1.05, .98)])
duck = ducker([b for b in BEATS if b % 2], .30, .14); master((filt(song, 130) * duck * .95 + low * duck * .80 + drum * .92), [(224, 240)], 1.3, (("payday", 0, 29), ("sad", 31, 50), ("dance", 51, 59), ("build", 60, 80), ("1-1", 80, 144), ("1-2", 144, 192), ("1-3", 192, 224), ("37", 228, 239), ("1-4", 240, 296), ("street", 296, 408), ("end", 408, 448)))
