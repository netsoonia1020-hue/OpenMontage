"""방토리 & 방토렐라: the two leads. Cute body, insufferable face."""
import math
import bpy
import characters as C
from characters import Character, ellipsoid, tube, set_tube, empty, revolve, mesh_obj, mat, KINDS, M

KINDS.update({
    "tori":  dict(R=0.54, H=0.78, lobes=6, top=-0.10, p=2.2),
    "rella": dict(R=0.50, H=0.84, lobes=0, top=-0.10, p=2.15),
})


def P(k):
    clay = lambda n, c, **kw: mat(n, c, 0.62, sss=0.18, **kw)
    return {
        "tori": lambda: clay("c_tori", (0.90, 0.085, 0.055)),
        "rella": lambda: clay("c_rella", (0.95, 0.20, 0.20)),
        "cap": lambda: clay("c_cap", (0.46, 0.22, 0.085)),
        "cap2": lambda: clay("c_cap2", (0.60, 0.32, 0.13)),
        "cheese": lambda: mat("c_cheese", (1.0, 0.93, 0.76), 0.38, coat=0.35, sss=0.25),
        "gold": lambda: mat("gold", (1.0, 0.66, 0.08), 0.35, coat=0.5),
        "gem": lambda: mat("gem", (0.25, 0.65, 1.0), 0.2, coat=1.0),
        "glass": lambda: mat("shoe_glass", (0.55, 0.88, 1.0), 0.08, coat=1.0),
        "tooth": lambda: mat("tooth", (1, 1, 0.96), 0.4),
        "lip": lambda: mat("lip", (0.62, 0.02, 0.10), 0.35, coat=0.6),
        "blush": lambda: mat("blush2", (1.0, 0.42, 0.40), 0.8),
    }[k]()


