"""EP20's third verse: the chairs have been sat on since 1974 and would like to discuss it. Coral and green."""
import math
import numpy as np
from retro import box, ball, lathe, empty
from metro import mk
from outfit import cloth
from office import soft
from street import sign
from feast import ghost
import smile
QX = 120.0
sin, cos, pi = math.sin, math.cos, math.pi


class Chair:
    """Four legs, one opinion."""
    TOP = .76
    def __init__(self, n, col, text=None, font=None, side=1):
        q = self.o = empty(n); q["far"] = 9.0; b = self.b = empty(n + "_b", q); m, d = cloth(n + "_m", col), cloth(n + "_d", tuple(int(x * .74) for x in col)); soft(box(n + "_s", (1.14, 1.0, .30), (0, 0, .62), m, 1, b), .10); soft(box(n + "_k", (1.14, .26, 1.18), (0, .40, 1.28), m, 1, b), .11); smile.put(n, 0, .25, 1.36, .98, b); self.l = []
        for i, (x, y) in enumerate(((-.42, -.36), (.42, -.36), (-.42, .36), (.42, .36))): e = empty(f"{n}_e{i}", b); e.location = (x, y, .52); lathe(f"{n}_l{i}", [(.001, -.52), (.10, -.52), (.10, -.42), (.065, -.40), (.075, 0), (.001, 0)], d, e, 16); self.l.append(e)
        self.p = empty(n + "_p", b); self.p.location = (0, .56, .75 + (.62 if side < 0 else 0))
        if text: lathe(n + "_ps", [(.001, -.2), (.045, -.2), (.045, 1.5), (.001, 1.5)], cloth("pole", (255, 236, 190)), self.p, 12); sign(n + "_pt", text, .29, (0, -.06, 1.52), (255, 250, 236), (226, 60, 60), font, self.p)
    def at(self, x, y, z, f, b, amt=1.0, k=1.0, lean=0.0, sit=0.0, march=0.0, sq=None, ph=0, yaw=0.0, kick=0.0):
        """sit: 1 with its legs out in front, like everybody it has ever met."""
        q = sq if sq is not None else b.sq(f, amt); s = b.sway(f, 2, ph); self.o.location = (x, y, z + b.hop(f, amt) * k); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, lean + .12 * s * amt, yaw); self.b.scale = (2 - q, 1, q); self.b.location.z = -.50 * sit
        for i, e in enumerate(self.l): w = (1, -1, -1, 1)[i] * s; e.rotation_euler = (.55 * march * w - 1.62 * sit * (1 if i < 2 else -.15) + .30 * kick * w, (.25 * sit if i > 1 else 0) * (1 if i % 2 else -1), 0)
        self.p.rotation_euler = (0, .16 * s * .7, 0)


class Square:
    def __init__(self):
        q = self.o = empty("sqr"); q.location = (QX, 0, 0); n = 192; yy, xx = np.mgrid[0:n, 0:n] - n / 2; a = np.zeros((n, n, 3)); a[:] = (255, 112, 92); a[(np.floor(np.arctan2(yy - 34, xx) / (pi / 11)) % 2) == 0] = (255, 150, 112); ghost(box("sqr_w", (46, .2, 46), (0, 13, 12), mk("sqrw", a, emit=True, haze=0), 46, q)); a = np.zeros((32, 32, 3)); a[:] = (40, 190, 130); a[:16, :16] = a[16:, 16:] = (76, 212, 150); box("sqr_f", (46, 34, .2), (0, -4, -.1), mk("sqrf", a, rough=.5, spec=.3), 2.6, q)
        pt = [cloth(f"petal{i}", c) for i, c in enumerate(((255, 226, 90), (255, 255, 255), (255, 150, 200)))]; self.p = [ball(f"ptl{i}", (.13, .05, .09), pt[i % 3], q, (0, 0, -60), 10, 6) for i in range(30)]; self.q = np.random.default_rng(3).random((30, 4)); m = self.pole = [lathe(f"sqr_p{i}", [(.001, -2.5), (.09, -2.5), (.09, 2.5), (.001, 2.5)], cloth("pole2", (255, 206, 84)), q, 16) for i in (0, 1)]
        for o in m: o.rotation_euler = (0, pi / 2, 0)
        for o in self.p: o["far"] = 9.0
    def pose(self, f, rain=False, poles=None):
        for o, (u, v, w, z) in zip(self.p, self.q): t = (f * .025 * (1 + w) + z) % 1; o.location = ((u - .5) * 7 + .4 * sin(f * .2 + 6 * v), -2.5 + 5 * v, 6.0 - 6.2 * t) if rain else (0, 0, -60); o.rotation_euler = (f * .2 + v, f * .25 * w, 0); o.scale = (.13, .05, .09)
        for o, y in zip(self.pole, (-.42, .42)): o.location = (0, poles[0] + y, poles[1]) if poles else (0, 0, -60)
