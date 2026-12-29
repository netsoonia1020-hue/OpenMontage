"""EP01 song: "난 슬플 때 모르겠고 춤이나 추자". Minor-key trot over a four-on-the-floor, 150 BPM, locked to reel01.py's frames.
reelsong.py OUT.wav VOICE_DIR SFX_DIR SOUNDFONT      (voices and sound effects are the owner's; not in this repo)"""
import sys, os, wave, subprocess, tempfile
import numpy as np
import mido
from sing import SR, load, sing, squeeze, trim
B = 0.4; FR = 1 / 15; DUR = 264 * FR; DROP, SAD = 72 * FR, 240 * FR
out, VD, FX, SF = sys.argv[1:5]
N = int(round(DUR * SR)); rng = np.random.default_rng(4)
T = lambda beat: DROP + beat * B


def midi(prog, notes, chan=0, gain=.6, bend=None):
    """notes = [(time s, midi, length s, velocity)] played on a real sampled instrument."""
    ev = [(t, 1, n, v) for t, n, d, v in notes] + [(t + d, 0, n, 0) for t, n, d, v in notes]; ev.sort(key=lambda e: (e[0], e[1]))
    f = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); f.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=400000))
    tr.append(mido.Message("program_change", channel=chan, program=prog, time=0)); last = 0
    for t, on, n, v in ev:
        k = int(round(t / B * 480)); tr.append(mido.Message("note_on" if on else "note_off", channel=chan, note=int(n), velocity=int(v), time=max(0, k - last))); last = max(last, k)
    d = tempfile.mkdtemp(); f.save(d + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-R", "0", "-C", "0", "-g", str(gain), "-r", str(SR), "-F", d + "/a.wav", SF, d + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(d + "/a.wav") as w: x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2).mean(1) / 32768
    y = np.zeros(N); y[:min(N, len(x))] = x[:N]; return y


def put(b, t, x, g=1.0):
    i = int(round(t * SR)); j = max(0, -i); x = x[j:max(j, N - i)]; b[max(0, i):max(0, i) + len(x)] += x * g


def fx(name, a=0.0, d=None, up=1.0, fade=.02):
    """A cut from one of the drawing-channel sounds, tuned by speed."""
    x = load(f"{FX}/{name}.wav"); x = x[int(a * SR):int((a + d) * SR) if d else None]
    if up != 1: n = int(len(x) / up); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    x = x / (abs(x).max() + 1e-9); k = min(len(x), int(fade * SR)); x = x.copy(); x[-k:] *= np.linspace(1, 0, k); return x


def hit(name, d=.3, up=1.0, pre=.004):
    x = load(f"{FX}/{name}.wav"); p = int(abs(x).argmax()); lo = max(0, p - int(.05 * SR)); q = lo + int(np.nonzero(abs(x[lo:p + 1]) > .25 * abs(x[p]))[0][0])
    return fx(name, max(0, q / SR - pre), d * up, up, min(.08, d * up / 2))


def lowpass(x, hz):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (f / hz) ** 4), len(x))


def highpass(x, hz): return x - lowpass(x, hz)


def room(x, sec=.28, g=.16):
    n = int(sec * SR); ir = rng.standard_normal(n) * np.exp(-np.linspace(0, 6, n)); ir /= np.sqrt((ir ** 2).sum()); m = 1 << int(np.ceil(np.log2(len(x) + n)))
    return x + g * np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(highpass(ir, 300), m), m)[:len(x)]


def saw(m, d, det=.10):
    t = np.arange(int(d * SR)) / SR; y = sum(2 * ((440 * 2 ** ((m + q - 69) / 12) * t + p) % 1) - 1 for q, p in ((-det, 0), (0, .3), (det, .7)))
    return y / 3 * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02) * np.exp(-t * 2.2)


