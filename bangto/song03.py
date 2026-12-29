"""EP03 music: a company-dinner trot medley. New tune, new key (A minor), new groove; only the clock is the same as every episode (150 BPM, 6 pictures = 1 beat).
A rubber stamp, a keyboard and a spoon in a mug find the tune between them, then the cheap accordion, the saxophone and the oom-chak arrive.
The boss walks in and it stops. His four hairs start it again, one note each. Third verse: a building's footsteps.
song03.py OUT.wav VOICE_OFF VOICE_SAD VOICE_DANCE SFX_DIR SOUNDFONT"""
import sys, os
sys.argv = sys.argv[:7] + ["office"]
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hook.py")).read().split("# ---- the hook ----")[0], "hook.py", "exec"))      # the workshop: put, gm, pulse, boing, shot, filt ...
RISE, OUTSIDE, LIFT, TOWN = F(456), F(480), F(492), F(516)

# ---- the tune ----  A minor with the two notes trot leaves out
E4, A4, B4, C5, E5, F5, A5 = 64, 69, 71, 72, 76, 77, 81
A1 = [(0, E5, .5), (.5, E5, .5), (1, F5, .5), (1.5, E5, .5), (2, C5, .5), (2.5, B4, .5), (3, A4, 1), (4, B4, .5), (4.5, C5, .5), (5, E5, .5), (5.5, C5, .5), (6, B4, 1.5)]
A2 = A1[:7] + [(4, B4, .5), (4.5, B4, .5), (5, C5, .5), (5.5, B4, .5), (6, A4, .5), (6.5, E4, .25), (6.75, E4, .25), (7, A4, .75)]
B1 = [(0, A5, 1), (1, F5, .5), (1.5, E5, .5), (2, F5, .5), (2.5, E5, .5), (3, C5, 1), (4, B4, .5), (4.5, C5, .5), (5, E5, .5), (5.5, F5, .5), (6, E5, 1), (7, E5, .25), (7.25, F5, .25), (7.5, E5, .25), (7.75, C5, .25)]
CHA, CHA2, CHB = ("Am", "Am", "Am", "Am", "E", "E", "E", "E"), ("Am", "Am", "Am", "Am", "E", "E", "Am", "Am"), ("Dm", "Dm", "Am", "Am", "E", "E", "Am", "E")
TRI = dict(Am=(57, 60, 64), Dm=(57, 62, 65), E=(56, 59, 64)); ROOT = dict(Am=45, Dm=50, E=40)
PLAN = [(0, A1, CHA, 0), (8, A2, CHA2, 0), (16, B1, CHB, 0), (24, A1[:3], CHA, 0), (32, B1, CHB, 2), (40, A2, CHA2, 2), (52, A1, CHA, 3), (60, B1, CHB, 5)]
BEATS = [*range(26), *range(32, 48), *range(52, 68)]
full = [(b0 + t, m + u, d) for b0, n, _, u in PLAN for t, m, d in n]
def at(b):
    b0, _, ch, u = [p for p in PLAN if p[0] <= b][-1]; return ch[int(b - b0) % 8], u


song, low, drum, e = (np.zeros(N) for _ in range(4)); play = lambda prog, notes, up=0, v=100, len_=.92: norm(gm(prog, [(T(t), m + up, d * B * len_, v) for t, m, d in notes])); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
nz = lambda d, lo, k, hi=None: norm(filt(rng.standard_normal(int(d * SR)), lo, hi) * np.exp(-np.linspace(0, k, int(d * SR))))
stamp_, clack_ = norm(shot("도장", .25, .22)), nz(.045, 1500, 9, 9000)
def mixdown(*q): y = np.zeros(max(len(x) for x, _ in q)); [y.__setitem__(slice(0, len(x)), y[:len(x)] + x * g) for x, g in q]; return y
def tock(m, d=.20): n = int(d * SR); t = np.arange(n) / SR; f = hz(m); return np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 70))) / SR) * np.exp(-t * 20) + .3 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 60)
stamp = lambda m: mixdown((tock(m - 12), .8), (stamp_, .7)); keyb = lambda m: mixdown((pulse(m, .13, .5, 0, 9), .55), (clack_, .6))
def ding(m, d=.9): n = int(d * SR); t = np.arange(n) / SR; f = hz(m); return norm(sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 6), (2.32, .45, 11), (4.25, .28, 18), (6.6, .12, 30))) * np.minimum(1, t / .001))
def phone(d): n = int(d * SR); t = np.arange(n) / SR; return norm(sum(np.sin(2 * np.pi * f * t) for f in (1180, 1480)) * (np.sin(2 * np.pi * 22 * t) > -.2)) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .03)
def whoosh(d): n = int(d * SR); x = rng.standard_normal(n); u = np.linspace(0, 1, n); return norm((filt(x, 300, 900) * (1 - u) + filt(x, 1200, 4000) * u) * np.sin(np.pi * u) ** 2)

