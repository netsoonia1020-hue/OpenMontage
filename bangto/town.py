"""EP03's third verse: six o'clock, and the company itself goes home. It has a tie, a briefcase and no intention of coming back.
The street from EP02 with a new tenant and a new sky: hot pink and peach, so it looks nothing like the teal room they just left."""
import math
import numpy as np
import bpy
import smile
from street import Street, House, sign, EX, SQ, HOP, lerp_
from mathutils import Matrix, Vector
from retro import box, ball, lathe, empty
from metro import mk
from outfit import cloth, ribbon
from office import soft
sin, cos, pi = math.sin, math.cos, math.pi


def drop(q):
    for o in list(q.children_recursive) + [q]: smile.FACES[:] = [p for p in smile.FACES if p[0] is not o]; bpy.data.objects.remove(o, do_unlink=True)


class Town(Street):
    LEG = 2.15
    def __init__(self, font):
        super().__init__(font); drop(self.gym.o)
        C = self.com = self.gym = House("hcom", 4.0, 6.2, (52, 178, 186), lit=(255, 240, 170), rows=6, cols=4, face=(0, .70, .55), limb=(255, 202, 64)); f = -1.26
        red = cloth("bigtie", (236, 52, 60), (255, 214, 80), 16, 5)
        ribbon("com_tie", [(0, f - .06, z) for z in (3.32, 3.02, 2.92, 1.75, 1.42)], (.30, .20, .17, .36, .01), red, C.o, thick=.08)
        for s in (-1, 1): ribbon(f"com_col{s}", [(s * .08, f - .05, 3.18), (s * .92, f - .05, 3.42)], (.05, .17), cloth("comcol", (255, 253, 246)), C.o, side=(0, 0, 1), thick=.08)
        sign("cg1", "방토상사", 2.3, (2.22, -1.0, 3.7), (255, 202, 64), (200, 36, 50), font, C.o, True); sign("cg2", "야근맛집", .46, (-1.18, f, 1.02), (34, 44, 92), (255, 226, 90), font, C.o); sign("cg3", "김밥", .46, (1.25, f, 1.02), (255, 116, 92), (255, 255, 255), font, C.o)
        q = self.case = empty("com_case", C.o); br = cloth("casem", (150, 84, 50)); soft(box("com_cb", (1.15, .42, .86), (0, 0, -.62), br, 1, q), .08); box("com_cc", (1.17, .44, .10), (0, 0, -.50), cloth("casel", (255, 202, 64)), 1, q); smile.put("case", 0, -.24, -.74, .56, q); soft(box("com_ch", (.42, .10, .10), (0, 0, -.13), br, 1, q), .03)
        h = 160; t = np.linspace(0, 1, h)[:, None, None]; K = [(0, (255, 104, 134)), (.45, (255, 140, 130)), (.75, (255, 190, 120)), (1, (255, 226, 150))]; g = np.stack([np.interp(t[:, 0, 0], [k for k, _ in K], [c[i] for _, c in K]) for i in range(3)], 1)[:, None].repeat(380, 1); rng = np.random.default_rng(12); yy, xx = np.mgrid[0:h, 0:380]
        for _ in range(22):                                                  # flat little clouds
            x, y, w = rng.integers(0, 380), rng.integers(20, 130), rng.integers(5, 11)
            for k in range(3): g[((xx - x - (k - 1) * w * .6) / w) ** 2 + ((yy - y + (k == 1) * 1.6) / (2 + (k == 1) * 1.6)) ** 2 < 1] = (255, 232, 214)
        o = bpy.data.objects["st_sky"]; o.data.materials.clear(); o.data.materials.append(mk("skyp", g, emit=True, haze=0))
        gr, tk = cloth("treeg", (96, 206, 110)), cloth("treet", (166, 96, 56)); self.tree = []                # things that stay put, so that you can see who does not
        for i in range(11):
            t_ = empty(f"tree{i}"); t_.location = (EX - 24 + i * 7.3, -.9, 0); lathe(f"tree_t{i}", [(.16, 0), (.12, 1.7)], tk, t_, 10); ball(f"tree_b{i}", (1.05, .95, 1.05), gr, t_, (0, 0, 2.5), 20, 14); smile.put(f"tree{i}", 0, -.97, 2.5, 1.1, t_); self.tree.append(t_)
        wh = cloth("dash", (255, 250, 240)); [box(f"dash{i}", (1.5, .16, .02), (EX - 24 + i * 3.2, -10.6, .008), wh) for i in range(24)]
        self.dance(0, 0, 0)

    def march(self, f, x, y, run, twirl=0.0):
        """Off the plot and down the road. One step a beat, the whole street on the same foot.
        x, y: where the company is. run: 0 walking at the camera, 1 running to the right. twirl: 0..1, once round, arms in the air."""
        ph = 2 * pi * f / 12; u = f % 6; s = sin(2 * pi * f / 24); dx, dy = (1, 0) if run else (0, -1); H, q = HOP[u], 1 + (SQ[u] - 1) * .8; tw = .42 + .12 * s if run else .16 * s; A = (1.25, 1.0)[not run]; g = (ph, dx, dy, A, .8 + .5 * run)
        arms = (.62 + .38 * s, .62 - .38 * s) if run else (.5 + .4 * s, .5 - .4 * s); spin = 0 < twirl < 1
        self.com.pose(x, y, 1, H * (3.0 if run else 1.6) + .9 * sin(pi * twirl), q, .13 * s + .05 * run, tw + 2 * pi * twirl, (1.05, 1.05) if spin else arms, 0, self.LEG, None, None if spin else g)
        gy = y if run else .7
        for h_, ox, oy in ((self.chick, -4.9, 1.4), (self.cu, 4.9, 1.4)): h_.pose(ox + x, gy + oy, 1, H * (3.0 if run else 2.0), q, .14 * s + .05 * run, tw, arms, 0, 1.3, None, (ph, dx, dy, A * (.8 if run else 0), .9) )
        for i, h_ in enumerate(self.flats): h_.pose((i - 2) * 4.5 + x, (gy + 7.6 if run else 9.5) + (i % 2), float(run), H * 2.4 * run + (0 if run else H * .8), 1 + (q - 1) * .8, .10 * s, tw * run, arms, 0, 1.6, None, (ph, dx, dy, A, 1.0) if run else None)
        self.moon.location.x = EX + 3.6 + x * .9; self.moon.rotation_euler = (0, .3 * s, 0); self.pole.location = (EX - 60, 0, 0); self.bar.location = (EX + 60, 0, 0)
        for i, c in enumerate(self.cars): c.at(x + (-7.6, 7.6)[i], gy - .4 if run else -9.5 , H * 1.6, .5 * (-1) ** (i + 1), .1 * s)
        for i, t_ in enumerate(self.tree): t_.rotation_euler = (0, .07 * s, 0)
        self.hold()

    def roof(self, x, up=0.0):
        """A spot on the company's roof, wherever that is just now."""
        o = self.com.o; return Matrix.LocRotScale(o.location, o.rotation_euler, o.scale) @ Vector((x, 0, self.com.h + .10 + up))

    def dance(self, f, amt, stand=1.0, lift=False):
        z = super().dance(f, amt, stand)
        if hasattr(self, "case"): self.hold()
        return z

    def hold(self):
        h = self.com.hands[0]; self.case.location = tuple(h.location); self.case.rotation_euler = (0, -self.com.o.rotation_euler[1] * 1.5, 0)
        for o in self.case.children_recursive: o.hide_render = h.hide_render
