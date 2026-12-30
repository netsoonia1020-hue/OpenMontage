"""EP12's sets: a chart you can stand on, the floors under the floor, and a roller coaster that happens to be the same chart.
Ink blue behind, and two colours in front of it: up is red here, down is blue."""
import math
import numpy as np
import bpy
import smile, retro
from retro import box, ball, lathe, empty, tube, set_tube
from metro import mk
from outfit import cloth
from office import soft
from gym import rod
from street import sign, EX
from game import Mob
from feast import glow, ghost
sin, cos, pi = math.sin, math.cos, math.pi
DX, LV = -44.0, 5.2                                                      # the shaft, and how far it is from one floor to the next
RED, BLUE, INK, YEL, WHITE, CREAM = (246, 54, 74), (54, 110, 255), (34, 30, 84), (255, 216, 62), (255, 255, 255), (255, 246, 224)


class Candle:
    """One day on the chart. It has no idea what it is going to do next either."""
    def __init__(self, n, w=1.12):
        q = self.o = empty(n); self.q = []
        for k, c in (("r", RED), ("b", BLUE)): e = empty(f"{n}_{k}", q); o = soft(box(f"{n}_x{k}", (w, .80, 1), (0, 0, -.5), cloth(f"cnd{k}", c), 1, e), .03); [setattr(p, "use_smooth", False) for p in o.data.polygons]; self.q.append(e)
        self.c = [rod(f"{n}_w{k}", (0, .1, -.05), (0, .1, .55), .05, cloth(f"cnd{k}", c), q) for k, c in (("r", RED), ("b", BLUE))]; smile.put(n, 0, -.42, -.55, w * .74, q); self.arms = [(tube(f"{n}_a{i}", .06, cloth("cndh", WHITE), 3, q), ball(f"{n}_h{i}", (.12,) * 3, cloth("cndh", WHITE), q)) for i in (0, 1)]; self.w = w

    def at(self, x, top, h, up=True, y=0.0, lean=0.0, wick=True, arms=None, k=1.0):
        self.o.location = (x, y, top); self.o.rotation_euler = (0, lean, 0); self.o.scale = (k,) * 3
        for i, e in enumerate(self.q): e.scale = (1, 1, h); on = (i == 0) == bool(up); e.children[0].hide_render = not on; self.c[i].hide_render = not (on and wick)
        for i, s in enumerate((-1, 1)):
            t, hd = self.arms[i]; t.hide_render = hd.hide_render = arms is None
            if arms is not None: a = arms[i]; p = (s * self.w * .5, -.1, -.75); h_ = (p[0] + s * .42 * cos(a), -.25, p[2] + .42 * sin(a)); set_tube(t, [p, tuple((u + v) / 2 for u, v in zip(p, h_)), h_]); hd.location = h_


class Chart:
    def __init__(self, font):
        q = self.o = empty("sk"); n = 128; a = np.zeros((n, n, 3)); a[:] = INK; a[::16] = (64, 56, 140); a[:, ::16] = (64, 56, 140); ghost(box("sk_w", (24, .2, 22), (0, 4.6, 2), mk("skw", a, emit=True, haze=0), 6, q))
        self.c = [Candle(f"cd{i}") for i in range(7)]; k = self.can = empty("wcan", q); m = cloth("wcanm", (90, 220, 170)); lathe("wcan_b", [(.001, 0), (.40, 0), (.44, .30), (.36, .66), (.001, .68)], m, k, 28); t = tube("wcan_s", .07, m, 3, k); set_tube(t, [(.34, 0, .18), (.62, 0, .42), (.80, 0, .72)]); o = lathe("wcan_r", [(.001, 0), (.18, .10), (.001, .13)], cloth("wcanr", YEL), k, 18); o.location = (.80, 0, .70); o.rotation_euler = (0, .7, 0)
        h = tube("wcan_h", .055, cloth("wcanr", YEL), 5, k); set_tube(h, [(-.36, 0, .16), (-.68, 0, .24), (-.72, 0, .52), (-.52, 0, .68), (-.30, 0, .60)]); smile.put("wcan", 0, -.45, .34, .56, k); w = glow("wtr", (120, 220, 255)); self.drop = [ghost(ball(f"wdr{i}", (.055, .055, .10), w, q, (0, 0, -30), 8, 6)) for i in range(14)]

    def pour(self, f, x, y, z, on=True):
        self.can.location = (x, y, z); self.can.rotation_euler = (0, .62 if on else 0, 0)
        for i, o in enumerate(self.drop): u = ((f * .12 + i / 14) % 1); o.location = (x + .98 + .20 * ((i * 7) % 5 - 2) / 2 + .15 * u, y - .05 * (i % 3), z + .12 - 1.7 * u * u - .2 * u) if on else (0, 0, -30)