# ---- nobody is playing music. it just sounds like it ----
song += play(10, [(-14, E5, .5), (-13.5, E5, .5), (-13, F5, .5), (-12.5, E5, .5), (-12, C5, .5), (-11.5, B4, .5), (-11, A4, 1)], 12) * .34
[put(e, F(q), phone(.22), .16) for q in (73, 77, 81)]
for t, m in zip((-8, -7.5, -7, -6.5), (E5, E5, F5, E5)): put(drum, T(t), stamp(m), .75)
for t, m in zip((-6, -5.5, -5, -4.5), (C5, B4, C5, A4)): put(song, T(t), keyb(m), .55)
for t, m in ((-4, B4), (-3, E5)): put(song, T(t), ding(m + 12), .50)
for t, m in zip((-2, -1.5, -1, -.5), (B4, C5, E5, E4 + 12)): put(song, T(t), keyb(m), .34); put(drum, T(t), stamp(m), .45); put(song, T(t), ding(m + 12, .4), .22)
for b in range(-6, 0): put(drum, T(b), stamp(E4), .22); put(drum, T(b + .5), clack_, .14)
# ---- the band the company books every year ----
song += play(21, full, 0, 116, .95) * .52 + play(65, full, 0, 108, .9) * .34 + play(80, full, 12, 92, .8) * .10                       # accordion, saxophone, a synthesizer nobody asked for
under = lambda t, m: max(q + 12 * o + at(t)[1] for q in TRI[at(t)[0]] for o in range(-1, 3) if q + 12 * o + at(t)[1] <= m - 3); harm = [(t, under(t, m), d) for t, m, d in full if t >= 8]; song += play(56, harm, 0, 100, .85) * .22 + play(22, harm, 0, 96, .9) * .12
song += play(56, [q for q in full if q[0] >= 32], 0, 110, .85) * .20 + play(48, [q for q in full if q[0] >= 52], 12, 104, 1) * .20       # trumpets, then a whole string section
reply = [(b + q, TRI[at(b)[0]][i] + 24 + at(b)[1], .22) for b in (3, 11, 19, 23, 35, 43, 47, 55, 63, 67) for q, i in ((0, 0), (.25, 1), (.5, 2), (.75, 1))]; song += play(11, reply, 0, 110) * .16                                 # vibraphone, showing off in the gaps
for t, m, d in full: put(song, T(t), keyb(m), .10)
bass, chak = [], []
for b in BEATS:
    ch, u = at(b); r = ROOT[ch] + u; lo5 = r + 7 if r < 45 else r - 5; bass += [(b, r if b % 2 == 0 else lo5, .42), (b + .5, r + 12, .2)]; chak += [(b + .5, m + u, .22) for m in TRI[ch]]
    if b % 8 == 7: bass += [(b + .75, r + 11, .2)]
    if b >= 32: chak += [(b + .75, m + u, .14) for m in TRI[ch]]
