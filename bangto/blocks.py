"""Block-game look: our own cube world (all textures generated here) and square versions of the leads.
blocks.py OUT.png round|square [FRAME]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import bpy
import retro
from retro import T, KINDS, uv_mesh, to_image, material, empty, tube, set_tube
pi, sin, cos = math.pi, math.sin, math.cos
U = 0.62                                            # one block


def cubes(name, parts, m, parent=None, tile=0.5):
    """One mesh from many boxes [(lo, hi)], origin where the character's origin is, so the face lands right."""
    V, F, UV = [], [], []
    for lo, hi in parts:
        b = len(V); V += [(x, y, z) for z in (lo[2], hi[2]) for y in (lo[1], hi[1]) for x in (lo[0], hi[0])]
        w, d, h = (hi[i] - lo[i] for i in range(3))
        for f, (p, q) in zip(((0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6), (4, 5, 7, 6), (2, 3, 1, 0)), ((w, h), (d, h), (w, h), (d, h), (w, d), (w, d))):
            F.append(tuple(b + i for i in f)); UV.append(((0, 0), (p / tile, 0), (p / tile, q / tile), (0, q / tile)))
    return uv_mesh(name, V, F, UV, m, parent, False)


def pix(name, cols, seed, n=16, **kw):
    """n x n texels picked from a small palette: chunky, readable, cheap."""
    m = bpy.data.materials.get("m_" + name)
    if m: return m
    rng = np.random.default_rng(seed); c = np.array(cols, float)
    a = c[rng.choice(len(c), (n, n), p=np.array([.46, .30, .16, .08][:len(c)]) / sum([.46, .30, .16, .08][:len(c)]))]
    return material("m_" + name, to_image(name, a.astype(np.uint8)), **kw)


class BlockToy(retro.Toy):
    def __init__(self, who, name=None):
        k = KINDS[who]; self.kind, self.dim, self.fat = who, 0.0, 1.0
        self.R, self.H = k["R"], k["H"]; n = self.name = name or who
        R, H = self.R * 0.90, self.H
        self.root = empty(n); self.body = empty(n + "_body", self.root)
        pal = dict(tori=[(226, 52, 38), (238, 70, 50), (208, 40, 32), (248, 104, 78)], rella=[(244, 112, 100), (250, 132, 118), (232, 94, 86), (255, 164, 148)])[who]
        plain = pix("sq_" + who, pal, 3, rough=0.5, spec=0.3)
        self.skin = material(n + "_skin", plain.node_tree.nodes["Image Texture"].image, 0.5, 0.3, face=(self.R, self.H))
        c = 0.10
        self.mesh = cubes(n + "_mesh", [((-R, -R, c), (R, R, H - c)), ((-R + c, -R + c, 0), (R - c, R - c, c)), ((-R + c, -R + c, H - c), (R - c, R - c, H))], self.skin, self.body, 0.8)
        self.crown = empty(n + "_crown", self.body); self.crown.location = (0, 0, H)
        leaf = pix("sq_leaf", [(84, 168, 58), (104, 190, 70), (66, 142, 48)], 4, rough=0.7)
        a, b, t = 0.10, 0.34, 0.07
        cubes(n + "_cal", [((-a, -a, 0), (a, a, t)), ((a, -a, 0), (b, a, t)), ((-b, -a, 0), (-a, a, t)), ((-a, a, 0), (a, b, t)), ((-a, -b, 0), (a, -a, t)),
                           ((-.05, -.05, t), (.05, .05, t + .13)), ((-.05, -.05, t + .13), (.15, .05, t + .22))], leaf, self.crown)
        g = 0.075
        self.arms = [tube(f"{n}_arm{i}", 0.07, plain, 3) for i in (0, 1)]; self.legs = [tube(f"{n}_leg{i}", 0.07, plain, 3) for i in (0, 1)]
        for t_ in self.arms + self.legs: t_.data.bevel_resolution = 0
        self.hands = [cubes(f"{n}_hand{i}", [((-g,) * 3, (g,) * 3)], plain) for i in (0, 1)]
        self.feet = [cubes(f"{n}_foot{i}", [((-.085, -.13, 0), (.085, .07, .10))], plain) for i in (0, 1)]
        self.expr("smug")

    def r_at(self, z): return self.R * 0.90


