"""방토리 & 방토렐라, second design: mochi bodies, simple hats, four candidate faces (A-D).

Only the hat (tori) or the basil propeller (rella) spins; the cheese stays put, so a face is never hidden.
"""
import math
import characters as C
from characters import Character, ellipsoid, tube, set_tube, empty, revolve, mesh_obj, mat, KINDS, M
from duo import P

KINDS.update({
    "tori2":  dict(R=0.56, H=0.74, lobes=0, top=-0.17, p=2.35),
    "rella2": dict(R=0.53, H=0.78, lobes=0, top=-0.17, p=2.35),
})
SKIN = {"tori2": lambda: mat("c_t2", (0.93, 0.105, 0.07), 0.62, sss=0.2), "rella2": lambda: mat("c_r2", (0.98, 0.27, 0.27), 0.62, sss=0.2)}


class Lead2(Character):
    def __init__(self, kind, face="A", name=None):
        self.face = face
        self.tori = kind == "tori2"
        base = C.M
        C.M = lambda k: SKIN[k]() if k in SKIN else base(k)
        try:
            super().__init__(kind, name)
        finally:
            C.M = base
        for sx in (-1, 1):
            ellipsoid(f"{self.name}_bun{sx}", (self.R * 0.40, self.R * 0.30, self.H * 0.24), SKIN[kind](), self.body,
                      (sx * self.R * 0.33, self.R * 0.76, self.H * 0.27))

    # ---- hats ----
    def _crown(self, kind):
        c = self.crown
        if self.tori:
            h = empty(self.name + "_hat", c)
            h.rotation_euler = (0, 0.20, 0)                       # worn crooked; wobbles when it spins
            cap = mat("c_cap3", (0.62, 0.33, 0.13), 0.65, sss=0.15)
            rim = mat("c_rim3", (0.42, 0.20, 0.07), 0.65, sss=0.15)
            for i in range(5):
                q = empty(f"{self.name}_ph{i}", h)
                q.rotation_euler = (0, 0, 2 * math.pi * i / 5 + 0.3)
                ellipsoid(f"{self.name}_pt{i}", (0.155, 0.092, 0.036), M("leaf"), q, (0.25, 0, -0.035)).rotation_euler = (0, 0.40, 0)
            prof = [(0.27, -0.045), (0.335, -0.035), (0.355, 0.01), (0.345, 0.06), (0.30, 0.125), (0.225, 0.175), (0.13, 0.215), (0.055, 0.26), (0.03, 0.29)]
            revolve(self.name + "_cap", prof, cap, h, 48)
            for ring, (r, zz, n, sz) in enumerate([(0.347, 0.030, 11, 1.0), (0.298, 0.120, 9, 0.92), (0.200, 0.182, 6, 0.82)]):
                for i in range(n):
                    a = 2 * math.pi * (i + 0.5 * (ring % 2)) / n
                    o = ellipsoid(f"{self.name}_sc{ring}_{i}", (0.066 * sz, 0.017, 0.043 * sz), rim, h, (r * math.cos(a), r * math.sin(a), zz))
                    o.rotation_euler = (-(0.15, 0.75, 1.10)[ring], 0, a + math.pi / 2)
            st = tube(self.name + "_stem", 0.036, rim, 3, h)
            set_tube(st, [(0, 0, 0.26), (0.005, 0, 0.31), (0.045, 0, 0.355)])
            ellipsoid(self.name + "_tip", (0.046,) * 3, rim, h, (0.045, 0, 0.358))
        else:
            ch, H = P("cheese"), self.H
            zs = [H * q for q in (0.72, 0.78, 0.84, 0.90, 0.95, 0.985)]
            revolve(self.name + "_wig", [(self.r_at(z) + 0.040, z) for z in zs] + [(0.02, H + 0.045)], ch, self.body, 56)
            #        angle from the front, how far down it has melted (fraction of H)
            for i, (deg, low) in enumerate([(-8, .74), (22, .69), (-36, .66), (52, .50), (-64, .36), (84, .60), (-98, .55), (116, .42), (-132, .60), (150, .52), (180, .40)]):
                a = math.radians(deg) - math.pi / 2
                pts = [((self.r_at(H * q) + 0.004) * math.cos(a), (self.r_at(H * q) + 0.004) * math.sin(a), H * q) for q in (0.84, (0.84 + low) / 2, low)]
                set_tube(tube(f"{self.name}_dr{i}", 0.082, ch, 3, self.body), pts)
                ellipsoid(f"{self.name}_dp{i}", (0.092, 0.092, 0.100), ch, self.body, pts[-1])
            for i in range(3):                                    # basil propeller
                q = empty(f"{self.name}_bh{i}", c)
                q.rotation_euler = (0, 0, 2 * math.pi / 3 * i + 0.5)
                ellipsoid(f"{self.name}_bs{i}", (0.150, 0.080, 0.034), M("leaf"), q, (0.135, 0, 0.115)).rotation_euler = (0, -0.18, 0)
            set_tube(tube(self.name + "_stem", 0.030, M("leaf"), 3, c), [(0, 0, 0), (0, 0, 0.07), (0, 0, 0.15)])
            # baby tiara, crooked, on the front of the cheese
            z = H * 0.90
            pt = lambda a, dz=0.0: ((self.r_at(z) + 0.105) * math.cos(a), (self.r_at(z) + 0.105) * math.sin(a), z + 0.035 + dz + 0.10 * (a + math.pi / 2))
            set_tube(tube(self.name + "_band", 0.030, P("gold"), 5, self.body), [pt(-math.pi / 2 + (i - 2) * 0.185) for i in range(5)])
            for i, hg in ((-1.35, 0.080), (0, 0.130), (1.35, 0.080)):
                a = -math.pi / 2 + i * 0.27
                b = pt(a, hg)
                set_tube(tube(f"{self.name}_tp{i}", 0.027, P("gold"), 3, self.body), [pt(a), pt(a, hg / 2), b])
                ellipsoid(f"{self.name}_tb{i}", (0.036,) * 3, P("gem") if i == 0 else P("gold"), self.body, b)

    # ---- face parts ----
    def _on_skin(self, o, x, z, out=0.0):
        super()._on_skin(o, x, z, out)
        slope = (self.r_at(z + 0.02) - self.r_at(z - 0.02)) / 0.04
        o.rotation_euler = (math.atan(slope), 0, o.rotation_euler[2])

    def _s(self, x, z, out=0.006):
        return (x, -math.sqrt(max(1e-4, self.r_at(z) ** 2 - x * x)) - out, z)

    def _line(self, tag, pts, r=0.0125, m=None, out=0.006):
        t = tube(f"{self.name}_{tag}", r, m or M("ink"), len(pts), self.body)
        set_tube(t, [self._s(x, z, out) for x, z in pts])

    def _blob(self, tag, x, z, w, h, m, out=0.0, d=0.018):
        o = ellipsoid(f"{self.name}_{tag}", (w, d, h), m, self.body)
        self._on_skin(o, x, z, out)
        return o

    def _dot(self, sx, x, z, w, h, glint=1.0):
        self._blob(f"e{sx}", x, z, w, h, M("ink"))
        self._blob(f"g{sx}", x - w * 0.30, z + h * 0.38, w * 0.34 * glint, h * 0.32 * glint, M("glint"), 0.014, 0.008)

    def _big(self, sx, x, z, w, h):
        self._dot(sx, x, z, w, h, 1.15)
        self._blob(f"g2{sx}", x + w * 0.34, z - h * 0.40, w * 0.19, h * 0.17, M("glint"), 0.014, 0.008)

    def _arc(self, sx, x, z, w, h):
        self._line(f"arc{sx}", [(x - w, z - h), (x - w * 0.55, z + h * 0.55), (x, z + h), (x + w * 0.55, z + h * 0.55), (x + w, z - h)], 0.0165)

    def _side(self, sx, x, z, w, look, lid):
        """White eye, pupil jammed into the corner, lid half down."""
        self._blob(f"w{sx}", x, z, w, w * 0.92, P("tooth"), 0.000, 0.020)
        self._blob(f"e{sx}", x + look * w * 0.46, z - w * 0.12, w * 0.46, w * 0.56, M("ink"), 0.014, 0.014)
        self._blob(f"g{sx}", x + look * w * 0.46 - w * 0.12, z + w * 0.10, w * 0.15, w * 0.15, M("glint"), 0.028, 0.006)
        self._blob(f"l{sx}", x, z + w * (0.95 - lid * 0.3), w * 1.14, w * 0.70, SKIN[self.kind](), 0.006, 0.030)
        self._line(f"ll{sx}", [(x - w * 1.12, z + w * 0.20), (x, z + w * 0.26), (x + w * 1.12, z + w * 0.20)], 0.0150, out=0.044)

    def _omega(self, z, w, h, r=0.0125):
        self._line("om", [(-w, z + h * 0.3), (-w * 0.55, z - h), (0, z + h * 0.35), (w * 0.55, z - h), (w, z + h * 0.3)], r)

    def _tongue(self, x, z, s=1.0, tilt=0.0):
        t = self._blob("tg", x, z - 0.038 * s, 0.036 * s, 0.056 * s, mat("tongue", (1.0, 0.33, 0.42), 0.5), 0.006, 0.020)
        t.rotation_euler = (t.rotation_euler[0] * 0.5, tilt, t.rotation_euler[2])

    def _pout(self, z, s=1.0):
        for dz, q in ((0.021, 1.0), (-0.019, 0.86)):
            self._blob(f"lp{dz}", 0, z + dz * s, 0.040 * s * q, 0.026 * s, P("lip"), 0.004, 0.034)

    def _lashes(self, x, z, sx, n=2):
        for j in range(n):
            self._line(f"la{sx}{j}", [(x, z - j * 0.026), (x + sx * 0.026, z + 0.012 - j * 0.026), (x + sx * 0.050, z + 0.030 - j * 0.032)], 0.0095, out=0.010)

    def _cheeks(self, x, z, w=0.088, h=0.054, puff=0.0):
        for sx in (-1, 1):
            if puff:
                o = ellipsoid(f"{self.name}_pf{sx}", (puff, puff * 0.72, puff * 0.86), SKIN[self.kind](), self.body)
                self._on_skin(o, sx * x, z, -puff * 0.30)
            self._blob(f"bl{sx}", sx * x, z, w, h, P("blush"), puff * 0.40 - 0.003, 0.012)

    def _face(self):
        H, R, t = self.H, self.R, self.tori
        z, g = H * 0.40, R * 0.46
        if self.face == "A":            # 멍: nobody home
            self._dot(-1, -g * 1.10, z, 0.036, 0.042); self._dot(1, g * 1.10, z, 0.036, 0.042)
            self._cheeks(g * 1.28, z - 0.10, 0.098, 0.060)
            if t:
                self._line("m", [(-0.050, z - 0.030), (0, z - 0.040), (0.050, z - 0.030)], 0.0125)
                self._tongue(0.026, z - 0.040, 1.0, 0.25)
            else:
                self._lashes(-g * 1.10 - 0.030, z + 0.028, -1); self._lashes(g * 1.10 + 0.030, z + 0.028, 1)
                self._blob("o", 0, z - 0.050, 0.027, 0.032, M("ink"), 0.0)
        elif self.face == "B":          # 메롱: laughing at you
            self._cheeks(g * 1.22, z - 0.10, 0.092, 0.056)
            if t:
                self._arc(-1, -g, z, 0.066, 0.036)
                self._big(1, g, z + 0.004, 0.062, 0.074)
            else:
                self._arc(-1, -g, z, 0.064, 0.034); self._arc(1, g, z, 0.064, 0.034)
                self._lashes(-g - 0.066, z - 0.004, -1); self._lashes(g + 0.066, z - 0.004, 1)
            self._omega(z - 0.045, 0.074, 0.026)
            self._tongue(0, z - 0.058, 1.15)
        elif self.face == "C":          # 곁눈질: side-eye
            look = 1 if t else -1
            self._side(-1, -g * 0.92, z + 0.012, 0.088, look, 0.5); self._side(1, g * 0.92, z + 0.012, 0.088, look, 0.5)
            self._cheeks(g * 1.32, z - 0.125, 0.086, 0.050)
            if t:
                self._omega(z - 0.105, 0.062, 0.022)
            else:
                self._lashes(-g * 0.92 - 0.098, z + 0.036, -1); self._lashes(g * 0.92 + 0.098, z + 0.036, 1)
                self._pout(z - 0.100)
        else:                           # D 곁눈질 메롱: side-eye with the tongue out
            look = 1 if t else -1
            self._side(-1, -g * 0.95, z + 0.012, 0.086, look, 0.5); self._side(1, g * 0.95, z + 0.012, 0.086, look, 0.5)
            self._cheeks(g * 1.30, z - 0.120, 0.090, 0.054)
            if not t:
                self._lashes(-g * 0.95 - 0.096, z + 0.036, -1); self._lashes(g * 0.95 + 0.096, z + 0.036, 1)
            self._omega(z - 0.085, 0.070, 0.024)
            self._tongue(look * 0.020, z - 0.096, 1.15, look * 0.25)

    def _slipper(self, name, s):
        root = empty(name)
        if self.tori:
            ellipsoid(name + "_s", (0.098 * s, 0.125 * s, 0.062 * s), M("slip"), root, (0, -0.030 * s, 0.055 * s))
        elif name[-1] == "0":
            ellipsoid(name + "_s", (0.098 * s, 0.125 * s, 0.062 * s), P("glass"), root, (0, -0.030 * s, 0.058 * s))
        else:
            ellipsoid(name + "_s", (0.084 * s, 0.105 * s, 0.052 * s), SKIN[self.kind](), root, (0, -0.022 * s, 0.048 * s))
        return root


