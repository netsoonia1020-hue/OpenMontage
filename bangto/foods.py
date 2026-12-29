"""The gym regulars: a diet plan. Sweet potato, boiled egg, broccoli, and the trainer, a yellow pepper who is all shoulders."""
import math
import numpy as np
import bpy
import retro, outfit, smile
from retro import KINDS, Toy, lathe, ball, tube, set_tube, material, to_image, fbm, ramp, speck, empty
from outfit import cloth, garment, trim, radius, ribbon, sleeves
sin, cos, pi = math.sin, math.cos, math.pi
KINDS.update({"yam": dict(R=0.32, H=0.96, lobes=0, top=-0.14, p=2.1), "boil": dict(R=0.41, H=0.82, lobes=0, top=-0.20, p=2.05), "broc": dict(R=0.25, H=0.74, lobes=0, top=-0.06, p=3.0),
              "chick": dict(R=0.37, H=0.70, lobes=0, top=-0.30, p=2.2), "nut": dict(R=0.24, H=0.56, lobes=0, top=-0.26, p=2.0),
              "pep": dict(R=0.56, H=0.98, lobes=0, top=0.24, p=2.9)})


def skin(name, lo, hi, seed, grid=(4, 14), specks=None):
    if bpy.data.materials.get("m_" + name): return
    a = ramp(fbm(128, 256, grid, 5, seed), (0, lo), (1, hi))
    if specks: a = a * (1 - speck(128, 256, specks[0], specks[1], seed + 1)) + np.array(specks[2], float) * speck(128, 256, specks[0], specks[1], seed + 1)
    material("m_" + name, to_image(name, np.clip(a, 0, 255).astype(np.uint8)), 0.34, 0.55)