# ---------------- the tune ----------------
KEY = lambda bar: 2 if bar >= 5 else 0                               # the shameless trot key change
CH = [("m", 57), ("M", 53), ("M", 55), ("M7", 52), ("m", 57), ("m", 57), ("M7", 52)]
SONG = {0: [(69, 1), (69, .5), (72, .5), (71, 1), (69, 1)], 1: [(72, 1), (69, .5), (72, .5), (74, 1), (72, 1)],
        2: [(76, .5), (74, .5), (72, .5), (74, .5)] * 2, 3: [(71, 1), (72, .5), (71, .5), (68, 1), (69, 1)],
        4: [(76, .5), (76, .5), (76, .5), (74, .5), (72, .5), (71, .5), (69, 1)],
        5: [(69, 1), (72, 1), (76, 2)], 6: [(76, 1), (76, .5), (77, .5), (76, .75), (74, .25), (69, 1)]}
S6 = [(76, 1), (76, .5), (77, .5), (76, 1), (69, 1)]
lead, chop, bass, bells = [], [], [], []
for bar in range(7):
    k = KEY(bar); t = T(4 * bar); q, root = CH[bar]; tri = {"m": (0, 3, 7), "M": (0, 4, 7), "M7": (0, 4, 10)}[q]
    for m, d in SONG[bar]:
        lead.append((t, m + k, d * B * .85, 112)); bells.append((t, m + k + 12, d * B * .6, 90)); t += d * B
    for b in range(4):
        t0 = T(4 * bar + b); r = root + k - 24 + (0 if b % 2 == 0 else 7 if root - 24 + 7 < 45 else -5)
        bass += [(t0, r + 12, .17, 118), (t0 + B / 2, r + 24, .10, 92)]
        for n in tri: chop.append((t0 + B / 2, root + k + n + (12 if root < 55 else 0), .11, 92))
music = np.zeros(N)
for prog, notes, g in ((21, chop, .75), (58, [(t, n - 0, d, v) for t, n, d, v in bass], 1.0), (79, lead, .70), (13, bells, .55), (105, [(t, n - 12, d, v) for t, n, d, v in lead], .55)):
    y = midi(prog, notes); music += y / (abs(y).max() + 1e-9) * g * .30                       # accordion, tuba, ocarina, xylophone, banjo
for t, n, d, v in bass: put(music, t, lowpass(saw(n, max(d, .15), .06), 900), .26)
for t, n, d, v in lead:
    if t >= T(16): put(music, t, saw(n, d + .05), .10); put(music, t, saw(n + 12, d + .05), .05)
br = [(T(16) + .0, 69), (T(16) + .4, 72), (T(17) + .4, 76), (T(18) + .4, 74)]
y = midi(61, [(t, n + o, .22, 118) for t, n in br for o in (0, 3, 7)]); music += y / abs(y).max() * .22
# ---------------- drums: a drum kit plus the drawing channel's props ----------------
drum = np.zeros(N); tt = np.arange(int(.30 * SR)) / SR
kick = np.sin(2 * np.pi * np.cumsum(48 + 130 * np.exp(-tt * 38)) / SR) * np.exp(-tt * 11)
melon, clap, stick, stamp, hammer = hit("수박두드리기", .22, 1.35), hit("박수", .20, 1.0), hit("막대풍선", .16, 1.4), hit("도장", .2, 1.2), hit("페인트통", .16, 1.5)
hat = highpass(rng.standard_normal(int(.05 * SR)) * np.exp(-np.linspace(0, 9, int(.05 * SR))), 6000); hat /= abs(hat).max()
snare = highpass(rng.standard_normal(int(.16 * SR)) * np.exp(-np.linspace(0, 7, int(.16 * SR))), 1200); snare /= abs(snare).max()
duck = np.ones(N)
for b in range(28):
    t0 = T(b); put(drum, t0, kick, .85); i = int(t0 * SR); n = int(.22 * SR); duck[i:i + n] = np.minimum(duck[i:i + n], .35 + .65 * np.linspace(0, 1, n) ** .7)
    if b % 2: put(drum, t0, clap, .42); put(drum, t0, snare, .22)
    for h in (0, .5): put(drum, t0 + h * B, hat, .07 if h == 0 else .16)
    for h, u in ((.5, 1.0), (.75, 1.25)) if b % 4 in (1, 3) else ((.5, 1.0),): put(drum, t0 + h * B, fx("수박두드리기", 1.22, .24, 1.15 * u), .34)
    if b % 4 == 3: put(drum, t0 + .25 * B, stick, .22); put(drum, t0 + .75 * B, hammer, .16)
