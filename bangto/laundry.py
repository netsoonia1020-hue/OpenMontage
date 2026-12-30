"""EP19's third verse: a washing machine, from the outside and then not from the outside. Lemon and denim."""
import math
import numpy as np
from retro import box, ball, lathe, empty
from metro import mk
from outfit import cloth
from office import soft
from street import sign
from feast import glow, ghost
import smile
WX, DX = 120.0, 170.0
sin, cos, pi = math.sin, math.cos, math.pi


def ring(name, prof, m, parent, seg):
    """A lathe with the lids off."""
    import bmesh
    o = lathe(name, prof, m, parent, seg); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[f for f in b.faces if len(f.verts) > 4], context="FACES_ONLY"); b.to_mesh(o.data); b.free(); return o


class Washer:
    """어서 와. It has seen everybody's socks."""
    def __init__(self, font):
        q = self.o = empty("wsh"); q.location = (WX, 0, 0); a = np.zeros((64, 64, 3)); a[:] = (255, 214, 84); a[::16] = a[:, ::16] = (255, 236, 170); ghost(box("wsh_w", (40, .2, 30), (0, 8, 10), mk("wshw", a, rough=.6, spec=.3), 3, q)); a = np.zeros((32, 32, 3)); a[:] = (96, 140, 250); a[:16, :16] = a[16:, 16:] = (124, 166, 255); box("wsh_f", (40, 30, .2), (0, -6, -.1), mk("wshf", a, rough=.4, spec=.4), 2.4, q)
        b = self.b = empty("wsh_b", q); b["far"] = 9.0; w, k = cloth("wshb", (250, 248, 255)), cloth("wshk", (255, 130, 178)); soft(box("wsh_m", (6.0, 4.2, 6.6), (0, 2.2, 3.35), w, 1, b), .22); soft(box("wsh_p", (5.5, .2, 1.05), (0, .06, 5.85), k, 1, b), .1); smile.put("wsh", 0, -.10, 5.85, 1.7, b); self.n = [ball(f"wsh_n{i}", (.30, .16, .30), cloth("goldb", (255, 214, 80)), b, (s * 2.05, -.06, 5.85), 20, 10) for i, s in enumerate((-1, 1))]
        r = empty("wsh_r", b); r.location = (0, .08, 2.85); r.rotation_euler = (pi / 2, 0, 0); lathe("wsh_d", [(.001, .02), (1.85, .02), (1.85, .04), (.001, .04)], mk("wshd", np.full((4, 4, 3), (44, 50, 110), float), rough=.8), r, 48); ring("wsh_g", [(1.80, 0), (1.80, .22), (2.05, .26), (2.22, .16), (2.24, 0)], k, r, 56)
        d = self.d = empty("wsh_e", b); d.location = (-2.15, -.10, 2.85); e = empty("wsh_ee", d); e.location = (2.15, 0, 0); e.rotation_euler = (pi / 2, 0, 0); ring("wsh_er", [(1.55, .05), (1.55, .30), (1.75, .36), (1.98, .26), (2.0, .05), (1.55, .05)], cloth("wshe", (96, 140, 250)), e, 56); lathe("wsh_eg", [(.001, .10), (1.57, .10), (1.57, .16), (.9, .28), (.001, .34)], mk("wshg", np.full((4, 4, 3), (150, 222, 255), float), rough=.1, spec=.9), e, 48); self.f = smile.put("wshe", 0, -.40, 0, 1.9, empty("wsh_ef", d)); self.f.parent.location = (2.15, 0, 0)
        [soft(box(f"wsh_l{i}", (.7, .7, .35), (s * 2.3, 1.0, .10), k, 1, q), .1) for i, s in enumerate((-1, 1))]; self.s = sign("wsh_s", "셀프 빨래방", .92, (0, 7.6, 9.3), (62, 104, 206), (255, 255, 255), font, q)
    def pose(self, f, b, door=0.0, amt=1.0, shake=0.0):
        """door: 0 shut, 1 as open as it goes."""
        q = b.sq(f, amt); self.b.scale = (2 - q, 1, q); self.b.rotation_euler = (0, .035 * b.sway(f, 2) * amt + .03 * shake * (1 if f % 2 else -1), 0); self.b.location.z = .25 * b.hop(f, amt); self.d.rotation_euler = (0, 0, -2.0 * door); self.s.rotation_euler = (0, .03 * b.sway(f, 4), 0); [setattr(o, "rotation_euler", (0, f * .3, 0)) for o in self.n]


class Drum:
    """And this is the inside."""
    R = 3.55
    def __init__(self):
        q = self.o = empty("drm"); q.location = (DX, 0, 0); n = 128; yy, xx = np.mgrid[0:n, 0:n]; a = np.zeros((n, n, 3)); a[:] = (150, 184, 250); a[((xx % 16 - 8) ** 2 + (yy % 16 - 8) ** 2) < 12] = (84, 116, 216); w = self.w = empty("drm_w", q); w["far"] = 9.0; m = mk("drmm", a, rough=.35, spec=.5); box("drm_b", (7.8, .2, 7.8), (0, 3.0, 0), m, 5, w)
        for i in range(24): t = 2 * pi * (i + .5) / 24; box(f"drm_s{i}", (2 * self.R * math.tan(pi / 24) * 1.10, 6.2, .3), ((self.R + .15) * sin(t), 0, -(self.R + .15) * cos(t)), m, 2, w).rotation_euler = (0, -t, 0)
        pk = cloth("wshk", (255, 130, 178))
        for i in range(3): t = 2 * pi * i / 3 + .5; e = empty(f"drm_p{i}", w); e.rotation_euler = (0, -t, 0); soft(box(f"drm_r{i}", (.5, 5.4, .55), (0, .2, -self.R + .2), pk, 1, e), .2)
        f = self.f = empty("drm_f", q); r = empty("drm_fr", f); r.rotation_euler = (pi / 2, 0, 0); ring("drm_fa", [(self.R - .15, 3.1), (self.R - .05, 3.5), (self.R + .35, 3.6), (self.R + .55, 3.3), (self.R + .55, 3.1)], pk, r, 64); ring("drm_fb", [(self.R + .3, 3.05), (22, 3.05), (22, 3.10), (self.R + .3, 3.10)], cloth("wshy", (255, 206, 74)), r, 64); smile.put("drm", 0, -3.35, 5.15, 2.0, f)
        bm = mk("sudm", np.full((4, 4, 3), (244, 250, 255), float), rough=.15, spec=.9); self.s = [ball(f"sud{i}", (1, 1, 1), bm, q, (0, 0, -60), 16, 10) for i in range(16)]; self.q = np.random.default_rng(12).random((16, 4))
        for o in self.s: o["far"] = 9.0
    def pose(self, f, b, a):
        self.w.rotation_euler = (0, -a, 0)
        for o, (u, v, w, z) in zip(self.s, self.q): t = (f * (.035 + .03 * w) + z) % 1; r = (.12 + .22 * w) * min(1, 6 * t, 6 * (1 - t)); o.location = ((u - .5) * 5.0 + .25 * sin(f * .3 + 9 * v), -2.4 + 1.2 * v, -3.0 + 5.8 * t); o.scale = (max(.001, r),) * 3
