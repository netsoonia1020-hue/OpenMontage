"""Sound for EP01, locked to metroep.py's frames. Everything synthesised except the two voice lines (Supertonic, free, offline).
metrosound.py OUT.wav VOICE_DIR"""
import sys, wave
import numpy as np
from music import SR, BEAT, song, note, noise, add, hz
FR = 1 / 15
DUR = 26 * BEAT


def voice(p, up):
    with wave.open(p) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2") / 32768
    on = np.nonzero(abs(x) > 0.02)[0]; x = x[on[0]:on[-1]]
    n = int(len(x) / up * SR / sr)
    x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    return x / abs(x).max()


def put(b, t, x, g):
    i = int(t * SR); x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += x * g


if __name__ == "__main__":
    out, vd = sys.argv[1:3]
    b = np.zeros(int(round(DUR * SR))); t = np.arange(len(b)) / SR
    rng = np.random.default_rng(3)
    hum = np.convolve(rng.uniform(-1, 1, len(b)), np.ones(220) / 220, "same")            # train rumble
    b += hum * np.where((t < 3.2) | (t >= 9.6), 0.9, 0) * np.clip(1.2 - 0.25 * t * (t < 3.2), 0.4, 1)
    for k, n in enumerate(("E5", "C5", "E5", "C5")): put(b, 0.05 + k * .22, note(hz(n), .4, tri=True, dec=5), .16)      # doors closing
    put(b, 0.10, voice(vd + "/v_off_M1.wav", 1.42), .62)
    put(b, 15 * FR, noise(.22, 6), .10)                                                     # hiss
    put(b, 18 * FR, np.sin(2 * np.pi * 70 * np.arange(int(.2 * SR)) / SR) * np.exp(-np.arange(int(.2 * SR)) / SR * 18), .9)
    put(b, 18 * FR, noise(.10, 40, False), .5)                                              # 쾅
    for k in range(3): put(b, (23 + 3 * k) * FR, note(1900, .03, .5, dec=60), .05)          # three dots
    tw = np.arange(int(.95 * SR)) / SR                                                       # the stalk winds up
    ph = np.cumsum(5 + 26 * (tw / .95) ** 2) / SR
    put(b, 34 * FR, (np.sin(2 * np.pi * ph) > .3) * np.sin(2 * np.pi * np.cumsum(200 + 900 * (tw / .95) ** 2) / SR) * np.clip(tw * 2, 0, 1), .11)
    vm, vf = voice(vd + "/v_whatever_M1.wav", 1.45), voice(vd + "/v_whatever_F2.wav", 1.30)
    t0 = 3.2 - 0.04 - max(len(vm), len(vf)) / SR
    put(b, t0, vm, .50); put(b, t0, vf, .50)
    s = song(16, 4, 12); put(b, 3.2, s / abs(s).max(), .80)
    for k in (0, 2): put(b, 3.2 + (8 + k) * BEAT, sum(note(f, .30, .5, dec=2) for f in (415, 523)), .07)                # 빵빵
    e = 9.6                                                                                 # they missed the stop
    for k, (n, d) in enumerate((("E5", .16), ("D#5", .16), ("D5", .16), ("C#5", .34))): put(b, e + .02 + sum((.16, .16, .16)[:k]), note(hz(n), d, .5, .03, dec=2), .13)
    b *= np.clip(np.minimum(t * 200, (DUR - t) * 200), 0, 1)
    b = np.tanh(b * 1.1); b = b / abs(b).max() * .87
    print("whatever starts", round(t0, 2), "s, voices", [round(len(v) / SR, 2) for v in (vm, vf)], "rms by part", [round(float(np.sqrt((b[int(p * SR):int(q * SR)] ** 2).mean())), 3) for p, q in ((0, 1.2), (1.2, 2), (2, 3.2), (3.2, 9.6), (9.6, 10.4))])
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b * 32767).astype("<i2").tobytes())
