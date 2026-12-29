"""EP01 music: our own two-bar hook (sol sol la-sol mi do / re re mi-re do), 150 BPM, played over and over and never developed. That is the point.
Two spoken lines, nothing sung.   hook.py OUT.wav VOICE_OFF VOICE_SAD VOICE_DANCE SFX_DIR SOUNDFONT [gym|office]
Picture: reel01.py's EDIT, 516 frames at 15 fps, 6 frames = 1 beat, 34.4 s.
A lonely music box; then the passengers play the hook between them (tumbler, phone keys, grab handles); then the whole car.
The boss gets on, the record stops, his shoe starts it again, and it all comes back a whole tone higher.
Then it is over. Then it is not: a third verse, another tone up, cut off so that it loops."""
import sys, wave, subprocess, tempfile
import numpy as np
import mido
SR, FPS = 44100, 15
B = 6 / FPS
F = lambda f: f / FPS                                                       # position in the edit, in frames
COLD, DROP, HALT, AGAIN, SAD, DUR = F(72), F(156), F(307), F(348), F(444), F(516)     # silence, everybody, the boss, everybody and the boss, emergency brake (third verse at beat 52), loop
out, V_OFF, V_SAD, V_DANCE, FX, SF = sys.argv[1:7]; OFFICE = sys.argv[7:] == ["office"]; GYM = OFFICE or sys.argv[7:] == ["gym"]      # EP02: same tune; shaker, treadmill buttons and dumbbells play it
if GYM: DUR = F(564)                                                        # EP02 goes outside: the third verse twice, and the second time the whole street is in it
N = int(round(DUR * SR)); rng = np.random.default_rng(8); tl = np.arange(N) / SR
T = lambda beat: DROP + beat * B


def load(p):
    with wave.open(p) as w: r, c = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, c).mean(1) / 32768
    if r != SR: n = int(len(x) * SR / r); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    return x


def put(b, t, x, g=1.0):
    i = int(round(t * SR)); j = max(0, -i); x = x[j:max(j, N - i)]; b[max(0, i):max(0, i) + len(x)] += x * g


def filt(x, lo=None, hi=None):
    Y = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    if hi: Y = Y / (1 + (f / hi) ** 4)
    if lo: Y = Y * (1 - 1 / (1 + (f / lo) ** 4))
    return np.fft.irfft(Y, len(x))


def norm(x): return x / (abs(x).max() + 1e-9)


def gm(prog, notes):
    ev = sorted([(t, 1, n, v) for t, n, d, v in notes] + [(t + d, 0, n, 0) for t, n, d, v in notes], key=lambda e: (e[0], e[1]))
    f = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); f.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=int(B * 1e6))); tr.append(mido.Message("program_change", program=prog)); last = 0
    for t, on, n, v in ev: k = int(round(t / B * 480)); tr.append(mido.Message("note_on" if on else "note_off", note=int(n), velocity=int(v), time=max(0, k - last))); last = max(last, k)
    d = tempfile.mkdtemp(); f.save(d + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-R", "0", "-C", "0", "-g", ".6", "-r", str(SR), "-F", d + "/a.wav", SF, d + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    x = load(d + "/a.wav"); y = np.zeros(N); y[:min(N, len(x))] = x[:N]; return y


def pulse(m, d, duty=.25, vib=0.0, dec=2.6):
    """Band-limited game-console square."""
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); ph = 2 * np.pi * (f * t + vib * f / (2 * np.pi * 6) * .012 * np.sin(2 * np.pi * 6 * t) * np.clip((t - .1) * 8, 0, 1))
    y = sum(np.sin(np.pi * k * duty) / k * np.cos(k * ph) for k in range(1, min(28, int(15000 / f)) + 1))
    return y * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .012) * (.35 + .65 * np.exp(-t * dec))


def boing(m, d):
    """Round toy bass: a sine that lands on its note, plus a little FM knock."""
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); ph = 2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t * 60))) / SR
    return (np.sin(ph + 1.6 * np.exp(-t * 22) * np.sin(ph)) + .35 * np.sin(2 * ph) * np.exp(-t * 9)) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .02) * np.exp(-t * 2.0)


def shot(name, a, d, up=1.0):
    x = load(f"{FX}/{name}.wav"); x = x[int(a * SR):int((a + d) * SR)]
    if up != 1: x = np.interp(np.arange(0, len(x) - 1, up), np.arange(len(x)), x)
    k = min(len(x), int(.03 * SR)); x = norm(x).copy(); x[-k:] *= np.linspace(1, 0, k); return x


