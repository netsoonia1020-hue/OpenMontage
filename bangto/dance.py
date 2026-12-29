"""The moves both of them know, shared by every episode from EP03 on. 6 poses = 1 beat. f counts poses."""
import math
from ep01 import parse
sin, cos, pi = math.sin, math.cos, math.pi
SM = [.88, .96, 1.04, 1.06, 1.02, .95]; HOP6 = [0, .08, .17, .19, .11, .01]; FL = (1, -1)
lerp = lambda a, b, t: a + (b - a) * max(0, min(1, t))
mix = lambda p, q, u: tuple(lerp(i, j, u) for i, j in zip(p, q))
snap = lambda r, n=3: 1 - (1 - max(0, min(1, r / n))) ** 3
over = lambda r, n=5: 1 - math.exp(-3.2 * max(0, r) / n) * cos(2.6 * max(0, r) / n)          # arrives, goes a little too far, comes back
say = lambda f, on, off: on if (f // 2) % 2 == 0 else off
since = lambda f, Q: min([f - q for q in Q if q <= f] or [99])
cyc = lambda T, x: lerp(T[int(x % 6)], T[(int(x % 6) + 1) % 6], x % 1)
UP, DOWN = dict(hands=((-1.4, -.4, 1.05), (1.4, -.4, 1.05))), dict(hands=((-1.5, -.4, .15), (1.5, -.4, .15)))


def swing(f):
    """One arm up, one down, two beats to each side."""
    t = sin(f * 2 * pi / 24); return dict(squash=SM[f % 6], sway=.20 * t, lean=.22 * t, twist=.20 * t, hands=((-1.5, -.3, .65 - .55 * t), (1.5, -.3, .65 + .55 * t)), feet=((0, 0, .10 * max(0, t), 0), (0, 0, .10 * max(0, -t), 0)))


def wave(f):
    """Both arms up, like the last song at a concert."""
    t = sin(f * 2 * pi / 24); return dict(squash=SM[f % 6], sway=.16 * t, lean=.26 * t, twist=0, hands=((-1.2 + .45 * t, -.2, 1.15 - .15 * t), (1.2 + .45 * t, -.2, 1.15 + .15 * t)))


def leap(f):
    """One proper jump every two beats."""
    u = f / 2; h = cyc([0, .22, .44, .50, .34, .10], u); return dict(squash=cyc([.72, 1.02, 1.10, 1.08, 1.03, .90], u), hop=h, lean=.10 * sin(f * 2 * pi / 24), twist=0, hands=((-1.35, -.2, .55 + 1.1 * h), (1.35, -.2, .55 + 1.1 * h)), feet=((-.07 * (h > .1), 0, 0, 0), (.07 * (h > .1), 0, 0, 0)))


def booty(f):
    t = sin(f * 2 * pi / 12); return dict(squash=SM[f % 6], twist=.25 * t, sway=.16 * t, lean=.18 * t, pitch=-.16, hands=((-1.6, 0, .55), (1.6, 0, .55)))


def kick(f):
    """Leans right back and throws a foot at the camera, one side then the other. Two beats each."""
    u = (f % 12) / 12; e = sin(pi * min(1, u * 1.5)); d = 1 if (f // 12) % 2 else -1; a, b = (0, -.42 * e, .34 * e, 0), (0, 0, 0, 0)
    return dict(squash=1 + .08 * e, hop=.10 * e, lean=-.20 * d * e, twist=.18 * d * e, pitch=-.20 * e, hands=((-1.5, -.2, .3 + .8 * e * (d > 0)), (1.5, -.2, .3 + .8 * e * (d < 0))), feet=(a, b) if d < 0 else (b, a))


def spins(t0, build, cold, drop, party):
    """Angle of the stalk: still, creeping, helicopter."""
    A = [0.0]
    for i in range(t0, 700): A.append(A[-1] + (1.36 if party(i) else .05 + 1.3 * ((i - t0) / 20) ** 2 if i < cold else .5 if i < drop else 0))
    return lambda f: A[max(0, min(len(A) - 1, f - t0))]
