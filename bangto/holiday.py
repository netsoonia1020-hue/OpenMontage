"""EP15's sets: the big room at grandmother's, three questions on legs, a set of yut the size of a sofa, and the full moon.
Red, gold and the blue of a very late night."""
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
from diet import Limbs
sin, cos, pi = math.sin, math.cos, math.pi
RED, GOLD, TEAL, NAVY, CREAM, WHITE, BROWN = (232, 44, 70), (255, 206, 84), (32, 178, 160), (34, 40, 120), (255, 244, 218), (255, 255, 255), (150, 84, 50)
YX = -48.0                                                               # the yut board


class Room:
    def __init__(self, font):
        q = self.o = empty("gm"); n = 64; a = np.zeros((n, n, 3)); a[:] = CREAM; a[:, ::16] = (176, 100, 56); a[::16] = (176, 100, 56); a[:, 1::16] = (176, 100, 56); ghost(box("gm_w", (20, .2, 7), (0, 4.6, 3.5), mk("gmw", a, rough=.8), 2.6, q)); a = np.zeros((n, n, 3)); a[:] = (255, 196, 96); a[::32] = (232, 164, 70); a[:, ::32] = (232, 164, 70); box("gm_f", (20, 14, .2), (0, -1.6, -.1), mk("gmf", a, rough=.45), 4, q)
        r = cloth("pil", RED); [lathe(f"gm_p{i}", [(.30, 0), (.30, 7)], r, q, 24).__setattr__("location", (x, 4.1, 0)) for i, x in enumerate((-3.6, 3.6))]; soft(box("gm_b", (20, .5, .8), (0, 4.1, 6.4), cloth("bem", TEAL), 1, q), .05); [ball(f"gm_d{i}", (.24, .06, .24), cloth(f"dan{i % 2}", (GOLD, RED)[i % 2]), q, (-4.5 + 1.0 * i, 3.82, 6.4), 16, 10) for i in range(10)]
        self.scr = []                                                    # the folding screen, unfolded for the occasion
        for i in range(5):
            e = empty(f"scr{i}", q); e.location = ((i - 2) * 1.02, 3.2 + .16 * (i % 2), 0); soft(box(f"scr_b{i}", (1.0, .10, 3.0), (0, 0, 1.55), cloth("scrb", NAVY), 1, e), .03); box(f"scr_p{i}", (.80, .12, 2.5), (0, 0, 1.62), cloth(f"scrp{i % 2}", ((255, 120, 140), (120, 220, 200))[i % 2]), 1, e); smile.put(f"scr{i}", 0, -.07, 2.0, .62, e); ball(f"scr_m{i}", (.26, .02, .26), cloth("bem2", GOLD), e, (0, -.06, 1.05), 20, 12); self.scr.append(e)
        t = self.tb = empty("sng", q); soft(box("sng_t", (3.5, 1.25, .16), (0, 0, .82), cloth("sngm", BROWN), 1, t), .05); [soft(box(f"sng_l{i}", (.20, .20, .76), (sx * 1.5, sy * .45, .38), cloth("sngm", BROWN), 1, t), .05) for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)))]; smile.put("sng", 0, -.64, .80, .5, t); t.location = (0, 1.4, 0)
        self.food = []
        b = self.bowl = empty("tgk", t); lathe("tgk_b", [(.001, 0), (.26, 0), (.30, .08), (.60, .42), (.64, .50), (.58, .48), (.001, .40)], cloth("celad", (120, 214, 200)), b, 36); ball("tgk_s", (.55, .55, .10), cloth("soup", (255, 250, 232)), b, (0, 0, .42), 28, 10); rng = np.random.default_rng(5); [ball(f"tgk_r{i}", (.15, .10, .035), cloth("rice", WHITE), b, (.32 * cos(i * 1.1), .30 * sin(i * 1.1), .52 + .02 * (i % 2)), 14, 8) for i in range(6)]; [ball(f"tgk_g{i}", (.05, .05, .02), cloth("gren", (90, 190, 90)), b, (.16 * cos(i * 2.4), .16 * sin(i * 2.4), .57), 8, 6) for i in range(4)]; smile.put("tgk", 0, -.52, .24, .58, b); self.arm = Limbs("tgk", .52, .30, .42, cloth("celad", (120, 214, 200)), b); self.food.append((b, 0))
        for i, x in enumerate((-1.25, 1.25)): p = empty(f"jn{i}", t); lathe(f"jn_p{i}", [(.001, 0), (.24, 0), (.42, .08), (.001, .06)], cloth("ktwh", WHITE), p, 28); [ball(f"jn_j{i}{k}", (.19, .19, .06), cloth(f"jnm{k % 2}", ((250, 196, 80), (255, 150, 90))[k % 2]), p, (.15 * cos(k * 2.1), .15 * sin(k * 2.1), .12 + .06 * k), 16, 8) for k in range(4)]; smile.put(f"jn{i}", 0, -.24, .26, .34, p); self.food.append((p, x))

    def pose(self, f, b, amt):
        s = b.sway(f, 4)
        for i, e in enumerate(self.scr): e.location.z = .28 * b.hop(f + 0, amt) if (b.n(f) + i) % 2 else 0; e.rotation_euler = (0, .05 * b.sway(f, 4, i) * amt, 0)
        self.tb.location.z = .16 * b.hop(f, amt); self.tb.rotation_euler = (0, .035 * s * amt, 0); self.arm.at(.7 + .6 * b.sway(f, 2), .7 - .6 * b.sway(f, 2))
        for i, (o, x) in enumerate(self.food): q = b.sq(f + 2 * i, amt * 1.2); o.location = (x, 0, .90 + .34 * b.hop(f + 3 * i, amt)); o.scale = (2 - q, 2 - q, q); o.rotation_euler = (0, .16 * b.sway(f, 2, i) * amt, 0)