# ---- the hook ----
C5, D5, E5, G5, A5 = 72, 74, 76, 79, 81
HOOK = [(0, G5, .5), (.5, G5, .5), (1, A5, .5), (1.5, G5, .5), (2, E5, 1), (3, C5, 1), (4, D5, .5), (4.5, D5, .5), (5, E5, .5), (5.5, D5, .5), (6, C5, 1), (7, G5 - 12, .5), (7.5, A5 - 12, .25), (7.75, 71, .25)]
CH = [("C", 0), ("C", 1), ("A", 2), ("A", 3), ("G", 4), ("G", 5), ("C", 6), ("G", 7)]
TRI, ROOT = {"C": (60, 64, 67), "A": (60, 64, 69), "G": (59, 62, 67)}, {"C": 36, "A": 45, "G": 43}
one = [(b + t, m, d) for b in (0, 8, 16) for t, m, d in HOOK] + [(24, G5, .5), (24.5, G5, .5), (25, A5, .5)]                      # three times round, cut off mid-word
two = [(32 + b + t, m + 2, d) for b in (0, 8) for t, m, d in HOOK]; enc = [(52 + t, m + 4, d) for t, m, d in HOOK]; full = one + two + enc                                      # and up a tone
if GYM: full = full + [(60 + t, m + 6, d) for t, m, d in HOOK]
BEATS = [*range(26), *range(32, 48), *range(52, 68 if GYM else 60)]; up_ = lambda t: 6 if t >= 60 else 4 if t >= 52 else 2 if t >= 32 else 0; hot = lambda b: b >= 16
song, low, drum = np.zeros(N), np.zeros(N), np.zeros(N)
play = lambda prog, notes, up=0, v=100, len_=.92: norm(gm(prog, [(T(t), m + up, d * B * len_, v) for t, m, d in notes]))
# alone: the hook at a crawl on a music box, giving up half way
song += play(10, [(-14, G5, .5), (-13.5, G5, .5), (-13, A5, .5), (-12.5, G5, .5), (-12, E5, 1), (-11, D5, .5), (-10.5, 75, .5)], 12) * .34
# tumbler: tong tong tong tong
wood = lambda up, d=.12: norm(shot("수박두드리기", 1.22, d, up)); tb = np.arange(int(.16 * SR)) / SR
tong = lambda f: np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-tb * 70))) / SR) * np.exp(-tb * 24) + .25 * np.sin(2 * np.pi * f * 2.7 * tb) * np.exp(-tb * 60)
if GYM:
    ice = norm(filt(rng.standard_normal(len(tb)), 2800, 9000)) * (np.exp(-tb * 55) + .7 * np.exp(-abs(tb - .055) * 90)); plain = tong; tong = lambda f: plain(f) * .75 + ice * .55


def clank(m, d=.9):
    """Two dumbbells: a struck bar, partials nowhere near in tune with each other, the lowest one on the note."""
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); return norm(sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 5), (2.01, .5, 7), (2.76, .55, 9), (5.40, .40, 14), (8.93, .22, 22))) * np.minimum(1, t / .001))


def whistle(d):
    if OFFICE: n = int(d * SR); t = np.arange(n) / SR; return norm(sum(np.sin(2 * np.pi * f * t) * np.sign(np.sin(2 * np.pi * 22 * t) + .3) for f in (1180, 1480, 2360))) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .03)      # the desk phone
    n = int(d * SR); t = np.arange(n) / SR; am = .55 + .45 * np.sin(2 * np.pi * 34 * t); return (np.sin(2 * np.pi * 2350 * t + 1.2 * np.sin(2 * np.pi * 34 * t)) + .35 * np.sin(2 * np.pi * 2790 * t)) * am * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .02)


if OFFICE:                                                                   # EP03: a rubber stamp, a keyboard, a spoon in a mug
    st_ = norm(shot("도장", .25, .22)); tk_ = norm(filt(rng.standard_normal(int(.05 * SR)), 1500, 9000)) * np.exp(-np.linspace(0, 9, int(.05 * SR)))
    tong = lambda f: (lambda y: (y.__setitem__(slice(0, len(st_)), y[:len(st_)] + st_ * .8), y.__setitem__(slice(0, len(tb)), y[:len(tb)] + plain(f) * .8), y)[2])(np.zeros(max(len(st_), len(tb))))

    def clank(m, d=.9): n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); return norm(sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 7), (2.32, .45, 11), (4.25, .30, 18), (6.6, .14, 30))) * np.minimum(1, t / .001))


