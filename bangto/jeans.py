"""EP19's sets: a hallway full of parcels, a fitting room that is on nobody's side, denim in every size but yours, and a washing line for whole buildings. Indigo and bubblegum."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, tube, set_tube, to_image
from metro import mk
from outfit import cloth, radius
from office import soft
from street import sign, EX
from game import Mob
from feast import glow, ghost
from diet import Limbs
sin, cos, pi = math.sin, math.cos, math.pi
DEN, DARK, ST_, PINK, BLUE, WHITE, KR = (62, 104, 206), (40, 72, 160), (255, 196, 84), (255, 130, 178), (120, 200, 255), (255, 255, 255), (222, 170, 112)
FX_ = -48.0
LV = (.07, .15, .23, .31, .39, .47)


class Worn:
    """The pair, on somebody, at one of six heights. The sixth is a legal fiction."""
    def __init__(self, c):
        self.c = c; self.s = []; d, k, y = cloth("denim", DEN), cloth("denimd", DARK), cloth("stitch", ST_)
        for i, z1 in enumerate(LV):
            e = empty(f"{c.name}_j{i}", c.body); Z = np.linspace(.0, z1, 10); lathe(f"{c.name}_js{i}", [(.001, -.03)] + [(radius(c, max(z, .03)) + .050, z) for z in Z], d, e, 40); r = radius(c, z1) + .058; lathe(f"{c.name}_jb{i}", [(r, z1 - .045), (r + .012, z1 - .03), (r + .012, z1 + .02), (r - .01, z1 + .03), (r - .05, z1 + .02)], k, e, 40)
            for a in (-2.4, -.8, .8, 2.4): soft(box(f"{c.name}_jl{i}{a}", (.03, .02, .085), ((r + .02) * sin(a), -(r + .02) * cos(a), z1 - .005), y, 1, e, a), .005)
            b = ball(f"{c.name}_jn{i}", (.040, .02, .040), cloth("goldb", (255, 214, 80)), e, (0, -r - .025, z1 - .01), 16, 8); self.s.append((e, b))
    def on(self, i, button=True):
        for j, (e, b) in enumerate(self.s):
            for o in e.children_recursive: o.hide_render = j != i or (o == b and not button)


class Pair:
    """A pair of trousers that stands up by itself, which is more than can be said for some."""
    def __init__(self, n, label, col, band, font, w=.9, h=1.2, bg=PINK):
        q = self.o = empty(n); q["far"] = 5.0; b = self.b = empty(n + "_b", q); self.w = w; m, k = cloth(n + "_m", col), cloth(n + "_k", band); self.leg = [soft(box(f"{n}_l{i}", (w * .44, .34, h * .56), (s * w * .245, 0, h * .30), m, 1, b), .06) for i, s in enumerate((-1, 1))]; soft(box(n + "_h", (w, .38, h * .44), (0, 0, h * .74), m, 1, b), .07); self.band = soft(box(n + "_w", (w * 1.06, .43, h * .15), (0, 0, h * .98), k, 1, b), .04); smile.put(n, 0, -.23, h * .74, w * .74, b); sign(n + "_t", label, .20 * max(1, w), (0, -.25, h * 1.16), bg, WHITE, font, b); self.arm = Limbs(n, w * .52, h * .8, .42 * w, m, b)
    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, wide=0.0, yaw=0.0):
        s = b.sway(f, 2); q = b.sq(f, amt * 1.3); self.o.location = (x, y, z + b.hop(f, amt) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .14 * s * amt, yaw); self.b.scale = ((2 - q) * (1 + wide), 1, q); [setattr(o, "location", (o.location[0], -.10 * amt * d * s, o.location[2])) for o, d in zip(self.leg, (1, -1))]; self.arm.at(.6 + .7 * s * amt, .6 - .7 * s * amt)


class Parcel:
    def __init__(self, i, w=.9, h=.7, label=None, font=None):
        n = f"pcl{i}"; q = self.o = empty(n); q["far"] = 5.0; b = self.b = empty(n + "_b", q); soft(box(n + "_m", (w, w * .8, h), (0, 0, h / 2), cloth("krft", KR), 1, b), .03); box(n + "_t", (.20 * w, w * .8 + .02, h + .02), (0, 0, h / 2), cloth("ptape", PINK), 1, b); smile.put(n, 0, -w * .4 - .03, h * .52, w * .72, b); self.h = h
        if label: sign(n + "_s", label, .22, (0, -w * .4 - .05, h * .16), WHITE, (60, 80, 180), font, b)
    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, ph=0): s = b.sway(f, 2, ph); q = b.sq(f, amt * 1.2); self.o.location = (x, y, z + b.hop(f, amt) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .14 * s * amt, 0); self.b.scale = (2 - q, 1, q)


class Hall:
    def __init__(self, font):
        q = self.o = empty("hal"); a = np.zeros((64, 64, 3)); a[:] = PINK; a[:, ::16] = a[:, 1::16] = (255, 158, 196); box("hal_w", (14, .2, 8), (0, 3.4, 3.8), mk("halw", a, rough=.8), 2.4, q); a = np.zeros((32, 32, 3)); a[:] = (120, 176, 250); a[::16] = (92, 146, 232); box("hal_f", (14, 14, .2), (0, -2.4, -.1), mk("half", a, rough=.6, spec=.3), 2, q); d = self.d = empty("hal_d", q); d.location = (0, 3.25, 0); soft(box("hal_df", (2.2, .12, 3.7), (0, 0, 1.85), cloth("winf", WHITE), 1, d), .05); soft(box("hal_dd", (1.9, .10, 3.45), (0, -.06, 1.75), cloth("hald", DEN), 1, d), .05); ball("hal_dk", (.10, .10, .10), cloth("goldb", (255, 214, 80)), d, (.72, -.16, 1.7), 12, 8); smile.put("hald", 0, -.14, 2.2, 1.2, d); sign("hal_s", "문 앞에 둠", .40, (0, 3.1, 4.25), WHITE, (60, 80, 180), font, q)
        m = self.m = empty("hal_m", q); m.location = (2.15, 2.5, 0); lathe("hal_mf", [(.001, -.06), (.72, -.06), (.72, .06), (.001, .06)], cloth("winf", WHITE), m, 40).rotation_euler = (pi / 2, 0, 0); bpy.data.objects["hal_mf"].scale = (1, 1.75, 1); bpy.data.objects["hal_mf"].location = (0, 0, 1.5); ghost(ball("hal_mg", (.62, .02, 1.12), glow("mirg", (200, 236, 255)), m, (0, -.08, 1.5), 32, 16)); smile.put("halm", 0, -.12, 1.7, .74, m)
    def pose(self, f, b, amt): s = b.sway(f, 4); q = b.sq(f, amt * .8); self.d.scale = (2 - q, 1, q); self.m.rotation_euler = (0, .08 * s * amt, 0)


class Fit:
    """피팅룸. The light is unkind on purpose."""
    def __init__(self, font):
        q = self.o = empty("fit"); q.location = (FX_, 0, 0); a = np.zeros((32, 64, 3)); t = np.arange(64) % 16; a[:] = np.array(DEN)[None, None]; a[:, t < 5] = DARK; a[:, t > 12] = (92, 136, 236); ghost(box("fit_w", (22, .2, 20), (0, 5, 6), mk("fitw", a, rough=.8), 4, q)); box("fit_f", (22, 18, .2), (0, -3, -.1), cloth("fitf", (255, 170, 204)), 1, q); lathe("fit_d", [(.001, 0), (2.4, 0), (2.4, .28), (.001, .28)], cloth("fitd", WHITE), q, 48); smile.put("fit", 0, -2.44, .14, .8, q); self.s = sign("fit_s", "피팅룸", .74, (0, 4.4, 5.2), PINK, WHITE, font, q); self.b = [ghost(ball(f"fit_l{i}", (.14,) * 3, glow(f"fitl{i % 2}", ((255, 246, 200), (255, 150, 200))[i % 2]), q, (0, 0, 0), 10, 6)) for i in range(14)]
    def pose(self, f, b):
        self.s.scale = (b.sq(f, 1.3),) * 3
        for i, o in enumerate(self.b): a = pi * i / 13; o.location = (2.9 * cos(a), 4.2, 1.5 + 2.9 * sin(a)); o.scale = (.14 * (1.5 if (i + b.n(f)) % 2 else 1),) * 3


class Big:
    """A building's pair. Somebody measured the whole street."""
    def __init__(self, h):
        n = h.n; z = h.h * .36; d, k, y = cloth("denim", DEN), cloth("denimd", DARK), cloth("stitch", ST_); box(n + "_jb", (h.w + .24, h.d + .24, z), (0, 0, z / 2), d, 1, h.o); box(n + "_jw", (h.w + .34, h.d + .34, .34), (0, 0, z), k, 1, h.o)
        for i in range(5): x = (i - 2) * h.w * .23; [box(f"{n}_jo{i}{s}", (.15, .10, .50), (x, s * (h.d / 2 + .20), z), y, 1, h.o) for s in (-1, 1)]
        ball(n + "_jn", (.22, .10, .22), cloth("goldb", (255, 214, 80)), h.o, (0, -h.d / 2 - .24, z), 16, 8)
        for l in h.legs: l.data.materials[0] = d


