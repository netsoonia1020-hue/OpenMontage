"""EP17's sets: a room that belongs to the cat, a stage for patting its bottom, and what the street would look like with ears. Tangerine and mint."""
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
TAN, CREAM, MINT, PINK, KRAFT, WHITE = (255, 160, 64), (255, 240, 214), (110, 220, 200), (255, 140, 170), (214, 160, 104), (255, 255, 255)
PX = -48.0


def ear(n, k, m, inn, parent, loc, tilt):
    e = empty(n, parent); e.location = loc; e.rotation_euler = (0, tilt, 0); o = lathe(n + "_o", [(.30 * k, 0), (.17 * k, .26 * k), (.03 * k, .48 * k), (.001, .50 * k)], m, e, 20); o.scale = (1, .55, 1); o = lathe(n + "_i", [(.19 * k, .02 * k), (.10 * k, .22 * k), (.001, .36 * k)], inn, e, 16); o.scale = (1, .3, 1); o.location = (0, -.125 * k, .02 * k); return e


class Cat:
    """It lives here. You are visiting."""
    def __init__(self, n, col=TAN, stripe=(226, 112, 36), tail=None):
        q = self.o = empty(n); q["far"] = 5.0; p = self.p = empty(n + "_p", q); p.location = (0, .30, .50); m = cloth(n + "_m", col, stripe, 16, 5) if stripe else cloth(n + "_m", col); pl = cloth(n + "_pl", col); w, pk = cloth("catw", CREAM), cloth("catp", PINK); self.n = n
        ball(n + "_b", (.60, .86, .54), m, p, (0, .10, .08), 32, 20); ball(n + "_w", (.42, .55, .36), w, p, (0, -.34, -.02), 24, 14); h = self.h = empty(n + "_h", p); h.location = (0, -.72, .46); ball(n + "_hd", (.60, .48, .49), pl, h, (0, 0, 0), 32, 20); smile.put(n, 0, -.50, .02, .74, h); ball(n + "_ns", (.05, .04, .035), pk, h, (0, -.50, .03), 10, 6)
        self.ear = [ear(f"{n}_e{i}", .85, pl, pk, h, (s * .34, .02, .30), s * .32) for i, s in enumerate((-1, 1))]; wh = cloth("whk", (90, 60, 70))
        for i, s in enumerate((-1, 1)):
            for j in (0, 1): t = tube(f"{n}_k{i}{j}", .010, wh, 2, h); set_tube(t, [(s * .36, -.42, -.03 - .07 * j), (s * .74, -.44, .02 - .13 * j)])
        self.leg = [ball(f"{n}_l{i}", (.15, .19, .15), w, q, (0, 0, 0), 14, 8) for i in range(4)]; self.arm = [tube(f"{n}_a{i}", .12, pl, 3, p) for i in (0, 1)]; self.paw = [ball(f"{n}_y{i}", (.17, .17, .16), w, p, (0, 0, 0), 14, 8) for i in (0, 1)]
        r = self.r = empty(n + "_r", p); r.location = (0, .52, .10); self.ck = []
        for i, s in enumerate((-1, 1)): c = empty(f"{n}_c{i}", r); c.location = (s * .25, .16, -.02); ball(f"{n}_cb{i}", (.33, .30, .33), pl, c, (0, 0, 0), 24, 14); g = empty(f"{n}_cg{i}", c); g.rotation_euler = (0, 0, pi - s * .10); smile.put(f"{n}c{i}", 0, -.31, .0, .38, g); self.ck.append(c)
        self.t = tube(n + "_t", .095, cloth(n + "_tm", tail or stripe or col), 6, r); self.tip = ball(n + "_tp", (.13, .13, .14), w, r, (0, 0, 0), 12, 8)

    def at(self, x, y, z, f, b, k=1.0, yaw=0.0, crouch=0.0, wig=0.0, amt=1.0, tail=1.0, punch=None, pitch=None, ph=0.0, fly=0.0):
        """crouch: front down, back up. wig: how much the back end is thinking about it. punch: 0..1 for each paw."""
        w = sin(4 * pi * f / b.P + ph) * wig; s = b.sway(f, 2, ph); h = b.hop(f, amt * .7) * (1 - crouch); q = b.sq(f, amt); self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, 0, yaw); p = self.p; p.location = (.05 * w, .30, .50 + h - .10 * crouch); p.scale = (2 - q, 1, q); p.rotation_euler = (pitch if pitch is not None else .42 * crouch, .10 * s * amt * (1 - crouch), .16 * w)
        self.h.rotation_euler = (-.42 * crouch, .16 * s * amt, -.14 * w); self.r.location = (.10 * w, .52, .10); self.r.rotation_euler = (0, -.26 * w, .16 * w)
        for i, c in enumerate(self.ck): v = (1, -1)[i] * w; c.location.z = -.02 + .08 * v; c.scale = (1 - .06 * v, 1, 1 + .12 * v)
        P = [(0, .26, .10)]
        for j in range(1, 6): u = j / 5; a = (.55 * s * amt + .5 * w) * u; P.append((.75 * u * sin(a * 2.2), .30 + .30 * math.sqrt(u) - .10 * u, .10 + 1.05 * tail * u))
        set_tube(self.t, P); self.tip.location = P[-1]
        for i, o in enumerate(self.leg): sx, bk = (-1, 1)[i % 2], i // 2; o.location = (sx * (.28 + .04 * bk), (-.42, .72)[bk], .13 + .10 * amt * max(0, sx * (1 - 2 * bk) * s) * (1 - crouch)) if not fly else (sx * .3, (-.7, 1.1)[bk], .5 + (-.1, -.2)[bk])
        for i, s_ in enumerate((-1, 1)):
            e = punch[i] if punch else 0; a = (s_ * .34, -.55, .05); g = (s_ * (.36 - .1 * e), -.72 - .75 * e, -.12 + .55 * e) if punch else (s_ * .30, -.70 - .4 * fly, -.24 + .45 * fly); set_tube(self.arm[i], [a, ((a[0] + g[0]) / 2 + s_ * .06, (a[1] + g[1]) / 2, (a[2] + g[2]) / 2), g]); self.paw[i].location = g


