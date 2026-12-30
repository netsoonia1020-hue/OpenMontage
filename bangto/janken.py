"""EP18's sets: three hands with opinions, a stage for losing on, and a pen you are sitting on. Violet and lime."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, tube, set_tube, to_image
from metro import mk
from outfit import cloth
from office import soft
from street import sign, EX
from feast import glow, ghost
sin, cos, pi = math.sin, math.cos, math.pi
VIO, LIME, HOT, SKY, WHITE = (112, 70, 236), (196, 244, 70), (255, 84, 150), (90, 210, 255), (255, 255, 255)
QX = -48.0
SK = {}                                                                  # strokes on a unit square, x right, z up
_l = lambda *p: list(p)
SK["토"] = [_l((.14, 1), (.86, 1)), _l((.14, .75), (.80, .75)), _l((.14, 1), (.14, .50), (.86, .50)), _l((.50, .46), (.50, .14)), _l((0, .10), (1, .10))]
SK["바"] = [_l((.02, .92), (.02, .12)), _l((.52, .92), (.52, .12)), _l((.02, .56), (.52, .56)), _l((.02, .12), (.52, .12)), _l((.78, 1), (.78, 0)), _l((.78, .54), (1.02, .54))]
SK["보"] = [_l((.18, 1), (.18, .42)), _l((.82, 1), (.82, .42)), _l((.18, .72), (.82, .72)), _l((.18, .42), (.82, .42)), _l((.50, .40), (.50, .10)), _l((0, .08), (1, .08))]
SK["ㅋ"] = [_l((.02, .96), (.92, .96), (.84, .50), (.60, .02)), _l((.02, .54), (.84, .54))]


class Pen:
    """It writes where the bum goes. Two poses to hop from one stroke to the next."""
    N = 9
    def __init__(self, n, ch, col, r=.07):
        self.S = SK[ch]; self.o = [ghost(tube(f"{n}_{i}", r, glow(n, col), self.N, None)) for i in range(len(self.S))]; self.len = [sum(math.dist(a, b) for a, b in zip(s, s[1:])) for s in self.S]
        for o in self.o: o["far"] = 9.0
    def along(self, i, u):
        s, d = self.S[i], self.len[i] * max(0, min(1, u))
        for a, b in zip(s, s[1:]):
            l = math.dist(a, b)
            if d <= l + 1e-6: k = d / l; return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
            d -= l
        return s[-1]
    def at(self, u, x, y, z, w, h, wob=lambda px, pz: (0, 0)):
        """u: 0..1 of the letter written. (x, z) is the bottom left corner. -> where the nib is"""
        n = len(self.S); L = [l + .22 for l in self.len]; T = sum(L); d = u * T; tip = None
        for i, o in enumerate(self.o):
            a = d / self.len[i] if d < self.len[i] else 1.0; o.hide_render = d <= .02
            if d > .02: q = [self.along(i, a * j / (self.N - 1)) for j in range(self.N)]; set_tube(o, [(x + w * p[0] + wob(*p)[0], y, z + h * p[1] + wob(*p)[1]) for p in q])
            if tip is None and d < L[i]:
                if d <= self.len[i]: tip = self.along(i, a)
                else: k = (d - self.len[i]) / .22; k = k * k * (3 - 2 * k); e = self.S[i][-1]; s = self.S[i + 1][0] if i + 1 < n else e; tip = (e[0] + (s[0] - e[0]) * k, e[1] + (s[1] - e[1]) * k)
            d -= L[i]
        tip = tip or self.S[-1][-1]; return x + w * tip[0], z + h * tip[1]
    def off(self): [setattr(o, "hide_render", True) for o in self.o]


class Hand:
    """Rock, scissors or paper. It has never been anything else."""
    def __init__(self, n, kind, col):
        q = self.o = empty(n); q["far"] = 5.0; b = self.b = empty(n + "_b", q); m, d = cloth(n + "_m", col), cloth(n + "_d", tuple(int(x * .72) for x in col)); ball(n + "_p", (.56, .40, .54), m, b, (0, 0, .62), 32, 20); lathe(n + "_c", [(.30, 0), (.36, .02), (.36, .20), (.30, .24)], cloth("cuff", WHITE), b, 28).location = (0, 0, .02); smile.put(n, 0, -.42, .60, .74, b); self.f = []; self.foot = [ball(f"{n}_t{i}", (.13, .17, .09), d, q, (0, 0, 0), 12, 8) for i in (0, 1)]
        up = dict(rock=(0, 0, 0, 0), scissors=(1, 1, 0, 0), paper=(1, 1, 1, 1))[kind]
        for i, v in enumerate(up):
            a = (-.42, -.14, .14, .42)[i] * (1.15 if v else 1); e = empty(f"{n}_f{i}", b); e.location = (sin(a) * .46, 0, .66 + .40 * cos(a)); e.rotation_euler = (0, a, 0); L = (.40, .46, .44, .36)[i]
            if v: ball(f"{n}_g{i}", (.135, .13, L), m, e, (0, 0, L * .72), 16, 12)
            else: ball(f"{n}_g{i}", (.15, .20, .15), m, e, (0, -.20, -.02), 14, 10)
            self.f.append((e, a, v))
        e = empty(n + "_th", b); e.location = (.46, -.08, .66); e.rotation_euler = (0, 1.0 if kind == "paper" else -.5, 0); ball(n + "_tb", (.13, .13, .32), m, e, (0, -.10 if kind != "paper" else 0, .22), 14, 10)
    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, yaw=0.0, ph=0):
        s = b.sway(f, 2, ph); q = b.sq(f, amt * 1.2); self.o.location = (x, y, z + b.hop(f, amt) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .15 * s * amt, yaw); self.b.scale = (2 - q, 1, q); self.b.location = (0, 0, .10)
        for i, (e, a, v) in enumerate(self.f): e.rotation_euler = (0, a * (1 + .5 * v * amt * abs(s)) + .10 * amt * s * v, 0)
        for i, o in enumerate(self.foot): o.location = ((-.2, .2)[i], -.06, .08 + .16 * amt * max(0, (-1, 1)[i] * s))


class Ring:
    """Where it happens. Best of one."""
    def __init__(self, font):
        q = self.o = empty("rng"); n = 96; yy, xx = np.mgrid[0:n, 0:n] - n / 2; a = np.zeros((n, n, 3)); a[:] = VIO; a[(np.floor(np.arctan2(yy - 14, xx) / (pi / 9)) % 2) == 0] = (134, 94, 250); ghost(box("rng_w", (22, .2, 22), (0, 6, 6), mk("rngw", a, rough=.8), 22, q)); a = np.zeros((32, 32, 3)); a[:] = LIME; a[:16, :16] = a[16:, 16:] = (166, 224, 50); box("rng_f", (22, 18, .2), (0, -3, -.1), mk("rngf", a, rough=.5, spec=.4), 2.4, q)
        self.s = sign("rng_s", "가위바위보", .72, (0, 5.0, 5.5), LIME, (90, 40, 210), font, q); self.b = [ghost(ball(f"rng_l{i}", (.13,) * 3, glow(f"rngl{i % 2}", (WHITE, HOT)[i % 2]), q, (0, 0, 0), 10, 6)) for i in range(14)]
    def pose(self, f, b, amt):
        self.s.scale = (1 + .5 * (b.sq(f, 1.2) - 1) * amt,) * 3; self.s.rotation_euler = (0, .05 * b.sway(f, 4) * amt, 0)
        for i, o in enumerate(self.b): o.location = ((-1, 1)[i % 2] * 2.7, 3.6, .4 + .8 * (i // 2)); o.scale = (.13 * (1.5 if amt and (i // 2 + b.n(f)) % 3 == 0 else 1),) * 3


class Exam:
    """Three judges. Two of them are scissors and rock, so nobody agrees."""
    def __init__(self, font):
        q = self.o = empty("exm"); q.location = (QX, 0, 0); a = np.zeros((64, 64, 3)); a[:] = (52, 30, 130); a[::16] = a[:, ::16] = (92, 60, 190); ghost(box("exm_w", (22, .2, 20), (0, 6, 6), mk("exmw", a, emit=True, haze=0), 3, q)); box("exm_f", (22, 18, .2), (0, -3, -.1), cloth("exmf", (74, 44, 170)), 1, q); d = self.d = empty("exm_d", q); d.location = (0, 2.4, 0); soft(box("exm_t", (5.2, .9, .95), (0, 0, .5), cloth("exmt", LIME), 1, d), .10); smile.put("exm", 0, -.47, .52, 1.0, d); self.s = sign("exm_s", "벌칙 시험장", .60, (0, 5.0, 6.0), HOT, WHITE, font, q)
    def pose(self, f, b): q = b.sq(f, .8); self.d.scale = (2 - q, 1, q); self.s.rotation_euler = (0, .06 * b.sway(f, 4), 0)