class World:
    def __init__(self):
        grass = pix("grass", [(108, 184, 78), (124, 200, 88), (92, 164, 68), (146, 214, 104)], 11, rough=0.9)
        dirt = pix("dirt", [(150, 106, 74), (134, 92, 64), (168, 122, 86), (116, 80, 58)], 12, rough=0.9)
        wood = pix("wood", [(124, 88, 56), (108, 76, 48), (140, 102, 66)], 13, rough=0.9)
        fol = pix("fol", [(70, 146, 62), (86, 166, 72), (56, 124, 54), (104, 184, 84)], 14, rough=0.9)
        fun = [pix("pink", [(250, 170, 196), (255, 190, 212), (238, 150, 180)], 15), pix("yel", [(255, 214, 92), (255, 226, 124), (244, 196, 70)], 16), pix("sky2", [(130, 196, 244), (152, 210, 250), (112, 180, 232)], 17)]
        me = cubes("blk", [((-U / 2, -U / 2, -0.17), (U / 2, U / 2, 0))], grass, tile=U); md = cubes("blkd", [((-U / 2, -U / 2, -U), (U / 2, U / 2, -0.17))], dirt, tile=U)
        cols = [cubes(f"blkc{i}", [((-U / 2, -U / 2, -U), (U / 2, U / 2, 0))], m, tile=U) for i, m in enumerate(fun)]
        for o in [me, md] + cols: o.location = (0, 0, -90)
        self.tiles = []

        def put(src, loc, par=None):
            o = bpy.data.objects.new(src.name + "i", src.data); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = par; return o
        for j in range(-9, 24):
            for i in range(-9 - max(0, j) // 3, 10 + max(0, j) // 3):
                h = 0 if j < 3 else int(max(0, round((j - 3) * 0.24 + 1.4 * sin(i * 0.7) + 0.8 * sin(j * 0.9 + i * 0.3))))
                q = empty(f"tile{i}_{j}"); q.location = (i * U, j * U, h * U)
                floor = j < 3 and abs(i) <= 3 and -3 <= j                # the dance floor: coloured blocks
                if floor: put(cols[(i * 2 + j * 5) % 3], (0, 0, 0), q)
                else:
                    put(me, (0, 0, 0), q); put(md, (0, 0, 0), q)
                    for k in range(1, min(h, 3) + 1): put(md, (0, 0, -(k - 1) * U - U + 0.17), q)
                self.tiles.append((q, i, j, h * U, floor))
        self.trees = []
        for x, y, z in ((-2.75, 3.4, 1.2), (2.9, 4.0, 0.62), (0.4, 8.0, 2.4)):
            q = empty("tree"); q.location = (x, y, z - 0.4); u = 0.5
            cubes("trunk", [((-.2, -.2, 0), (.2, .2, 1.5))], wood, q)
            cubes("folg", [((-1, -1, 1.3), (1, 1, 2.1)), ((-.6, -.6, 2.1), (.6, .6, 2.7))], fol, q, U)
            self.trees.append(q)
        white = material("m_cloud", to_image("cloud", np.full((4, 4, 3), 250, np.uint8)), emit=True, haze=0.2)
        self.clouds = [cubes("cl", [((-1.6, 0, 0), (1.6, 1, .5)), ((-.8, 0, .5), (.9, 1, .9))], white) for _ in range(3)]
        for c, l in zip(self.clouds, ((-3.4, 17, 7.6), (3.0, 19, 9.3), (0.2, 22, 12))): c.location = l
        sun = cubes("sq_sun", [((-.8, 0, -.8), (.8, .1, .8))], material("m_sun", to_image("sunq", np.full((4, 4, 3), (255, 236, 150), np.uint8)), emit=True, haze=0)); sun.location = (4.6, 24, 12.2)

    def dance(self, f):
        k = f % 6; s = 1 if (f // 6) % 2 else -1
        for q, i, j, h, floor in self.tiles:                      # the ground itself does the wave
            d = math.hypot(i, j)
            q.location.z = h + ((0.07 if (i + j) % 2 == (f // 6) % 2 else 0) * [0, .5, 1, 1, .6, .1][k] if floor else 0.20 * max(0, sin(f * 2 * pi / 12 - d * 0.75)) * min(1, max(0, d - 3) / 3))
        for n, q in enumerate(self.trees):
            q.rotation_euler = (0, 0.16 * s * (-1) ** n, 0); q.scale = (1, 1, [0.82, .94, 1.08, 1.12, 1.04, .92][k])
        for n, c in enumerate(self.clouds): c.location.x += 0.12 * s * (-1) ** n


if __name__ == "__main__":
    from ep01 import move_point, move_jump
    out, mode = sys.argv[1:3]; f = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    s, cam = retro.setup(samples=24)
    W = World(); W.dance(f)
    K = BlockToy if mode == "square" else retro.Toy
    for j, n in enumerate(("tori", "rella")):
        c = K(n); c.expr("smug" if f < 20 else "laugh"); p = (move_point if f < 20 else move_jump)(f, (1, -1)[j])
        c.pose(x=(-0.62, 0.62)[j], y=-0.3, crown=f * 1.3 * (1, -1)[j], crown_lift=0.04, **p)
    retro.aim(cam, (0, -9.2, 2.3), (0, 0, 1.25), 62)
    s.render.filepath = out; bpy.ops.render.render(write_still=True)