class Yut:
    """Four sticks. Flat side up is good. All of it is luck and somebody has to do the dishes."""
    def __init__(self, font):
        q = self.o = empty("yt"); q.location = (YX, 0, 0); n = 96; a = np.zeros((n, n, 3)); a[:] = RED; a[::24] = (250, 90, 100); a[:, ::24] = (250, 90, 100); ghost(box("yt_w", (24, .2, 14), (0, 5.4, 6.5), mk("ytw", a, rough=.8), 5, q)); box("yt_f", (24, 15, .2), (0, -2, -.1), cloth("ytf", GOLD), 1, q); a = np.zeros((64, 64, 3)); a[:] = (90, 200, 150); a[::8, ::8] = (60, 160, 120); soft(box("yt_m", (7.0, 4.4, .12), (0, -.3, .06), mk("ytm", a), 2, q), .04)
        self.st = []; w, d = cloth("ytc", (255, 226, 170)), cloth("ytk", BROWN)
        for i in range(4):
            e = empty(f"yut{i}", q); e["far"] = 5.0; g = empty(f"yut_g{i}", e); lathe(f"yut_a{i}", [(.001, -1.3), (.30, -1.22), (.38, -.6), (.40, 0), (.38, .6), (.30, 1.22), (.001, 1.3)], d, g, 28); soft(box(f"yut_f{i}", (.66, .20, 2.36), (0, -.26, 0), w, 1, g), .05); smile.put(f"yut{i}", 0, -.37, .40, .56, g); [box(f"yut_x{i}{k}{z}", (.30, .02, .07), (0, -.365, z), d, 1, g).__setattr__("rotation_euler", (0, k * .8, 0)) for z in (-.35, -.80) for k in (-1, 1)]; self.st.append((e, g))
        self.sg = []
        for i, t in enumerate(("도", "윷", "모")): e = empty(f"ysg{i}", q); ghost(ball(f"ysg_b{i}", (1.25, .10, 1.25), cloth("bem2", GOLD), e, (0, .1, 0), 40, 20)); sign(f"ysg_t{i}", t, 1.5, (0, -.05, 0), GOLD, RED, font, e); e.location = (0, 0, -30); self.sg.append(e)

    def pose(self, f, b, g, P):
        """A throw every two beats: up on the first, down on the second."""
        T = 2 * P; k = min(2, g // T); u = (g - k * T) / T; j = clamp01(u / .50)
        for i, (e, r) in enumerate(self.st):
            x = (i - 1.5) * 1.22; h = 4 * j * (1 - j); land = u >= .5; e.location = (x * (1 - .35 * h), 1.55, 1.38 + 3.4 * h + (.25 * b.hop(f + i, 1) if land else 0)); flat = (i == 0, True, True)[k] if k else i == 0
            r.rotation_euler = ((1 - j) * 2 * pi * (1 + i % 2), .10 * b.sway(f, 2, i) if land else 0, (1 - j) * 2 * pi * (-1) ** i + (0 if (k == 0 and i == 0) or k > 0 else pi))
        for i, e in enumerate(self.sg): on = i == k and u >= .5; q = over_((g - k * T) - T // 2 + 1, 5) if on else 0; e.location = (0, 3.9, 4.55) if on else (0, 0, -30); e.scale = (max(.01, q),) * 3; e.rotation_euler = (0, .12 * b.sway(f, 2), 0)


clamp01 = lambda u: max(0.0, min(1.0, u))
def over_(g, n): u = clamp01(g / n) - 1; return 1 + 2.7 * u ** 3 + 1.7 * u ** 2


class Green:
    """The village green, with a stage in the middle for whoever is best at the ribbon."""
    def __init__(self):
        q = self.o = empty("grn"); a = np.zeros((64, 64, 3)); a[:] = (30, 120, 124); a[::16, ::8] = (44, 146, 140); a[8::16, 4::8] = (44, 146, 140); box("grn_f", (90, 60, .1), (EX, 4, .50), mk("grnf", a), 5, q); rr = tube("grn_r", .16, cloth("bem2", GOLD), 49, q); set_tube(rr, [(EX + 12.6 * cos(i * pi / 24), 2 + 10.6 * sin(i * pi / 24), .56) for i in range(49)])
        t = self.tb = empty("stg", q); t.location = (EX, 2, .5); m = cloth("stgm", RED); lathe("stg_t", [(.001, 3.0), (3.5, 3.0), (3.75, 3.2), (3.75, 3.5), (3.5, 3.6), (.001, 3.6)], m, t, 48); lathe("stg_g", [(3.77, 3.24), (3.80, 3.35), (3.77, 3.46)], cloth("bem2", GOLD), t, 48); [soft(box(f"stg_l{i}", (.6, .6, 3.0), (2.4 * cos(i * pi / 2 + pi / 4), 2.4 * sin(i * pi / 2 + pi / 4), 1.5), m, 1, t), .12) for i in range(4)]; smile.put("stg", 0, -3.80, 3.28, 1.5, t)
        o = self.moon = empty("fmn", q); ghost(ball("fmn_b", (6.2, .3, 6.2), glow("fmnm", (255, 232, 140)), o, (0, 0, 0), 64, 32)); [ghost(ball(f"fmn_c{i}", (r, .1, r), glow("fmnc", (250, 214, 110)), o, (x, -.28, z), 24, 14)) for i, (x, z, r) in enumerate(((-3.6, 2.6, .9), (3.4, -2.8, 1.1), (2.6, 3.8, .6), (-2.8, -3.6, .6)))]; smile.put("fmn", 0, -.40, .2, 7.0, o); o.location = (EX, 20, 13.5)
        self.lan = []
        for i in range(10): e = empty(f"lnt{i}", q); ball(f"lnt_b{i}", (.55, .55, .62), glow(f"lntm{i % 2}", ((255, 90, 90), (255, 200, 80))[i % 2]), e, (0, 0, 0), 20, 14); smile.put(f"lnt{i}", 0, -.56, 0, .8, e); self.lan.append(e)
        r = cloth("sash", WHITE); self.rb = tube("sang_r", .16, r, 22, q); self.rb["far"] = 9.0; self.hat = empty("sang_h", q); self.hat["far"] = 6.0; self.hat.location = (EX, 0, -80); lathe("sang_a", [(1.25, 0), (1.20, .10), (.75, .16), (.70, .62), (.001, .74)], cloth("tyre", (54, 46, 78)), self.hat, 36); ball("sang_b", (.24,) * 3, cloth("pil", RED), self.hat, (0, 0, .84), 14, 10)

    def pose(self, f, b):
        q = b.sq(f, .8); self.tb.scale = (2 - q, 2 - q, 1); self.moon.rotation_euler = (0, .10 * b.sway(f, 4), 0); self.moon.location.z = 13.5 + .5 * b.hop(f, 1)
        for i, e in enumerate(self.lan): a = pi * (i + .5) / 10; e.location = (EX - 13 * cos(a), 12, 6.5 + 6.5 * sin(a) + .5 * b.sway(f, 2, i)); e.rotation_euler = (0, .2 * b.sway(f, 4, i), 0)

    def ribbon(self, f, x, y, z, r, turn):
        """The sangmo: a long white line that only knows circles."""
        self.hat.location = (x, y, z); P = []
        for i in range(22): u = i / 21; a = turn - u * 5.2; R = r * u ** .7; P.append((x + R * cos(a), y - .2 - .25 * R * sin(a) - .4 * u, z + .9 + .15 * R + R * .80 * sin(a)))
        set_tube(self.rb, P)


def ask(i, text, col, font):
    """One of the questions. They come in threes and they do not wait for an answer."""
    m = Mob(f"ask{i}", text, 1.5, 1.3, (-.14, 1.02, .70), WHITE, col, font, lz=.42); soft(box(f"ask_b{i}", (1.62, .20, 1.36), (0, 0, .74), cloth(f"askm{i}", col), 1, m.b), .10); t = bpy.data.objects[f"ask{i}_t"]; t.scale = (2.0,) * 3; t.location = (0, -.20, .36); m.arm = Limbs(f"ask{i}", .80, .72, .50, cloth(f"askm{i}", col), m.b); m.o["far"] = 4.0; return m


def menu(font):
    """The winner. Payment first."""
    m = Mob("mnu", "잔소리 메뉴판", 1.5, 2.2, (-.20, 1.98, .80), GOLD, RED, font, lz=1.36); soft(box("mnu_b", (1.72, .22, 2.36), (0, 0, 1.18), cloth("mnub", BROWN), 1, m.b), .08); soft(box("mnu_p", (1.50, .06, 2.14), (0, -.11, 1.18), cloth("mnup", CREAM), 1, m.b), .03)
    bpy.data.objects["mnu_t"].scale = (.82,) * 3
    for i, t in enumerate(("취업 5만원", "결혼 10만원", "연봉 20만원")): sign(f"mnu_l{i}", t, .24, (0, -.16, .98 - .32 * i), CREAM, (60, 40, 60), font, m.b)
    m.arm = Limbs("mnu", .86, 1.1, .60, cloth("mnub", BROWN), m.b); return m