FLOORS = (("지하 1층", (122, 70, 220), (90, 46, 180)), ("지하 2층", (20, 176, 160), (12, 130, 130)), ("지하 3층", (240, 90, 60), (150, 30, 60)), ("지하 4층", (60, 60, 130), (30, 24, 70)))
class Shaft:
    """There was a floor under the floor. People have been living there for years."""
    def __init__(self, font):
        q = self.o = empty("sh"); q.location = (DX, 0, 0)
        for i, (t, c, d) in enumerate(FLOORS):
            e = empty(f"sh{i}", q); e.location = (0, 0, -LV * (i + 1)); a = np.zeros((64, 64, 3)); a[:] = c; a[::16] = d; a[8::16, ::32] = d; ghost(box(f"sh_w{i}", (9, .2, LV), (0, 2.2, LV / 2), mk(f"shw{i}", a, rough=.8), 1.8, e))
            for s in (-1, 1): soft(box(f"sh_f{i}{s}", (3.0, 4.2, .34), (s * 2.52, .1, -.17), cloth(f"shf{i}", d), 1, e), .04); ghost(box(f"sh_l{i}{s}", (.10, .10, 1.7), (s * 1.42, 2.05, 2.6), glow(f"shl{i % 2}", (YEL, (120, 240, 255))[i % 2]), 1, e))
            sign(f"sh_t{i}", t, .62, (0, 2.06, 2.95), (30, 24, 60), YEL, font, e)
        ghost(box("sh_top", (9, .2, 6), (0, 2.0, 3), cloth("shtop", INK), 1, q)); [soft(box(f"sh_g{s}", (3.0, 4.2, .6), (s * 2.52, .1, .3), cloth("shg", (90, 200, 130)), 1, q), .05) for s in (-1, 1)]
        self.lava = [ghost(ball(f"lav{i}", (.9, .6, .42), glow("lava", (255, 170, 40)), q, (-2.8 + 1.4 * i, 1.6, -LV * 3 + .05), 16, 10)) for i in range(5)]


HILLS = [(-14, 3.2), (0, 13.4), (17, 3.0), (26, 7.4), (35, 3.0), (43, 5.6), (51, 3.0)]
def zt(x):
    """The track: up, up, up, over the top, and then the rest of it."""
    if x <= HILLS[0][0]: return HILLS[0][1]
    for (a, p), (b, q) in zip(HILLS, HILLS[1:]):
        if x <= b: u = (x - a) / (b - a); return p + (q - p) * u * u * (3 - 2 * u)
    return HILLS[-1][1]


slope = lambda x: math.atan2(zt(x + .6) - zt(x - .6), 1.2)


