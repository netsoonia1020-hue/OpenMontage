"""EP11's sets: a room full of good intentions, a mountain with a sun that will not get up, and buildings that leave by the roof.
Deep blue, red and gold all the way through."""
import math
import numpy as np
import bpy
import smile, retro
from retro import box, ball, lathe, empty, tube, set_tube
from metro import mk
from outfit import cloth
from office import soft
from street import sign
from game import Mob
from feast import glow, ghost
sin, cos, pi = math.sin, math.cos, math.pi
MX = -40.0                                                              # the mountain
RED, GOLD, NAVY, WHITE, CREAM, TEAL, PINK = (232, 44, 60), (255, 206, 70), (40, 48, 120), (255, 255, 255), (255, 246, 224), (50, 200, 190), (255, 110, 150)
PLANS = (("6시 기상", (255, 214, 80), (150, 50, 40)), ("매일 운동", (90, 214, 170), (20, 70, 80)), ("영어 공부", (255, 140, 170), (120, 20, 60)))


class Room:
    def __init__(self, font):
        q = self.o = empty("ny"); w = np.zeros((64, 64, 3)); w[:] = (70, 92, 196); yy, xx = np.mgrid[0:64, 0:64]; w[((xx % 32 - 16) ** 2 + (yy % 32 - 16) ** 2) < 14] = GOLD; ghost(box("ny_w", (9, .2, 7), (0, 2.6, 3.4), mk("nyw", w, rough=.9), 1.5, q)); f = np.zeros((64, 64, 3)); f[:] = (255, 186, 120); f[::16] = (236, 154, 92); box("ny_f", (9, 12, .2), (0, -2.4, -.1), mk("nyf", f, rough=.5), 1.6, q); soft(box("ny_s", (9, .16, .30), (0, 2.45, .15), cloth("nys", CREAM), 1, q), .03)
        c = self.cal = empty("cal", q); soft(box("cal_b", (1.62, .14, 1.90), (0, 0, 0), cloth("calb", CREAM), 1, c), .05); soft(box("cal_t", (1.70, .20, .36), (0, -.02, .88), cloth("calt", RED), 1, c), .05); smile.put("cal", 0, -.085, .12, 1.0, c); self.pg = []; [ball(f"cal_r{s}", (.06, .10, .12), cloth("calr", GOLD), c, (s * .5, -.06, 1.04), 10, 8) for s in (-1, 1)]
        for i in range(3): e = empty(f"cal_p{i}", c); sign(f"cal_x{i}", f"1월 {i + 1}일", .52, (0, -.08, -.55), CREAM, RED if i == 0 else (40, 40, 70), font, e); self.pg.append(e)
        self.fly = soft(box("cal_f", (1.5, .03, 1.3), (0, 0, 0), cloth("calf", (255, 252, 240)), 1, q), .02); self.plan = []
        for i, (t, bg, fg) in enumerate(PLANS):
            m = Mob(f"plan{i}", t, .96, 1.2, (-.13, .78, .56), bg, fg, font, lz=.32); soft(box(f"plan{i}_c", (1.02, .16, 1.10), (0, 0, .58), cloth(f"planm{i}", bg), 1, m.b), .08); ball(f"plan{i}_p", (.08, .08, .08), cloth("pin", RED), m.b, (0, -.10, 1.08), 12, 8); self.plan.append(m)
        self.lan = []
        for s in (-1, 1): e = empty(f"lan{s}", q); e.location = (s * 1.45, 1.5, 3.35); ball(f"lan_b{s}", (.34, .34, .30), glow("lan", (255, 90, 80)), e, (0, 0, 0), 20, 14); [lathe(f"lan_c{s}{k}", [(.001, -.04), (.17, -.04), (.17, .04), (.001, .04)], cloth("lanc", GOLD), e, 16).__setattr__("location", (0, 0, k * .29)) for k in (-1, 1)]; ball(f"lan_t{s}", (.05, .05, .18), cloth("lanc", GOLD), e, (0, 0, -.48), 8, 6); smile.put(f"lan{s}", 0, -.35, 0, .42, e); self.lan.append(e)

    def day(self, i): [setattr(o, "hide_render", k != i) for k, e in enumerate(self.pg) for o in e.children_recursive]

    def pose(self, f, b, amt):
        s = b.sway(f); self.cal.location = (0, 2.36, 2.55 + b.hop(f, amt * .8)); self.cal.rotation_euler = (0, .09 * amt * s, 0); q = b.sq(f, amt); self.cal.scale = (2 - q, 1, q); self.fly.location = (0, 0, -20)
        for i, e in enumerate(self.lan): e.rotation_euler = (0, .28 * amt * b.sway(f, 2, i), 0); e.location.z = 3.35 + b.hop(f, amt * .7)

    def drop(self, i, u, x, y, wob=0.0):
        """Plan i goes over backwards. u: 0 standing, 1 flat."""
        o = self.plan[i].o; o.location = (x, y, .10 * u); o.rotation_euler = (-pi / 2 * .96 * u, .06 * wob, 0); o.scale = (1.1,) * 3; self.plan[i].b.scale = (1, 1, 1); self.plan[i].b.location = (0, 0, .1)