class Food(Toy):
    def __init__(self, who, name=None):
        skin("yam", (150, 44, 92), (196, 78, 120), 71, (10, 6), (70, 1.6, (112, 34, 74))); skin("boil", (246, 240, 230), (255, 254, 248), 72); skin("broc", (168, 206, 112), (200, 228, 142), 73, (3, 18)); skin("pep", (250, 180, 22), (255, 212, 52), 74, (3, 8))
        skin("nut", (150, 88, 44), (196, 128, 70), 76, (3, 22)); skin("chick", (250, 214, 170), (255, 236, 204), 75)
        super().__init__(who, name)
        if who == "chick":                                                   # grill marks, worn like stripes
            m = cloth("grill", (150, 84, 44))
            for i, z in enumerate((.50, .57, .64)): r = radius(self, z); lathe(f"{self.name}_g{i}", [(r + .002, -.012), (r + .008, 0), (r + .002, .012)], m, empty(f"{self.name}_gq{i}", self.body), 28); bpy.data.objects[f"{self.name}_gq{i}"].location = (0, 0, z); bpy.data.objects[f"{self.name}_gq{i}"].rotation_euler = (0, .16, 0)
        if who == "pep":                                                     # three soft ribs: lathe again with a wobble
            self.mesh.hide_render = True
            self.mesh = lathe(self.name + "_rib", self.prof, self.skin, self.body, 60, wob=lambda a, u: 1 + .035 * cos(5 * (a + pi / 2)) * sin(pi * min(1, u * 1.1)) ** .6)

    def _hat(self):
        c, n = self.crown, self.name
        if self.kind == "yam":
            m = retro.T("yam")
            for i, (x, y, h) in enumerate(((0, 0, .15), (.05, .02, .10), (-.05, 0, .08))): t = tube(f"{n}_rt{i}", .017, m, 3, c); t.data.bevel_resolution = 1; set_tube(t, [(x * .4, y, -.03), (x, y, h * .5), (x * 2.0, y, h)])
        elif self.kind == "boil":                                            # still wearing a bit of shell
            sh = cloth(n + "_shell", (236, 190, 150)); H, R = self.H, self.R; p = [(r + .022, z - H + .006) for r, z in self.prof if z > H * .80]; A = 26
            v, f, uv = [], [], []
            for i, (r, z) in enumerate(p):
                for s in range(A): a = 2 * pi * s / A; v.append((r * cos(a), r * sin(a), z - (.050 * (s % 2) + .02 * sin(3 * a) if i == 0 else 0)))
            for i in range(len(p) - 1):
                for s in range(A): f.append((i * A + s, i * A + (s + 1) % A, (i + 1) * A + (s + 1) % A, (i + 1) * A + s)); uv.append(((0, 0), (.2, 0), (.2, .2), (0, .2)))
            retro.uv_mesh(n + "_cap", v, f, uv, sh, c, False)
        elif self.kind == "broc":                                            # the hair
            m = bpy.data.materials.get("m_curl")
            if not m: a = ramp(fbm(128, 128, (16, 16), 4, 81), (0, (34, 120, 50)), (1, (104, 190, 82))); m = material("m_curl", to_image("curl", a.astype(np.uint8)), .8, .2)
            P = [(0, 0, .10, .27)] + [(.24 * cos(a), .22 * sin(a), .02 + .05 * (i % 2), .185) for i, a in enumerate(np.linspace(0, 2 * pi, 7)[:-1])] + [(.13 * cos(a), .13 * sin(a), .23, .165) for a in np.linspace(.5, .5 + 2 * pi, 5)[:-1]]
            for i, (x, y, z, r) in enumerate(P): ball(f"{n}_cu{i}", (r, r, r * .92), m, c, (x, y, z), 12, 8)
        elif self.kind in ("chick", "nut"):                                  # a sprig of something, for the photo
            g = retro.T("leaf", rough=.6); k = 1 if self.kind == "chick" else .7
            for i in range(3): a = 2 * pi * i / 3 + .5; ball(f"{n}_sp{i}", (.085 * k, .045 * k, .020), g, c, (.06 * k * cos(a), .06 * k * sin(a), .02), 10, 6).rotation_euler = (0, -.5, a)
        elif self.kind == "pep":
            g = retro.T("leaf", rough=.6)
            for i in range(5): a = 2 * pi * i / 5; ball(f"{n}_cx{i}", (.115, .075, .030), g, c, (.10 * cos(a), .10 * sin(a), -.005), 10, 6).rotation_euler = (0, .12, a)
            t = tube(n + "_stem", .058, g, 3, c); t.data.bevel_resolution = 1; set_tube(t, [(0, 0, -.02), (.01, 0, .10), (.07, 0, .19)])


