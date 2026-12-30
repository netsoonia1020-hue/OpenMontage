"""EP18's sets: three hands with opinions, a stage for losing on, and a squeaky hammer for afterwards. Violet and lime."""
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


class Hammer:
    """It says ppyong. side -1: the head is to the left of the hand that holds it."""
    L = 2.0
    def __init__(self, n, side=-1, col=HOT):
        q = self.o = empty(n); q["far"] = 9.0; self.sd = side; st = lathe(n + "_s", [(.001, 0), (.10, 0), (.10, self.L), (.001, self.L)], cloth("hms", (255, 226, 80), WHITE, 16, 5), q, 14); st.rotation_euler = (0, side * pi / 2, 0); h = self.h = empty(n + "_h", q); h.location = (side * self.L, 0, 0); m, y = cloth(n + "_m", col), cloth("hmy", (255, 226, 80)); w = self.w = empty(n + "_w", h)
        prof = [(.001, -.42)]
        for i in range(7): z = -.42 + .84 * i / 6; prof += [(.50 if i % 2 else .42, z)]
        lathe(n + "_b", prof + [(.001, .42)], m, w, 30); self.c = [lathe(f"{n}_c{i}", [(.001, -.13), (.54, -.13), (.58, -.06), (.58, .06), (.54, .13), (.001, .13)], y, h, 30) for i in (0, 1)]; smile.put(n, 0, -.53, 0, .62, h)
        self.hit(0)
    def hit(self, v): self.w.scale = (1 + .22 * v, 1 + .22 * v, 1 - .55 * v); [setattr(c, "location", (0, 0, d * .52 * (1 - .50 * v))) for c, d in zip(self.c, (-1, 1))]
    def at(self, x, y, z, up, k=1.0, v=0.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, -self.sd * up, 0); self.hit(v)


class Court:
    """Where it is carried out."""
    def __init__(self, font):
        q = self.o = empty("crt"); q.location = (QX, 0, 0); n = 96; yy, xx = np.mgrid[0:n, 0:n] - n / 2; a = np.zeros((n, n, 3)); a[:] = HOT; a[(np.floor(np.arctan2(yy - 14, xx) / (pi / 9)) % 2) == 0] = (255, 116, 172); ghost(box("crt_w", (22, .2, 22), (0, 6, 6), mk("crtw", a, rough=.8), 22, q)); box("crt_f", (22, 18, .2), (0, -3, -.1), cloth("crtf", (255, 226, 90)), 1, q); lathe("crt_d", [(.001, 0), (2.5, 0), (2.5, .22), (.001, .22)], cloth("crtd", LIME), q, 48).location = (0, -.7, 0); self.s = sign("crt_s", "뿅망치 벌칙", .72, (0, 5.0, 5.6), LIME, (90, 40, 210), font, q)
        self.st = []
        for i in range(10):
            v = [((.17 if j % 2 == 0 else .075) * sin(pi * j / 5), (0, .05)[k], (.17 if j % 2 == 0 else .075) * cos(pi * j / 5)) for k in (0, 1) for j in range(10)]; me = bpy.data.meshes.new(f"star{i}"); me.from_pydata(v, [], [tuple(range(10))[::-1], tuple(range(10, 20))] + [(j, (j + 1) % 10, 10 + (j + 1) % 10, 10 + j) for j in range(10)]); o = bpy.data.objects.new(f"star{i}", me); bpy.context.collection.objects.link(o); me.materials.append(glow(f"starm{i % 2}", ((255, 240, 90), WHITE)[i % 2])); self.st.append(ghost(o) or o)
    def burst(self, x, y, z, q, k=1.0):
        """q: 0..1 since the hammer landed."""
        for i, o in enumerate(self.st): a = pi * (i + .5) / 10; r = k * (.5 + 1.5 * q); o.location = (x + cos(a) * r, y, z + sin(a) * r * .9 - .5 * k * q * q); o.rotation_euler = (0, 3 * q + i, 0); o.scale = (max(.001, k * (1.1 - q)) if 0 <= q < 1 else .001,) * 3
    def pose(self, f, b): self.s.scale = (1 + .5 * (b.sq(f, 1.2) - 1),) * 3; self.s.rotation_euler = (0, .05 * b.sway(f, 4), 0)