class Peak:
    """Six in the morning, one thousand metres up. Everybody made it except one."""
    def __init__(self, font):
        q = self.o = empty("pk"); q.location = (MX, 0, 0); h = 128; g = np.stack([np.interp(np.linspace(0, 1, h), (0, .45, .72, 1), c) for c in ((66, 180, 255, 255), (70, 90, 150, 226), (190, 180, 90, 130))], 1)[:, None].repeat(32, 1); ghost(box("pk_k", (40, .1, 26), (0, 16, 7), mk("pksky", g, emit=True, haze=0), 26, q))
        gr = cloth("pkg", (90, 200, 120)); box("pk_f", (12, 7, .3), (0, -1.6, -.15), gr, 1, q); self.hill = []; [ball(f"pk_b{i}", (.55, .4, .34), cloth("pkb", (60, 170, 110)), q, (x, 1.7, .05), 16, 10) for i, x in enumerate((-2.4, -1.5, 1.6, 2.5))]
        for i, (x, y, r, z, c) in enumerate(((-3.2, 6.4, 2.5, 3.4, (120, 100, 220)), (3.3, 6.8, 2.6, 3.0, (150, 110, 230)), (0, 9.2, 3.6, 2.2, (190, 120, 220)))):
            e = empty(f"mt{i}", q); e.location = (x, y, -1.2); lathe(f"mt_b{i}", [(r, 0), (r * .62, z * .55), (r * .20, z), (.001, z * 1.06)], cloth(f"mtm{i}", c), e, 28); lathe(f"mt_s{i}", [(r * .345, z * .84), (r * .21, z * 1.01), (.001, z * 1.08)], cloth("snow", WHITE), e, 28); smile.put(f"mt{i}", 0, -r * .74, z * .50, r * .56, e); self.hill.append(e)
        s = self.sun = empty("sunr", q); ball("sunr_b", (1.55, .3, 1.55), glow("sunr", (255, 214, 80)), s, (0, 0, 0), 32, 20); self.ray = empty("sunr_r", s)
        for i in range(14): e = empty(f"sunr_e{i}", self.ray); e.rotation_euler = (0, i * pi / 7, 0); ghost(ball(f"sunr_y{i}", (.16, .05, .36), glow("sunry", (255, 150, 60)), e, (0, .1, 1.98), 12, 8))
        smile.put("sunr", 0, -.33, .12, 1.75, s); ghost(s.children[0]); self.cloud = []
        for i in range(4):
            e = empty(f"cld{i}", q); m = cloth("cldm", (255, 236, 240)); [ball(f"cld_b{i}{k}", r, m, e, p, 16, 10) for k, (r, p) in enumerate((((.7, .3, .42), (0, 0, 0)), ((.5, .3, .32), (-.62, 0, -.08)), ((.5, .3, .32), (.62, 0, -.08))))]; smile.put(f"cld{i}", 0, -.32, .02, .62, e); self.cloud.append(e)
        p = self.post = empty("pks", q); soft(box("pks_p", (.12, .12, 1.3), (0, 0, .65), cloth("pkw", (170, 100, 60)), 1, p), .03); sign("pks_t", "정상 (숨 참)", .30, (0, -.10, 1.18), CREAM, (150, 50, 40), font, p); p.location = (-1.40, 1.9, .75)

    def pose(self, f, b, amt, up):
        """up: how much of the sun has bothered to appear, 0..1"""
        s = b.sway(f); self.sun.location = (0, 8.0, -1.7 + 7.1 * up + b.hop(f, amt * 1.5)); self.sun.rotation_euler = (0, .10 * s * amt, 0); self.ray.rotation_euler = (0, f * .05, 0); self.ray.scale = (.9 + .1 * b.sq(f, 2),) * 3
        for i, e in enumerate(self.hill): q = b.sq(f + 3 * i, amt * .9); e.scale = (2 - q, 1, q); e.rotation_euler = (0, .05 * s * amt * (-1) ** i, 0)
        for i, e in enumerate(self.cloud): e.location = ((-2.5, 2.6, -1.4, 3.1)[i] + .3 * sin(f * .04 + i), (5.0, 5.2, 7.0, 7.2)[i], (3.2, 4.0, 5.6, 6.0)[i] + b.hop(f + 2 * i, amt)); e.scale = (1, 1, b.sq(f + 2 * i, amt))
        self.post.rotation_euler = (0, .09 * s * amt, 0)


