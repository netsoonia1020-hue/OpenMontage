"""EP14's sets: a beach with full bars, the bottom of the sea, also with full bars, and enough water for eight buildings.
Turquoise and coral. The waves are cut out of card and slide past each other, the way they do in a puppet theatre."""
import math
import numpy as np
import bpy
import smile, retro
from retro import box, ball, lathe, empty, tube, set_tube
from metro import mk
from outfit import cloth, radius
from office import soft
from gym import rod
from street import sign, EX
from game import Mob
from feast import glow, ghost
from diet import Limbs
from studio import sky
sin, cos, pi = math.sin, math.cos, math.pi
BX, UX, SL = -52.0, -110.0, .55                                          # the beach, the deep end, and sea level where the buildings are
TURQ, DEEP, CORAL, SAND, WHITE, YEL, NAVY = (54, 214, 214), (20, 150, 190), (255, 122, 104), (255, 224, 164), (255, 255, 255), (255, 216, 76), (40, 60, 130)


class Waves:
    """One row of scallops. Every third one is enjoying itself."""
    def __init__(self, n, x, y, z, r, count, col, parent=None):
        q = self.o = empty(n, parent); self.x, self.y, self.z, self.r = x, y, z, r; m = cloth(n + "m", col); w = cloth("foam", WHITE); q["far"] = 4.0
        for i in range(count):
            u = (i - (count - 1) / 2) * r * 1.62; ball(f"{n}_{i}", (r, .30, r * .92), m, q, (u, 0, 0), 24, 14); ball(f"{n}f{i}", (r * .52, .16, r * .13), w, q, (u - r * .10, -.20, r * .80), 14, 8)
            if i % 3 == 1: smile.put(f"{n}s{i}", u, -.31, r * .42, r * .9, q)
    def at(self, f, b, k=1.0, amt=1.0, ph=0.0, dz=0.0): self.o.location = (self.x + k * self.r * .8 * b.sway(f, 4, ph), self.y, self.z + dz + .22 * self.r * abs(b.sway(f, 4, ph + .8)) * amt); self.o.rotation_euler = (0, .03 * k * b.sway(f, 4, ph), 0)