for b in (7, 15, 19, 27):
    for h in range(4): put(drum, T(b) + h * B / 4, snare, .10 + .05 * h)
# ---------------- voices ----------------
vox = np.zeros(N); v = lambda n: load(f"{VD}/{n}_0.wav"); WD, WM, WA = [1.1, .7, .8, 1, 1.3], [1, .8, 1, 1.2], [1, 1, 1.3]
sg = lambda who, line, notes, w, oct=0, **k: sing(v(f"{who}_{line}"), [(m + oct, d * B) for m, d in notes], weights=w, **k)
R, TO, CR = ("rella", 0), ("tori", -12), (("c1", -12), ("c2", 0), ("c3", 0))
for bar, lines in ((0, ((TO, .62), (R, .62))), (1, ((R, .74), (TO, .45))), (3, ((TO, .66), (R, .66)))):
    for (who, o), g in lines: put(vox, T(4 * bar) - .015, sg(who, "dance", SONG[bar], WD, o), g)
for h, (who, o) in enumerate((R, TO)): put(vox, T(8 + 2 * h) - .015, sg(who, "what", SONG[2][:4], WM, o, hold=.86), .86)
put(vox, T(16.5), sing(v("rella_train"), [(76, .2), (76, .2), (74, .4), (76, .2), (77, .2), (76, .4)], weights=[1, 1, 1, 1, 1, 1.3], natural=.35), .80)
for (who, o), g in ((R, .55), (TO, .55), *((c, .34) for c in CR)):
    for h, up in ((0, 1.0), (2, 1.12)):                                                       # a shout, twice, the second one higher
        y = squeeze(trim(v(f"{who}_all")), .03); y = y[:int(1.1 * SR)]; r = max(1.0, len(y) / (.74 * SR)) * up; y = np.interp(np.arange(0, len(y) - 1, r), np.arange(len(y)), y)
        put(vox, T(20 + h) + (.012 * int(who[1]) if who[0] == "c" else 0), y / abs(y).max(), g * 1.05)
    put(vox, T(24) - .015 + (.010 * int(who[1]) if who[0] == "c" else 0), sg(who, "dance", [(m + 2, d) for m, d in S6], WD, o if who != "rella" else 0), g)