for t, f in ((-8, 392), (-7.5, 392), (-7, 440), (-6.5, 392)): put(drum, T(t), tong(f), .62); put(drum, T(t), wood(1.4), .16)
for b in [*range(-6, 0), *BEATS]:
    g = .20 if b < 0 else .15
    for q, f in ((0, 392), (.5, 294), (.75, 330)) if b % 2 == 0 else ((0, 392), (.5, 440)): put(drum, T(b + q), tong(f), g)
# phone keys: tti-tti-tti-tti (two sines per key, like the real thing)
def key(m, d, n_=1.0):
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); return (np.sin(2 * np.pi * f * t) + .55 * np.sin(2 * np.pi * f * 1.5 * t) + .18 * np.sin(2 * np.pi * f * 2 * t)) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02) * .5
if OFFICE:
    key_ = key; key = lambda m, d, n_=1.0: (lambda y: (y.__setitem__(slice(0, len(tk_)), y[:len(tk_)] + tk_[:len(y)] * .5), y)[1])(np.pad(key_(m, d), (0, max(0, len(tk_) - int(d * SR)))))
for t, m in ((-6, G5), (-5.5, G5), (-5, A5), (-4.5, G5)): put(song, T(t), key(m, .15), .52)
for t, m, d in full: put(song, T(t), key(m, min(.13, d * B * .8)), .13)
# grab handles: ttaeng ... ttaeng
bell = [(-4, E5, 1), (-3, C5, 1)]
if GYM: [put(song, T(t), clank(m + 12), .50) for t, m, _ in bell]
song += (.35 if GYM else 1) * ( play(9, bell, 12, 112) * .46 + play(14, bell, 0, 90) * .22)
# all four, holding their breath
run = [(-2, D5, .5), (-1.5, D5, .5), (-1, E5, .5), (-.5, D5, .5)]; song += play(9, run, 12) * .26 + play(13, run) * .26
for t, m, d in run: put(song, T(t), key(m, .14), .30); put(drum, T(t), tong(392), .4)
# ---- the whole car: wobbly recorder, xylophone, tuba. cheap and proud of it ----
song += play(74, full, 0, 110, .86) * .50 + play(13, full, 0, 112) * .40 + play(9, [q for q in full if q[2] >= .5], 12, 96) * .20
third = lambda t, m: m - (lambda q: 3 if q in (7, 0, 2) else 4 if q in (4, 9) else 5)((m - up_(t)) % 12)
second = [(t, third(t, m), d) for t, m, d in full if t >= 8]; song += play(75, second, 0, 96, .8) * .20 + play(13, second, 0, 90) * .14
brass = [(t, m, .22) for t, m, d in full if t >= 8 and t % 1 == 0]; song += play(61, brass, -12, 96, 1) * .16                     # the brass section wakes up for the second time round
song += play(72, [q for q in full if q[0] >= 32], 12, 100, .8) * .16 + play(21, [q for q in full if hot(q[0])], -12, 104, .85) * .24     # piccolo on top, somebody found an accordion
tuba, uke, hop, stab = [], [], [], []
for b in BEATS:
    ch = CH[(b - 4 * (b >= 52)) % 8][0]; k = up_(b); r = ROOT[ch] + (12 if ROOT[ch] < 40 else 0) + k
    tuba.append((b, r if b % 2 == 0 else r - 5, .45)); hop.append((b + .5, r + 12, .3)); uke += [(b + .5, m + k, .3) for m in TRI[ch]]              # oom-pah, and the bass jumps the octave
    if b % 4 == 3: tuba.append((b + .75, r + 7, .2))
    if hot(b): uke += [(b + .75, m + k, .16) for m in TRI[ch]]; stab += [(b + .5, m + k, .2) for m in TRI[ch]]
low += play(58, tuba, 0, 112, 1) * .55 + play(33, tuba + hop, 0, 110, 1) * .34
for t, m, d in tuba: put(low, T(t), boing(m, d * B), .26)
for t, m, d in hop: put(low, T(t), boing(m, d * B), .15)
song += play(24, uke, 12, 100, 1) * .24 + play(45, uke, 0, 100, 1) * .22 + play(61, stab, 0, 104, 1) * .15
for t, m in ((3, 88), (3.5, 91), (7, 88), (11, 88), (11.5, 91), (11.75, 96), (15, 91), (15.5, 96), (19, 88), (19.5, 91), (23, 91), (23.5, 96), (35, 90), (35.5, 93), (39, 90), (39.5, 98), (43, 90), (43.5, 93), (43.75, 98), (47, 93), (47.5, 98), (55, 92), (55.5, 95), (59, 95), (59.25, 97), (59.5, 100), (59.75, 104)): put(song, T(t), key(m, .10), .10)      # the phone has to have the last word
if GYM:                                                                      # plates on the two and four, a coach who has found the beat
    for b in BEATS:
        if b % 2: put(song, T(b), clank(72 + up_(b), .5), .13)
        if b >= 8: put(song, T(b + .5), clank(79 + up_(b), .25), .07)
        if b >= 8 and b % 4 == 3: [put(song, T(b + q), whistle(d), .11) for q, d in ((0, .10), (.5, .10), (.75, .10))]
        if b >= 52: [put(song, T(b + q), whistle(.08), .09) for q in (.25, .75)]
