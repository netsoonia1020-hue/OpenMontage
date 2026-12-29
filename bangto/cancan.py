"""EP01 music: Offenbach's galop (1858, public domain) as toy-box game music. 150 BPM, four on the floor, square lead + glockenspiel, root-fifth bounce.
Two spoken lines and nothing else sung.   cancan.py OUT.wav VOICE_OFF VOICE_SAD VOICE_DANCE SFX_DIR SOUNDFONT
Picture: reel01.py's EDIT, 288 frames at 15 fps, 6 frames = 1 beat, 19.2 s.
One tiny music box while two tomatoes dance alone; every passenger who cracks brings one more instrument; then everybody."""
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


# ---- the tune everybody knows ----
C5, D5, E5, F5, G5, A5, B5, C6 = 72, 74, 76, 77, 79, 81, 83, 84
BARS = [([(C5, 2)], "C"), ([(D5, .5), (F5, .5), (E5, .5), (D5, .5)], "C"), ([(G5, 1), (G5, 1)], "C"), ([(G5, .5), (A5, .5), (E5, .5), (F5, .5)], "C"),
        ([(D5, 1), (D5, 1)], "G"), ([(D5, .5), (F5, .5), (E5, .5), (D5, .5)], "G"), ([(C5, .5), (C6, .5), (B5, .5), (A5, .5)], "C"), ([(G5, .5), (F5, .5), (E5, .5), (D5, .5)], "G")]
TRI, ROOT = {"C": (60, 64, 67), "G": (59, 62, 65, 67)}, {"C": 36, "G": 43}
lead, chord, bass = [], [], []                                               # beats counted from the drop; the silence is -14 .. 0
for i, b in enumerate([0, 1, 2, 3, 4, 5, 8] + [0, 1, 2, 3, 4, 5, 6, 7, 0]):
    t0 = 2 * i - 14; notes, ch = BARS[b] if b < 8 else ([(67 + n, .25) for n in (0, 2, 4, 5, 7, 9, 11, 12)], "G"); t = t0
    if b == 0: notes = [(C5, 1), (C5, .5), (C5, .5)] if t0 else [(C5, .5), (G5, .5), (C6, .5), (C6, .5)]
    if t0 == 16: notes = [(C6, .5), (B5, .5), (C6, 1)]
    for m, d in notes: lead.append((t, m, d)); t += d
    for j in range(2):
        r = ROOT[ch]; fifth = r + (7 if ch == "C" else -5)
        if t0 + j >= -8: bass += [(t0 + j, (r, fifth)[j], .42), (t0 + j + .5, (r, fifth)[j] + 12, .30)]                              # aubergine
        if t0 + j >= -4: chord += [(t0 + j + .5, m, .22) for m in TRI[ch]] + ([(t0 + j + .75, m, .12) for m in TRI[ch]] if j else [])    # onion
song = np.zeros(N); low = np.zeros(N)
full = [q for q in lead if q[0] >= 0]
for t, m, d in full:
    put(song, T(t), pulse(m, d * B * .86, .25, 1.0), .21); put(song, T(t), pulse(m + 12, d * B * .55, .5), .035 if t < 8 else .06)
    if t >= 8: put(song, T(t) + .004, pulse(m - 5 if m % 12 in (7, 0) else m - 3 if m % 12 in (5, 2, 11) else m - 4, d * B * .8, .125), .075)      # a second voice underneath
    if t >= 12: put(song, T(t) + .2, pulse(m, d * B * .5, .125), .045)
for t, m, d in lead:
    if -6 <= t < 0: put(song, T(t), pulse(m, d * B * .8, .125), .05 + .018 * (t + 6))                                              # the game console wakes up
for prog, g, o, v in ((9, .30, 12, 104), (13, .17, 0, 100)): song += norm(gm(prog, [(T(t), m + o, d * B * .9, v) for t, m, d in full])) * g
song += norm(gm(10, [(T(t), m + 12, max(d, .5) * B, 100) for t, m, d in lead if t < 0])) * .30                                       # music box, all by itself at first
song += norm(gm(13, [(T(t), m, d * B, 96) for t, m, d in lead if -4 <= t < 0])) * .16
for t, m, d in chord: put(song, T(t), pulse(m, d * B, .5, dec=14), .055)
song += norm(gm(62, [(T(t), m, .10, 100) for t, m, d in chord if t >= 8])) * .11
for t, m, d in bass: put(low, T(t), boing(m, d * B), .40 if t % 1 == 0 else .20)
for t0, run in ((7.5, (91, 88)), (15, (88, 91, 95, 96))):
    for j, m in enumerate(run): put(song, T(t0 + .25 * j), pulse(m, .09, .125), .07)