fit = lambda x, d: (lambda x: np.interp(np.linspace(0, len(x) - 1, int(min(len(x), d * SR))), np.arange(len(x)), x) / abs(x).max())(trim(x))
speak = np.zeros(N)
put(speak, .02, sing(v("tori_off"), [(62, .20), (66, .20), (69, .20), (66, .16), (71, .26)], natural=.6, weights=[.9, .7, 1, 1, 1.3]), .85)
put(speak, 31 * FR, sing(squeeze(v("tori_sad")), [(57, .34), (60, .30), (59, .24), (57, .40)], form=1.06, weights=[1.3, 1, .9, 1.2], vib=.7, natural=.25), .85)
put(speak, 51 * FR, sg("rella", "what", [(69, .35), (71, .35), (72, .35), (76, .55)], WM, 0, natural=.3), .92)
for who, o in (R, TO): put(speak, 60 * FR, sing(v(f"{who}_dance"), [(69 + o, .18), (71 + o, .12), (72 + o, .12), (74 + o, .17), (76 + o, .20)], weights=WD, natural=.2), .62)
put(speak, 253 * FR, sg("rella", "what", [(69, .4), (71, .35), (72, .4), (76, .6)], WM, 0, natural=.3), .9)
# ---------------- everything around the song ----------------
e = np.zeros(N)
rum = lowpass(rng.standard_normal(N), 160); rum /= abs(rum).max(); tl = np.arange(N) / SR
e += rum * np.where(tl < 3.4, .30, np.where((tl >= SAD) & (tl < 252 * FR), .16, 0))
bellx = lambda m, d=.5: midi(9, [(0, m, d, 110)])[:int(1.2 * SR)]
for i, m in enumerate((76, 72)): put(e, .02 + .30 * i, bellx(m), 1.0)
put(e, 14 * FR, fx("제동", .1, 1.0, 1.6, .3), .10); put(e, 18 * FR, kick, 1.0); put(e, 18 * FR, hit("도장", .35, .8), .8); put(e, 18 * FR, hit("막대풍선", .2, .8), .5)
for i in range(3): put(e, (22 + 2.5 * i) * FR, hit("딸깍", .10, 1.6), .28)
y = midi(40, [(2.0, 69, .62, 80), (2.62, 68, .30, 84), (2.92, 64, .5, 80)]) + .5 * midi(0, [(2.0, 45, 1.3, 60), (2.04, 52, 1.3, 55), (2.08, 60, 1.3, 55)]); y[int(3.38 * SR):] *= 0; e += y / abs(y).max() * .34      # world's smallest violin
put(e, 51 * FR, hit("전등", .35, .8), .7); put(e, 51 * FR, kick, .6)
n = int((DROP - 56 * FR) * SR); u = np.linspace(0, 1, n); put(e, 56 * FR, np.sin(2 * np.pi * np.cumsum(180 + 1500 * u ** 2) / SR) * (np.sin(2 * np.pi * np.cumsum(5 + 24 * u ** 2) / SR) > 0) * u, .13)      # the stalk winding up
put(e, 56 * FR, highpass(rng.standard_normal(n), 2500) * u ** 2, .035)
for i in range(4): put(e, (66 + 1.5 * i) * FR, snare, .12 + .05 * i)
crash = highpass(rng.standard_normal(int(1.4 * SR)) * np.exp(-np.linspace(0, 6, int(1.4 * SR))), 3000); crash /= abs(crash).max()
for b in (0, 8, 16, 20, 24): put(e, T(b), crash, .22 if b in (0, 20) else .12)
frog = fx("개구리", 5.12, .16, .9)
for b in (9.75, 11.75, 13.5, 13.75): put(e, T(b), frog, .34)                                     # the audience answers
for b in (18.5, 19, 19.5): put(e, T(b), fx("경적_택시", .35, .15, 1.12), .30)
put(e, T(16), fx("뱃고동", .55, .7, 1.33, .2), .22); put(e, T(3.5), hit("반짝", .5, 1.0), .16); put(e, T(15.5), hit("반지", .5), .14)
put(e, T(20), fx("함성", .5, 3.2, 1.15, .5), .20)
put(e, SAD, fx("제동", .1, 1.2, 1.9, .4), .22)                                                  # emergency brake: record scratch, silence
n = int(.28 * SR); u = np.linspace(0, 1, n); put(e, SAD, np.sin(2 * np.pi * np.cumsum(900 * np.exp(-u * 3.2)) / SR) * np.exp(-u * 3), .42)
for i in range(3): put(e, SAD + .30 + .12 * i, hit("딸깍", .08, 1.4 + .2 * i), .22)
y = midi(58, [(16.36, 57, .15, 90), (16.52, 56, .15, 90), (16.68, 55, .14, 90)]); e += y / abs(y).max() * .22
# ---------------- mix ----------------
gate = (tl >= DROP - .01) & (tl < SAD); band = room(music, .22, .10) * duck * np.where(gate, 1, 0)
vx = highpass(vox, 130); vx = np.tanh(vx * 1.5) / 1.1; vduck = 1 - .32 * np.clip(np.convolve(abs(vx), np.ones(2205) / 2205, "same") * 6, 0, 1)
mix = band * vduck * 1.0 + drum * .92 * np.where(tl < SAD, 1, 0) + room(vx, .20, .10) * .92 + room(speak, .16, .08) * np.where(tl < DROP, .95, .95) + e
mix *= np.clip(np.minimum(tl * 300, (DUR - tl) * 300), 0, 1); mix = highpass(mix, 28); mix = np.tanh(mix * 1.15); mix *= .89 / abs(mix).max()
db = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
print("loudness: intro", db(mix[:int(1.1 * SR)]), "sad", db(mix[int(2 * SR):int(3.3 * SR)]), "drop bars", [db(mix[int(T(4 * b) * SR):int(T(4 * b + 4) * SR)]) for b in range(7)], "end", db(mix[int(SAD * SR):]), "| voice over band", round(db(vx[int(T(0) * SR):int(T(16) * SR)] * .92) - db(band[int(T(0) * SR):int(T(16) * SR)]), 1))
with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
with wave.open(out[:-4] + "_vox.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(room(vx, .2, .1) + speak, -1, 1) * 32767).astype("<i2").tobytes())