class Coaster:
    def __init__(self):
        q = self.o = empty("cst"); X = [-34 + 1.0 * i for i in range(97)]; last = None; seg = []
        for x in X:                                                      # painted like the chart it is
            up = zt(x + .5) >= zt(x - .5)
            if up != last: seg.append((up, [])); last = up
            seg[-1][1].append(x)
        for i, (up, L) in enumerate(seg):
            L = L + [L[-1] + 1.0]; m = cloth("trkr" if up else "trkb", RED if up else BLUE)
            for y in (-1.3, .3): t = tube(f"trk{i}{y}", .15, m, len(L), q); set_tube(t, [(EX + x, y, zt(x)) for x in L])
        w, g = cloth("trkt", WHITE), cloth("trkp", (120, 100, 220)); [box(f"tie{i}", (.18, 2.0, .10), (EX + x, -.5, zt(x) - .08), w, 1, q, 0) for i, x in enumerate(X) if i % 2 == 0]
        for i, x in enumerate(X):
            if i % 5 == 0 and zt(x) > 1: rod(f"pst{i}", (EX + x, .9, 0), (EX + x, .9, zt(x) - .1), .13, g, q)
        self.bar = []
        for i in range(30):                                              # and behind it, everybody's portfolio
            x = -40 + 3.4 * i; up = zt(x + 1.7) >= zt(x - 1.7); h = 1.6 + .62 * zt(x) + 1.3 * (i * 7 % 5) / 5; e = empty(f"pbar{i}", q); e.location = (EX + x, 11 + (i % 2), 0); soft(box(f"pbar_b{i}", (2.1, 1.4, h), (0, 0, h / 2), cloth("cndr" if up else "cndb", RED if up else BLUE), 1, e), .08); rod(f"pbar_w{i}", (0, 0, h), (0, 0, h + 1.1), .10, cloth("cndh", WHITE), e); smile.put(f"pbar{i}", 0, -.74, h - .9, 1.3, e); self.bar.append(e)
        self.cart = []
        for i, (w_, c) in enumerate(((3.5, YEL), (4.8, (255, 120, 60)), (3.5, (90, 230, 180)))):
            e = empty(f"crt{i}", q); e["far"] = 4.0; e.location = (EX, 0, -60); soft(box(f"crt_b{i}", (w_, 3.0, 1.3), (0, 0, .95), cloth(f"crtm{i}", c), 1, e), .16); soft(box(f"crt_t{i}", (w_ + .16, 3.1, .26), (0, 0, 1.56), cloth("cndh", WHITE), 1, e), .06); smile.put(f"crt{i}", 0, -1.54, .94, 1.35, e)
            for s in (-1, 1): p = empty(f"crt_e{i}{s}", e); p.location = (s * w_ * .32, -1.3, .22); p.rotation_euler = (pi / 2, 0, 0); lathe(f"crt_h{i}{s}", [(.001, .12), (.30, .12), (.34, 0), (.30, -.1)], cloth("tyre", (54, 46, 78)), p, 20)
            self.cart.append(e)

    def pose(self, f, b, xs):
        for i, (e, x) in enumerate(zip(self.cart, xs)): e.location = (EX + x, -.5, zt(x) + .08); e.rotation_euler = (0, -slope(x), 0)
        for i, e in enumerate(self.bar): e.scale = (1, 1, b.sq(f + 2 * i, .8)); e.rotation_euler = (0, .05 * b.sway(f, 4, i), 0)

    def seat(self, H, i, x, b, f, arms, hop=0.0, sit=.75, back=0.0):
        """Put a building in cart i."""
        a = -slope(x); H.pose(x, 0, 1, 0, b.sq(f, .8), 0, 0, arms, 0, .30); up = sit + hop; H.o.location = (EX + x + up * sin(a), -.35 + back, zt(x) + .08 + up * cos(a)); H.o.rotation_euler = (0, a + .05 * b.sway(f, 4, i), 0)


def door(font):
    """The winner: there is always one more floor."""
    m = Mob("bsm", "지하실", 1.1, 1.7, (-.20, 1.12, .84), YEL, (70, 30, 120), font, lz=.52); soft(box("bsm_b", (1.24, .30, 1.62), (0, 0, .85), cloth("bsmm", (124, 72, 226)), 1, m.b), .08); soft(box("bsm_f", (1.44, .20, 1.78), (0, .10, .90), cloth("bsmf", (80, 40, 170)), 1, m.b), .08); ball("bsm_k", (.09, .08, .09), glow("gold3", YEL), m.b, (.44, -.22, .80), 12, 8)
    m.arm = [(tube(f"bsm_a{i}", .06, cloth("bsmf", (80, 40, 170)), 3, m.b), ball(f"bsm_h{i}", (.13,) * 3, cloth("cndh", WHITE), m.b)) for i in (0, 1)]; return m


def wave(m, s):
    for i, k in enumerate((-1, 1)): a = .7 + .8 * k * s; p = (k * .64, -.05, .95); h = (k * (.66 + .5 * cos(a)), -.2, .95 + .6 * sin(a)); set_tube(m.arm[i][0], [p, (p[0] + k * .22, -.12, .95 + .2 * sin(a)), h]); m.arm[i][1].location = h
