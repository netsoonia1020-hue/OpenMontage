"""EP01 music: our own two-bar hook (sol sol la-sol mi do / re re mi-re do), 150 BPM, played over and over and never developed. That is the point.
Two spoken lines, nothing sung.   hook.py OUT.wav VOICE_OFF VOICE_SAD VOICE_DANCE SFX_DIR SOUNDFONT
Picture: reel01.py's EDIT, 288 frames at 15 fps, 6 frames = 1 beat, 19.2 s.
A lonely music box; then the passengers play the hook between them (tumbler, phone keys, grab handles); then the whole car."""
import sys, wave, subprocess, tempfile
import numpy as np
import mido
SR, FPS = 44100, 15
B = 6 / FPS
F = lambda f: f / FPS                                                       # position in the edit, in frames
COLD, DROP, SAD, DUR = F(72), F(156), F(264), F(288)                        # silence, everybody, emergency brake, loop
out, V_OFF, V_SAD, V_DANCE, FX, SF = sys.argv[1:7]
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
full = [(b + t, m, d) for b in (0, 8) for t, m, d in HOOK] + [(16, C5, .5), (16.5, G5, .5), (17, C5 + 12, 1)]
song, low, drum = np.zeros(N), np.zeros(N), np.zeros(N)
play = lambda prog, notes, up=0, v=100, len_=.92: norm(gm(prog, [(T(t), m + up, d * B * len_, v) for t, m, d in notes]))
# alone: the hook at a crawl on a music box, giving up half way
song += play(10, [(-14, G5, .5), (-13.5, G5, .5), (-13, A5, .5), (-12.5, G5, .5), (-12, E5, 1), (-11, D5, .5), (-10.5, 75, .5)], 12) * .34
# tumbler: tong tong tong tong
wood = lambda up, d=.12: norm(shot("수박두드리기", 1.22, d, up)); tb = np.arange(int(.16 * SR)) / SR
tong = lambda f: np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-tb * 70))) / SR) * np.exp(-tb * 24) + .25 * np.sin(2 * np.pi * f * 2.7 * tb) * np.exp(-tb * 60)
for t, f in ((-8, 392), (-7.5, 392), (-7, 440), (-6.5, 392)): put(drum, T(t), tong(f), .62); put(drum, T(t), wood(1.4), .16)
for b in range(-6, 18):
    g = .20 if b < 0 else .15
    for q, f in ((0, 392), (.5, 294), (.75, 330)) if b % 2 == 0 else ((0, 392), (.5, 440)): put(drum, T(b + q), tong(f), g)
# phone keys: tti-tti-tti-tti (two sines per key, like the real thing)
def key(m, d, n_=1.0):
    n = int(d * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12); return (np.sin(2 * np.pi * f * t) + .55 * np.sin(2 * np.pi * f * 1.5 * t) + .18 * np.sin(2 * np.pi * f * 2 * t)) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02) * .5
for t, m in ((-6, G5), (-5.5, G5), (-5, A5), (-4.5, G5)): put(song, T(t), key(m, .15), .52)
for t, m, d in full: put(song, T(t), key(m, min(.13, d * B * .8)), .13)
# grab handles: ttaeng ... ttaeng
bell = [(-4, E5, 1), (-3, C5, 1)]; song += play(9, bell, 12, 112) * .46 + play(14, bell, 0, 90) * .22
# all four, holding their breath
run = [(-2, D5, .5), (-1.5, D5, .5), (-1, E5, .5), (-.5, D5, .5)]; song += play(9, run, 12) * .26 + play(13, run) * .26
for t, m, d in run: put(song, T(t), key(m, .14), .30); put(drum, T(t), tong(392), .4)
# ---- the whole car: wobbly recorder, xylophone, tuba. cheap and proud of it ----
song += play(74, full, 0, 110, .86) * .50 + play(13, full, 0, 112) * .40 + play(9, [q for q in full if q[2] >= .5], 12, 96) * .20
second = [(t, m - (3 if m % 12 in (7, 0, 2) else 4 if m % 12 in (4, 9) else 5), d) for t, m, d in full if t >= 8]; song += play(75, second, 0, 96, .8) * .20 + play(13, second, 0, 90) * .14
song += play(61, [(t, m, .22) for t, m, d in full if t >= 8 and t % 1 == 0], -12, 96, 1) * .16                                  # the brass section wakes up for the second time round
tuba, uke = [], []
for b in range(18):
    ch = "C" if b >= 16 else CH[b % 8][0]; r = ROOT[ch]; r += 12 if r < 40 else 0
    tuba.append((b, r if b % 2 == 0 else r - 5, .55)); tuba += [(b + .75, r - 5 + 12, .2)] if b % 4 == 3 else []; uke += [(b + .5, m, .3) for m in TRI[ch]]
