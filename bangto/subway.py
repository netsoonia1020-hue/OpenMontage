"""Set: a pastel toy subway car. Interior shots look towards +Y at the doors,
exterior shots look towards -Y from the platform."""
import math, os
import bpy
from mathutils import Vector
import characters as C

FONT = os.environ.get("BANGTO_FONT", "")


def box(name, a, b, m, parent=None):
    (x0, y0, z0), (x1, y1, z1) = a, b
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return C.mesh_obj(name, v, f, m, parent, smooth=False)


def glass():
    m = bpy.data.materials.get("glass")
    if m:
        return m
    m = bpy.data.materials.new("glass")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    t = nt.nodes.new("ShaderNodeBsdfTransparent")
    t.inputs[0].default_value = (0.86, 0.92, 0.90, 1)
    g = nt.nodes.new("ShaderNodeBsdfGlossy")
    g.inputs["Roughness"].default_value = 0.03
    mix.inputs[0].default_value = 0.07
    nt.links.new(t.outputs[0], mix.inputs[1])
    nt.links.new(g.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], o.inputs[0])
    return m


def text(name, body, size, loc, rot, m):
    c = bpy.data.curves.new(name, "FONT")
    c.body, c.size, c.align_x, c.align_y = body, size, "CENTER", "CENTER"
    if FONT:
        c.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new(name, c)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler = loc, rot
    c.materials.append(m)
    return o


