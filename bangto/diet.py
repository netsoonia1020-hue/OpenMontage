"""EP13's sets: a kitchen that has been waiting, a bucket that knows the way, a scale with opinions, and a burger you could live in.
Hot pink and butter yellow, with one green thing in the corner that nobody has touched."""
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
PINK, YEL, CREAM, GREEN, RED, GOLD, WHITE = (255, 104, 158), (255, 214, 76), (255, 244, 214), (112, 214, 92), (240, 56, 70), (226, 142, 52), (255, 255, 255)
GX = -46.0                                                               # where the scale lives


class Limbs:
    """Two arms for something that was never supposed to have any."""
    def __init__(self, n, w, z, r, m, parent): self.w, self.z, self.r = w, z, r; self.a = [(tube(f"{n}_a{i}", r * .16, m, 3, parent), ball(f"{n}_h{i}", (r * .34,) * 3, cloth("glove", WHITE), parent)) for i in (0, 1)]
    def at(self, *A):
        for i, s in enumerate((-1, 1)):
            a = A[i]; p = (s * self.w, -.05, self.z); h = (p[0] + s * self.r * cos(a), -.22, p[2] + self.r * sin(a)); set_tube(self.a[i][0], [p, (p[0] + s * self.r * .5 * cos(a * .6), -.14, p[2] + self.r * .5 * sin(a * .6)), h]); self.a[i][1].location = h


class Kitchen:
    def __init__(self, font):
        q = self.o = empty("kt"); n = 128; a = np.zeros((n, n, 3)); a[:] = (255, 122, 170); a[:, ::32] = (255, 170, 200); a[::32] = (255, 170, 200); ghost(box("kt_w", (20, .2, 12), (0, 4.4, 5), mk("ktw", a, rough=.7), 4, q))
        a = np.zeros((64, 64, 3)); a[:] = CREAM; a[:32, :32] = YEL; a[32:, 32:] = YEL; box("kt_f", (20, 14, .2), (0, -1.6, -.1), mk("ktf", a, rough=.6), 1.7, q); y = cloth("kty", YEL); w = cloth("ktwh", WHITE)
        soft(box("kt_c", (9, 1.3, 1.25), (1.6, 3.5, .62), y, 1, q), .06); soft(box("kt_t", (9.2, 1.5, .16), (1.6, 3.46, 1.32), w, 1, q), .05)
        f = self.fr = empty("frd", q); f.location = (-2.15, 3.0, 0); mt = cloth("frm", (110, 226, 214)); soft(box("frd_b", (1.7, 1.2, 3.5), (0, 0, 1.75), mt, 1, f), .16); box("frd_l", (1.62, .03, .05), (0, -.61, 2.15), cloth("frl", (60, 170, 165)), 1, f); [soft(box(f"frd_h{i}", (.08, .12, .5), (.62, -.66, z), w, 1, f), .03) for i, z in enumerate((2.55, 1.6))]; smile.put("frd", -.05, -.62, 2.75, 1.25, f)
        c = self.cl = empty("ckl", q); c.location = (.15, 4.2, 4.6); lathe_ = lathe("ckl_b", [(.001, -.08), (.62, -.08), (.62, .08), (.52, .10), (.001, .10)], y, c, 32); lathe_.rotation_euler = (pi / 2, 0, 0); smile.put("ckl", 0, -.16, 0, .8, c)
        p = self.pot = empty("pot", q); p.location = (2.0, 3.3, 1.4); lathe("pot_b", [(.001, 0), (.46, 0), (.50, .5), (.44, .52), (.001, .52)], cloth("potm", RED), p, 28); self.lid = empty("pot_l", p); lathe("pot_c", [(.52, 0), (.44, .12), (.10, .20), (.001, .20)], cloth("potm", RED), self.lid, 28); ball("pot_k", (.09,) * 3, w, self.lid, (0, 0, .28), 12, 8); smile.put("pot", 0, -.50, .26, .62, p)
        t = self.tb = empty("tbl", q); lathe("tbl_t", [(.001, .84), (1.05, .84), (1.08, .92), (1.02, .98), (.001, .98)], w, t, 40); lathe("tbl_l", [(.36, 0), (.10, .10), (.10, .84)], cloth("tblp", PINK), t, 24); t.location = (0, 1.35, 0)
        d = self.dr = empty("dor", q); soft(box("dor_f", (2.7, .24, 4.3), (0, .12, 2.15), y, 1, d), .06); box("dor_i", (2.1, .26, 3.85), (0, .10, 1.92), glow("dori", (255, 250, 214)), 1, d); h = self.hinge = empty("dor_h", d); h.location = (-1.05, -.06, 0); soft(box("dor_p", (2.08, .16, 3.8), (1.04, 0, 1.9), cloth("dorp", (110, 226, 214)), 1, h), .06); smile.put("dor", 1.04, -.09, 2.5, 1.2, h); ball("dor_k", (.10,) * 3, y, h, (1.85, -.16, 1.75), 12, 8); d.location = (0, 0, -30)

    def pose(self, f, b, amt):
        s = b.sway(f, 4)
        for i, o in enumerate((self.fr, self.pot)): q = b.sq(f + 2 * i, amt); o.scale = (2 - q, 1, q); o.rotation_euler = (0, .05 * s * amt * (-1) ** i, 0)
        self.lid.location = (0, 0, .52 + .30 * b.hop(f, amt)); self.lid.rotation_euler = (0, .25 * s * amt, 0); self.cl.rotation_euler = (0, .22 * s * amt, 0)

    def door(self, u): self.dr.location = (0, .6, 0) if u is not None else (0, 0, -30); self.hinge.rotation_euler = (0, 0, -1.9 * (u or 0))


