"""EP18 music: drum and bass. 180 BPM under a picture that nods at 90. F minor. A break that never sits down, a reese underneath it, music-box pentatonics on top, and a game-show buzzer."""
import sys; from songkit import *
B, DUR, N, tl, T, tr = tempo(10, 340, 110); song, low, drum, fx = tr["song"], tr["low"], tr["drum"], tr["fx"]
CH = [(41, (68, 72, 75, 79)), (41, (68, 72, 75, 79)), (37, (65, 68, 72, 75)), (39, (67, 70, 75, 77))]
A_ = [(0, 80, .25), (.25, 84, .25), (.5, 87, .5), (1, 84, .25), (1.25, 87, .25), (1.5, 89, .5), (2, 87, .25), (2.25, 84, .25), (2.5, 80, .5), (3, 82, .25), (3.25, 84, .25), (3.5, 82, .25), (3.75, 79, .25), (4, 77, .25), (4.25, 80, .25), (4.5, 84, .5), (5, 80, .25), (5.25, 84, .25), (5.5, 87, .5), (6, 84, .25), (6.25, 80, .25), (6.5, 77, .5), (7, 79, .5), (7.5, 75, .5)]
C_ = [(0, 89, .75), (.75, 87, .25), (1, 89, .5), (1.5, 92, .5), (2, 91, .5), (2.5, 87, .5), (3, 84, .75), (3.75, 87, .25), (4, 89, .5), (4.5, 87, .25), (4.75, 84, .25), (5, 80, .5), (5.5, 84, .5), (6, 82, .5), (6.5, 87, .5), (7, 86, .25), (7.25, 87, .25), (7.5, 91, .5)]
PLAN = [(0, 6, A_, 0), (6, 11, C_, 0), (11, 19, A_, 2), (19, 23, C_, 2)]; tune, BEATS = grid(PLAN)
def at(b): a, e, _, u = [p for p in PLAN if p[0] <= b][-1]; r, t = CH[int((b - a) // 1) % 4]; return r + u, [x + u for x in t]
KK = kick(48, 200, .20, 16); SN = norm(mixdown((nz(.13, 1300, 26, 9500), 1), (tock(62, .10), .9), (slide(57, 50, .08, 20), .6))); GH = nz(.05, 1600, 60, 7000); HT, OH, cr = nz(.03, 8000, 90, 15000), nz(.14, 7000, 22, 14000), nz(1.4, 2500, 4, 9000)
def reese(m, d): t = tt(d); x = sum(np.sign(np.sin(2 * np.pi * hz(m) * k * t + p)) for k, p in ((.992, 0), (1, 1), (1.009, 2))); return norm(filt(x, None, 620)) * np.clip(t / .01, 0, 1) * np.clip((d - t) / .03, 0, 1)
def buzz(d=.5): t = tt(d); return np.tanh(3 * (np.sin(2 * np.pi * 116 * t) + np.sin(2 * np.pi * 123 * t))) * np.clip((d - t) / .05, 0, 1)
# ga, wi, ba, wi, bo
for i in range(3): put(fx, F(5 * i), tock(67 + 3 * i, .10), .38); put(fx, F(5 * i), KK, .5); fx += norm(gm(10, [(F(5 * i), 72 + 3 * i, .2, 100), (F(5 * i), 79 + 3 * i, .2, 90)])) * .10
put(fx, F(15), ding(91, .4), .24); 
for i, f in enumerate((21, 31, 41)): put(fx, F(f), tock(67 + 2 * i, .10), .30); put(fx, F(f + 3), buzz(.34 + .06 * i), .17 + .05 * i); put(fx, F(f + 3), KK, .5); fx += norm(gm(10, [(F(f), 72 + 2 * i, .15, 96)])) * .08
put(fx, F(51), nz(1.1, 300, 2, 900), .10); [put(fx, F(56 + 2 * i), ding(74 - 2 * i, .4), .10) for i in range(3)]; thud(63, fx, .4)      # it looks at its own hand
signature(fx, 68, 90, 101, 110, (77, 75, 73, 72), (41, 56, 60), SN, (68, 72, 77, 84), 4)
song += norm(gm(10, [(T(t), m, d * B * 1.4, 112) for t, m, d in tune])) * .30; song += norm(gm(12, [(T(t), m - 12, d * B, 100) for t, m, d in tune])) * .18
for t, m, d in tune: put(song, T(t), saw(m - 12, d * B * .8, .12, 5200, 2.2), .13)
for a, e, *_ in PLAN:
    for b in range(a, e): r, c = at(b); [put(song, T(b), saw(m, B * .98, .16, 2200, .4, n=3), .05) for m in c]
for b in BEATS:
    r = at(b)[0]; put(low, T(b), np.sin(2 * np.pi * hz(r - 12 if r > 43 else r) * tt(B * .46)), .50); put(low, T(b + .625), np.sin(2 * np.pi * hz(r - 12 if r > 43 else r) * tt(B * .34)), .44); put(low, T(b), reese(r, B * .55), .30); put(low, T(b + .625), reese(r + (3 if b % 2 else 0), B * .34), .28)
    for k, g in ((0, .86), (.625, .70)): put(drum, T(b + k), KK, g)                         # kick .. snare .. kick snare: two bars of 180 in every nod
    for k, g in ((.25, .50), (.75, .54)): put(drum, T(b + k), SN, g)
    for k in (.4375, .5625, .9375): put(drum, T(b + k), GH, .16)
    for k in range(8): put(drum, T(b + k / 8), HT, .13 if k % 2 == 0 else .08)
    put(drum, T(b + .5), OH, .12)
    if b % 4 == 3: [put(drum, T(b + .75 + k / 16), SN, .20 + .07 * k) for k in range(4)]
for a, *_ in PLAN: put(drum, T(a), cr, .26)
# ppyong
def ppyong(k=1.0): return norm(mixdown((slide(70 * 1, 98, .09, 3), .9), (slide(98, 80, .16, 3) * .8, .7), (nz(.05, 700, 50, 4000), .7))) * k
[put(fx, F(110 + 10 * i), tock((60, 67, 74)[i % 3], .10), .30) for i in range(6)]
for i in range(5): f = 170 + 10 * i; put(fx, F(f), ppyong(), .50 + .12 * (i == 4)); put(fx, F(f), KK, .5); put(fx, F(f - 2), whoosh(.14), .16)
put(fx, F(210), kick(30, 90, .5, 6), .9); [put(fx, F(212 + 2 * i), ding(88 + 3 * (i % 2), .3), .08) for i in range(4)]
for i in range(8): put(fx, F(220 + 5 * i), slide(58 + 3 * (i % 4), 74 + 3 * (i % 4), .10, 1.5), .16)      # up, down, up
for f, g in ((230, .7), (240, .7), (250, .7), (275, .6), (280, .6), (285, .6), (290, .6), (295, .8), (300, .4), (310, .4), (320, .4), (330, .4)): put(fx, F(f), ppyong(), g); put(fx, F(f), kick(28, 90, .3, 8), .5)
put(fx, F(260), tock(48, .12), .5); put(fx, F(260), ding(84, .5), .18); [put(fx, F(262 + 2 * i), tock(62 + 2 * i, .05), .12) for i in range(4)]      # caught it
for f in (170, 220, 300): put(fx, F(f) - .3, whoosh(.32), .24)
put(fx, F(310), ding(96, .7), .22)
voices([(V_OFF, 2, 1.25, .95), (V_SAD, 68, F(90) - F(68), .85), (V_DANCE, 90, 1.08, .98)])
master((song * ducker(BEATS, .24, .10) + low * .74 + drum * .9), [], 1.35, (("open", 0, 21), ("lose", 21, 51), ("why", 51, 68), ("sad", 68, 90), ("dance", 90, 110), ("v1", 110, 170), ("v2", 170, 220), ("v3", 220, 300), ("win", 300, 340)))
