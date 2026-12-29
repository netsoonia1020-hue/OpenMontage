"""Make a spoken line sing: find the syllables, stretch them onto notes, replace the pitch (WORLD vocoder), nudge the formants up so it stays small and silly."""
import wave
import numpy as np
import pyworld as pw
SR = 44100


def load(p, sr=SR):
    with wave.open(p) as w: r, c = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, c).mean(1) / 32768
    if r != sr: n = int(len(x) * sr / r); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    return x


def trim(x, th=0.03):
    e = np.convolve(abs(x), np.ones(441) / 441, "same"); on = np.nonzero(e > th * e.max())[0]
    return x[max(0, on[0] - 300):on[-1] + 600]


def squeeze(x, gap=0.05):
    """Drop long pauses inside a line."""
    e = np.convolve(abs(x), np.ones(882) / 882, "same"); q = e < 0.035 * e.max(); keep = np.ones(len(x), bool); i = 0
    while i < len(x):
        if q[i]:
            j = i
            while j < len(x) and q[j]: j += 1
            if j - i > gap * SR: keep[i + int(gap * SR):j] = False
            i = j
        else: i += 1
    return x[keep]


def syllables(sp, n, weights=None):
    """Cut points of n syllables: strongest spectral change near where each boundary is expected."""
    L = np.log(sp[:, ::16] + 1e-9); T = len(L); w = 3
    nov = np.array([np.abs(L[min(T - 1, i + w)] - L[max(0, i - w)]).mean() for i in range(T)]); nov /= nov.max()
    e = np.log(sp.sum(1) + 1e-9); e = (e - e.min()) / (np.ptp(e) + 1e-9)
    W = np.cumsum(weights or [1] * n) / sum(weights or [1] * n) * T; score = nov + 0.7 * (1 - e)
    best = {0: (0.0, [0])}
    for k in range(n - 1):
        new = {}
        for p, (s, path) in best.items():
            for c in range(p + int(.45 * T / n), min(T - 8, p + int(1.9 * T / n))):
                v = s + score[c] - 1.6 * ((c - W[k]) / (T / n)) ** 2
                if c not in new or v > new[c][0]: new[c] = (v, path + [c])
        best = new
    s, path = max(best.values(), key=lambda q: q[0])
    return path + [T]


def sing(x, notes, form=1.10, weights=None, vib=0.25, hold=0.92, natural=0.0):
    """notes = [(midi, seconds)], one per syllable. natural 0..1 keeps some of the speaker's own melody."""
    x = trim(x).astype(np.float64); f0, t = pw.harvest(x, SR, f0_floor=90, f0_ceil=800, frame_period=5); sp = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR)
    cut = syllables(sp, len(notes), weights); src, hz = [], []; prev = notes[0][0] - 2.0
    voiced = f0 > 0; med = np.median(f0[voiced])
    for (m, d), a, b in zip(notes, cut, cut[1:]):
        N = max(2, int(round(d / .005))); n = int(N * hold); L = b - a; head = min(int(.42 * L), int(.5 * n))      # consonant at natural speed, vowel stretched
        tail = min(int(.12 * L), n - head); mid = n - head - tail
        q = np.concatenate([np.arange(head), np.linspace(head, L - tail, max(1, mid), endpoint=False) if mid > 0 else [], np.linspace(L - tail, L - 1, max(1, tail))])
        q = np.concatenate([q[:N], np.full(max(0, N - len(q)), np.nan)]); src.append(a + q)
        k = np.arange(N) * .005; g = m + (prev - m) * np.exp(-k / .022) + vib * np.sin(2 * np.pi * 6 * k) * np.clip((k - .18) * 6, 0, 1); hz.append(440 * 2 ** ((g - 69) / 12)); prev = m
    src, hz = np.concatenate(src), np.concatenate(hz); gate = ~np.isnan(src); i = np.clip(np.nan_to_num(src), 0, len(f0) - 1); lo = np.floor(i).astype(int); hi = np.minimum(lo + 1, len(f0) - 1); u = (i - lo)[:, None]
    S = sp[lo] * (1 - u) + sp[hi] * u; A = ap[lo] * (1 - u) + ap[hi] * u; v = voiced[lo]
    ax = np.arange(S.shape[1]); S = np.array([np.interp(ax / form, ax, r) for r in S])
    own = np.where(v, f0[lo] / med, 1.0) ** natural
    S[~gate] *= 1e-6; y = pw.synthesize(np.where(v & gate, hz * own, 0.0), np.ascontiguousarray(S), np.ascontiguousarray(A), SR, 5)
    return y / (abs(y).max() + 1e-9)


def pitch(x):
    f0, _ = pw.harvest(np.asarray(x, float), SR, f0_floor=90, f0_ceil=1000, frame_period=5); return f0