class Burst:
    """One firework. Forty sparks that leave together and hang about for a bit."""
    def __init__(self, i, col):
        n = f"bur{i}"; self.o = empty(n); V, F = [], []
        for k in range(44):
            z = 1 - 2 * (k + .5) / 44; a = k * 2.39996; r = math.sqrt(1 - z * z); d = np.array((r * cos(a), .35 * r * sin(a), z)); s = 1.0 if k % 2 else .62; u = np.cross(d, (0, 1, .01)); u /= np.linalg.norm(u); w = np.cross(d, u); w /= np.linalg.norm(w); c = d * s; t = .050 if k % 2 else .036; b = len(V)
            V += [tuple(c * 1.0 + d * .10), *(tuple(c + (u * cos(q) + w * sin(q)) * t) for q in (0, pi / 2, pi, 3 * pi / 2)), tuple(c - d * .34 * s)]; F += [(b, b + 1 + j, b + 1 + (j + 1) % 4) for j in range(4)] + [(b + 5, b + 1 + (j + 1) % 4, b + 1 + j) for j in range(4)]
        m = bpy.data.meshes.new(n); m.from_pydata(V, [], F); m.materials.append(glow("bur" + str(col), col)); q = self.m = bpy.data.objects.new(n + "_m", m); bpy.context.scene.collection.objects.link(q); q.parent = self.o; ghost(q); ghost(ball(n + "_c", (.14, .14, .14), glow("burw", (255, 250, 220)), self.o, (0, 0, 0), 10, 8)); self.o["far"] = 3.0

    def at(self, x, y, z, g, r=2.6, n=14):
        """g: poses since it went off, None before."""
        if g is None or not 0 <= g < n: self.o.location = (x, y, -40); self.o.scale = (.01,) * 3; return
        u = 1 - exp_(-.45 * (g + .6)); v = 1 if g < n - 5 else (n - g) / 6; self.o.location = (x, y, z - .012 * g * g); self.o.scale = (r * u * (.35 + .65 * v),) * 3; self.o.rotation_euler = (0, .02 * g, 0)


def exp_(x): return math.exp(x)


def fireworks(n=9): return [Burst(i, (RED, GOLD, (90, 226, 255), PINK, (150, 255, 150), (200, 140, 255), (255, 150, 60))[i % 7]) for i in range(n)]


class Flame:
    def __init__(self, i): self.o = empty(f"flm{i}"); ghost(ball(f"flm_a{i}", (.52, .5, 1.25), glow("fla", (255, 130, 40)), self.o, (0, 0, -.8), 16, 10)); ghost(ball(f"flm_b{i}", (.30, .54, .80), glow("flb", (255, 236, 130)), self.o, (0, -.06, -.55), 14, 10)); self.o["far"] = 3.0
    def at(self, x, y, z, k, f): self.o.location = (x, y, z); j = 1 + .22 * (f % 2); self.o.scale = (k * (2 - j) if k else .001, k or .001, k * j or .001)


def party_hat(H, i):
    """Every building that leaves by the roof gets one of these, so that it knows which way is up."""
    c = ((255, 206, 70), (255, 110, 150), (90, 226, 255), (150, 255, 150))[i % 4]; e = empty(f"hat{H.n}", H.o); e.location = (0, 0, H.h + .1); w = H.w * .40; lathe(f"hat_c{H.n}", [(w, 0), (.001, w * 2.0)], cloth(f"hatm{i % 4}", c, (255, 255, 255), 32, 9), e, 24); ball(f"hat_b{H.n}", (w * .26,) * 3, cloth("hatp", WHITE), e, (0, 0, w * 2.0), 12, 8); return e


class Pouch:
    """복주머니. Lunar new year, in person: the second chance."""
    def __init__(self, font, n="pch"):
        q = self.o = empty(n); m = cloth(n + "_m", RED); lathe(n + "_b", [(.001, .10), (.42, .12), (.62, .34), (.64, .58), (.46, .86), (.24, .98), (.30, 1.10), (.40, 1.22), (.32, 1.22), (.001, 1.10)], m, q, 32); lathe(n + "_t", [(.26, .94), (.30, .98), (.26, 1.03)], cloth(n + "_g", GOLD), q, 24); smile.put(n, 0, -.66, .62, .80, q); sign(n + "_x", "구정", .34, (0, -.68, .24), GOLD, (190, 30, 40), font, q); self.arms = [(tube(f"{n}_a{i}", .06, m, 3, q), ball(f"{n}_h{i}", (.11,) * 3, cloth(n + "_g", GOLD), q)) for i in (0, 1)]
        for s in (-1, 1): ball(f"{n}_k{s}", (.05, .05, .20), cloth(n + "_g", GOLD), q, (s * .22, -.36, .80), 8, 6)
        self.feet = [ball(f"{n}_f{i}", (.15, .20, .10), cloth("shoe", WHITE), q, (s * .26, -.04, .08), 12, 8) for i, s in enumerate((-1, 1))]

    def pose(self, x, y, z, k=1.0, lean=0.0, squash=1.0, step=0.0, arms=0.0, yaw=0.0):
        self.o.location = (x, y, z); self.o.rotation_euler = (0, lean, yaw); w = 1 / math.sqrt(squash); self.o.scale = (k * w, k * w, k * squash); self.feet[0].location.z, self.feet[1].location.z = .08 + .16 * max(0, step), .08 + .16 * max(0, -step)
        for i, s in enumerate((-1, 1)): a = .55 + arms * s * .7; h = (s * (.62 + .42 * cos(a)), -.12, .62 + .52 * sin(a)); set_tube(self.arms[i][0], [(s * .56, -.05, .60), (s * .82, -.10, .58 + .22 * sin(a)), h]); self.arms[i][1].location = h
