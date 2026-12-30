"""Outer space, as kept by a cat: a shelf, four planets, and somebody who has to know what happens if you push them."""
import math
import numpy as np
import smile
from retro import box, ball, lathe, empty, fbm, ramp, set_tube
from metro import mk
from outfit import cloth
from office import soft
from feast import ghost
SX = 120.0


class Planet:
    def __init__(self, n, r, m, w=1.1, ring=None):
        q = self.o = empty(n); q["far"] = 9.0; self.r = r; self.w = empty(n + "_w", q); ball(n + "_b", (r,) * 3, m, self.w, (0, 0, 0), 40, 24); smile.put(n, 0, -r - .03, 0, w * r, q)
        if ring: g = self.g = empty(n + "_g", q); g.rotation_euler = (.30, .22, 0); lathe(n + "_gr", [(r * 1.35, -.04), (r * 1.95, -.04), (r * 1.95, .04), (r * 1.35, .04), (r * 1.35, -.04)], ring, g, 48)
    def at(self, x, y, z, k=1.0, roll=0.0, pitch=0.0, spin=0.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (pitch, roll, 0); self.w.rotation_euler = (0, 0, spin)


class Space:
    def __init__(self):
        n = 256; yy, xx = np.mgrid[0:n, 0:n]; a = ramp(fbm(n, n, (3, 3), 4, 8), (0, (52, 22, 132)), (.55, (98, 40, 190)), (1, (196, 70, 200))); g = np.random.default_rng(4)
        for i in range(170): x, y, s = g.integers(3, n - 3), g.integers(3, n - 3), int(g.random() < .25); a[y - s:y + s + 1, x] = (255, 244, 190); a[y, x - s:x + s + 1] = (255, 244, 190)
        ghost(box("spc_w", (64, .2, 64), (SX, 26, 4), mk("spcw", a, emit=True, haze=0), 64)); q = self.o = empty("shf"); q["far"] = 9.0; q.location = (SX, 0, 0); wd = cloth("shfm", (255, 176, 84), (240, 146, 60), 24, 8); soft(box("shf_b", (10.6, 2.6, .55), (0, 0, -.28), wd, 2, q), .12); smile.put("shf", 0, -1.36, -.28, 1.5, q)
        [soft(box(f"shf_l{s}", (.42, 2.0, 1.5), (s * 4.0, .2, -1.2), wd, 1, q), .1) for s in (-1, 1)]
        b = np.zeros((64, 64, 3)); y = np.arange(64)[:, None]; b[:] = (255, 196, 90); b[(y[:, 0] // 7) % 2 == 0] = (255, 140, 80); e = ramp(fbm(128, 128, (4, 5), 4, 21), (0, (60, 150, 255)), (.52, (70, 170, 255)), (.54, (90, 214, 110)), (1, (140, 236, 120)))
        m = np.clip(ramp(fbm(64, 64, (6, 6), 3, 5), (0, (232, 60, 70)), (1, (255, 110, 90))), 0, 255); self.p = [Planet("mars", .74, mk("mars", m, rough=.7)), Planet("sat", .72, mk("sat", b, rough=.6), ring=cloth("satr", (120, 240, 215))), Planet("ven", .70, cloth("ven", (120, 240, 215), (90, 214, 190), 12, 5))]; self.e = Planet("erth", 1.35, mk("erth", e, rough=.6), 1.0)
        wh = mk("strk", np.full((4, 4, 3), (255, 240, 190), float), emit=True, haze=0); self.s = [ghost(box(f"strk{i}", (.07, .07, 1.0), (0, 0, -60), wh)) for i in range(26)]; r = np.random.default_rng(9); self.q = r.random((26, 4))
        for o in self.s: o["far"] = 9.0

    def streaks(self, f, on, v=1.7):
        for o, (a, b, c, d) in zip(self.s, self.q): o.location = (SX + (a - .5) * 17, 3 + 9 * b, -9 + ((c * 24 + v * (1 + d) * f) % 24)) if on else (SX, 0, -60); o.scale = (1, 1, 2.2 + 1.5 * d)


def reach(c, i, tgt, k, bend=.8):
    """A very long, very calm arm. tgt in the world, c already posed."""
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update(); v = c.p.matrix_world.inverted() @ Vector(tgt); s = (-1, 1)[i]; a = (s * .30, -.45, .02); set_tube(c.arm[i], [a, ((a[0] + v[0]) / 2 + s * bend * .25, min(a[1], v[1]) - .10, (a[2] + v[2]) / 2 + .10), tuple(v)]); c.paw[i].location = v; c.paw[i].scale = (.21, .21, .20)