def ring(c, a, b_):
    """A swimming ring, worn over the suit."""
    n = c.name; q = empty(n + "_ring", c.body); R = radius(c, .14) + .13; t = .115; P = [(R + t * cos(u), t * sin(u)) for u in [pi + 2 * pi * i / 14 for i in range(15)]]; im = np.zeros((8, 128, 3)); im[:] = a; im[:, (np.arange(128) // 16) % 2 == 0] = b_; lathe(n + "_rg", P, mk(n + "_rgm", im, rough=.35), q, 40); q.location = (0, 0, .10); return q


class Crab:
    def __init__(self):
        q = self.o = empty("crb"); m = cloth("crbm", (255, 84, 74)); ball("crb_b", (.62, .42, .40), m, q, (0, 0, .46), 28, 16); smile.put("crb", 0, -.41, .46, .66, q); self.arm = Limbs("crb", .56, .50, .55, m, q)
        for i, s in enumerate((-1, 1)): self.arm.a[i][1].data.materials.clear(); self.arm.a[i][1].data.materials.append(m)
        self.leg = [ball(f"crb_l{i}", (.09, .10, .18), m, q) for i in range(6)]
    def at(self, x, y, z, f, b, k=1.0): s = b.sway(f, 2); q = b.sq(f, 1.1); self.o.location = (x, y, z + b.hop(f, .6)); self.o.scale = (k * (2 - q), k, k * q); self.arm.at(1.0 + .5 * s, 1.0 - .5 * s); [setattr(o, "location", ((-1 if i < 3 else 1) * (.28 + .16 * (i % 3)), -.05, .12 + .10 * max(0, sin(f * 1.3 + i * 2)))) for i, o in enumerate(self.leg)]


class Beach:
    def __init__(self, font):
        q = self.o = empty("bch"); q.location = (BX, 0, 0); n = 96; t = np.linspace(0, 1, n)[:, None]; a = (np.array((60, 206, 236)) * (1 - t) + np.array((206, 252, 240)) * t)[:, None].repeat(n, 1); rng = np.random.default_rng(3); yy, xx = np.mgrid[0:n, 0:n]
        for _ in range(9):
            x, y, w = rng.integers(0, n), rng.integers(8, 60), rng.integers(4, 8)
            for k in range(3): a[((xx - x - (k - 1) * w * .7) / w) ** 2 + ((yy - y + (k == 1) * 1.6) / (2 + (k == 1) * 1.4)) ** 2 < 1] = 255
        ghost(box("bch_w", (28, .2, 16), (0, 7.4, 7.2), mk("bchw", a, emit=True, haze=0), 16, q)); box("bch_f", (28, 11, .2), (0, -3.6, -.1), cloth("sand", SAND), 1, q); box("bch_s", (28, 6, .2), (0, 4.6, .02), cloth("seam", TURQ), 1, q)
        s = self.sun = empty("bsun", q); s.location = (1.75, 7.0, 6.3); ghost(ball("bsun_b", (1.15, .1, 1.15), glow("sunb", (255, 226, 90)), s, (0, 0, 0), 40, 20)); smile.put("bsun", 0, -.12, 0, 1.5, s); [ghost(ball(f"bsun_r{i}", (.15, .06, .32), glow("sunr", (255, 170, 60)), s, (1.55 * sin(i * pi / 6), 0, 1.55 * cos(i * pi / 6)), 10, 8)) for i in range(12)]; [setattr(bpy.data.objects[f"bsun_r{i}"], "rotation_euler", (0, i * pi / 6, 0)) for i in range(12)]
        self.w = [Waves(f"wv{i}", 0, 5.4 - 1.5 * i, .35 - .20 * i, .78, 11, c, q) for i, c in enumerate(((20, 160, 200), (40, 190, 214), (96, 230, 224)))]
        p = self.par = empty("prs", q); p.location = (-2.35, 1.5, 0); rod("prs_r", (0, 0, 0), (0, 0, 3.2), .06, cloth("foam", WHITE), p); im = np.zeros((8, 128, 3)); im[:] = CORAL; im[:, (np.arange(128) // 16) % 2 == 0] = WHITE; lathe("prs_t", [(1.55, 2.55), (1.35, 2.95), (.8, 3.28), (.001, 3.42)], mk("prsm", im, rough=.6), p, 40); smile.put("prs", 0, -1.30, 2.92, .9, p)

    def pose(self, f, b, amt): s = b.sway(f, 4); [w.at(f, b, (-1) ** i, amt, i) for i, w in enumerate(self.w)]; self.sun.rotation_euler = (0, .16 * s * amt, 0); self.sun.location.z = 6.3 + .5 * b.hop(f, amt); q = b.sq(f, amt); self.par.scale = (2 - q, 1, q); self.par.rotation_euler = (0, .08 * s * amt, 0)


class Deep:
    """Diving, which in Korean is also what you call not answering."""
    def __init__(self):
        q = self.o = empty("dep"); q.location = (UX, 0, 0); n = 96; t = np.linspace(0, 1, n)[:, None]; a = (np.array((96, 236, 232)) * (1 - t) + np.array((18, 60, 160)) * t)[:, None].repeat(n, 1); ghost(box("dep_w", (26, .2, 14), (0, 6, 6), mk("depw", a, emit=True, haze=0), 14, q)); box("dep_f", (26, 14, .2), (0, -1, -.1), cloth("sand2", (240, 190, 150)), 1, q)
        for i in range(4): e = ghost(box(f"dep_r{i}", (.7 + .3 * (i % 2), .02, 14), (-4.5 + 3 * i, 5.4, 7), glow("ray", (130, 240, 240)), 1, q)); e.rotation_euler = (0, .32, 0)
        self.weed = []
        for i, x in enumerate((-3.1, -2.4, 2.5, 3.2)): t_ = tube(f"wd{i}", .17, cloth(f"wdm{i % 2}", ((255, 122, 150), (110, 230, 140))[i % 2]), 5, q); self.weed.append((t_, x, 2.4 + .5 * (i % 2), 2.6 + .7 * (i % 2)))
        self.fish = []
        for i, c in enumerate(((255, 214, 76), (255, 122, 104), (255, 150, 200), (255, 214, 76), (150, 240, 160))): e = empty(f"fsh{i}", q); ball(f"fsh_b{i}", (.46, .24, .34), cloth(f"fshm{i}", c), e, (0, 0, 0), 24, 14); ball(f"fsh_t{i}", (.10, .06, .28), cloth(f"fshm{i}", c), e, (.52, 0, 0), 12, 8); smile.put(f"fsh{i}", -.06, -.23, .02, .46, e); e["far"] = 3.0; self.fish.append(e)
        g = cloth("bub", (214, 250, 255)); self.bub = [ball(f"bb{i}", (.07 + .05 * (i % 3),) * 3, g, q, (0, 0, 0), 10, 8) for i in range(18)]

    def pose(self, f, b):
        for i, (t, x, y, h) in enumerate(self.weed): set_tube(t, [(x + .35 * (k / 4) * sin(2 * pi * f / (b.P * 4) - k * .9 + i), y, h * k / 4) for k in range(5)])
        for i, e in enumerate(self.fish): d = (-1) ** i; u = ((f * .011 + i * .37) % 1) * 9 - 4.5; e.location = (-d * u, 2.6 - .5 * i, 2.2 + .72 * i + .25 * sin(f * .3 + i)); e.scale = (d, 1, 1); e.rotation_euler = (0, .14 * b.sway(f, 2, i), 0)
        for i, o in enumerate(self.bub): u = (f * .02 + i * .381) % 1; o.location = (-2.9 + 5.8 * ((i * .618) % 1) + .12 * sin(f * .4 + i), -1.6 + 3.4 * ((i * .37) % 1), 6.5 * u)


class Pool:
    """The sea, where the street was."""
    def __init__(self):
        q = self.o = empty("pol"); a = np.zeros((128, 128, 3)); a[:] = TURQ; rng = np.random.default_rng(8); yy, xx = np.mgrid[0:128, 0:128]
        for _ in range(16): x, y, w = rng.integers(8, 120), rng.integers(4, 124), rng.integers(5, 12); a[(abs(xx - x) < w) & (abs(yy - y - np.round(1.2 * np.sin(xx * .8))) < 1)] = (170, 246, 240)
        s = box("pol_s", (90, 60, .1), (EX, 4, SL - .05), mk("pols", a, rough=.25), 9, q); self.back = [Waves(f"pwb{i}", EX, 17 - 2.2 * i, SL + .1, 1.7, 16, c, q) for i, c in enumerate(((20, 160, 200), (40, 190, 214)))]; self.front = [Waves(f"pwf{i}", EX, -3.6 - 1.2 * i, SL - .22 - .22 * i, 1.0, 14, c, q) for i, c in enumerate(((24, 160, 200), (40, 184, 212)))]
        w = cloth("foam", WHITE); self.sp = [ball(f"spl{i}", (.17 + .07 * (i % 3),) * 3, w, q, (0, 0, -30), 10, 8) for i in range(36)]; [o.__setitem__("far", 5.0) for o in self.sp]; self.foam = [ball(f"fom{i}", (1.0, .75, .10), w, q, (0, 0, -30), 28, 8) for i in range(8)]
        for i in range(3): r = empty(f"rop{i}", q)
        self.buoy = [ball(f"boy{i}", (.42, .42, .38), cloth(f"boym{i % 2}", (CORAL, WHITE)[i % 2]), q, (EX - 14 + 2.0 * i, 13.5, SL + .1), 20, 12) for i in range(15)]

    def pose(self, f, b):
        for i, w in enumerate(self.back): w.at(f, b, (-1) ** i, 1, i)
        for i, w in enumerate(self.front): w.at(f, b, (-1) ** i, 1, i + 1)
        for i, o in enumerate(self.buoy): o.location.z = SL + .12 + .22 * b.sway(f, 2, i * .9)
        for o in self.sp: o.location = (EX, 0, -30)

    def splash(self, g, x, y, r=2.0, h=5.0, base=0, n=18):
        """n drops, up and out, from pose g = 0."""
        for i in range(n):
            u = g / 13
            if 0 < u < 1: a = 2 * pi * i / n; k = .6 + .4 * ((i * 7) % 5) / 4; self.sp[(base + i) % 36].location = (EX + x + r * (.6 + u * 1.3) * cos(a) * k, y + r * (.4 + u * .8) * sin(a), SL + 4 * h * k * u * (1 - u))


def plane(font):
    """The winner. Nobody can reach it, by design."""
    m = Mob("air", "비행기모드", 1.2, 1.5, (-.62, .98, .82), WHITE, NAVY, font, lz=.46); w, c, b = cloth("foam", WHITE), cloth("airc", CORAL), cloth("airb", (150, 226, 255)); ball("air_b", (.64, .66, .72), w, m.b, (0, .04, .84), 36, 22)
    for s in (-1, 1): e = empty(f"air_w{s}", m.b); e.location = (s * .52, .15, .72); soft(box(f"air_x{s}", (1.15, .42, .14), (s * .52, 0, 0), c, 1, e), .06); lathe(f"air_e{s}", [(.001, -.26), (.13, -.26), (.15, .12), (.001, .16)], b, e, 16).location = (s * .52, -.12, -.16); m.__dict__.setdefault("wing", []).append(e)
    soft(box("air_t", (.14, .40, .70), (0, .40, 1.62), c, 1, m.b), .05); soft(box("air_h", (.9, .30, .10), (0, .46, 1.72), c, 1, m.b), .04); return m
