"""EP16's sets: a fish-bread cart in the snow, a debate with only two sides, and an iron the size of a crossroads. Midnight blue and hot custard."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, tube, set_tube, to_image
from metro import mk
from outfit import cloth
from office import soft
from street import sign, EX
from game import Mob
from feast import glow, ghost
from diet import Limbs
sin, cos, pi = math.sin, math.cos, math.pi
NAVY, GOLD, CRUST, RED, CREAM, WHITE, IRON, BLUE = (34, 44, 120), (255, 196, 84), (196, 116, 44), (236, 56, 60), (255, 244, 218), (255, 255, 255), (62, 60, 84), (60, 130, 240)
VX = -48.0


class Fish:
    """붕어빵. Custard or red bean, it will not say."""
    def __init__(self, n):
        q = self.o = empty(n); q["far"] = 4.0; b = self.b = empty(n + "_b", q); g, d = cloth("fbg", GOLD), cloth("fbd", CRUST); ball(n + "_m", (.74, .26, .46), g, b, (0, 0, 0), 30, 18); ball(n + "_e", (.77, .17, .49), d, b, (0, .05, 0), 30, 18)
        for i, (x, k) in enumerate(((.12, 1.0), (.34, .9), (.54, .7))): t = tube(f"{n}_s{i}", .018, d, 7, b); set_tube(t, [(x + .10 * cos(a) * k - .05, -.262 * math.sqrt(max(.05, 1 - ((x + .10 * cos(a) * k) / .74) ** 2 - (.30 * k * sin(a) / .46) ** 2)), .30 * k * sin(a)) for a in np.linspace(-1.3, 1.3, 7)])
        smile.put(n, -.30, -.275, .05, .56, b).rotation_euler = (0, 0, -.16); f = ball(n + "_f", (.24, .07, .17), d, b, (.08, 0, .46), 14, 8); f.rotation_euler = (0, .3, 0); j = self.j = empty(n + "_j", b); j.location = (.66, 0, 0)
        for i, s in enumerate((-1, 1)): o = ball(f"{n}_t{i}", (.34, .11, .17), g, j, (.24, 0, s * .15), 18, 10); o.rotation_euler = (0, -s * .62, 0); o = ball(f"{n}_u{i}", (.36, .07, .20), d, j, (.24, .04, s * .15), 18, 10); o.rotation_euler = (0, -s * .62, 0)
        self.ft = [ball(f"{n}_l{i}", (.11, .15, .08), d, q, (0, 0, 0), 12, 8) for i in (0, 1)]

    def at(self, x, y, z, f, b, k=1.0, amt=1.0, flip=1, lean=0.0, ph=0):
        s = b.sway(f + ph, 1); q = b.sq(f + ph, amt); self.o.location = (x, y, z); self.o.scale = (k * flip, k, k); h = b.hop(f + ph, amt * .9); self.b.location = (0, 0, .56 + h); self.b.scale = (2 - q, 1, q); self.b.rotation_euler = (0, lean + .16 * s * amt, .16 * s * amt); self.j.rotation_euler = (0, .55 * s * amt, .75 * s * amt)
        for i, o in enumerate(self.ft): o.location = ((-.24, .24)[i], -.04, .08 + .14 * amt * max(0, (-1, 1)[i] * b.sway(f + ph, 2)))


class Cart:
    def __init__(self, font):
        q = self.o = empty("crt"); a = np.zeros((96, 160, 3)); t = np.linspace(0, 1, 96)[:, None, None]; a[:] = np.array((26, 30, 100)) * (1 - t) + np.array((92, 74, 190)) * t; rng = np.random.default_rng(4); [a.__setitem__((rng.integers(0, 70), rng.integers(0, 160)), (255, 250, 220)) for _ in range(60)]; ghost(box("crt_w", (24, .2, 12), (0, 6.5, 5.5), mk("crtw", a, emit=True, haze=0), 24, q)); box("crt_f", (24, 16, .2), (0, -1.5, -.1), cloth("snowf", (226, 236, 255)), 1, q)
        for i, (x, r) in enumerate(((-3.6, 1.3), (3.9, 1.6), (-1.5, .8), (1.9, .7))): ball(f"crt_h{i}", (r * 1.5, .8, r), cloth("snowf", (226, 236, 255)), q, (x, 4.6, 0), 24, 12); smile.put(f"crth{i}", x, 3.78, r * .45, r, q)
        c = self.c = empty("crt_c", q); c.location = (0, 1.5, 0); soft(box("crt_b", (3.7, 1.2, .98), (0, 0, .62), cloth("crtb", RED), 1, c), .08); soft(box("crt_t", (3.9, 1.4, .12), (0, 0, 1.15), cloth("crtt", WHITE), 1, c), .04); smile.put("crt", 0, -.62, .74, 1.1, c)
        for s in (-1, 1): tube(f"crt_p{s}", .06, cloth("crtt", WHITE), 2, c); set_tube(bpy.data.objects[f"crt_p{s}"], [(s * 1.75, .3, 1.1), (s * 1.75, .3, 3.1)]); w = empty(f"crt_wh{s}", c); w.location = (s * 1.25, -.62, .30); w.rotation_euler = (pi / 2, 0, 0); lathe(f"crt_wl{s}", [(.001, -.07), (.30, -.07), (.30, .07), (.001, .07)], cloth("tyre", (54, 46, 78)), w, 24)
        r = self.roof = empty("crt_r", c); r.location = (0, 0, 3.1)
        for i in range(8): soft(box(f"crt_a{i}", (.52, 1.9, .16), (-1.82 + .52 * i, -.1, .22), cloth(f"awn{i % 2}", (RED, WHITE)[i % 2]), 1, r), .04); ball(f"crt_v{i}", (.26, .10, .22), cloth(f"awn{i % 2}", (RED, WHITE)[i % 2]), r, (-1.82 + .52 * i, -1.05, .16), 14, 8)
        sign("crt_s", "붕어빵", .62, (0, -1.10, .72), GOLD, (150, 40, 30), font, r); self.bulb = [ghost(ball(f"crt_l{i}", (.12,) * 3, glow(f"crtl{i % 2}", ((255, 226, 120), (255, 150, 90))[i % 2]), r, (-1.7 + .567 * i, -1.12, -.10), 12, 8)) for i in range(7)]
        self.iron = empty("crt_i", c); self.iron.location = (0, -.1, 1.22); soft(box("crt_ib", (3.0, .9, .14), (0, 0, .07), cloth("iron", IRON), 1, self.iron), .04)
        self.fl = [ghost(ball(f"flk{i}", (.055 + .03 * (i % 3),) * 3, glow("flk", WHITE), q, (0, 0, 0), 8, 6)) for i in range(34)]; self.rn = np.random.default_rng(8).random((34, 3))

    def snow(self, f, x=0.0, w=8.0, h=6.0, y=-3.0, k=1.0):
        for o, (a, b, c) in zip(self.fl, self.rn): u = (a + f * (.008 + .006 * b)) % 1; o.location = (x + (b - .5) * w + .2 * k * sin(f * .12 + 9 * a), y + 5 * c * k, h * (1 - u)); o.scale = ((.055 + .04 * c) * k,) * 3

    def pose(self, f, b, amt):
        s = b.sway(f, 4); q = b.sq(f, amt * .7); self.c.scale = (2 - q, 1, q); self.c.rotation_euler = (0, .03 * s * amt, 0); self.roof.rotation_euler = (0, -.07 * s * amt, 0); self.roof.location.z = 3.1 + .22 * b.hop(f, amt)
        for i, o in enumerate(self.bulb): o.scale = (.12 * (1.35 if (b.n(f) + i) % 2 and amt else 1),) * 3


class Versus:
    """Left or right. There is no middle."""
    def __init__(self, font):
        q = self.o = empty("vs"); q.location = (VX, 0, 0)
        for s, c, d in ((-1, BLUE, (90, 160, 255)), (1, RED, (255, 110, 96))): a = np.zeros((64, 64, 3)); a[:] = c; yy, xx = np.mgrid[0:64, 0:64]; a[(yy + s * xx) % 32 < 16] = d; ghost(box(f"vs_w{s}", (12, .2, 14), (s * 6, 5.5, 6), mk(f"vsw{s}", a, rough=.8), 3, q)); box(f"vs_f{s}", (12, 16, .2), (s * 6, -2, -.1), cloth(f"vsf{s}", tuple(int(x * .75) for x in c)), 1, q)
        v = self.v = empty("vs_s", q); v.location = (0, 3.6, 5.6); lathe("vs_d", [(.001, -.1), (1.15, -.1), (1.15, .1), (.001, .1)], cloth("vsd", GOLD), v, 40).rotation_euler = (pi / 2, 0, 0); sign("vs_t", "VS", 1.0, (0, -.16, 0), GOLD, (70, 30, 90), font, v)
        self.fl = []
        for i, (t, c) in enumerate((("머리파", BLUE), ("꼬리파", RED))): p = empty(f"vs_p{i}", q); tube(f"vs_pl{i}", .05, cloth("crtt", WHITE), 2, p); set_tube(bpy.data.objects[f"vs_pl{i}"], [(0, 0, 0), (0, 0, 3.0)]); sign(f"vs_pt{i}", t, .70, (0, -.05, 3.1), WHITE, c, font, p); self.fl.append(p)

    def pose(self, f, b):
        self.v.rotation_euler = (0, .16 * b.sway(f, 2), 0); self.v.scale = (b.sq(f, 1.2),) * 3
        for i, p in enumerate(self.fl): p.location = ((-1.28, 1.28)[i], 1.9, .3 * b.hop(f, 1)); p.rotation_euler = (0, .16 * b.sway(f, 2, i * pi), 0)


class Iron:
    """The mould. Opens like a book, closes like an opinion."""
    def __init__(self):
        q = self.o = empty("irn"); q.location = (EX, 0, 0); q["far"] = 6.0; m, g = cloth("iron", IRON), cloth("irong", (110, 106, 140)); soft(box("irn_b", (6.2, 4.0, 1.0), (0, 0, .5), m, 1, q), .15); soft(box("irn_r", (5.4, 3.2, .10), (0, 0, 1.02), g, 1, q), .04); smile.put("irn", 0, -2.03, .50, 1.8, q)
        l = self.l = empty("irn_l", q); l.location = (0, 2.0, 1.0); l["far"] = 6.0; soft(box("irn_lb", (6.2, 4.0, .9), (0, -2.0, .5), m, 1, l), .15); tube("irn_h", .20, cloth("ironh", (255, 120, 70)), 4, l); set_tube(bpy.data.objects["irn_h"], [(-1.2, -4.0, .5), (-1.0, -4.9, .5), (1.0, -4.9, .5), (1.2, -4.0, .5)]); smile.put("irnl", 0, -4.03, .5, 1.6, l)
    def shut(self, u): self.l.rotation_euler = (1.75 * u, 0, 0)            # 0 shut, 1 open


class Fin:
    """What the iron does to a building: a tail, a fin, and a lovely colour."""
    def __init__(self, h, side=1):
        n = h.n; self.h, self.side = h, side; j = self.j = empty(n + "_fj", h.o); j.location = (side * (h.w / 2 - .05), .2, h.h * .24); g, d = cloth("fbg", GOLD), cloth("fbd", CRUST); r = h.w * .50
        for i, s in enumerate((-1, 1)): o = ball(f"{n}_fa{i}", (r, .30, r * .48), g, j, (side * r * .72, 0, s * r * .42), 20, 12); o.rotation_euler = (0, -s * side * .62, 0); o = ball(f"{n}_fb{i}", (r * 1.07, .20, r * .56), d, j, (side * r * .72, .12, s * r * .42), 20, 12); o.rotation_euler = (0, -s * side * .62, 0)
        self.t = ball(n + "_fc", (h.w * .26, .2, h.w * .20), d, h.o, (0, 0, h.h + .1), 18, 10); b = bpy.data.objects[n + "_b"]; self.b = b; self.raw = [s.material for s in b.material_slots]; self.done = []
        for m in self.raw:
            i = next(x.image for x in m.node_tree.nodes if x.type == "TEX_IMAGE"); w, h_ = i.size; a = np.array(i.pixels[:]).reshape(h_, w, -1)[::-1, :, :3]; l = a.mean(2, keepdims=True); l = l / max(1e-3, np.percentile(l, 60)); k = np.clip(l, .25, 1.12) * np.array(GOLD) ; self.done.append(mk(n + "_gold", np.clip(k, 0, 255), rough=.6))
    def bake(self, on):
        for s, a, b in zip(self.b.material_slots, self.raw, self.done): s.material = b if on else a
        for o in (*self.j.children_recursive, self.t): o.hide_render = not on
    def wag(self, v, amt=1.0): self.j.rotation_euler = (0, .42 * v * amt, .62 * v * amt * self.side)


def bag(font):
    """The winner. It has been warm once."""
    m = Mob("bag", "종이봉투", 1.5, 2.0, (-.42, 1.05, .82), GOLD, (150, 60, 30), font, lz=.50); a = np.zeros((32, 32, 3)); a[:] = (238, 206, 160); a[:, ::8] = (222, 186, 138); soft(box("bag_b", (1.55, .72, 1.75), (0, 0, .92), mk("bagm", a), 1.5, m.b), .06)
    for i in range(6): ball(f"bag_z{i}", (.17, .10, .14), cloth("bagz", (250, 226, 186)), m.b, (-.65 + .26 * i, -.30, 1.80), 10, 6)
    m.arm = Limbs("bag", .80, 1.0, .58, cloth("bagz", (250, 226, 186)), m.b); return m