low += play(58, tuba, 0, 112, 1) * .55
for t, m, d in tuba: put(low, T(t), boing(m, d * B), .26)
song += play(24, uke, 12, 100, 1) * .24 + play(45, uke, 0, 100, 1) * .22
for t, m in ((3, 88), (3.5, 91), (7, 88), (11, 88), (11.5, 91), (11.75, 96), (15, 91), (15.5, 96)): put(song, T(t), key(m, .10), .10)      # the phone has to have the last word
# ---- drums ----
tt = np.arange(int(.32 * SR)) / SR
kick = np.sin(2 * np.pi * np.cumsum(48 + 120 * np.exp(-tt * 40)) / SR) * np.exp(-tt * 10); nz = lambda d, lo, k, hi=None: norm(filt(rng.standard_normal(int(d * SR)), lo, hi) * np.exp(-np.linspace(0, k, int(d * SR))))
hat, sn, crash = nz(.05, 5200, 8, 11000), nz(.13, 900, 7, 6000), nz(1.1, 2500, 6, 9000)
clap = norm(sum(np.pad(nz(.12, 700, 9, 4500), (o, 1323 - o)) for o in (0, 441, 926))); cl = load(f"{FX}/박수.wav"); real = shot("박수", max(0, abs(cl).argmax() / SR - .01), .22)
duck = np.ones(N)
for b in range(18):
    t = T(b); put(drum, t, kick, .85); i = int(t * SR); n = int(.16 * SR); duck[i:i + n] = np.minimum(duck[i:i + n], .55 + .45 * np.linspace(0, 1, n))
    if b % 2: put(drum, t, clap, .40); put(drum, t, real, .26)
    if b >= 8 and b % 4 == 3: put(drum, T(b + .5), clap, .28)
    for q in range(4): put(drum, T(b + q / 4), hat, (.03, .02, .07, .03)[q])
for q in range(8): put(drum, T(-1 + q / 8), sn, .05 + .03 * q)
for b in (7, 15): [put(drum, T(b + q / 4), sn, .10 + .05 * q) for q in range(4)]
put(drum, T(0), crash, .22); put(drum, T(8), crash, .14); put(drum, T(16), crash, .10)
# ---- before and after ----
e = np.zeros(N); rum = norm(filt(rng.standard_normal(N), None, 170)); e += rum * np.where(tl < F(51), .13, np.where((tl >= COLD) & (tl < T(-8)), .05, 0))
e += norm(gm(9, [(.02, 76, .3, 100), (.30, 72, .4, 100)])) * .16                                                                    # doors closing
put(e, F(18), kick, .95); put(e, F(18), sn, .22); put(e, F(18), boing(29, .35), .4)
for i, m in enumerate((72, 71, 70)): put(e, F(21) + .16 * i, key(m - 12, .11), .16)
sad = [(0, 79, .3), (.27, 79, .3), (.54, 80, .3), (.81, 79, .3), (1.08, 75, .32)]                                                   # the hook in minor, slow
e += norm(gm(10, [(F(30) + t, m, d, 92) for t, m, d in sad] + [(F(30), 60, 1.3, 60), (F(30), 63, 1.3, 60)])) * .22 * np.where(tl < F(51), 1, 0)
put(e, F(51), kick, .5); a = F(58); L = COLD - a                                                                                     # a huge build-up ... to nothing
for j in range(12): put(e, a + L * j / 12, sn, .05 + .020 * j); put(e, a + L * j / 12, key((67, 69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86)[j], .07), .10 + .014 * j)
e += norm(gm(10, [(F(276) + .2 * i, m + 12, .3, 84) for i, m in enumerate((G5, G5))])) * .17; put(e, F(282), tong(392), .42); put(e, F(285), tong(330), .30)      # back to the phones ... one last tong
# ---- the two lines, untouched apart from trimming ----
vox = np.zeros(N); say = []
for p, t, room_, g in ((V_OFF, .08, 1.12, .92), (V_SAD, F(30.5), F(51) - F(30.5), .85), (V_DANCE, F(51), 1.2, .98)):
    x = load(p); q = np.convolve(abs(x), np.ones(441) / 441, "same"); on = np.nonzero(q > .04 * q.max())[0]; x = x[max(0, on[0] - 400):on[-1] + 1500]; x[-600:] *= np.linspace(1, 0, 600)
    put(vox, t, norm(filt(x, 110)), g); say.append((round(t, 2), round(len(x) / SR, 2), "fits" if len(x) / SR <= room_ else f"LONG by {len(x) / SR - room_:.2f}"))
print("lines:", say)
# ---- mix ----
ir = rng.standard_normal(int(.22 * SR)) * np.exp(-np.linspace(0, 6, int(.22 * SR))); ir = filt(ir, 400) / np.sqrt((ir ** 2).sum()); m2 = 1 << int(np.ceil(np.log2(2 * N)))
wet = lambda x, g: x + g * np.fft.irfft(np.fft.rfft(x, m2) * np.fft.rfft(ir, m2), m2)[:N]
side = 1 - .45 * np.clip(np.convolve(abs(vox), np.ones(4410) / 4410, "same") * 5, 0, 1)
band = filt(wet(song, .10), 90, 7500) * (.6 + .4 * duck) * 1.1 + low * duck * .95 + drum * .85
i = int(SAD * SR); n = int(.42 * SR); u = np.arange(n) / n; pos = i + np.cumsum(1 - u) ; stop = np.interp(pos, np.arange(N), np.concatenate([band[:i], band[i - int(4 * B * SR):i], np.zeros(N)])[:N]); band[i:] = 0; band[i:i + n] = stop * (1 - u) ** .5      # the brake grabs the record as well
mix = band + e * side + wet(vox, .06) * .8
mix = filt(mix, 28); mix = np.tanh(mix * 1.25); mix *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); mix *= .89 / abs(mix).max()
db = lambda x: round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)), 1); cut = lambda p, q: db(mix[int(p * SR):int(q * SR)])
print("length", round(DUR, 2), "| lines", cut(.1, 1.1), cut(F(31), F(50)), cut(F(51), F(58)), "| build, 2 beats each", [cut(T(b), T(b + 2)) for b in range(-14, 0, 2)], "| all", [cut(T(b), T(b + 3)) for b in range(0, 18, 3)], "| end", cut(SAD + .5, DUR))
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