class Bucket:
    """It was ordered before the speech."""
    def __init__(self, font):
        q = self.o = empty("bkt"); a = np.zeros((64, 128, 3)); a[:] = WHITE; a[:, (np.arange(128) // 8) % 2 == 0] = RED; self.b = empty("bkt_b", q); lathe("bkt_c", [(.001, 0), (.50, 0), (.68, 1.05), (.72, 1.08), (.70, 1.14), (.64, 1.10), (.001, 1.02)], mk("bktm", a, rough=.6), self.b, 40)
        ghost(ball("bkt_p", (.50, .10, .34), cloth("bktp", YEL), self.b, (0, -.52, .56), 28, 16)).rotation_euler = (.16, 0, 0); smile.put("bkt", 0, -.68, .60, .74, self.b); self.arm = Limbs("bkt", .62, .62, .52, cloth("bkta", RED), self.b); self.leg = [ball(f"bkt_f{i}", (.16, .20, .10), cloth("bkta", RED), q) for i in (0, 1)]
        self.top = [stick(f"bk{i}", self.b, False) for i in range(4)]; [setattr(o, "location", ((i - 1.5) * .26, .05 * (-1) ** i, 1.02)) for i, o in enumerate(self.top)]; [setattr(o, "rotation_euler", (0, (i - 1.5) * .28, 0)) for i, o in enumerate(self.top)]

    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, arms=None, full=4):
        s = b.sway(f, 2); q = b.sq(f, amt * 1.2); self.o.location = (x, y, z + b.hop(f, amt * .8) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .10 * s * amt, 0); self.b.scale = (2 - q, 2 - q, q); self.b.location = (0, 0, .10); self.arm.at(*(arms or (.5 + .6 * s, .5 - .6 * s)))
        for i, o in enumerate(self.leg): o.location = ((-1, 1)[i] * .28, -.06, .09)
        for i, o in enumerate(self.top): o.scale = (1, 1, 1 if i < full else .001); o.location.z = 1.02 + .10 * b.hop(f + 3 * i, amt)


def stick(n, parent=None, face=True):
    """A drumstick. Meat up, bone down, no regrets."""
    q = empty(f"stk_{n}", parent); lathe(f"stk_m{n}", [(.001, .22), (.10, .24), (.24, .42), (.28, .62), (.20, .82), (.001, .90)], cloth("fried", GOLD), q, 24); lathe(f"stk_b{n}", [(.001, .02), (.06, .02), (.055, .30)], cloth("bone", CREAM), q, 12); [ball(f"stk_k{n}{s}", (.075,) * 3, cloth("bone", CREAM), q, (s * .055, 0, .03), 10, 8) for s in (-1, 1)]
    if face: smile.put(f"stk{n}", 0, -.285, .60, .36, q)
    return q


class Leaf:
    """Lettuce. It was in the speech."""
    def __init__(self):
        q = self.o = empty("let"); self.b = empty("let_b", q); g = [cloth("let0", GREEN), cloth("let1", (170, 236, 120))]
        for r in range(2):
            for i in range(7): a = 2 * pi * (i + r * .5) / 7; ball(f"let_{r}{i}", (.34 - .06 * r, .16, .46 - .05 * r), g[r], self.b, (cos(a) * (.40 - .14 * r), sin(a) * (.30 - .12 * r) + .06, .52 + .14 * r), 16, 10).rotation_euler = (0, .5 * cos(a), a + pi / 2)
        ball("let_c", (.44, .36, .46), g[1], self.b, (0, 0, .48), 24, 16); smile.put("let", 0, -.40, .50, .66, self.b); self.arm = Limbs("let", .46, .42, .44, g[0], self.b)

    def at(self, x, y, z, f, b, amt=1.0, k=1.0, arms=None, sag=0.0): s = b.sway(f, 2, 1); q = b.sq(f, amt * 1.2) * (1 - .35 * sag); self.o.location = (x, y, z + b.hop(f, amt * .8) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, .14 * s * amt + .2 * sag, 0); self.b.scale = (2 - q, 1, q); self.arm.at(*(arms or (.9 + .5 * s, .9 - .5 * s)))


class Scale:
    """It only wanted one at a time."""
    def __init__(self, font):
        q = self.o = empty("scl"); q.location = (GX, 0, 0); n = 128; a = np.zeros((n, n, 3)); a[:] = (255, 214, 76); a[(np.add.outer(np.arange(n), np.arange(n)) // 16) % 2 == 0] = (255, 196, 40); ghost(box("scl_w", (26, .2, 18), (0, 5.4, 7), mk("sclw", a, rough=.8), 6, q)); box("scl_f", (26, 16, .2), (0, -2, -.1), cloth("sclf", PINK), 1, q)
        p = self.p = empty("scl_p", q); m = cloth("sclm", (110, 226, 214)); w = cloth("ktwh", WHITE); soft(box("scl_b", (6.4, 2.7, .42), (0, -.2, .30), m, 1, p), .16); soft(box("scl_t", (6.0, 2.3, .10), (0, -.2, .54), w, 1, p), .04)
        c = self.c = empty("scl_c", p); soft(box("scl_n", (.9, .5, 3.4), (0, 1.5, 2.0), m, 1, c), .12); d = self.d = empty("scl_d", c); d.location = (0, 1.3, 4.35); e = lathe("scl_e", [(.001, -.2), (1.62, -.2), (1.66, .16), (1.46, .22), (.001, .22)], m, d, 48); e.rotation_euler = (pi / 2, 0, 0); ball("scl_g", (1.44, .05, 1.44), w, d, (0, -.20, 0), 48, 12)
        for i in range(12): t = 2 * pi * i / 12; box(f"scl_k{i}", (.07, .04, .22), (1.20 * sin(t), -.245, 1.20 * cos(t)), cloth("tyre", (54, 46, 78)), 1, d).rotation_euler = (0, t, 0)
        smile.put("scl", 0, -.29, -.42, 1.35, d); self.nd = empty("scl_nd", d); self.nd.location = (0, -.34, .35); rod("scl_r", (0, 0, 0), (0, 0, .85), .06, cloth("ndl", RED), self.nd); ball("scl_x", (.13, .06, .13), cloth("ndl", RED), self.nd, (0, 0, 0), 14, 10); self.arm = Limbs("scl", 1.5, 0, 1.0, m, d)

    def pose(self, f, b, heavy, needle):
        s = b.sway(f); self.p.location = (0, 0, -.16 * heavy + .05 * b.hop(f, 1)); self.c.rotation_euler = (0, .05 * s, 0); q = b.sq(f, 1.2); self.d.scale = (2 - q, 1, q); self.d.rotation_euler = (0, .10 * s, 0); self.nd.rotation_euler = (0, needle, 0); self.arm.at(.6 + .7 * s, .6 - .7 * s)


class Burger:
    """The food pyramid, standing up."""
    def __init__(self):
        L = self.L = {}; bun = cloth("bun", (236, 158, 72), None); se = cloth("sesame", CREAM)
        e = L["base"] = empty("bgr_a"); lathe("bgr_a1", [(.001, 0), (2.5, 0), (2.85, .35), (2.8, .85), (2.55, 1.0), (.001, 1.0)], bun, e, 56); smile.put("bgra", 0, -2.86, .52, 1.6, e); self.foot = [ball(f"bgr_f{i}", (.62, .85, .36), cloth("cometie", RED), e) for i in (0, 1)]
        e = L["leaf"] = empty("bgr_l"); P = []; g = cloth("let0", GREEN)
        for i in range(18): a = 2 * pi * i / 18; ball(f"bgr_l{i}", (.68, .46, .20), g, e, (cos(a) * 2.45, sin(a) * 2.0, .18 + .10 * (i % 2)), 16, 8).rotation_euler = (.25 * (-1) ** i, 0, a + pi / 2)
        lathe("bgr_lc", [(.001, .08), (2.4, .08), (2.4, .30), (.001, .30)], g, e, 40)
        e = L["patty"] = empty("bgr_p"); lathe("bgr_p1", [(.001, 0), (2.5, 0), (2.72, .3), (2.66, .72), (2.4, .85), (.001, .85)], cloth("patty", (136, 70, 44)), e, 56); smile.put("bgrp", 0, -2.73, .42, 1.4, e)
        e = L["cheese"] = empty("bgr_c"); c = cloth("chs", (255, 200, 40)); soft(box("bgr_c1", (4.9, 3.6, .24), (0, 0, .12), c, 1, e), .08); [ball(f"bgr_cd{i}", (.34, .12, .55 + .22 * (i % 2)), c, e, (x, -1.80, -.12), 16, 10) for i, x in enumerate((-1.7, -.6, .7, 1.8))]
        e = L["top"] = empty("bgr_t"); lathe("bgr_t1", [(.001, 0), (2.6, 0), (2.85, .28), (2.7, .95), (2.0, 1.75), (1.0, 2.15), (.001, 2.25)], bun, e, 56); smile.put("bgrt", 0, -2.72, .98, 2.1, e); rng = np.random.default_rng(4)
        for i in range(22): a = -pi + pi * (i + .5) / 22 + .1 * rng.random(); t = (.35, .7, .95)[i % 3]; r = 2.75 * math.sin(t * 1.25); z = 2.2 - 1.9 * (r / 2.8) ** 3; ball(f"bgr_s{i}", (.10, .10, .16), se, e, (cos(a) * r, sin(a) * r * .98, z), 10, 6)
        for e in L.values(): e["far"] = 6.0; e.location = (EX, 0, -60)


def can(font):
    """The winner. If it tasted good, it was this."""
    m = Mob("zero", "0칼로리", 1.0, 1.7, (-.62, 1.08, .86), WHITE, (232, 40, 110), font, lz=.50); lathe("zero_b", [(.001, 0), (.50, 0), (.60, .10), (.60, 1.52), (.50, 1.66), (.46, 1.62), (.001, 1.62)], cloth("zerom", (255, 74, 140)), m.b, 48); lathe("zero_r", [(.606, .16), (.612, .20), (.612, .27), (.606, .31)], cloth("zeror", YEL), m.b, 48); lathe("zero_q", [(.606, 1.36), (.612, 1.39), (.612, 1.45), (.606, 1.48)], cloth("zeror", YEL), m.b, 48); ball("zero_t", (.16, .10, .03), cloth("zeror", YEL), m.b, (0, -.12, 1.68), 14, 8)
    s = rod("zero_s", (.22, .1, 1.5), (.42, .1, 2.35), .06, cloth("ktwh", WHITE), m.b); m.arm = Limbs("zero", .56, .80, .62, cloth("zerom", (255, 74, 140)), m.b); return m