class Subway:
    DW, DH, Y = 1.05, 2.55, 1.60   # door half-width, height, wall plane

    SCALE, X0 = 0.8, 3.2           # X0: world x of the bench section used for interior shots

    def __init__(self):
        before = set(bpy.data.objects)
        W, DW, DH, Y = 6.5, self.DW, self.DH, self.Y
        wall = C.mat("car_wall", (0.62, 0.86, 0.78), 0.7)
        steel = C.mat("steel", (0.80, 0.85, 0.88), 0.5)
        floor = C.mat("car_floor", (0.93, 0.76, 0.55), 0.7)
        seat = C.mat("seat", (0.36, 0.60, 0.90), 0.85)
        black = C.mat("tunnel", (0.055, 0.05, 0.16), 0.9)
        white = C.mat("paper", (1.0, 0.95, 0.86), 0.7)
        ink, redink = C.mat("print", (0.02, 0.02, 0.02), 0.6), C.mat("print_red", (0.70, 0.02, 0.02), 0.6)
        box("floor", (-W, -12.0, -0.1), (W, Y + 0.15, 0), floor)
        ceil = box("ceil", (-W, -12.0, 3.3), (W, Y + 0.15, 3.4), wall)
        for sx in (-1, 1):
            a, b = sorted((sx * DW, sx * W))
            box("lower", (a, Y, 0), (b, Y + 0.15, 1.15), wall)
            box("upper", (a, Y, 2.35), (b, Y + 0.15, 3.3), wall)
            box("post", (sorted((sx * DW, sx * (DW + 0.42)))[0], Y, 1.1), (sorted((sx * DW, sx * (DW + 0.42)))[1], Y + 0.15, 2.4), wall)
            box("win", (a, Y + 0.06, 1.15), (b, Y + 0.08, 2.35), glass())
            s0, s1 = sorted((sx * (DW + 0.45), sx * W))
            box("seat", (s0, Y - 0.75, 0.40), (s1, Y - 0.02, 0.56), seat)
            box("back", (s0, Y - 0.16, 0.56), (s1, Y - 0.02, 1.10), seat)
            box("seatbase", (s0, Y - 0.55, 0), (s1, Y - 0.02, 0.40), steel)
            pole = C.tube("pole", 0.032, steel)
            px = sx * (DW + 0.38)
            C.set_tube(pole, [(px, Y - 0.72, 0), (px, Y - 0.72, 1.6), (px, Y - 0.72, 3.3)])
        for ax in (3.36, 4.64):
            box("ad", (ax - 0.60, Y - 0.03, 2.45), (ax + 0.60, Y - 0.005, 3.1), white)
        self.ads = [
            text("ad1", "급구\n춤출 토마토", 0.235, (3.36, Y - 0.04, 2.77), (math.pi / 2, 0, 0), redink),
            text("ad2", "꼭지 도는 날\n춤추는 날", 0.215, (4.64, Y - 0.04, 2.77), (math.pi / 2, 0, 0), ink)]
        box("lintel", (-DW, Y, DH), (DW, Y + 0.15, 3.3), wall)
        text("exit", "내리는 문", 0.20, (0, Y - 0.012, 2.93), (math.pi / 2, 0, 0), ink)
        # sliding doors
        self.doors = []
        for sx in (-1, 1):
            d = C.empty(f"door{sx}")
            a, b = sorted((0.0, sx * DW))
            y0, y1 = Y + 0.04, Y + 0.10
            box("d_bot", (a, y0, 0), (b, y1, 0.36), steel, d)
            box("d_top", (a, y0, 2.25), (b, y1, DH), steel, d)
            box("d_l", (a, y0, 0.36), (a + 0.09, y1, 2.25), steel, d)
            box("d_r", (b - 0.09, y0, 0.36), (b, y1, 2.25), steel, d)
            box("d_g", (a + 0.09, y0 + 0.02, 0.36), (b - 0.09, y0 + 0.03, 2.25), glass(), d)
            self.doors.append((sx, d))
        # lights
        self.lights = []
        for i, y in enumerate((-0.4, -2.2)):
            m = C.mat(f"tube{i}", (1.0, 0.96, 0.88), 0.5, emit=1.0)
            box("tube", (-W, y - 0.14, 3.27), (W, y + 0.14, 3.29), m)
            self.lights.append(m)
        # rail with straps
        rail = C.tube("rail", 0.026, steel)
        C.set_tube(rail, [(-W, 0.35, 2.72), (0, 0.35, 2.72), (W, 0.35, 2.72)])
        self.straps = []
        sm, rm = C.mat("strap", (0.95, 0.93, 0.88), 0.6), C.mat("ring", (1.0, 0.62, 0.25), 0.6)
        for i in range(-3, 13):
            e = C.empty(f"strap{i}")
            e.location = (i * 0.46 + 0.23, 0.35, 2.72)
            box("belt", (-0.022, -0.008, -0.30), (0.022, 0.008, 0), sm, e)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.088, minor_radius=0.016, major_segments=28, minor_segments=8)
            r = bpy.context.object
            r.data.materials.append(rm)
            r.parent = e
            r.location, r.rotation_euler = (0, 0, -0.385), (math.pi / 2, 0, 0)
            self.straps.append(e)
        # interior-only: tunnel with passing lamps. exterior-only: platform + far wall of the car
        self.interior, self.exterior = [], []
        self.interior.append(box("tun", (-14, 3.4, -1), (18, 3.5, 5), black))
        lamp = C.mat("lamp", (1.0, 0.72, 0.30), 0.5, emit=1.6)
        self.lamps = [box("lamp", (-0.55, 3.3, 1.55), (0.55, 3.35, 1.72), lamp) for _ in range(4)]
        self.interior += self.lamps
        plat = C.mat("platform", (0.90, 0.80, 0.70), 0.8)
        yel = C.mat("tactile", (1.0, 0.72, 0.10), 0.7)
        self.exterior.append(box("plat", (-9, Y + 0.30, -0.1), (9, 12, -0.02), plat))
        self.exterior.append(box("tact", (-9, Y + 0.75, -0.02), (9, Y + 1.15, 0.0), yel))
        self.exterior.append(box("far", (-W, -4.1, 0), (W, -4.0, 3.3), wall))
        band = C.mat("band", (0.98, 0.45, 0.35), 0.7)
        for sx in (-1, 1):
            a, b = sorted((sx * DW, sx * W))
            self.exterior.append(box("band", (a, Y + 0.15, 0.72), (b, Y + 0.165, 0.98), band))
            self.exterior.append(box("skin", (a, Y + 0.15, 0), (b, Y + 0.155, 0.72), steel))
        self.exterior.append(text("num", "4-4", 0.34, (-1.62, Y + 0.17, 2.75), (math.pi / 2, 0, math.pi), ink))
        self.exterior_text = text("e2", "출입문 닫힙니다", 0.20, (0, Y + 0.16, 2.90), (math.pi / 2, 0, math.pi), redink)
        self.exterior.append(self.exterior_text)
        root = C.empty("car")
        for o in set(bpy.data.objects) - before - {root}:
            if o.parent is None:
                o.parent = root
        root.scale = (self.SCALE,) * 3

    def pose(self, opening=0.0, sway=0.0, exterior=False, t=0.0, color=None, level=1.2):
        for sx, d in self.doors:
            d.location.x = sx * opening * (self.DW - 0.03)
        for i, s in enumerate(self.straps):
            s.rotation_euler = (0.25 * sway, sway * (1 + 0.12 * math.sin(i * 2.1)), 0)
        for o in self.interior:
            o.hide_render = exterior
        for o in self.exterior:
            o.hide_render = not exterior
        for i, l in enumerate(self.lamps):
            l.location.x = ((t * 21 + i * 7) % 28) - 10
        for i, m in enumerate(self.lights):
            b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            c = color[i % len(color)] if color else (1.0, 0.96, 0.88)
            b.inputs["Emission Color"].default_value = (*c, 1)
            b.inputs["Emission Strength"].default_value = level
