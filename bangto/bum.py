"""EP16 to EP20, the bum pentalogy. A round tomato has no back, so it gets one: two cheeks, and each of them has its own face and its own opinion.
Five ways to move it: a fish tail, a cat about to jump, a signature, a pair of jeans, a seat on the subway. The buildings get one too, obviously."""
import math
import smile
from retro import ball, empty, tube, set_tube
from outfit import cloth, radius
sin, cos, pi, exp = math.sin, math.cos, math.pi, math.exp


class Bum:
    """For one of the two. Lives on the body, looks backwards."""
    def __init__(self, c, m, k=1.0, band=None):
        n = c.name + "_bum"; e = self.o = empty(n, c.body); e.rotation_euler = (0, 0, pi); r = radius(c, .20); self.p = []; self.base = []
        for i, s in enumerate((-1, 1)):
            p = empty(f"{n}{i}", e); loc = (s * .158 * k, -r + .070, .185); p.location = loc; ball(f"{n}_b{i}", (.200 * k, .185 * k, .185 * k), m, p, (0, 0, 0), 28, 18); f = smile.put(f"{n}{i}", 0, -.191 * k, .02, .235 * k, p); f.rotation_euler = (0, 0, s * .10); self.p.append(p); self.base.append(loc)
        if band:
            t = tube(n + "_w", .020, band, 13, e); set_tube(t, [((radius(c, .36) + .045) * sin(a), -(radius(c, .36) + .045) * cos(a), .36) for a in [-1.0 + 2.0 * j / 12 for j in range(13)]])

    def wag(self, a=0.0, b=0.0, side=0.0, out=0.0):
        """a, b: how high each cheek is just now (-1..1). side: both, sideways. out: how proud."""
        for p, l, v in zip(self.p, self.base, (a, b)): p.location = (l[0] + .035 * side, l[1] - .05 * out, l[2] + .055 * v); q = 1 + .16 * v; p.scale = (1 / math.sqrt(q), 1 + .25 * out, q)


class Rear:
    """The same thing at the scale of a building."""
    def __init__(self, h, m, k=1.0, z=.20):
        n = h.n + "_bum"; e = self.o = empty(n, h.o); e.rotation_euler = (0, 0, pi); R = self.R = h.w * .255 * k; self.p = []; self.base = []
        for i, s in enumerate((-1, 1)):
            p = empty(f"{n}{i}", e); loc = (s * R * .90, -h.d / 2 - R * .12, max(R * 1.02, h.h * z)); p.location = loc; ball(f"{n}_b{i}", (R, R * .92, R * .98), m, p, (0, 0, 0), 32, 20); smile.put(f"{n}{i}", 0, -R * .95, R * .12, R * 1.25, p); self.p.append(p); self.base.append(loc)

    def wag(self, a=0.0, b=0.0, side=0.0, out=0.0):
        R = self.R
        for p, l, v in zip(self.p, self.base, (a, b)): p.location = (l[0] + .2 * R * side, l[1] - .25 * R * out, l[2] + .30 * R * v); q = 1 + .18 * v; p.scale = (1 / math.sqrt(q), 1 + .25 * out, q)


def shake(kind, f, P, i=0):
    """-> x, z, lean, pitch, twist, (cheek, cheek, side, out). One beat is P poses."""
    w = 2 * pi * f / P; d = 1 if i % 2 == 0 else -1; b = f % P / P
    if kind == "tail": s = sin(2 * w); return .07 * s, .10 * abs(sin(w / 2)), -.20 * s, .16, .34 * s, (.7 * s, -.7 * s, s, .3)
    if kind == "cat": s = sin(2 * w + .4 * i); return .05 * s, 0, -.13 * s, .42, .26 * s, (.6 * s, -.6 * s, 1.2 * s, .5)
    if kind == "twerk": s = sin(2 * w); q = max(0, s); return .02 * sin(w / 2), .05 * q, .05 * sin(w / 2), .16 + .20 * s, .10 * sin(w / 2), (1.3 * s, 1.3 * sin(2 * w + .9), .4 * sin(w), .5 + .8 * q)
    if kind == "roll": s, c = sin(w / 2), cos(w / 2); return .10 * s, .06 * (1 + c), -.24 * s, .22 + .16 * c, .20 * s, (s, -s, 1.4 * s, .5 + .4 * c)
    if kind == "bump": s = sin(w / 2) * d; k = exp(-6 * b); return .16 * s * (1 + k), .12 * abs(sin(w / 2)), .20 * s, .10, -.25 * s, (.5 * s, -.5 * s, 1.6 * s, .3 + .5 * k)
    return 0, 0, 0, 0, 0, (0, 0, 0, 0)


def rump(C, c, bum, f, x, y, z=0.0, k=1.0, kind="twerk", i=0, turn=pi, amt=1.0, hands=None, sq=1.0, e=("laugh", "tongue"), feet=None, spin=.7, add=0.0):
    """Turn round and mean it. turn: pi is all the way, less is over the shoulder."""
    dx, dz, ln, pt, tw, ch = shake(kind, f, C.P, i); B = C.B; c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); s = 1 if cos(turn) > 0 else -1; u = B.sway(f, 2)
    c.pose(x=x + s * dx * k * amt, y=y, z=z + dz * k * amt, yaw=turn, scale=k, squash=sq * (1 + (B.sq(f, 1) - 1) * .7 * amt), lean=ln * amt + add, pitch=pt * amt, twist=tw * amt, hands=hands or (((-1.3, -.7, .9 + .5 * u), (1.3, -.7, .9 - .5 * u))), feet=feet or ((-.05, 0, .05 * max(0, u), 0), (.05, 0, .05 * max(0, -u), 0)), crown=f * spin * (1, -1)[i % 2], crown_lift=.05)
    bum.wag(*[q * amt for q in ch])


def heave(h, rear, f, P, x, y, z=0.0, kind="twerk", i=0, hop=0.0, sq=1.0, arms=(.8, .8), leg=1.5, amt=1.0, twist=pi, add=0.0):
    """A building, turned round. It moves half as fast because it weighs a great deal."""
    dx, dz, ln, pt, tw, ch = shake(kind, f / 2 if kind != "bump" else f, P, i); h.pose(x + dx * h.w * .5 * amt, y, 1, hop + dz * h.w * .5 * amt, sq, ln * .55 * amt + add, twist + tw * .5 * amt, arms, 0, leg); h.o.rotation_euler[0] = 0; h.o.location.z += z; rear.wag(*[q * amt for q in ch])