# ---- drums ----
drum = np.zeros(N); tt = np.arange(int(.32 * SR)) / SR
kick = np.sin(2 * np.pi * np.cumsum(50 + 150 * np.exp(-tt * 42)) / SR) * np.exp(-tt * 10); nz = lambda d, lo, k: norm(filt(rng.standard_normal(int(d * SR)), lo) * np.exp(-np.linspace(0, k, int(d * SR))))
hat, ohat, sn, crash = nz(.04, 7000, 8), nz(.14, 6500, 6), nz(.15, 1500, 7), nz(1.3, 3500, 6)
clap = norm(sum(np.pad(nz(.13, 1100, 9), (o, 1323 - o)) for o in (0, 441, 926))); cl = load(f"{FX}/박수.wav"); real = shot("박수", max(0, abs(cl).argmax() / SR - .01), .22)
duck = np.ones(N)
for b in range(-6, 18):
    t = T(b); on_ = b >= 0
    if b >= -2:                                                              # kick: everybody
        put(drum, t, kick, .80 if on_ else .55); i = int(t * SR); n = int(.18 * SR); duck[i:i + n] = np.minimum(duck[i:i + n], .45 + .55 * np.linspace(0, 1, n))
    if b % 2: put(drum, t, clap, .34 if on_ else .22); put(drum, t, real, .14 if on_ else .10)       # leek: claps, hats, a knock on a watermelon
    for q in range(4): put(drum, T(b + q / 4), ohat if q == 2 else hat, (.05, .035, .10, .045)[q] * (1 if on_ else .9))
    put(drum, T(b + .5), shot("수박두드리기", 1.22, .22, 1.3), .20)
    if b % 4 == 3: put(drum, T(b + .75), shot("수박두드리기", 1.22, .20, 1.75), .20)
for q in range(8): put(drum, T(-1 + q / 8), sn, .07 + .025 * q)
for b in (7, 15):
    for q in range(4): put(drum, T(b + q / 4), sn, .10 + .06 * q)
for b, g in ((0, .22), (8, .15), (12, .12)): put(drum, T(b), crash, g)
# ---- before and after ----
e = np.zeros(N); rum = norm(filt(rng.standard_normal(N), None, 170)); e += rum * np.where(tl < F(51), .14, np.where((tl >= COLD) & (tl < T(-8)), .05, 0))
e += norm(gm(9, [(.02, 76, .3, 100), (.30, 72, .4, 100)])) * .18                                                                    # doors closing
put(e, F(18), kick, .95); put(e, F(18), sn, .22); put(e, F(18), boing(29, .35), .4)
for i, m in enumerate((72, 71, 70)): put(e, F(21) + .16 * i, pulse(m, .09, .5, dec=20), .10)
box = [(0, 72, .5), (.45, 74, .2), (.62, 77, .2), (.79, 75, .2), (.96, 74, .4)]                                                    # the tune in minor
e += norm(gm(10, [(F(30) + t, m, d, 96) for t, m, d in box] + [(F(30), 60, 1.3, 60), (F(30), 63, 1.3, 60), (F(30) + .79, 59, .6, 60)])) * .24 * np.where(tl < F(51), 1, 0)
put(e, F(51), kick, .5); a = F(58); L = COLD - a                                                                                     # a huge build-up ... to nothing
for j in range(12): put(e, a + L * j / 12, sn, .05 + .020 * j); put(e, a + L * j / 12, pulse((67, 69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86)[j], .07, .25), .05 + .012 * j)
n = int(L * SR); u = np.linspace(0, 1, n); put(e, a, filt(rng.standard_normal(n), 2500) * u ** 2, .06)
end = np.zeros(N); put(end, F(270), pulse(60, .10, .5, dec=20), 0.0)
e += norm(gm(10, [(F(276), C5 + 12, .3, 84), (F(279), C5 + 12, .2, 76)])) * .16                                                    # everyone looks at a phone ...
put(e, F(282), boing(36, .22), .55); put(e, F(284.5), boing(48, .16), .30)                                                          # ... one last twitch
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
band = wet(song, .10) * (.55 + .45 * duck) * 1.15 + low * duck * .95 + drum * .85
i = int(SAD * SR); n = int(.42 * SR); u = np.arange(n) / n; pos = i + np.cumsum(1 - u) ; stop = np.interp(pos, np.arange(N), np.concatenate([band[:i], band[i - int(4 * B * SR):i], np.zeros(N)])[:N]); band[i:] = 0; band[i:i + n] = stop * (1 - u) ** .5      # the brake grabs the record as well
mix = band + e * side + wet(vox, .06) * .8
mix = filt(mix, 28); mix = np.tanh(mix * 1.25); mix *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); mix *= .89 / abs(mix).max()
db = lambda x: round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)), 1); cut = lambda p, q: db(mix[int(p * SR):int(q * SR)])
print("length", round(DUR, 2), "| lines", cut(.1, 1.1), cut(F(31), F(50)), cut(F(51), F(58)), "| build, 2 beats each", [cut(T(b), T(b + 2)) for b in range(-14, 0, 2)], "| all", [cut(T(b), T(b + 3)) for b in range(0, 18, 3)], "| end", cut(SAD + .5, DUR))
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