class Lead(Character):
    def __init__(self, kind, name=None):
        C_M = C.M
        C.M = lambda k: P(k) if k in ("tori", "rella") else C_M(k)   # skin lookup for the base class
        try:
            super().__init__(kind, name)
        finally:
            C.M = C_M
        # the famous behind
        for sx in (-1, 1):
            ellipsoid(f"{self.name}_bun{sx}", (self.R * 0.43, self.R * 0.36, self.H * 0.25), P(kind), self.body,
                      (sx * self.R * 0.35, self.R * 0.70, self.H * 0.28))

    # ---- hats: everything here is on the crown, so it all spins ----
    def _crown(self, kind):
        c = self.crown
        if kind == "tori":
            leaf = M("leaf")
            for i in range(6):                         # tomato petals peeking out under the acorn cap
                h = empty(f"{self.name}_ph{i}", c)
                h.rotation_euler = (0, 0, 2 * math.pi * i / 6)
                o = ellipsoid(f"{self.name}_petal{i}", (0.17, 0.10, 0.036), leaf, h, (0.335, 0, -0.045))
                o.rotation_euler = (0, 0.42, 0)
            prof = [(0.30, -0.05), (0.375, -0.045), (0.400, 0.0), (0.385, 0.06), (0.33, 0.13), (0.24, 0.19), (0.13, 0.225), (0.02, 0.235)]
            revolve(self.name + "_cap", prof, P("cap"), c, 48)
            for ring, (r, z, n) in enumerate([(0.392, 0.025, 12), (0.345, 0.115, 10), (0.235, 0.190, 7)]):
                for i in range(n):
                    a = 2 * math.pi * (i + 0.5 * (ring % 2)) / n
                    b = ellipsoid(f"{self.name}_nub{ring}_{i}", (0.066, 0.020, 0.044), P("cap2"), c, (r * math.cos(a), r * math.sin(a), z))
                    b.rotation_euler = (0, 0, a + math.pi / 2)
            st = tube(self.name + "_stem", 0.040, P("cap"), 3, c)
            set_tube(st, [(0, 0, 0.21), (0.01, 0, 0.29), (0.07, 0, 0.36)])
            ellipsoid(self.name + "_tip", (0.05, 0.05, 0.05), P("cap2"), c, (0.07, 0, 0.365))
        else:
            ch = P("cheese")
            top = self.H - self.dim * 0.9
            revolve(self.name + "_wig", [(self.r_at(z) + 0.045, z - top) for z in [self.H * q for q in (0.74, 0.79, 0.84, 0.89, 0.93, 0.965, 0.99)]] + [(0.02, 0.055)], ch, c, 56)
            # melted locks: long at the back and sides, short fringe at the front
            n = 13
            for i in range(n):
                a = 2 * math.pi * i / n - math.pi / 2
                front = max(0.0, -math.sin(a))
                low = self.H * (0.30 + 0.40 * front ** 0.6 + 0.05 * (i % 2))
                zs = [self.H * 0.82, (self.H * 0.82 + low) / 2, low]
                t = tube(f"{self.name}_lock{i}", 0.074, ch, 3, c)
                set_tube(t, [((self.r_at(z) + 0.012) * math.cos(a), (self.r_at(z) + 0.012) * math.sin(a), z - top) for z in zs])
                r = self.r_at(low) + 0.016
                ellipsoid(f"{self.name}_drop{i}", (0.088, 0.088, 0.098), ch, c, (r * math.cos(a), r * math.sin(a), low - top))
            st = tube(self.name + "_stem", 0.034, M("leaf"), 3, c)
            set_tube(st, [(0, 0, 0.02), (0.0, 0, 0.12), (0.05, 0, 0.19)])
            for i in range(4):                         # basil on top
                h = empty(f"{self.name}_bh{i}", c)
                h.rotation_euler = (0, 0, math.pi / 2 * i + 0.4)
                o = ellipsoid(f"{self.name}_basil{i}", (0.125, 0.066, 0.028), M("leaf"), h, (0.11, 0, 0.075))
                o.rotation_euler = (0, 0.10, 0)
            z = self.H * 0.90                          # tiara: one band, five points
            rr = self.r_at(z) + 0.085
            pt = lambda a, dz=0.0, out=0.0: ((rr + out) * math.cos(a), (rr + out) * math.sin(a), z - top + dz)
            bd = tube(self.name + "_band", 0.028, P("gold"), 7, c)
            set_tube(bd, [pt(-math.pi / 2 + (i - 3) * 0.25) for i in range(7)])
            for i in (-2, -1, 0, 1, 2):
                a, hgt = -math.pi / 2 + i * 0.30, 0.20 - 0.045 * abs(i)
                w = 0.115
                pts = [pt(a - w), pt(a + w), pt(a, hgt, -0.03)]
                o = mesh_obj(f"{self.name}_ti{i}", pts, [(0, 1, 2)], P("gold"), c, smooth=False)
                o.modifiers.new("t", "SOLIDIFY").thickness = 0.035
                ellipsoid(f"{self.name}_tb{i}", (0.026,) * 3, P("gold"), c, pt(a, hgt, -0.03))
            ellipsoid(self.name + "_gem", (0.042, 0.028, 0.046), P("gem"), c, pt(-math.pi / 2, 0.055, 0.012))

    # ---- faces ----
    def _half_eye(self, sx, x, z, w, h, cut, tilt):
        """Black eye with its top sliced flat by a heavy lid: maximum 'and what about it'."""
        n = 24
        v = [(0, -0.026, 0)]
        for i in range(n):
            a = 2 * math.pi * i / n
            px, pz = w * math.cos(a), h * math.sin(a)
            v.append((px, -0.012 * (1 - (abs(px) / w) ** 2) - 0.008, min(pz, h * cut)))
        o = mesh_obj(f"{self.name}_eye{sx}", v, [(0, (i + 1) % n + 1, i + 1) for i in range(n)], M("ink"), self.body)
        self._on_skin(o, x, z, 0.006)
        lid = tube(f"{self.name}_lid{sx}", 0.0125 * self.fat, M("ink"), 3, o)
        set_tube(lid, [(-w * 1.22, -0.004, h * cut - tilt), (0, -0.018, h * cut + 0.006), (w * 1.22, -0.004, h * cut + tilt)])
        g = ellipsoid(f"{self.name}_gl{sx}", (w * 0.27, 0.008, h * 0.22), M("glint"), o, (-w * 0.32, -0.030, h * (cut - 0.42)))
        return o

    def _face(self):
        k, R, H, ink = self.fat, self.R, self.H, M("ink")
        tori = self.kind == "tori"
        ez = H * (0.45 if tori else 0.43)
        gap = R * (0.36 if tori else 0.37)
        w, h = 0.070 * k, 0.082 * k
        surf = lambda x, z, out=0.006: (x, -math.sqrt(max(1e-4, self.r_at(z) ** 2 - x * x)) - out, z)
        for sx in (-1, 1):
            self._half_eye(sx, sx * gap, ez, w, h, 0.18 if tori else 0.02, 0.0 if tori else sx * 0.012)
            b = ellipsoid(f"{self.name}_bl{sx}", (0.082 * k, 0.012, 0.048 * k), P("blush"), self.body)
            self._on_skin(b, sx * gap * 1.55, ez - 0.120 * k, -0.002)
        if tori:
            # one eyebrow up
            for sx, dz, tl in ((-1, 0.075, 0.000), (1, 0.128, 0.030)):
                br = tube(f"{self.name}_br{sx}", 0.0165 * k, ink, 3, self.body)
                z = ez + dz * k
                set_tube(br, [surf(sx * gap - 0.055 * k, z - (tl if sx > 0 else 0)), surf(sx * gap, z + 0.012 * k), surf(sx * gap + 0.055 * k, z)])
            # lopsided smirk + one tooth
            mz = ez - 0.105 * k
            m = tube(self.name + "_mouth", 0.0125 * k, ink, 4, self.body)
            set_tube(m, [surf(-0.060 * k, mz), surf(-0.005 * k, mz - 0.016 * k), surf(0.055 * k, mz + 0.004 * k), surf(0.098 * k, mz + 0.048 * k)])
            t = ellipsoid(self.name + "_tooth", (0.021 * k, 0.012, 0.028 * k), P("tooth"), self.body)
            self._on_skin(t, 0.004 * k, mz - 0.032 * k, 0.004)
        else:
            for sx in (-1, 1):                         # lashes + thin arched brow
                for j, (lx, lz) in enumerate(((1.20, 0.052), (1.62, 0.036), (1.85, 0.008))):
                    l = tube(f"{self.name}_la{sx}{j}", 0.0095 * k, ink, 3, self.body)
                    x0, x1 = sx * (gap + w * (0.65 + 0.25 * j)), sx * (gap + w * lx)
                    z0, z1 = ez + 0.004, ez + lz * k + 0.004
                    set_tube(l, [surf(x0, z0), surf((x0 + x1) / 2, (z0 + z1) / 2, 0.012), surf(x1, z1, 0.014)])
            mz = ez - 0.105 * k                        # "3" pout
            for dz, s in ((0.022, 1.0), (-0.018, 0.86)):
                q = ellipsoid(f"{self.name}_lip{dz}", (0.044 * k * s, 0.032, 0.027 * k), P("lip"), self.body)
                self._on_skin(q, 0, mz + dz * k, 0.004)
            d = ellipsoid(self.name + "_mole", (0.0125 * k, 0.010, 0.0125 * k), ink, self.body)
            self._on_skin(d, gap * 1.12, ez - 0.105 * k, 0.010)

    def _slipper(self, name, s):
        if self.kind == "rella":
            i = int(name[-1])
            root = empty(name)
            if i == 0:                                 # the one she kept
                ellipsoid(name + "_s", (0.100 * s, 0.140 * s, 0.062 * s), P("glass"), root, (0, -0.035 * s, 0.060 * s))
                ellipsoid(name + "_bow", (0.045 * s, 0.022 * s, 0.026 * s), P("gem"), root, (0, -0.120 * s, 0.112 * s))
            else:                                      # the one she lost
                ellipsoid(name + "_s", (0.082 * s, 0.112 * s, 0.050 * s), P("rella"), root, (0, -0.025 * s, 0.048 * s))
            return root
        return super()._slipper(name, s)
