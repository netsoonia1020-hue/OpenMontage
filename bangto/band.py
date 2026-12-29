"""The band. Everything the songs of EP04 and later are made of; no tune in here, every episode writes its own.
songNN.py OUT.wav VOICE_OFF VOICE_SAD VOICE_DANCE SFX_DIR SOUNDFONT"""
import sys, wave, subprocess, tempfile
import numpy as np
import mido
SR, FPS = 44100, 15
out, V_OFF, V_SAD, V_DANCE, FX, SF = sys.argv[1:7]
rng = np.random.default_rng(8)
INS = []
F = lambda f: (f + sum((D - k) for a, k, D in INS if f >= a)) / FPS       # an old pose, in seconds
R = lambda a, g: F(a - 1) + (1 + g) / FPS if a else g / FPS               # g poses into the scene that was put in at pose a


def tempo(P, frames, drop, ins=()):
    """P poses to a beat, the length in poses, the pose the first beat of the tune falls on."""
    global B, DUR, N, tl, T, tr
    INS[:] = list(ins)
    B = P / FPS; DUR = (frames + sum(D - k for _, k, D in ins)) / FPS; N = int(round(DUR * SR)); tl = np.arange(N) / SR; T = lambda b: F(drop + b * P + 1e-6); tr = {k: np.zeros(N) for k in ("song", "low", "drum", "fx", "vox")}; return B, DUR, N, tl, T, tr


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



hz = lambda m: 440 * 2 ** ((m - 69) / 12)
nz = lambda d, lo, k, hi=None: norm(filt(rng.standard_normal(int(d * SR)), lo, hi) * np.exp(-np.linspace(0, k, int(d * SR))))
def tt(d): return np.arange(int(d * SR)) / SR
def mixdown(*q): y = np.zeros(max(len(x) for x, _ in q)); [y.__setitem__(slice(0, len(x)), y[:len(x)] + x * g) for x, g in q]; return y
def play(prog, notes, up=0, v=100, len_=.92): return norm(gm(prog, [(T(t), m + up, d * B * len_, v) for t, m, d in notes]))
def kick(deep=50, top=130, d=.30, k=11): t = tt(d); return np.sin(2 * np.pi * np.cumsum(deep + top * np.exp(-t * 42)) / SR) * np.exp(-t * k)
def saw(m, d, det=.12, cut=9000, dec=0.0, n=3, rel=.02):
    """n saws, slightly out of tune with each other: the sound of 1996."""
    t = tt(d); y = np.zeros(len(t))
    for i in range(n):
        f = hz(m + det * (i - (n - 1) / 2)); K = min(30, int(cut / f)) or 1
        for k in range(1, K + 1): y += np.sin(2 * np.pi * f * k * t + i * 2.1 * k) / k
    return norm(y) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / rel).clip(0) * np.exp(-t * dec)
def ding(m, d=.9): t = tt(d); f = hz(m); return norm(sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 6), (2.32, .45, 11), (4.25, .28, 18), (6.6, .12, 30))) * np.minimum(1, t / .001))
def tock(m, d=.20): t = tt(d); f = hz(m); return np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 70))) / SR) * np.exp(-t * 20) + .3 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 60)
def whoosh(d): x = rng.standard_normal(int(d * SR)); u = np.linspace(0, 1, len(x)); return norm((filt(x, 300, 900) * (1 - u) + filt(x, 1200, 4000) * u) * np.sin(np.pi * u) ** 2)
def rise(d, lo=300, hi=6000): x = rng.standard_normal(int(d * SR)); u = np.linspace(0, 1, len(x)); return norm((filt(x, lo, lo * 3) * (1 - u) + filt(x, hi / 3, hi) * u) * u ** 2)
def slide(a, b, d, k=3.0): t = tt(d); return np.sin(2 * np.pi * np.cumsum(hz(a + (b - a) * t / d)) / SR) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02) * np.exp(-t * k)
def voices(L):
    """L = [(file, pose, room in seconds, gain)]. Trimmed, checked against the room there is."""
    say = []
    for p, f, room, g in L:
        x = load(p); q = np.convolve(abs(x), np.ones(441) / 441, "same"); on = np.nonzero(q > .04 * q.max())[0]; x = x[max(0, on[0] - 400):on[-1] + 1500].copy(); x[-600:] *= np.linspace(1, 0, 600); put(tr["vox"], F(f), norm(filt(x, 110)), g); say.append((round(F(f), 2), round(len(x) / SR, 2), "fits" if len(x) / SR <= room else "LONG"))
    print("lines:", say)
def ducker(beats, depth=.45, d=.16):
    y = np.ones(N)
    for b in beats: i = int(T(b) * SR); n = int(d * SR); y[i:i + n] = np.minimum(y[i:i + n], 1 - depth + depth * np.linspace(0, 1, n))[:max(0, N - i)]
    return y
def stop(b_, f, back, keep_fill=0.0):
    """A hand on the record at pose f, nothing until pose back."""
    i = int(F(f) * SR); n = int(.40 * SR); u = np.arange(n) / n; pos = i + np.cumsum(1 - u); src = b_.copy(); k = int(4 * B * SR); src[i:i + 2 * n] = b_[i - k:i - k + 2 * n]; y = np.interp(pos, np.arange(N), src); j = int((F(back) - keep_fill) * SR); b_[i:j] = 0; b_[i:i + n] = y * (1 - u) ** .5
def master(band, stops=(), drive=1.25, marks=()):
    ir = rng.standard_normal(int(.22 * SR)) * np.exp(-np.linspace(0, 6, int(.22 * SR))); ir = filt(ir, 400) / np.sqrt((ir ** 2).sum()); m2 = 1 << int(np.ceil(np.log2(2 * N))); wet = lambda x, g: x + g * np.fft.irfft(np.fft.rfft(x, m2) * np.fft.rfft(ir, m2), m2)[:N]
    side = 1 - .45 * np.clip(np.convolve(abs(tr["vox"]), np.ones(4410) / 4410, "same") * 5, 0, 1); b_ = wet(band, .07)
    for q in stops: stop(b_, *q)
    x = np.tanh(filt(b_ * side + tr["fx"] * side + wet(tr["vox"], .06) * .8, 28) * drive); x *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); x *= .89 / abs(x).max()
    db = lambda p, q: round(float(20 * np.log10(np.sqrt((x[int(p * SR):int(q * SR)] ** 2).mean()) + 1e-9)), 1); print("length", round(DUR, 2), "all", db(0, DUR), "|", [(n, db(F(a), F(b))) for n, a, b in marks])
    with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
