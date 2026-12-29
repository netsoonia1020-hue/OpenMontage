"""방·울·토 + 마토: the reusable cast. Every episode imports this file, so the
faces, proportions and materials never drift between episodes.

Units: metres-ish. A character stands on z=0 and faces -Y (towards camera).
Nothing is keyframed; an episode calls Character.pose(...) once per frame.
"""
import math
import bpy
from mathutils import Vector, Matrix, Euler


# ---------- materials ----------
def mat(name, color, rough=0.5, coat=0.0, sss=0.0, metal=0.0, emit=0.0, noise=0.0, color2=None, scale=8.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    c = (*color, 1.0)
    b.inputs["Base Color"].default_value = c
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.06
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.12, 0.03, 0.02)
        b.inputs["Subsurface Scale"].default_value = 0.35
    if emit:
        b.inputs["Emission Color"].default_value = c
        b.inputs["Emission Strength"].default_value = emit
    if color2:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = scale
        r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position = 0.42
        r.color_ramp.elements[1].position = 0.62
        r.color_ramp.elements[0].color = c
        r.color_ramp.elements[1].color = (*color2, 1.0)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs["Fac"], r.inputs["Fac"])
        nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    return m


# ---------- geometry helpers ----------
def mesh_obj(name, verts, faces, material, parent=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(material)
    if parent:
        o.parent = parent
    return o


def empty(name, parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def revolve(name, profile, material, parent=None, seg=48, lobes=0, lobe_amt=0.0):
    """profile: [(r, z)] bottom to top. lobes adds tomato-style ridges near the top."""
    v, f = [], []
    n = len(profile)
    zs = [p[1] for p in profile]
    z0, z1 = min(zs), max(zs)
    for r, z in profile:
        k = (z - z0) / (z1 - z0)
        for s in range(seg):
            a = 2 * math.pi * s / seg
            rr = r * (1 + lobe_amt * (0.35 + k) * (abs(math.cos(lobes * a / 2)) - 0.6)) if lobes else r
            v.append((rr * math.cos(a), rr * math.sin(a), z))
    for i in range(n - 1):
        for s in range(seg):
            a, b = i * seg + s, i * seg + (s + 1) % seg
            f.append((a, b, b + seg, a + seg))
    f.append(tuple(reversed(range(seg))))
    f.append(tuple((n - 1) * seg + s for s in range(seg)))
    return mesh_obj(name, v, f, material, parent)


def ellipsoid(name, r, material, parent=None, loc=(0, 0, 0), seg=32, rings=18):
    prof = [(max(1e-4, math.sin(math.pi * i / rings)), -math.cos(math.pi * i / rings)) for i in range(rings + 1)]
    o = revolve(name, prof, material, parent, seg)
    o.scale = r
    o.location = loc
    return o


def tube(name, radius, material, npts=3, parent=None):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = radius
    c.bevel_resolution = 5
    c.resolution_u = 10
    c.use_fill_caps = True
    s = c.splines.new("BEZIER")
    s.bezier_points.add(npts - 1)
    for p in s.bezier_points:
        p.handle_left_type = p.handle_right_type = "AUTO"
    o = bpy.data.objects.new(name, c)
    bpy.context.scene.collection.objects.link(o)
    c.materials.append(material)
    if parent:
        o.parent = parent
    return o


def set_tube(o, pts):
    for bp, p in zip(o.data.splines[0].bezier_points, pts):
        bp.co = p


def superellipse_profile(R, H, top=0.0, n=26, p=2.3, dimple=0.0):
    """Rounded body profile, z from 0 to H."""
    out = []
    for i in range(n + 1):
        a = -math.pi / 2 + math.pi * i / n
        c, s = max(0.0, math.cos(a)), math.sin(a)
        r = R * (c ** (2 / p)) * (1 + top * s)
        z = H / 2 + H / 2 * math.copysign(abs(s) ** (2 / p), s)
        if dimple and s > 0:
            z -= dimple * math.exp(-((r / (R * 0.42)) ** 2))
        out.append((max(r, 1e-4), z))
    return out


# ---------- shared palette: matte clay toys, nothing glossy but the eyes ----------
def M(k):
    clay = lambda n, c, **kw: mat(n, c, 0.62, sss=0.18, **kw)
    return {
        "bang": lambda: clay("c_bang", (0.90, 0.085, 0.055)),
        "ul": lambda: clay("c_ul", (0.90, 0.17, 0.16)),
        "to": lambda: clay("c_to", (0.98, 0.36, 0.055)),
        "leaf": lambda: clay("c_leaf", (0.20, 0.52, 0.12)),
        "ink": lambda: mat("ink", (0.012, 0.007, 0.007), 0.25, coat=0.6),
        "glint": lambda: mat("glint", (1, 1, 1), 0.5, emit=1.2),
        "blush": lambda: mat("blush", (1.0, 0.36, 0.33), 0.8),
        "slip": lambda: clay("c_slip", (0.20, 0.45, 0.88)),
        "scallion": lambda: clay("c_scal", (0.93, 0.93, 0.80)),
        "scal_leaf": lambda: clay("c_scal_l", (0.38, 0.68, 0.22)),
        "potato": lambda: clay("c_pot", (0.80, 0.56, 0.28)),
        "eggplant": lambda: clay("c_egg", (0.36, 0.20, 0.60)),
        "onion": lambda: clay("c_oni", (0.94, 0.70, 0.36)),
        "pigeon": lambda: clay("c_pig", (0.50, 0.55, 0.64)),
        "pig_dk": lambda: clay("c_pig_d", (0.27, 0.31, 0.40)),
        "pig_belly": lambda: clay("c_pig_b", (0.74, 0.77, 0.82)),
        "collar": lambda: mat("collar", (0.20, 0.55, 0.42), 0.4, color2=(0.52, 0.30, 0.62), scale=4),
        "beak": lambda: clay("c_beak", (0.95, 0.62, 0.22)),
        "pink": lambda: clay("c_pink", (0.95, 0.42, 0.40)),
    }[k]()


KINDS = {
    "bang": dict(R=0.54, H=0.82, lobes=6, top=0.0, p=2.15),
    "ul":   dict(R=0.43, H=0.96, lobes=0, top=-0.10, p=2.1),
    "to":   dict(R=0.38, H=0.56, lobes=6, top=0.0, p=2.15),
    "scallion": dict(R=0.27, H=0.78, lobes=0, top=-0.10, p=2.6),
    "potato":   dict(R=0.44, H=0.68, lobes=0, top=-0.08, p=2.2),
    "eggplant": dict(R=0.37, H=0.84, lobes=0, top=-0.22, p=2.1),
    "onion":    dict(R=0.46, H=0.66, lobes=0, top=-0.08, p=2.0),
}


class Character:
    LEG = 0.115      # stubby
    ARM = 0.20

    def __init__(self, kind, name=None):
        k = KINDS[kind]
        self.kind, self.R, self.H = kind, k["R"], k["H"]
        n = self.name = name or kind
        self.fat = 0.55 + 0.9 * self.R          # limb / face size factor, ~1 for bang
        self.root = empty(n)
        self.body = empty(n + "_body", self.root)
        self.dim = 0.055 if kind in ("bang", "to") else 0.0
        self.prof = superellipse_profile(self.R, self.H, k["top"], n=36, p=k["p"], dimple=self.dim)
        skin = M(kind)
        self.mesh = revolve(n + "_mesh", self.prof, skin, self.body, 72, k["lobes"], 0.045 if k["lobes"] else 0)
        self.crown = empty(n + "_crown", self.body)
        self.crown.location = (0, 0, self.H - self.dim * 0.9)
        self._crown(kind)
        self._face()
        lr = self.lr = 0.072 * self.fat
        self.arms = [tube(f"{n}_arm{i}", lr, skin, 3) for i in (0, 1)]
        self.hands = [ellipsoid(f"{n}_hand{i}", (lr * 1.08,) * 3, skin) for i in (0, 1)]
        self.legs = [tube(f"{n}_leg{i}", lr * 0.95, skin, 3) for i in (0, 1)]
        self.feet = [self._slipper(f"{n}_slip{i}", 0.95 * self.fat) for i in (0, 1)]

    def r_at(self, z):
        p = self.prof
        for (r0, z0), (r1, z1) in zip(p, p[1:]):
            if min(z0, z1) <= z <= max(z0, z1) and z1 != z0:
                return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return self.R * 0.5

    def _crown(self, kind):
        c, leaf = self.crown, M("leaf")
        if kind in ("bang", "ul", "to"):
            s = {"bang": 1.0, "ul": 0.86, "to": 0.80}[kind]
            for i in range(5):          # five chubby petals = rotor blades
                a = 2 * math.pi * i / 5
                h = empty(f"{self.name}_ph{i}", c)
                h.rotation_euler = (0, 0, a)
                o = ellipsoid(f"{self.name}_petal{i}", (0.185 * s, 0.092 * s, 0.040 * s), leaf, h, (0.165 * s, 0, 0.035 * s))
                o.rotation_euler = (0, 0.20, 0)
            st = tube(self.name + "_stem", 0.042 * s, leaf, 3, c)
            set_tube(st, [(0, 0, 0), (0.0, 0, 0.10 * s), (0.045 * s, 0, 0.175 * s)])
            ellipsoid(self.name + "_stip", (0.043 * s,) * 3, leaf, c, (0.045 * s, 0, 0.175 * s))
        elif kind == "scallion":
            g = M("scal_leaf")
            for i, (dx, h) in enumerate([(-0.15, 0.30), (0.16, 0.27), (0.0, 0.40)]):
                t = tube(f"{self.name}_lf{i}", 0.082, g, 3, c)
                set_tube(t, [(dx * 0.3, 0, -0.14), (dx * 0.7, 0, h * 0.5), (dx * 1.35, 0, h)])
                ellipsoid(f"{self.name}_lt{i}", (0.083,) * 3, g, c, (dx * 1.35, 0, h))
        elif kind == "eggplant":
            for i in range(5):
                h = empty(f"{self.name}_ph{i}", c)
                h.rotation_euler = (0, 0, 2 * math.pi * i / 5)
                o = ellipsoid(f"{self.name}_petal{i}", (0.115, 0.065, 0.035), leaf, h, (0.085, 0, 0.0))
                o.rotation_euler = (0, 0.55, 0)
            ellipsoid(self.name + "_stem", (0.045, 0.045, 0.085), leaf, c, (0, 0, 0.06))
        elif kind == "onion":
            ellipsoid(self.name + "_tip", (0.085, 0.085, 0.13), M("onion"), c, (0, 0, 0.0))
            ellipsoid(self.name + "_sprout", (0.04, 0.04, 0.10), M("scal_leaf"), c, (0, 0, 0.13))

    def _on_skin(self, o, x, z, out=0.0):
        r = self.r_at(z)
        az = math.asin(max(-1, min(1, x / r)))
        o.location = (x + out * math.sin(az), -(math.cos(az) * r + out), z)
        o.rotation_euler = (0, 0, az)

    def _face(self):
        """Low on the body, eyes far apart, tiny flat mouth right between them. Never changes."""
        ink, k = M("ink"), self.fat
        ez = self.H * {"ul": 0.44, "scallion": 0.46, "eggplant": 0.40}.get(self.kind, 0.43)
        gap = self.R * 0.43
        ew, eh = 0.043 * k, 0.058 * k
        for sx in (-1, 1):
            e = ellipsoid(f"{self.name}_eye{sx}", (ew, 0.022, eh), ink, self.body)
            self._on_skin(e, sx * gap, ez)
            g = ellipsoid(f"{self.name}_gl{sx}", (0.013 * k, 0.008, 0.015 * k), M("glint"), self.body)
            self._on_skin(g, sx * gap - 0.012 * k, ez + 0.024 * k, 0.020)
            b = ellipsoid(f"{self.name}_bl{sx}", (0.062 * k, 0.010, 0.036 * k), M("blush"), self.body)
            self._on_skin(b, sx * gap * 1.42, ez - 0.088 * k, -0.002)
        mz, w = ez - 0.030 * k, 0.034 * k
        m = tube(self.name + "_mouth", 0.0105 * k, ink, 3, self.body)
        r = self.r_at(mz)
        set_tube(m, [(sx * w, -math.sqrt(r * r - (sx * w) ** 2) - 0.004, mz) for sx in (-1, 0, 1)])

    def _slipper(self, name, s):
        root = empty(name)
        ellipsoid(name + "_s", (0.102 * s, 0.140 * s, 0.062 * s), M("slip"), root, (0, -0.035 * s, 0.055 * s))
        return root

    def pose(self, x=0, y=0, z=0, yaw=0, hop=0, squash=1.0, lean=0, pitch=0, twist=0, sway=0,
             crown=0, crown_lift=0, hands=((-1.6, -0.1, 0.20), (1.6, -0.1, 0.20)), elbow=0.0,
             feet=((0, 0, 0, 0), (0, 0, 0, 0)), stance=0.42, scale=1.0):
        """hands: where each hand *wants* to be, (x/R, y/R, z/H) in the body's frame. Arms are
        stubs, so they only point that way. feet: (dx, dy, lift, toe-out). squash<1 is flatter."""
        self.root.location = (x, y, z)
        self.root.rotation_euler = (0, 0, yaw)
        self.root.scale = (scale,) * 3
        wide = 1 / math.sqrt(max(squash, 0.2))
        self.body.location = (sway, 0, self.LEG + hop)
        self.body.rotation_euler = Euler((pitch, lean, twist))
        self.body.scale = (wide, wide, squash)
        if crown is not None:  # None: the episode has keyframed the spin (for motion blur)
            self.crown.rotation_euler = (0, 0, crown)
        self.crown.location.z = self.H - self.dim * 0.9 + crown_lift
        R0 = Matrix.LocRotScale((x, y, z), Euler((0, 0, yaw)), (scale,) * 3)
        B0 = R0 @ Matrix.LocRotScale(self.body.location, self.body.rotation_euler, self.body.scale)
        for i, sx in enumerate((-1, 1)):
            sh_z = self.H * 0.36
            sl = Vector((sx * self.r_at(sh_z) * 0.93, -0.03, sh_z))
            hx, hy, hz = hands[i]
            want = Vector((hx * self.R, hy * self.R, hz * self.H)) - sl
            want = want.normalized() * self.ARM * self.fat
            sh, hd = B0 @ sl, B0 @ (sl + want)
            set_tube(self.arms[i], [sh, (sh + hd) / 2, hd])
            self.hands[i].location = hd
            dx, dy, lift, toe = feet[i]
            hip = B0 @ Vector((sx * self.R * stance, 0, self.H * 0.07))
            ft = R0 @ Vector((sx * self.R * stance + dx, dy, lift + hop * 0.95))
            top = ft + Vector((0, 0, 0.06 * scale))
            set_tube(self.legs[i], [hip, (hip + top) / 2, top])
            self.feet[i].location = ft
            self.feet[i].rotation_euler = (0.5 * min(1, lift * 4), 0, yaw + sx * (0.30 + toe))
            self.feet[i].scale = (scale,) * 3


class Pigeon:
    """마토. A round pigeon. Watches everyone, moves nothing but the neck."""

    def __init__(self, name="mato"):
        self.root = empty(name)
        g = M("pigeon")
        self.tum = ellipsoid(name + "_b", (0.37, 0.39, 0.33), g, self.root, (0, 0.04, 0.42), 48, 28)
        ellipsoid(name + "_belly", (0.27, 0.30, 0.25), M("pig_belly"), self.root, (0, -0.075, 0.36), 40, 24)
        t = ellipsoid(name + "_t", (0.13, 0.20, 0.05), M("pig_dk"), self.root, (0, 0.42, 0.40))
        t.rotation_euler = (0.35, 0, 0)
        for sx in (-1, 1):
            w = ellipsoid(f"{name}_w{sx}", (0.055, 0.20, 0.145), M("pig_dk"), self.root, (sx * 0.35, 0.05, 0.44))
            w.rotation_euler = (-0.3, sx * -0.12, 0)
            ellipsoid(f"{name}_f{sx}", (0.075, 0.105, 0.035), M("pink"), self.root, (sx * 0.14, -0.07, 0.035))
            leg = tube(f"{name}_leg{sx}", 0.032, M("pink"), 3, self.root)
            set_tube(leg, [(sx * 0.13, -0.02, 0.03), (sx * 0.13, -0.01, 0.09), (sx * 0.12, 0, 0.18)])
        self.collar = ellipsoid(name + "_col", (0.265, 0.265, 0.15), M("collar"), self.root)
        self.head = empty(name + "_head", self.root)
        ellipsoid(name + "_h", (0.27, 0.26, 0.245), g, self.head, seg=48, rings=28)
        bk = ellipsoid(name + "_beak", (0.050, 0.075, 0.036), M("beak"), self.head, (0, -0.268, -0.035))
        for sx in (-1, 1):
            az = 0.52 * sx
            pos = lambda out, a, z: (math.sin(a) * (0.262 + out), -math.cos(a) * (0.252 + out), z)
            for nm, sc, m, out, a, z in (("e", (0.040, 0.022, 0.054), "ink", -0.004, az, 0.02),
                                         ("g", (0.012, 0.008, 0.014), "glint", 0.016, az - 0.045, 0.043),
                                         ("c", (0.055, 0.010, 0.032), "blush", -0.012, az * 1.45, -0.062)):
                o = ellipsoid(f"{name}_{nm}{sx}", sc, M(m), self.head, pos(out, a, z))
                o.rotation_euler = (0, 0, a)
        self.pose()

    def pose(self, x=0, y=0, z=0, yaw=0, bob=0.0, tilt=0.0, turn=0.0, scale=1.0):
        """bob 0 = neck back, 1 = neck thrust forward."""
        self.root.location = (x, y, z)
        self.root.rotation_euler = (0, 0, yaw)
        self.root.scale = (scale,) * 3
        self.collar.location = (0, -0.06 - 0.07 * bob, 0.655 - 0.02 * bob)
        self.collar.rotation_euler = (0.15 + 0.2 * bob, 0, 0)
        self.head.location = (0, -0.09 - 0.17 * bob, 0.83 - 0.05 * bob)
        self.head.rotation_euler = (0.10 * bob, tilt, turn)
