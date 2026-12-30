"""EP20's sets: the first episode's train, with one seat going, a stool that everybody wants, a bench for buildings, and a chair that is not there. Line 2 green and tangerine."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, tube, set_tube
import metro
from metro import mk
from outfit import cloth
from office import soft
from street import sign, EX
from game import Mob
from feast import glow, ghost
from diet import Limbs
sin, cos, pi = math.sin, math.cos, math.pi
GRN, ORG, WHITE = (0, 176, 92), (255, 140, 60), (255, 255, 255)
RB = [(255, 120, 170), (255, 146, 58), (255, 206, 62), (70, 198, 134), (60, 158, 246), (138, 104, 244)]


class Car(metro.Metro):
    """The inside is all we need; nobody is getting off."""
    def _outside(self, font): self.train = empty("train"); self.doors = []


class Bench:
    """Three across. There are always four."""
    def __init__(self, W=3.9, n=3, x=-2.7):
        q = self.o = empty("bch"); q.location = (EX + x, 0, 0); self.s = []
        for i in range(n):
            e = empty(f"bch{i}", q); e.location = ((i - (n - 1) / 2) * W, 1.3, 0); m = cloth(f"bcm{i}", RB[(i * 2) % 6]); soft(box(f"bch_c{i}", (W - .12, 3.2, .9), (0, 0, 1.15), m, 1, e), .20); soft(box(f"bch_b{i}", (W - .12, .7, 4.6), (0, 1.7, 2.9), m, 1, e), .25); soft(box(f"bch_l{i}", (W * .6, 1.6, .75), (0, .3, .38), cloth("bcl", (210, 220, 236)), 1, e), .05); smile.put(f"bch{i}", 0, -1.64, 1.16, 1.3, e); self.s.append(e)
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


class Air:
    """A chair. You can tell where it is not."""
    E = [((-.72, -.45, .5), (.72, -.45, .5)), ((-.72, .35, .5), (.72, .35, .5)), ((-.72, -.45, .5), (-.72, .35, .5)), ((.72, -.45, .5), (.72, .35, .5)), ((-.72, .35, .5), (-.72, .35, 1.85)), ((.72, .35, .5), (.72, .35, 1.85)), ((-.72, .35, 1.85), (.72, .35, 1.85)), *[((x, y, 0), (x, y, .5)) for x in (-.72, .72) for y in (-.45, .35)]]
    def __init__(self, n, r=.030):
        V, F = [], []
        for a, b in self.E:
            a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); m = max(2, round(L / .15)); d = (b - a) / L
            for j in range(m):
                c = a + (b - a) * (j + .5) / m; h = np.full(3, r) + np.abs(d) * (L / m * .30 - r); o = len(V); V += [tuple(c + h * np.array(s)) for s in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]; F += [tuple(o + i for i in q) for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
        me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); o = self.o = bpy.data.objects.new(n, me); bpy.context.collection.objects.link(o); me.materials.append(glow("airm", (255, 255, 235))); ghost(o); o["far"] = 9.0
    def at(self, x, y, z, k=1.0, lean=0.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean, 0)


SX = -60.0


class Game:
    """의자 뺏기. One stool, five people, and a whistle."""
    def __init__(self, font):
        q = self.o = empty("gam"); q.location = (SX, 0, 0); n = 96; yy, xx = np.mgrid[0:n, 0:n] - n / 2; a = np.zeros((n, n, 3)); a[:] = ORG; a[(np.floor(np.arctan2(yy - 14, xx) / (pi / 9)) % 2) == 0] = (255, 164, 84); ghost(box("gam_w", (22, .2, 22), (0, 6, 6), mk("gamw", a, rough=.8), 22, q)); a = np.zeros((32, 32, 3)); a[:] = (70, 214, 140); a[:16, :16] = a[16:, 16:] = (44, 190, 116); box("gam_f", (22, 18, .2), (0, -3, -.1), mk("gamf", a, rough=.5, spec=.4), 2.4, q); self.s = sign("gam_s", "의자 뺏기", .76, (0, 5.0, 5.7), GRN, WHITE, font, q)
        t = self.t = empty("stl", q); m = cloth("stlm", (150, 104, 246)); lathe("stl_t", [(.001, .34), (.50, .34), (.56, .38), (.56, .48), (.50, .54), (.001, .54)], m, t, 36); [setattr(lathe(f"stl_l{i}", [(.001, 0), (.06, 0), (.06, .36), (.001, .36)], cloth("stll", WHITE), t, 12), "location", (.34 * cos(i * pi / 2 + pi / 4), .34 * sin(i * pi / 2 + pi / 4), 0)) for i in range(4)]; smile.put("stl", 0, -.58, .44, .42, t); self.b = [ghost(ball(f"gam_l{i}", (.13,) * 3, glow(f"gaml{i % 2}", (WHITE, (255, 240, 90))[i % 2]), q, (0, 0, 0), 10, 6)) for i in range(14)]
    def pose(self, f, b, amt=1.0):
        self.s.scale = (1 + .5 * (b.sq(f, 1.2) - 1) * amt,) * 3; self.s.rotation_euler = (0, .05 * b.sway(f, 4) * amt, 0); self.t.scale = (1, 1, b.sq(f, .8 * amt))
        for i, o in enumerate(self.b): a = pi * i / 13; o.location = (3.0 * cos(a), 4.4, 1.6 + 3.1 * sin(a)); o.scale = (.13 * (1.5 if amt and (i + b.n(f)) % 2 else 1),) * 3