# ---- drums ----
tt = np.arange(int(.32 * SR)) / SR
kick = np.sin(2 * np.pi * np.cumsum(48 + 120 * np.exp(-tt * 40)) / SR) * np.exp(-tt * 10); nz = lambda d, lo, k, hi=None: norm(filt(rng.standard_normal(int(d * SR)), lo, hi) * np.exp(-np.linspace(0, k, int(d * SR))))
hat, sn, crash = nz(.05, 5200, 8, 11000), nz(.13, 900, 7, 6000), nz(1.1, 2500, 6, 9000)
clap = norm(sum(np.pad(nz(.12, 700, 9, 4500), (o, 1323 - o)) for o in (0, 441, 926))); cl = load(f"{FX}/박수.wav"); real = shot("박수", max(0, abs(cl).argmax() / SR - .01), .22)
duck = np.ones(N)
opn, tam = nz(.16, 5000, 5, 11000), nz(.07, 6500, 6, 12000); heyo = lambda t, g: (put(drum, t, clap, .40 * g), put(drum, t, real, .26 * g))
for b in BEATS:
    t = T(b); put(drum, t, kick, .85); i = int(t * SR); n = int(.16 * SR); duck[i:i + n] = np.minimum(duck[i:i + n], .55 + .45 * np.linspace(0, 1, n))
    if b % 2: heyo(t, 1)
    if b >= 8 and b % 4 == 3: put(drum, T(b + .5), clap, .28)
    if hot(b) and b % 4 == 1: heyo(T(b + .75), .6)
    if b >= 32: heyo(T(b + .5), .45)                                                                                                  # by now everybody claps
    put(drum, T(b + .5), opn, .10 if b < 8 else .14)
    for q in range(4): put(drum, T(b + q / 4), hat, (.03, .02, .07, .03)[q]); put(drum, T(b + q / 4), tam, (.05, .02, .06, .03)[q] * hot(b))
for z in (0, 32, 52, 60)[:4 if GYM else 3]:
    for q in range(4 if z == 52 else 0, 8): put(drum, T(z - 1 + q / 8), sn, .05 + .03 * q)
for b in (7, 15, 23, 39, 47, 59, 67)[:7 if GYM else 6]: [put(drum, T(b + q / 4), sn, .10 + .05 * q) for q in range(4)]
for b, g in ((0, .22), (8, .14), (16, .18), (32, .26), (40, .18), (52, .30), (54, .20), (56, .26), (60, .30), (64, .24))[:10 if GYM else 6]: put(drum, T(b), crash, g)
# ---- before and after ----
e = np.zeros(N); rum = norm(filt(rng.standard_normal(N), None, 170)); e += rum * np.where(tl < F(51), .03 if GYM else .13, np.where((tl >= COLD) & (tl < T(-8)), .05, 0))
e += norm(gm(9, [(.02, 76, .3, 100), (.30, 72, .4, 100)])) * .16 * (not GYM)                                                        # doors closing
put(e, F(18), kick, .95); put(e, F(18), sn, .22); put(e, F(18), boing(29, .35), .4)
for i, m in enumerate((72, 71, 70)): put(e, F(21) + .16 * i, key(m - 12, .11), .16)
sad = [(0, 79, .3), (.27, 79, .3), (.54, 80, .3), (.81, 79, .3), (1.08, 75, .32)]                                                   # the hook in minor, slow
e += norm(gm(10, [(F(30) + t, m, d, 92) for t, m, d in sad] + [(F(30), 60, 1.3, 60), (F(30), 63, 1.3, 60)])) * .22 * np.where(tl < F(51), 1, 0)
put(e, F(51), kick, .5); a = F(58); L = COLD - a                                                                                     # a huge build-up ... to nothing
for j in range(12): put(e, a + L * j / 12, sn, .05 + .020 * j); put(e, a + L * j / 12, key((67, 69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86)[j], .07), .10 + .014 * j)
e += norm(gm(10, [(F(456) + .2 * i, m + 12, .3, 84) for i, m in enumerate((G5, G5))])) * .17; put(e, F(462), tong(392), .42); put(e, F(465), tong(330), .30)      # back to the phones ... one last tong
# ---- the boss ----
for i, (q, m) in enumerate(((310, 43), (316, 38))): put(e, F(q), boing(m, .5), .28); put(e, F(q), kick, .34)                            # two heavy steps
e += norm(play(58, [((310 - 156) / 6, 43, .8), ((316 - 156) / 6, 38, 1.2)], 0, 100, 1)) * .15
put(e, F(324), key(96, .06), .05)
if GYM: put(e, F(18), clank(55, 1.0), .5); put(e, F(HALT * FPS - 1), whistle(.42), .42); put(e, F(323), clank(79, .4), .20); put(e, F(325), clank(76, .4), .16); put(e, SAD, clank(48, 1.2), .6); put(e, SAD, kick, .9)      # a plate; the whistle; everybody grabs something; the bar comes back down
foot = np.zeros(N)
if GYM:                                                                      # five storeys, dancing
    for b in range(56, 68, 2): put(foot, T(b), boing(26, .6), .42); put(foot, T(b), kick, .55)
    for t, m in ((63, 94), (63.5, 97), (67, 97), (67.25, 99), (67.5, 102), (67.75, 106)): put(song, T(t), key(m, .1), .12)
