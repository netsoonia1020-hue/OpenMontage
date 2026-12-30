"""EP20's sets: the first episode's train, with one seat going, and a seat for buildings. Line 2 green and tangerine, and all seven colours of not sitting down."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, tube, set_tube
import metro
from metro import mk
from outfit import cloth
from office import soft
from street import EX
from game import Mob
from feast import ghost
from diet import Limbs
sin, cos, pi = math.sin, math.cos, math.pi
GRN, ORG, WHITE = (0, 176, 92), (255, 140, 60), (255, 255, 255)
RB = [(255, 120, 170), (255, 146, 58), (255, 206, 62), (70, 198, 134), (60, 158, 246), (138, 104, 244)]


class Car(metro.Metro):
    """The inside is all we need; nobody is getting off."""
    def _outside(self, font): self.train = empty("train"); self.doors = []


class Bench:
    """Four across. There are always five."""
    def __init__(self, W=3.75, n=4):
        q = self.o = empty("bch"); q.location = (EX, 0, 0); self.s = []
        for i in range(n):
            e = empty(f"bch{i}", q); e.location = ((i - (n - 1) / 2) * W, 1.3, 0); m = cloth(f"bcm{i}", RB[(i * 2) % 6 if i < 3 else 1]); soft(box(f"bch_c{i}", (W - .12, 3.2, .9), (0, 0, 1.15), m, 1, e), .20); soft(box(f"bch_b{i}", (W - .12, .7, 4.6), (0, 1.7, 2.9), m, 1, e), .25); soft(box(f"bch_l{i}", (W * .6, 1.6, .75), (0, .3, .38), cloth("bcl", (210, 220, 236)), 1, e), .05); smile.put(f"bch{i}", 0, -1.64, 1.16, 1.3, e); self.s.append(e)
        self.r = []                                                          # and something to hold on to
        for i in range(5):
            e = empty(f"hng{i}"); c = RB[(i * 2 + 1) % 6]; soft(box(f"hng_s{i}", (.42, .16, 9.0), (0, 0, -4.5), cloth("hngs", (255, 214, 80)), 1, e), .05); o = lathe(f"hng_r{i}", [(.95 + .24 * cos(a), .24 * sin(a)) for a in np.linspace(0, 2 * pi, 13)], cloth(f"hngr{i}", c), e, 32); o.rotation_euler = (pi / 2, 0, 0); o.location = (0, 0, -10.0); o = ball(f"hng_d{i}", (.80, .10, .80), cloth(f"hngd{i}", tuple(int(x * .5 + 127) for x in c)), e, (0, .05, -10.0), 28, 14); smile.put(f"hng{i}", 0, -.16, -10.0, 1.25, e); self.r.append(e)

    def pose(self, f, b, z=20.0, y=3.6, hit=0.0):
        for i, e in enumerate(self.s): q = b.sq(f + (i % 2) * b.P // 2, .9); e.scale = (2 - q, 1, q)
        for i, e in enumerate(self.r): e.location = (EX + (i - 2) * 3.6, y, z); e.rotation_euler = (0, .24 * b.sway(f, 4, i * .5) + hit * .1 * sin(f), 0)


def sit(h, x, y, z, b, f, lean=0.0, sq=1.0, arms=(.3, .3), k=0):
    """A building sitting down. Its feet do not quite reach."""
    h.pose(x, y, 1, 0, sq, lean, 0, arms, 0, 0); h.o.location.z = z
    for i, s in enumerate((-1, 1)): fx = s * h.w * .24; kick = .35 * max(0, s * b.sway(f, 2, k)); set_tube(h.legs[i], [(fx, -1.0, .30), (fx, -1.75, .30), (fx, -1.95 - kick, -.75 + kick)]); h.feet[i].location = (fx, -2.15 - kick, -.85 + kick)


def tile(font):
    """The winner. Always free, seats everybody."""
    m = Mob("flr", "바닥", 1.9, 1.9, (-.28, 1.02, 1.0), GRN, WHITE, font, lz=.42); a = np.zeros((32, 32, 3)); a[:] = (224, 210, 242); a[::16] = a[:, ::16] = (176, 158, 222); r = np.random.default_rng(3)
    for _ in range(60): a[r.integers(0, 32), r.integers(0, 32)] = (255, 255, 255)
    soft(box("flr_b", (1.9, .40, 1.75), (0, 0, .92), mk("flrm", a, rough=.4, spec=.5), 1.9, m.b), .08); m.arm = Limbs("flr", .98, 1.0, .60, cloth("flra", (200, 180, 236)), m.b); return m
