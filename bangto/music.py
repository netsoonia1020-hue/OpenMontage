"""꼭지송: original 150 BPM chiptune 뽕짝, synthesised from scratch (no samples, no third-party audio)."""
import sys, wave
import numpy as np
SR, BEAT = 44100, 0.4
N = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}
hz = lambda s: 440 * 2 ** ((N[s[:-1]] + 12 * (int(s[-1]) + 1) - 69) / 12)
rng = np.random.default_rng(7)


def note(f, d, duty=0.25, vib=0.0, slide=0.0, tri=False, dec=3.0):
    t = np.arange(int(d * SR)) / SR
    fr = f * (1 + slide * np.exp(-t * 28)) * (1 + vib * np.sin(2 * np.pi * 6.5 * t) * np.clip(t * 9, 0, 1))
    ph = np.cumsum(fr) / SR % 1
    w = 4 * abs(ph - 0.5) - 1 if tri else np.where(ph < duty, 1.0, -1.0) - (2 * duty - 1)
    return w * np.exp(-t * dec) * np.clip(t * 400, 0, 1) * np.clip((d - t) * 120, 0, 1)


def add(buf, t, x, g):
    i = int(round(t * SR)); idx = (i + np.arange(len(x))) % len(buf)      # wraps: seamless loop
    np.add.at(buf, idx, x * g)


def kick():
    t = np.arange(int(.16 * SR)) / SR
    return np.sin(2 * np.pi * (48 * t + 16 * (1 - np.exp(-t * 32)) / 3.2)) * np.exp(-t * 17)


def noise(d, dec, hp=True):
    x = rng.uniform(-1, 1, int(d * SR)); t = np.arange(len(x)) / SR
    return (np.diff(x, prepend=0) if hp else x) * np.exp(-t * dec)


def song(beats=8, bum=4, heli=6, dream=None):
    b = np.zeros(int(round(beats * BEAT * SR)))
    lead = ["E5", "E5", "G5", "E5", "D5", "C5", "A4", None, "C5", "D5", "E5", "A5", "G5", "E5", "D5", "B4"]
    bass = [("A2", "E3"), ("A2", "E3"), ("F2", "C3"), ("G2", "D3")]
    chord = [("A4", "C5", "E5"), ("A4", "C5", "E5"), ("A4", "C5", "F5"), ("B4", "D5", "G5")]
    for i in range(beats * 2):
        t, n = i * BEAT / 2, lead[i % 16]
        if n:
            add(b, t, note(hz(n), .19, .25, .012, -.09 if i % 4 == 0 else 0), .17)
            add(b, t + .1, note(hz(n) * 2, .10, .5, dec=12), .045)
    for k in range(beats):
        t, (lo, hi), ch = k * BEAT, bass[k // 2 % 4], chord[k // 2 % 4]
        add(b, t, kick(), .62)
        add(b, t, note(hz(lo), .17, tri=True, dec=4), .42)                     # 쿵
        add(b, t + BEAT / 2, note(hz(hi), .13, tri=True, dec=6), .30)          # 짝
        for c in ch: add(b, t + BEAT / 2, note(hz(c), .09, .125, dec=14), .06)
        add(b, t + BEAT / 2, noise(.05, 90), .16)
        if k % 2: add(b, t, noise(.13, 26, False), .20)
    for j, f in enumerate((1200, 1500, 1200, 1800)):                          # 엉덩이 뿅뿅
        add(b, (bum + j / 2) * BEAT, note(f, .07, .5, slide=.5, dec=18), .07)
    t = np.arange(int(.75 * SR)) / SR                                         # 헬리콥터
    add(b, heli * BEAT, noise(.75, .5, False) * (np.sin(2 * np.pi * 22 * t) > .2) * np.clip(t * 4, 0, 1) * np.clip((.75 - t) * 8, 0, 1), .07)
    b = np.tanh(b * 1.25)
    if dream:                                                                 # 아련 구간: muffled, echoing, sparkly
        i0, i1 = (int(x * BEAT * SR) for x in dream)
        f = np.fft.rfft(b); q = np.fft.rfftfreq(len(b), 1 / SR)
        d = np.fft.irfft(f / (1 + (q / 420) ** 4), len(b))
        for k, g in ((0.13, .5), (0.27, .32), (0.41, .2)): d = d + np.roll(d, int(k * SR)) * g
        for j, n in enumerate(["A5", "C6", "E6", "A6", "G6", "E6", "C6", "E6"] * 2):
            t = dream[0] * BEAT + j * BEAT / 4
            if t < dream[1] * BEAT - .1: add(d, t, note(hz(n), .5, tri=True, dec=7), .16)
        e = np.zeros(len(b)); r = int(.02 * SR); e[i0:i1] = 1
        e = np.convolve(e, np.ones(r) / r, "same")
        b = b * (1 - e) + d * .9 * e
        add(b, dream[1] * BEAT - .04, note(700, .16, .5, slide=1.2, dec=16), .3)   # 메롱 뿅
    return b


if __name__ == "__main__":
    x = np.tile(song(16, 4, 12, (8, 11.5)) if len(sys.argv) > 3 else song(), int(sys.argv[2])); x = x / abs(x).max() * .85
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