for q, g in ((330, .34), (336, .42), (339, .48), (342, .54), (345, .60)): put(foot, F(q), wood(.9), .5 * g); put(foot, F(q), kick, 1.1 * g); put(foot, F(q), tong(262 if q < 339 else 294 if q < 345 else 330), .5 * g)       # his shoe
e += foot
# ---- the two lines, untouched apart from trimming ----
vox = np.zeros(N); say = []
for p, t, room_, g in ((V_OFF, .03, 1.24, .92), (V_SAD, F(30.5), F(51) - F(30.5), .85), (V_DANCE, F(51), 1.2, .98)):
    x = load(p); q = np.convolve(abs(x), np.ones(441) / 441, "same"); on = np.nonzero(q > .04 * q.max())[0]; x = x[max(0, on[0] - 400):on[-1] + 1500]; x[-600:] *= np.linspace(1, 0, 600)
    put(vox, t, norm(filt(x, 110)), g); say.append((round(t, 2), round(len(x) / SR, 2), "fits" if len(x) / SR <= room_ else f"LONG by {len(x) / SR - room_:.2f}"))
print("lines:", say)
# ---- mix ----
ir = rng.standard_normal(int(.22 * SR)) * np.exp(-np.linspace(0, 6, int(.22 * SR))); ir = filt(ir, 400) / np.sqrt((ir ** 2).sum()); m2 = 1 << int(np.ceil(np.log2(2 * N)))
wet = lambda x, g: x + g * np.fft.irfft(np.fft.rfft(x, m2) * np.fft.rfft(ir, m2), m2)[:N]
side = 1 - .45 * np.clip(np.convolve(abs(vox), np.ones(4410) / 4410, "same") * 5, 0, 1)
band = filt(wet(song, .10), 90, 7500) * (.6 + .4 * duck) * 1.1 + low * duck * .95 + drum * .85

def halt(b_, at, back):                                                      # a hand on the record. drum fill for the comeback stays
    i = int(at * SR); n = int(.42 * SR); u = np.arange(n) / n; pos = i + np.cumsum(1 - u); src = b_.copy(); src[i:i + 2 * n] = b_[i - int(4 * B * SR):i - int(4 * B * SR) + 2 * n]
    stop = np.interp(pos, np.arange(N), src); keep = int(back * SR); b_[i:keep] = 0; b_[i:i + n] = stop * (1 - u) ** .5


halt(band, HALT, T(31)); halt(band, SAD, T(51.5))
mix = band + e * side + wet(vox, .06) * .8
mix = filt(mix, 28); mix = np.tanh(mix * 1.25); mix *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); mix *= .89 / abs(mix).max()
db = lambda x: round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)), 1); cut = lambda p, q: db(mix[int(p * SR):int(q * SR)])
print("length", round(DUR, 2), "| lines", cut(.1, 1.1), cut(F(31), F(50)), cut(F(51), F(58)), "| build, 2 beats each", [cut(T(b), T(b + 2)) for b in range(-14, 0, 2)], "| first", [cut(T(b), T(b + 4)) for b in range(0, 24, 4)], "| boss", [cut(T(b), T(b + 1)) for b in range(24, 32)], "| second", [cut(T(b), T(b + 4)) for b in range(32, 48, 4)], "| third", [cut(T(b), T(b + 4)) for b in (52, 56)], "| end", cut(SAD + .5, T(51.5)))
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