class Room:
    def __init__(self, font):
        q = self.o = empty("crm"); a = np.zeros((64, 64, 3)); a[:] = MINT; a[:, ::16] = (86, 200, 180); a[:, 1::16] = (140, 234, 214); box("crm_w", (14, .2, 8), (0, 3.4, 3.8), mk("crmw", a, rough=.8), 3, q); a = np.zeros((32, 32, 3)); a[:] = (255, 214, 150); a[::16] = (240, 186, 116); box("crm_f", (14, 14, .2), (0, -2.4, -.1), mk("crmf", a, rough=.6, spec=.3), 2, q)
        ball("crm_g", (2.1, 1.5, .03), cloth("rug", PINK, WHITE, 16, 6), q, (0, .1, .015), 40, 6); w = self.win = empty("crm_n", q); w.location = (-1.65, 3.24, 2.9); soft(box("crm_nf", (1.7, .10, 1.7), (0, 0, 0), cloth("winf", WHITE), 1, w), .05); ghost(box("crm_ng", (1.45, .05, 1.45), (0, -.06, 0), glow("wing", (170, 226, 255)), 1, w)); smile.put("crmn", 0, -.10, 0, 1.0, w)
        t = self.t = empty("crm_t", q); t.location = (2.05, 2.3, 0); kr = cloth("cpost", (236, 206, 160), (214, 176, 124), 8, 3)                                # the tower. More expensive than your chair
        lathe("crm_tp", [(.17, 0), (.17, 3.0)], kr, t, 20)
        for i, (z, r) in enumerate(((.1, .85), (1.35, .62), (2.35, .56), (3.1, .60))): lathe(f"crm_t{i}", [(.001, z - .09), (r, z - .09), (r, z + .09), (.001, z + .09)], cloth("ctw", TAN), t, 32)
        smile.put("ctw", 0, -.64, 1.36, .9, t).location.y = 0; self.fr = sign("crm_s", "주인님 방", .46, (.35, 3.2, 4.55), TAN, WHITE, font, q)

    def pose(self, f, b, amt): s = b.sway(f, 4); q = b.sq(f, amt); self.win.rotation_euler = (0, .08 * s * amt, 0); self.win.scale = (2 - q, 1, q); self.t.rotation_euler = (0, .07 * s * amt, 0); self.t.scale = (2 - q, 1, q)


