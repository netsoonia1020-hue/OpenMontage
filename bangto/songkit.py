"""The bits every song from EP11 on has in the same place, so that the ear knows where it is: the piano under the sad line, the thud on the shout, the wind-up."""
import band
from band import *


def signature(fx, SAD, WORD, BUILD, DROP, notes=(76, 74, 72, 69), roots=(45, 60, 64), snare=None, up=(64, 66, 68, 69, 71, 72, 74, 75), hits=12):
    a, w, b, d = F(SAD), F(WORD), F(BUILD), F(DROP); k = (w - a) / 1.53
    x = norm(gm(21, [(a + t * k, m, q, 72) for m, (t, q) in zip(notes, ((0, .42), (.32, .4), (.62, .34), (.88, .6)))] + [(a, roots[0], 1.4, 54), (a + .53 * k, roots[1], 1.0, 46), (a + k, roots[2], .7, 44)])) * .20 * np.where(band.tl < w, 1, 0); fx += x
    put(fx, w, kick(), .5); L = d - b; sn = snare if snare is not None else nz(.12, 1500, 24, 9000)
    for i in range(hits): put(fx, b + L * i / hits, sn, .10 + .02 * i)
    fx += norm(gm(81, [(b + L * i / len(up), m, .10, 96) for i, m in enumerate(up)])) * .10; put(fx, b, rise(L), .24)


def sup(m, d, cut=9000, dec=0.0): return norm(saw(m, d, .16, cut, dec, 5) + .4 * saw(m + 12, d, .10, cut, dec, 3))
def thud(f, fx, g=.8): put(fx, F(f), kick(36, 90, .5, 6), g)
def brass(fx, f, ms, d=.45, g=.24, prog=57): fx += norm(gm(prog, [(F(f), m, d, 106) for m in ms])) * g
def grid(P_):
    """P_ = [(from beat, to beat, notes, transpose)] -> tune, beats"""
    return [(a + t, m + u, min(d, e - a - t)) for a, e, n, u in P_ for t, m, d in n if t < e - a], [b for a, e, *_ in P_ for b in range(a, e)]
