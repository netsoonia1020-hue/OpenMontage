"""EP06's set: one lift. Mustard and navy, brass where it has been touched too often. The camera is the back wall and never moves; everything else had better come to it.
The doors decide what the world is. Behind them: four landings, a street, and in the end nothing at all, with stars."""
import math
import numpy as np
import bpy
import smile
from retro import box, ball, lathe, empty, uv_mesh
from metro import mk
from outfit import cloth
from office import soft, poster
from gym import rod, printed
from street import sign
from studio import sky
sin, cos, pi = math.sin, math.cos, math.pi
SP = -260.0                                                              # space, for now
SAYS = [str(i) for i in range(1, 21)] + ["37", "64", "99", "밖", "하늘", "우주"]


class Lift:
    HW, YB, HH, DW, DH = 1.72, 1.30, 3.55, 1.08, 2.72
    def __init__(self, font):
        self.font = font; q = self.o = empty("lft"); HW, YB, HH, DW, DH = self.HW, self.YB, self.HH, self.DW, self.DH; yy, xx = np.mgrid[0:128, 0:128]
        w = np.zeros((128, 128, 3)); w[:] = (255, 190, 54); w[xx % 32 < 3] = (246, 164, 40); mu = mk("lwall", w, rough=.55, spec=.35); nv = cloth("lnavy", (44, 62, 150)); br = mk("brass", np.full((4, 4, 3), (255, 214, 110), float), rough=.25, spec=.9); self.br = br
        self.fl = box("lft_f", (2 * HW + .1, 6.0, .16), (0, YB - 3.0 + .05, -.08), mk("lfl", np.where((((xx // 32) + (yy // 32)) % 2)[..., None], (56, 78, 178), (72, 98, 204)).astype(float), rough=.4, spec=.5), 1.6, q)
        c = self.ce = empty("lft_c", q); c.location = (0, 0, HH); o = box("lft_cb", (2 * HW + .1, 3.8, .12), (0, YB - 1.9, .06), cloth("lceil", (255, 246, 224)), 1, c); self.lamp = []
        for i in range(2):
            x = (-.82, .82)[i]; e = empty(f"lft_l{i}", c); e.location = (x, .10, -.02); g = lathe(f"lft_g{i}", [(.001, -.09), (.36, -.09), (.42, -.02), (.42, .03)], mk("lglow", np.full((4, 4, 3), (255, 248, 206), float), emit=True, haze=0), e, 28); self.lamp.append(e)
        k = self.back = empty("lft_k", q)
        for s in (-1, 1): soft(box(f"lft_k{s}", (HW - DW, .14, HH), (s * (HW + DW) / 2, YB, HH / 2), mu, 1.2, k), .02); soft(box(f"lft_j{s}", (.10, .20, DH + .05), (s * (DW + .02), YB - .02, DH / 2), br, 1, k), .03); soft(box(f"lft_s{s}", (HW - DW, .18, .30), (s * (HW + DW) / 2, YB - .01, .15), nv, 1, k), .02)
        soft(box("lft_kt", (2 * DW + .1, .14, HH - DH), (0, YB, (HH + DH) / 2), mu, 1.2, k), .02); soft(box("lft_jt", (2 * DW + .3, .20, .10), (0, YB - .02, DH + .02), br, 1, k), .03)
        self.door = []
        for s in (-1, 1):
            e = empty(f"ldr{s}", k); soft(box(f"ldr_b{s}", (DW, .08, DH), (0, 0, DH / 2), cloth("ldoor", (226, 236, 252)), 1, e), .02); soft(box(f"ldr_p{s}", (DW * .72, .04, DH * .80), (0, -.04, DH / 2), cloth("ldoorp", (196, 212, 244)), 1, e), .02); smile.put(f"ldr{s}", 0, -.075, 1.92, .52, e); self.door.append(e)
        d = self.dsp = empty("ldsp", k); d.location = (0, YB - .12, 3.14); soft(box("ldsp_b", (1.30, .14, .62), (0, 0, 0), cloth("dspm", (36, 40, 84)), 1, d), .05); smile.put("ldsp", -.36, -.085, .0, .44, d); self.num = {}
        for t in SAYS: a = set(bpy.data.objects); sign(f"ln_{t}", t, .36 if len(t) < 3 else .30, (.28, -.06, -.17), (36, 40, 84), (255, 120, 90), font, d); self.num[t] = [o for o in bpy.data.objects if o not in a]
        self._panel(nv, br); self._sides(mu, nv, br); self.halls = [self._hall(i, *a) for i, a in enumerate((("1층", (255, 128, 122), (255, 214, 200), "어서오세요"), ("7층", (96, 214, 196), (220, 250, 240), "금연"), ("13층", (176, 138, 250), (236, 222, 255), "재활용"), ("20층", (110, 190, 255), (222, 240, 255), "옥상")))]; self._space()
        for o in [self.ce, self.back] + self.side:
            for x in o.children_recursive: x.visible_shadow = x.visible_diffuse = False

    def _panel(self, nv, br):
        p = self.pan = empty("lpan", self.back); p.location = (-1.41, self.YB - .10, 1.62); soft(box("lpan_b", (.50, .07, 1.62), (0, 0, 0), br, 1, p), .03); w = cloth("btnw", (255, 252, 244))
        for i in range(6): lathe(f"lpan_n{i}", [(.001, .05), (.075, .05), (.085, 0)], w if i != 4 else cloth("btnon", (255, 120, 90)), e := empty(f"lpan_e{i}", p), 16); e.rotation_euler = (pi / 2, 0, 0); e.location = ((-.11, .11)[i % 2], -.03, .62 - .22 * (i // 2))
        self.btn = {}
        for n, z, c, t in (("cbtn", -.46, (255, 90, 110), "닫힘"), ("obtn", -.05, (120, 220, 130), "열림")): e = self.btn[n] = empty(n, p); e.location = (0, -.04, z); soft(box(n + "_b", (.40, .12, .34), (0, 0, 0), cloth(n + "_m", c), 1, e), .05); sign(n + "_t", t, .13, (0, -.045, -.145), c, (255, 255, 255), self.font, e); smile.put(n, 0, -.075, .055, .25, e)

    def _sides(self, mu, nv, br):
        self.side, self.hinge = [], []
        for s in (-1, 1):
            a = empty(f"lsd_a{s}", self.o); a.location = (s * self.HW, self.YB, 0); b = empty(f"lsd_b{s}", a); L = 3.4; soft(box(f"lsd_w{s}", (.12, L, self.HH), (s * .06, -L / 2, self.HH / 2), mu, 1.2, b), .02); soft(box(f"lsd_s{s}", (.14, L, .30), (s * .05, -L / 2, .15), nv, 1, b), .02)
            g = printed(f"lsd_m{s}", (.03, L * .72, 1.35), (-s * .02, -L / 2, 2.15), np.where((np.add(*np.mgrid[0:32, 0:32]) % 13 < 3)[..., None], (236, 250, 255), (186, 222, 250)), b, .2); rod(f"lsd_r{s}", (-s * .10, -.2, 1.12), (-s * .10, -L + .2, 1.12), .045, br, b); e = empty(f"lsd_e{s}", b); e.location = (-s * .05, -L / 2, 2.2); e.rotation_euler = (0, 0, -s * pi / 2); smile.put(f"lsd{s}", 0, 0, 0, .95, e); self.side.append(a); self.hinge.append(b)

    def _hall(self, i, t, col, pale, note):
        q = empty(f"hal{i}", self.o); y = self.YB; yy, xx = np.mgrid[0:64, 0:64]; w = np.zeros((64, 64, 3)); w[:] = col; w[yy > 40] = pale
        box(f"hal_w{i}", (9, .1, 5), (0, y + 3.4, 2.5), mk(f"halw{i}", w, rough=.8), 5, q); box(f"hal_f{i}", (9, 3.5, .16), (0, y + 1.8, -.081), cloth(f"halfl{i}", tuple(int(c * .55 + 110) for c in pale)), 1, q); sign(f"hal_n{i}", t, .85, (0, y + 3.30, 2.20), pale, (44, 62, 150), self.font, q); sign(f"hal_t{i}", note, .30, (0, y + 3.30, 1.45), (255, 226, 90), (200, 36, 50), self.font, q)
        for s in (-1, 1): e = empty(f"hal_p{i}{s}", q); e.location = (s * .98, y + 2.8, 0); lathe(f"hal_b{i}{s}", [(.18, 0), (.26, .42), (.22, .42)], cloth("hpot", (255, 250, 240)), e, 18); [ball(f"hal_l{i}{s}{k}", (.10, .06, .34), cloth("hleaf", (70, 180, 100)), e, (.15 * (k - 1), 0, .70), 10, 8) for k in range(3)]; smile.put(f"hal{i}{s}", 0, -.25, .23, .30, e)
        return q

    def _space(self):
        q = self.spc = empty("spc"); q.location = (SP, 0, 0); o = uv_mesh("spc_sky", [(-26, 24, -16), (26, 24, -16), (26, 24, 26), (-26, 24, 26)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mk("sskym", np.zeros((4, 4, 3)), emit=True, haze=0), q); h = 160; t = np.linspace(0, 1, h); K = [(0, (30, 20, 92)), (.5, (72, 36, 150)), (.8, (190, 60, 170)), (1, (255, 120, 170))]
        g = np.stack([np.interp(t, [k for k, _ in K], [c[i] for _, c in K]) for i in range(3)], 1)[:, None].repeat(200, 1); r = np.random.default_rng(4)
        for _ in range(150): a, b = r.integers(1, 158), r.integers(1, 198); c = ((255, 255, 255), (255, 230, 140), (170, 230, 255))[r.integers(3)]; g[a, b] = c; big = r.random() < .22; g[a - big:a + 1 + big, b] = c; g[a, b - big:b + 1 + big] = c
        o.data.materials.clear(); o.data.materials.append(mk("sskyg", g, emit=True, haze=0)); o.visible_shadow = o.visible_diffuse = False; self.pl = []
        for n, r_, c1, c2, at in (("ear", 1.9, (70, 170, 255), (110, 220, 130), (-3.0, 11, 7.0)), ("sat", 1.05, (255, 196, 90), (255, 150, 80), (2.9, 9, 7.4)), ("mar", .75, (255, 120, 110), (230, 80, 90), (3.3, 7, 2.6)), ("lun", .85, (255, 244, 190), (250, 226, 150), (-3.0, 7, 2.3))):
            e = empty(n, q); e.location = at; yy, xx = np.mgrid[0:64, 0:128]; a = np.zeros((64, 128, 3)); a[:] = c1; a[(np.sin(xx * .19 + 2 * np.sin(yy * .13)) + np.sin(yy * .31 + xx * .05) > .75) if n != "sat" else (yy % 14 < 5)] = c2; ball(n + "_b", (r_,) * 3, mk(n + "_m", a, rough=.6), e, (0, 0, 0), 32, 20); smile.put(n, 0, -r_ * 1.01, .05, r_ * .95, e); self.pl.append((e, at))
            if n == "sat": f_ = lathe(n + "_r", [(r_ * 1.3, -.02), (r_ * 1.85, 0), (r_ * 1.3, .02)], cloth("ring", (255, 226, 170)), e, 40); f_.rotation_euler = (.35, .3, 0)

    def show(self, t):
        for k, L in self.num.items(): [setattr(o, "hide_render", k != t) for o in L]

    def pose(self, f, b, amt, op, hall, at=(0, 0, 0), wings=0.0, fall=0.0, press=0.0, tilt=0.0):
        """op 0..1 the doors. hall: which landing, None for whatever is really there. wings: the side walls stop being walls. fall: the front takes the rest of the day off."""
        s = b.sway(f); h = b.hop(f, amt); q = b.sq(f, amt); self.o.location = at; self.o.rotation_euler = (0, tilt, 0)
        for i, g in enumerate(self.halls): g.location = (0, 0, 0) if i == hall else (0, 0, -60 - 9 * i)
        for i, e in enumerate(self.door): x = (self.DW / 2 + op * self.DW * .97) * (-1, 1)[i]; e.location = (x, self.YB + .10, 0); e.scale = (1 - .03 * h * 5, 1, 1 + .5 * (q - 1) * .3)
        self.back.location = (0, 0, -14 * fall ** 2); self.back.rotation_euler = (-.5 * fall, 0, 0); self.ce.location = (0, 0, self.HH + .25 * h + 9 * fall); self.dsp.rotation_euler = (0, .07 * s * amt, 0); self.dsp.scale = (1 + .3 * h,) * 3
        for i, e in enumerate(self.lamp): e.rotation_euler = (0, .18 * s * amt * (1, -1)[i], 0); e.scale = (1 + h,) * 3
        for i, (a, g) in enumerate(zip(self.side, self.hinge)): sg = (-1, 1)[i]; g.rotation_euler = (0, 0, sg * (1.45 * wings + .03 * s * amt)); a.rotation_euler = (0, -sg * wings * (.10 + .42 * sin(2 * pi * f / (b.P * 2))), 0)
        for n, e in self.btn.items(): z = dict(cbtn=-.46, obtn=-.05)[n]; e.location = (0, -.04 + (.05 * press if n == "cbtn" else 0), z); e.rotation_euler = (0, .22 * s * amt * (1 if n == "cbtn" else -1), 0); e.scale = (1 + .8 * h,) * 3
        self.pan.scale = (1, 1, 1 + .5 * (q - 1))
        for i, (e, p) in enumerate(self.pl): e.location = (p[0], p[1], p[2] + .5 * h * (-1) ** i + .25 * sin(f * .1 + i)); e.rotation_euler = (0, .22 * s * (-1) ** i, 0); e.scale = (1 + .5 * h,) * 3