if __name__ == "__main__":              # duo2.py OUT PERCENT FACE
    import sys, bpy, look
    out, pct, face = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    s, cam, fl = look.reset(1440, 1080, 32, pct)
    prof = [(-14, 0)] + [(1.6 + 1.6 * math.sin(a), 1.6 - 1.6 * math.cos(a)) for a in [i * math.pi / 24 for i in range(13)]] + [(3.2, 9)]
    v = [(x, y, zz) for y, zz in prof for x in (-14, 14)]
    col = dict(A=(0.98, 0.72, 0.50), B=(0.56, 0.82, 0.86), C=(0.98, 0.80, 0.42), D=(0.70, 0.86, 0.60))[face]
    C.mesh_obj("bg", v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)], mat("bg", col, 0.9))
    a, b = Lead2("tori2", face), Lead2("rella2", face)
    a.pose(x=-0.66, yaw=0.06, lean=-0.05, hands=((-1.5, -0.5, 0.15), (1.5, -0.2, 0.15)))
    b.pose(x=0.66, yaw=-0.06, lean=0.05, hands=((-1.5, -0.3, 0.2), (1.4, -0.4, 0.95)))
    look.aim(cam, fl, (0, -9.0, 1.6), (0, 0, 0.55), 108, 150)
    s.render.filepath = out; bpy.ops.render.render(write_still=True)
