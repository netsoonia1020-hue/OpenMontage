"""EP07's set: a side scroller about money. Blocks, coins, three worlds, and eight things that live off your salary, each of them delighted to see you.
Everything is a solid object lit like a toy shop; only the texture is eight bit."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, uv_mesh, tube, set_tube
from metro import mk
from outfit import cloth
from office import soft
from gym import rod, printed
from street import sign
from studio import sky
sin, cos, pi = math.sin, math.cos, math.pi


def tile(n, body, top, seed=0):
    """16 pixels of brick with something growing on it."""
    r = np.random.default_rng(seed); a = np.zeros((32, 32, 3)); a[:] = body; dk = np.array(body) * .72; lt = np.minimum(255, np.array(body) * 1.18); a[8::12] = dk; a[8:20, 8] = dk; a[8:20, 24] = dk; a[20:, 0] = dk; a[20:, 16] = dk; a[9::12, :] = lt
    a[:7] = top; [a.__setitem__((slice(7, 7 + int(r.integers(1, 4))), x), top) for x in range(0, 32) if (x // 3) % 2]; a[0:2] = np.minimum(255, np.array(top) * 1.15); return mk(n, a, rough=.6, spec=.3)


class Mob:
    """It has a face, two feet and a direct debit."""
    def __init__(self, n, label, w, h, face, bg, fg, font, lz=.20):
        q = self.o = empty(n); self.b = empty(n + "_b", q); self.h = h; self.w = w; self.foot = [ball(f"{n}_f{i}", (.13, .17, .09), cloth(n + "_sh", tuple(int(c * .7) for c in bg)), q) for i in (0, 1)]
        smile.put(n, 0, face[0], face[1], face[2], self.b); sign(n + "_t", label, .20, (0, face[0] + .045, lz), bg, fg, font, self.b)

    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, sq=None, run=0.0, yaw=0.0):
        s = b.sway(f, 2); h = b.hop(f, amt); self.o.location = (x, y, z + h * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .16 * s * amt, yaw); q = sq or b.sq(f, amt * 1.2); self.b.scale = (2 - q, 1, q); self.b.location = (0, 0, .10); w = 2 * pi * f / b.P
        for i, o in enumerate(self.foot): p = w + pi * i; o.location = ((-1, 1)[i] * self.w * .24 + .16 * run * cos(p), -.04, .08 + .16 * run * max(0, sin(p)))


class Game:
    def __init__(self, font):
        self.font = font; self.sets = []; self.V = []
        for i, (bd, tp, hill) in enumerate((((244, 142, 74), (96, 224, 130), (70, 200, 160)), ((150, 80, 230), (255, 110, 190), (110, 70, 220)), ((120, 60, 110), (255, 96, 70), (90, 40, 100)), ((255, 170, 60), (70, 226, 214), (255, 120, 170)))):
            m = tile(f"tile{i}", bd, tp, i); q = empty(f"wld{i}"); G = [soft(box(f"grd{i}_{k}", (.98, 3.0, 1.98), (0, 0, 0), m, 1, q), .05) for k in range(12)]; h = cloth(f"hill{i}", hill); H = []
            for k in range(5): e = empty(f"hil{i}{k}", q); r = (1.5, 1.1, 1.8, 1.2, 1.6)[k]; ball(f"hil_b{i}{k}", (r, .8, r * (1.5 if k % 2 else 1.15)), h, e, (0, 0, 0), 24, 16); smile.put(f"hil{i}{k}", 0, -.84, r * .62, r * .62, e); H.append(e)
            P = []
            for k in range(2): e = empty(f"plt{i}{k}", q); [soft(box(f"plt_b{i}{k}{j}", (.70, .9, .42), ((j - 1) * .71, 0, -.21), m, 1, e), .05) for j in range(3)]; P.append(e)
            self.sets.append((q, G, H, P))
        o = self.bg = uv_mesh("gm_sky", [(-16, 9, -6), (16, 9, -6), (16, 9, 14), (-16, 9, 14)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mk("gsky", np.zeros((4, 4, 3)), emit=True, haze=0)); o.visible_shadow = o.visible_diffuse = False; self.skies = []
        for i, (st, c, cl) in enumerate((([(0, (60, 170, 255)), (.55, (130, 220, 255)), (.8, (255, 244, 190)), (1, (255, 220, 150))], 14, (255, 255, 255)), ([(0, (30, 20, 100)), (.5, (90, 40, 190)), (.8, (240, 80, 190)), (1, (255, 150, 170))], 10, (150, 90, 230)), ([(0, (60, 14, 50)), (.5, (150, 24, 60)), (.8, (250, 80, 50)), (1, (255, 180, 70))], 12, (110, 20, 60)), ([(0, (255, 90, 150)), (.4, (255, 150, 90)), (.7, (255, 220, 90)), (1, (130, 240, 190))], 14, (255, 250, 220)))):
            q = o.copy(); q.data = o.data.copy(); q.name = f"gsk{i}"; bpy.context.scene.collection.objects.link(q); sky(q, st, c, cl, 30 + i); self.skies.append(q)
        o.hide_render = True; self._mobs(font); self._gold(font)

    def _mobs(self, font):
        W = (255, 255, 255); D = (34, 44, 92); M = self.m = {}
        def new(n, *a, **k): M[n] = Mob(n, *a, font, **k); return M[n].b
        q = new("rent", "월세", .74, .95, (-.30, .50, .42), (255, 226, 190), (200, 36, 50)); soft(box("rent_w", (.78, .56, .74), (0, 0, .37), cloth("rentm", (255, 226, 190)), 1, q), .04); o = lathe("rent_r", [(.62, 0), (.001, .42)], cloth("rentr", (236, 72, 72)), q, 4, flat=True); o.location = (0, 0, .73); o.rotation_euler = (0, 0, pi / 4); box("rent_c", (.12, .12, .34), (.22, .05, .98), cloth("rentr", (236, 72, 72)), 1, q)
        q = new("umb", "보험", .60, 1.1, (-.36, .72, .42), (90, 130, 255), W, lz=.16); lathe("umb_c", [(.52, .50), (.46, .74), (.28, .96), (.001, 1.04)], cloth("umbm", (90, 130, 255), (255, 255, 255), 32, 8), q, 24); rod("umb_r", (0, 0, .0), (0, 0, 1.16), .035, cloth("umbr", (255, 214, 90)), q); soft(box("umb_b", (.52, .40, .34), (0, -.08, .24), cloth("umbb", (90, 130, 255)), 1, q), .06)
        q = new("fon", "통신비", .52, 1.0, (-.14, .66, .38), (150, 240, 200), D, lz=.18); soft(box("fon_b", (.62, .16, 1.0), (0, 0, .5), cloth("fonm", (60, 50, 120)), 1, q), .07); soft(box("fon_s", (.52, .04, .84), (0, -.08, .5), cloth("fons", (150, 240, 200)), 1, q), .03)
        q = new("box", "배달", .74, .8, (-.40, .52, .46), (255, 130, 60), W); soft(box("box_b", (.86, .74, .82), (0, 0, .41), cloth("boxm", (255, 130, 60)), 1, q), .06); soft(box("box_l", (.90, .78, .14), (0, 0, .84), cloth("boxl", (60, 210, 200)), 1, q), .04)
        q = new("tv", "구독", .74, .8, (-.30, .58, .46), (236, 52, 70), W, lz=.13); soft(box("tv_b", (.96, .50, .78), (0, 0, .42), cloth("tvm", (70, 50, 110)), 1, q), .07); soft(box("tv_s", (.80, .06, .46), (0, -.24, .54), cloth("tvs", (200, 236, 255)), 1, q), .03); [rod(f"tv_a{s}", (0, 0, .80), (s * .26, 0, 1.12), .022, cloth("tva", (255, 214, 90)), q) for s in (-1, 1)]
        q = new("env", "경조사", .74, .7, (-.12, .46, .40), (255, 255, 250), (200, 36, 50), lz=.10); soft(box("env_b", (.92, .14, .70), (0, 0, .35), cloth("envm", (255, 252, 240)), 1, q), .04); o = lathe("env_h", [(.12, 0), (.12, .05), (.001, .05)], cloth("envh", (255, 90, 120)), q, 16); o.rotation_euler = (pi / 2, 0, 0); o.location = (.30, -.06, .56)
        q = new("cof", "커피", .46, .95, (-.33, .54, .38), (120, 72, 50), W, lz=.17); lathe("cof_c", [(.24, 0), (.34, .80)], cloth("cofm", (255, 250, 240)), q, 24); lathe("cof_s", [(.285, .10), (.325, .42), (.315, .42)], cloth("cofs", (120, 72, 50)), q, 24); lathe("cof_l", [(.37, .80), (.37, .88), (.28, .94), (.001, .94)], cloth("cofl", (120, 72, 50)), q, 24); rod("cof_r", (.06, 0, .9), (.14, 0, 1.28), .03, cloth("cofr", (90, 220, 150)), q)
        q = new("card", "카드값", .90, .72, (-.10, .46, .50), (255, 214, 80), (200, 36, 50), lz=.10); soft(box("card_b", (1.20, .12, .78), (0, 0, .39), cloth("cardm", (70, 74, 220)), 1, q), .05); box("card_s", (1.21, .02, .12), (0, -.055, .68), cloth("cards", (30, 30, 80)), 1, q); soft(box("card_c", (.18, .04, .14), (-.42, -.06, .50), cloth("gold2", (255, 214, 80)), 1, q), .02)
        self.arm = [(tube(f"card_a{i}", .05, cloth("cardm", (70, 74, 220)), 3, q), ball(f"card_h{i}", (.12, .10, .12), cloth("gold2", (255, 214, 80)), q)) for i in (0, 1)]

    def _gold(self, font):
        def coin(n, col, rim, t, fg, r=.62):
            e = empty(n); d = empty(n + "_d", e); d.rotation_euler = (pi / 2, 0, 0); lathe(n + "_c", [(.001, -.07), (r * .86, -.07), (r, -.03), (r, .03), (r * .86, .07), (.001, .07)], cloth(n + "_m", col), d, 36); lathe(n + "_r", [(r * .86, .065), (r * .97, .085), (r, .03)], cloth(n + "_rm", rim), d, 36); smile.put(n, 0, -.095, .14, r * .86, e); sign(n + "_t", t, .30, (0, -.055, -.42), col, fg, font, e); return e
        self.pay = coin("pay", (255, 206, 50), (255, 232, 130), "월급", (200, 60, 30)); self.last = coin("lst", (240, 150, 90), (255, 190, 130), "37원", (120, 40, 20)); c = cloth("gold3", (255, 214, 60)); cr = self.crown = empty("lst_cr", self.last); cr.location = (0, 0, .60); lathe("lst_cb", [(.24, 0), (.26, .14), (.24, .14)], c, cr, 20)
        for i in range(5): a = 2 * pi * i / 5 - pi / 2; o = lathe(f"lst_cp{i}", [(.07, 0), (.001, .18)], c, cr, 8); o.location = (.24 * cos(a), .24 * sin(a), .12); ball(f"lst_cq{i}", (.035,) * 3, cloth("ruby", (236, 52, 90)), cr, (.24 * cos(a), .24 * sin(a), .31), 8, 6)
        self.bits = []
        for i in range(14): e = empty(f"bit{i}"); d = empty(f"bit_d{i}", e); d.rotation_euler = (pi / 2, 0, 0); lathe(f"bit_c{i}", [(.001, -.03), (.13, -.03), (.15, 0), (.13, .03), (.001, .03)], c, d, 14); self.bits.append(e)
        q = self.blk = empty("blk"); a = np.zeros((32, 32, 3)); a[:] = (255, 190, 40); a[:2] = a[:, :2] = (255, 236, 150); a[-2:] = a[:, -2:] = (210, 130, 20); [a.__setitem__((slice(y, y + 3), slice(x, x + 3)), (210, 130, 20)) for x in (3, 26) for y in (3, 26)]; soft(box("blk_b", (.86, .86, .86), (0, 0, .43), mk("blkm", a, rough=.4, spec=.5), .86, q), .05); smile.put("blk", 0, -.46, .44, .52, q)

    def world(self, i, X, f, b, amt=1.0, plat=1.0):
        """Everything repeats; that is what a salary is."""
        for j, (q, G, H, P) in enumerate(self.sets):
            on = j == i; q.location = (0, 0, 0 if on else -80 - 20 * j); self.skies[j].hide_render = not on; self.skies[j].location = (X, 0, 0)
            if not on: continue
            h = b.hop(f, amt); s = b.sway(f)
            for k, o in enumerate(G): x = (k - X) % 12 - 6; o.location = (X + x, .2, -.99 + .22 * h * (1 if (k % 2) == (b.n(f) % 2) else 0))
            for k, o in enumerate(H): x = (k * 2.7 - X * .45) % 13.5 - 6.75; o.location = (X + x, 4.6 + (k % 2), -.4 + .5 * h); o.rotation_euler = (0, .10 * s * (-1) ** k * amt, 0); o.scale = (1, 1, b.sq(f, amt))
            for k, o in enumerate(P): o.location = (X + (-1.02, .98)[k], .9, (2.02, 3.02)[k] + (1 - plat) * 7 + .35 * h); o.rotation_euler = (0, .05 * s * (-1) ** k * amt, 0)

    def burst(self, f, at, x, y, z, n=14, k=1.0):
        """Money, leaving."""
        g = f - at
        for i, e in enumerate(self.bits):
            if 0 <= g < 11 and i < n: a = 2.4 * i; v = .10 + .05 * (i % 3); e.location = (x + v * g * cos(a) * 1.3, y - .5 - .03 * g, z + .30 * g - .026 * g * g + v * g * sin(a) * .6); e.rotation_euler = (0, 0, g * .7 + i); e.scale = (k,) * 3
            else: e.location = (0, 0, -70)