class Carton:
    """The present was inside it. The present was it."""
    def __init__(self, n="ctn", w=1.7, d=1.3, h=.85):
        q = self.o = empty(n); q["far"] = 5.0; b = self.b = empty(n + "_b", q); m, dk, tp = cloth("krft", KRAFT), cloth("krfd", (176, 122, 72)), cloth("krtp", (250, 226, 160)); t = .05
        box(n + "_f", (w, t, h), (0, -d / 2, h / 2), m, 1, b); box(n + "_k", (w, t, h), (0, d / 2, h / 2), dk, 1, b); [box(f"{n}_s{s}", (t, d, h), (s * w / 2, 0, h / 2), dk, 1, b) for s in (-1, 1)]; box(n + "_o", (w - .1, d - .1, .04), (0, 0, .06), dk, 1, b); box(n + "_t", (.26, .02, h), (0, -d / 2 - .035, h / 2), tp, 1, b); smile.put(n, 0, -d / 2 - .06, h * .52, w * .52, b); self.fl = []
        for i, (s, a) in enumerate(((-1, 0), (1, 0))): e = empty(f"{n}_e{i}", b); e.location = (s * w / 2, 0, h); box(f"{n}_l{i}", (w * .42, d, t * .7), (s * w * .21, 0, 0), m, 1, e); self.fl.append(e)
        e = self.fr = empty(n + "_ef", b); e.location = (0, -d / 2, h); box(n + "_lf", (w, d * .38, t * .7), (0, -d * .19, 0), m, 1, e)
    def at(self, x, y, z, f, b, k=1.0, amt=1.0): s = b.sway(f, 1); q = b.sq(f, amt); self.o.location = (x, y, z + b.hop(f, amt * .6)); self.o.scale = (k,) * 3; self.b.scale = (2 - q, 1, q); self.b.rotation_euler = (0, .05 * b.sway(f, 2) * amt, 0); [setattr(e, "rotation_euler", (0, d * (-.15 + .5 * s * amt), 0)) for e, d in zip(self.fl, (1, -1))]; self.fr.rotation_euler = (.95 + .25 * s * amt, 0, 0)


def churu(font):
    m = Mob("chu", "츄르", .72, 1.9, (-.34, 1.12, .62), (255, 90, 120), WHITE, font, lz=.55); soft(box("chu_b", (.72, .26, 1.7), (0, 0, .92), cloth("chub", (255, 214, 70), (255, 120, 90), 16, 5), 1, m.b), .10); soft(box("chu_t", (.42, .20, .30), (0, 0, 1.88), cloth("chut", (255, 90, 120)), 1, m.b), .06); m.arm = Limbs("chu", .40, .9, .52, cloth("chut", (255, 90, 120)), m.b); return m


class Spa:
    """궁디팡팡. A place of work."""
    def __init__(self, font):
        q = self.o = empty("spa"); q.location = (PX, 0, 0); n = 96; yy, xx = np.mgrid[0:n, 0:n] - n / 2; a = np.zeros((n, n, 3)); a[:] = PINK; a[(np.floor(np.arctan2(yy - 12, xx) / (pi / 8)) % 2) == 0] = (255, 176, 196); ghost(box("spa_w", (22, .2, 22), (0, 7, 5.5), mk("spaw", a, rough=.8), 22, q)); box("spa_f", (24, 18, .2), (0, -2, -.1), cloth("spaf", (255, 214, 120)), 1, q); lathe("spa_d", [(.001, 0), (2.3, 0), (2.3, .30), (.001, .30)], cloth("spad", MINT), q, 48).location = (0, .8, 0); smile.put("spa", 0, -1.54, .15, .9, q); self.pf = [ball(f"spa_p{i}", (.11, .05, .11), glow("pf", WHITE), q, (0, 0, 0), 10, 6) for i in range(8)]
        self.s = sign("spa_s", "궁디팡팡", .86, (0, 6.2, 6.3), MINT, (255, 60, 110), font, q)
    def pose(self, f, b): self.s.scale = (b.sq(f, 1.3),) * 3


class Kitty:
    """A building with ears. It was only a matter of time."""
    def __init__(self, h, m, inn):
        k = h.w * .62; self.h = h; self.e = [ear(f"{h.n}_ce{i}", k, m, inn, h.o, (s * h.w * .33, 0, h.h + .02), s * .14) for i, s in enumerate((-1, 1))]; self.t = tube(h.n + "_ct", .20 * h.w / 3, m, 7, h.o); self.tip = ball(h.n + "_cp", (.30 * h.w / 3,) * 3, cloth("catw", CREAM), h.o, (0, 0, 0), 14, 8)
    def wag(self, a, up=1.0):
        h = self.h; P = [(0, h.d / 2 - .05, h.h * .34)]
        for j in range(1, 7): u = j / 6; P.append((h.w * .62 * u * sin(a * 1.6 * u + .5 * a), h.d / 2 + .9 * math.sqrt(u), h.h * (.34 + .55 * up * u)))
        set_tube(self.t, P); self.tip.location = P[-1]
        for i, e in enumerate(self.e): e.rotation_euler = (0, (-1, 1)[i] * .14 + .06 * a, 0)