class Line:
    """If it is too small, hang it out. If it is a building, use more pegs."""
    def __init__(self, W=8.0, Z=12.6):
        self.W, self.Z = W, Z; self.rope = tube("wl_r", .10, cloth("wlr", (255, 250, 240)), 17, None); self.rope["far"] = 9.0; self.post = []
        for i, s in enumerate((-1, 1)): q = empty(f"wl_p{i}"); q.location = (EX + s * W, 0, 0); lathe(f"wl_s{i}", [(.34, 0), (.34, Z + .7), (.001, Z + .7)], cloth("wls", PINK, WHITE, 16, 6), q, 20); ball(f"wl_b{i}", (.72, .72, .72), cloth("wlb", (255, 206, 90)), q, (0, 0, Z + 1.0), 24, 16); smile.put(f"wl{i}", 0, -.75, Z + 1.0, .95, q); self.post.append(q)
        self.peg = []
        for i in range(8): e = empty(f"peg{i}"); e["far"] = 9.0; soft(box(f"peg_b{i}", (.34, .50, 1.0), (0, 0, 0), cloth(f"pegm{i % 4}", ((255, 110, 150), (255, 206, 90), (110, 220, 200), (120, 180, 255))[i % 4]), 1, e), .08); smile.put(f"peg{i}", 0, -.28, .12, .36, e); self.peg.append(e)
    def y(self, x, sag): return self.Z - sag * (1 - (x / self.W) ** 2)
    def at(self, sag, amt=0.0, f=0.0): set_tube(self.rope, [(EX + x, 0, self.y(x, sag) + amt * sin(x * 1.3 + f) * (1 - (x / self.W) ** 2)) for x in np.linspace(-self.W, self.W, 17)])
    def off(self): self.rope.hide_render = True; [setattr(p, "location", (70, 0, -60)) for p in (*self.post, *self.peg)]
    def on(self): self.rope.hide_render = False; [setattr(p, "location", (EX + s * self.W, 0, 0)) for p, s in zip(self.post, (-1, 1))]