low += play(33, bass, 0, 116, 1) * .52 + play(58, [q for q in bass if q[0] % 1 == 0], 0, 100, 1) * .26
for t, m, d in bass: put(low, T(t), boing(m, d * B), .24 if t % 1 == 0 else .10)
song += play(27, chak, 12, 108, 1) * .24 + play(21, chak, 0, 92, .9) * .13 + play(61, chak, 0, 100, 1) * .10
# ---- oom chak oom chak ----
tt = np.arange(int(.30 * SR)) / SR; kick = np.sin(2 * np.pi * np.cumsum(50 + 130 * np.exp(-tt * 42)) / SR) * np.exp(-tt * 11); sn, hat, tam, crash = nz(.12, 1100, 8, 7000), nz(.04, 5500, 8, 11000), nz(.07, 6500, 6, 12000), nz(1.1, 2500, 6, 9000)
clap = norm(sum(np.pad(nz(.12, 700, 9, 4500), (o, 1323 - o)) for o in (0, 441, 926))); cl = load(f"{FX}/박수.wav"); real = shot("박수", max(0, abs(cl).argmax() / SR - .01), .22); duck = np.ones(N)
def tom(m, d=.25): n = int(d * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(hz(m) * (1 + .6 * np.exp(-t * 30))) / SR) * np.exp(-t * 13)
for b in BEATS:
    t = T(b); put(drum, t, kick, .85); put(drum, t, stamp_, .13); i = int(t * SR); n = int(.15 * SR); duck[i:i + n] = np.minimum(duck[i:i + n], .6 + .4 * np.linspace(0, 1, n))
    put(drum, T(b + .5), sn, .30); put(drum, T(b + .5), clap, .20 if b < 16 else .30); put(drum, T(b + .5), real, .14 if b >= 8 else 0)
    if b % 2: put(song, T(b + .5), ding(88 + at(b)[1], .3), .06)
    for q in range(4): put(drum, T(b + q / 4), clack_, (.07, .04, .05, .06)[q]); put(drum, T(b + q / 4), tam, (.04, .03, .08, .04)[q] * (b >= 8))
for b in (7, 15, 23, 39, 47, 59, 67): [put(drum, T(b + q / 4), tom(m), .34) for q, m in enumerate((55, 55, 50, 45))]
for z in (0, 32, 52, 60): [put(drum, T(z - 1 + q / 8), sn, .05 + .03 * q) for q in range(4 if z in (52,) else 0, 8)]
for b, g in ((0, .24), (8, .14), (16, .20), (32, .28), (40, .18), (52, .30), (56, .22), (60, .32)): put(drum, T(b), crash, g)
for b in (15.5, 47.5): put(song, T(b), play(61, [(b, m + at(int(b))[1], .3) for m in (69, 72, 76)], 0, 120)[int(T(b) * SR):int(T(b + .5) * SR)], .30)
# ---- everything that is not the tune ----
rum = norm(filt(rng.standard_normal(N), None, 170)); e += rum * np.where(tl < F(51), .03, np.where((tl >= COLD) & (tl < T(-8)), .04, 0))
put(e, F(18), kick, 1.0); put(e, F(18), stamp_, .55); put(e, F(18), sn, .30); put(e, F(18), boing(29, .4), .45)                         # two hundred pages
[put(e, F(21) + .16 * i, keyb(m - 12), .18) for i, m in enumerate((72, 71, 69))]
e += norm(gm(10, [(F(30) + t, m, d, 92) for t, m, d in ((0, E5, .3), (.27, E5, .3), (.54, F5, .3), (.81, E5, .3), (1.08, C5, .32))] + [(F(30), 57, 1.3, 60), (F(30), 60, 1.3, 60)])) * .22 * np.where(tl < F(51), 1, 0)
put(e, F(51), kick, .5); a = F(58); L = COLD - a
for j in range(12): put(e, a + L * j / 12, sn, .05 + .020 * j); put(e, a + L * j / 12, keyb((64, 65, 69, 71, 72, 76, 77, 81, 83, 84, 88, 89)[j]), .12 + .014 * j)
put(e, HALT - 1 / FPS, phone(.30), .30)
for q, m in ((310, 43), (316, 38)): put(e, F(q), boing(m, .5), .28); put(e, F(q), kick, .34)
for i, (q, m) in enumerate(((330, E5), (336, E5), (339, F5), (342, E5))): put(e, F(q), boing(m - 12, .3), .40 + .05 * i); put(e, F(q), ding(m + 12, .5), .24); put(e, F(q), stamp_, .30)              # a hair stands up. then another
[put(e, F(345) + .05 * i, keyb(m), .22) for i, m in enumerate((72, 76, 81, 84))]
put(e, SAD, kick, .95); put(e, SAD, stamp_, .6); put(e, SAD, boing(28, .5), .45); put(e, F(457), phone(.18), .16); [put(e, F(462) + .2 * i, stamp(m), .5) for i, m in enumerate((E5, C5))]
for b in range(57, 68): put(e, T(b), boing(26 if b % 2 else 29, .4), .34); put(e, T(b), kick, .40)                                    # six storeys, on foot
put(e, LIFT, boing(33, .7), .4); put(e, F(TOWN * FPS + 16), whoosh(.55), .30); put(e, OUTSIDE, whoosh(.4), .22)
# ---- the two lines ----
vox = np.zeros(N); say = []
for p, t, room_, g in ((V_OFF, .03, 1.24, .92), (V_SAD, F(30.5), F(51) - F(30.5), .85), (V_DANCE, F(51), 1.2, .98)):
    x = load(p); q = np.convolve(abs(x), np.ones(441) / 441, "same"); on = np.nonzero(q > .04 * q.max())[0]; x = x[max(0, on[0] - 400):on[-1] + 1500]; x[-600:] *= np.linspace(1, 0, 600); put(vox, t, norm(filt(x, 110)), g); say.append((round(t, 2), round(len(x) / SR, 2), "fits" if len(x) / SR <= room_ else "LONG"))