class Trainer(Food):
    """파프리카 트레이너. Counts for a living and has never once reached the last number."""
    ARM = 0.40

    def __init__(self, name="pep"):
        KINDS["pep"]["up"] = .10
        super().__init__("pep", name); n = self.name
        k = cloth(n + "_tank", (255, 250, 242)); w = cloth(n + "_wh", (255, 252, 246)); red = cloth(n + "_red", (240, 50, 60)); sil = cloth(n + "_sil", (214, 222, 232)); skin_ = retro.T("pep")
        trim(self, garment(self, k, [(0, .250), (.35, .262), (.75, .42), (1.0, .60), (1.35, .30), (pi - .7, .34), (pi, .52)], "tank", .020), red, "tankt", .013)
        for i, o in enumerate(self.arms): o.data.bevel_depth = .088
        self.bic = [ball(f"{n}_bic{i}", (.13, .13, .13), skin_) for i in (0, 1)]; self.wrist = [ball(f"{n}_wr{i}", (.098, .098, .05), red) for i in (0, 1)]
        for h in self.hands: h.scale = (.092,) * 3
        self.pec = []
        for s in (-1, 1):                                                     # they have a life of their own
            q = empty(f"{n}_pq{s}", self.body); r = radius(self, .175) - .005; a = s * .33; q.location = (r * sin(a), -r * cos(a), .165); q.rotation_euler = (0, 0, a); ball(f"{n}_pec{s}", (.135, .060, .085), k, q, (0, 0, 0), 14, 10); smile.put(f"pec{s}", 0, -.066, .004, .19, q); self.pec.append(q)
        z = .80; r = radius(self, z) + .018; hb = empty(n + "_hb", self.body); hb.location = (0, 0, z); lathe(n + "_hbm", [(radius(self, z - .05) + .020, -.05), (r + .008, 0), (radius(self, z + .05) + .018, .05)], red, hb, 40); self.band = hb
        cord = tube(n + "_cord", .013, cloth(n + "_crd", (60, 110, 240)), 9, self.body); cord.data.bevel_resolution = 1; P = []
        for u in np.linspace(-1, 1, 9): a = u * .62; zz = .20 + .20 * abs(u) ** 1.2; q = radius(self, zz) + .058 + .02 * (1 - abs(u)); P.append((q * sin(a), -q * cos(a), zz))
        set_tube(cord, P); q = self.whistle = empty(n + "_whi", self.body); q.location = (0, -radius(self, .19) - .115, .185); ball(n + "_wb", (.040, .030, .040), sil, q, (0, 0, -.01), 10, 8); retro.box(n + "_wm", (.030, .030, .030), (.045, 0, .012), sil, 1, q)
        self.flex = [0.0, 0.0]; self.expr("smug")

    def pose(self, flex=(0, 0), pecs=(0, 0), arm=.40, **k):
        self.ARM = arm; super().pose(**k); s = k.get("scale", 1.0); v = bpy.context.view_layer
        for i in (0, 1):
            p = [q.co.copy() for q in self.arms[i].data.splines[0].bezier_points]; d = (p[2] - p[0]).normalized(); b = 1 + .30 * flex[i]
            self.bic[i].location = p[0] + (p[2] - p[0]) * .40; self.bic[i].rotation_euler = d.to_track_quat("Z", "Y").to_euler(); self.bic[i].scale = tuple(s * q * b for q in (.150, .150, .165))
            self.wrist[i].location = p[0] + (p[2] - p[0]) * .86; self.wrist[i].rotation_euler = d.to_track_quat("Z", "Y").to_euler(); self.wrist[i].scale = (.104 * s, .104 * s, .040 * s); self.hands[i].scale = (.098 * s,) * 3
            q = self.pec[i]; q.scale = (1 + .10 * pecs[i], 1 + .8 * pecs[i], 1 + .25 * pecs[i]); q.location.z = .165 + .045 * pecs[i]


# ---- gym clothes for the two of them ----
def gymwear(c):
    """Him: the grey rental kit, still with his office tie on. Her: a tennis dress. The roller stays."""
    n = c.name; KINDS[c.kind]["up"] = .050
    for i in [q for q in bpy.data.images if q.name.startswith(f"face_{c.kind}_")]: i.name = "old_" + i.name
    c.expr("smug"); w = cloth(n + "_w", (255, 253, 248))
    if c.kind == "rella":
        outfit.roller(c); outfit.onepiece(c, stripes(n + "_ten", (255, 255, 252), (150, 120, 250)), cloth(n + "_co", (150, 120, 250)), cloth(n + "_ac", (255, 210, 60)), w)
    else:
        m = cloth(n + "_tee", (150, 196, 255)); edge = garment(c, m, outfit.CLOSED, "tee", .026); trim(c, edge, cloth(n + "_tr", (255, 255, 255)), "teet", .015); sleeves(c, m, cloth(n + "_snk", (250, 250, 255)))
        y = lambda z: -radius(c, z) - .036; ribbon(n + "_ntie", [(0, y(z), z) for z in (.192, .168, .158, .102, .045, .020)], (.036, .030, .020, .038, .046, .004), cloth(n + "_tie2", (236, 52, 60), (255, 214, 80), 16, 4), c.body, thick=.012)


def stripes(name, a_, b_):
    a = np.zeros((64, 64, 3)); a[:] = a_; yy, xx = np.mgrid[0:64, 0:64]; a[xx % 32 < 7] = b_; return material("m_" + name, to_image(name, a.astype("uint8")), .8, .1)