print("lines:", say)
# ---- mix ----
ir = rng.standard_normal(int(.22 * SR)) * np.exp(-np.linspace(0, 6, int(.22 * SR))); ir = filt(ir, 400) / np.sqrt((ir ** 2).sum()); m2 = 1 << int(np.ceil(np.log2(2 * N))); wet = lambda x, g: x + g * np.fft.irfft(np.fft.rfft(x, m2) * np.fft.rfft(ir, m2), m2)[:N]
side = 1 - .45 * np.clip(np.convolve(abs(vox), np.ones(4410) / 4410, "same") * 5, 0, 1); band = filt(wet(song, .12), 90, 8000) * (.6 + .4 * duck) * 1.1 + low * duck * .95 + drum * .85


def halt(b_, at_, back):                                                     # a hand on the record; the fill for the comeback stays
    i = int(at_ * SR); n = int(.42 * SR); u = np.arange(n) / n; pos = i + np.cumsum(1 - u); src = b_.copy(); k = int(4 * B * SR); src[i:i + 2 * n] = b_[i - k:i - k + 2 * n]; stop = np.interp(pos, np.arange(N), src); keep = int(back * SR); b_[i:keep] = 0; b_[i:i + n] = stop * (1 - u) ** .5


halt(band, HALT, T(31)); halt(band, SAD, T(51.5)); mix = filt(band + e * side + wet(vox, .06) * .8, 28); mix = np.tanh(mix * 1.25); mix *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); mix *= .89 / abs(mix).max()
db = lambda p, q: round(float(20 * np.log10(np.sqrt((mix[int(p * SR):int(q * SR)] ** 2).mean()) + 1e-9)), 1)
print("length", round(DUR, 2), "lines", db(.1, 1.1), db(F(31), F(50)), db(F(51), F(58)), "| objects", [db(T(b), T(b + 2)) for b in range(-14, 0, 2)], "| 1", [db(T(b), T(b + 4)) for b in range(0, 24, 4)], "| boss", [db(T(b), T(b + 1)) for b in range(25, 32)], "| 2", [db(T(b), T(b + 4)) for b in range(32, 48, 4)], "| 3", [db(T(b), T(b + 4)) for b in (52, 56, 60, 64)])
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
