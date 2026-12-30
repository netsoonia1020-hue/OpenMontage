"""Light and physics for the reels: a rig of real spotlights (key, coloured back light, sunset through the window, pin spot),
visible beams, and small honest simulations (inertia of a train, ballistic sweat)."""
import math
import bpy
from mathutils import Vector
from retro import ball, uv_mesh
sin, cos, pi = math.sin, math.cos, math.pi


class Rig:
    def __init__(self, scene):
        self.world = next(n for n in scene.world.node_tree.nodes if n.type == "BACKGROUND"); self.L, self.beams = {}, []

    def ambient(self, col, k): self.world.inputs[0].default_value = (*col, 1); self.world.inputs[1].default_value = k

    def spot(self, name, loc, tgt, watts, col=(1, 1, 1), deg=40, size=0.06, blend=0.35):
        if name not in self.L:
            o = bpy.data.objects.new(name, bpy.data.lights.new(name, "SPOT")); bpy.context.scene.collection.objects.link(o); self.L[name] = o
        o = self.L[name]; l = o.data
        o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        l.energy, l.color, l.spot_size, l.spot_blend, l.shadow_soft_size = watts, col, math.radians(deg), blend, size
        o.hide_render = watts <= 0
        return o

    def beam(self, i, loc, ang, col, k, length=3.6, r=0.42):
        """A cone of lit dust. Camera-only, stays behind the leads so it never greys out their eyes."""
        while len(self.beams) <= i:
            j, n = len(self.beams), 20
            m = bpy.data.materials.new(f"beam{j}"); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links
            out = next(q for q in N if q.type == "OUTPUT_MATERIAL")
            tr, em, ad, tc, sp, mr = (N.new("ShaderNode" + q) for q in ("BsdfTransparent", "Emission", "AddShader", "TexCoord", "SeparateXYZ", "MapRange")); em.name = "em"; mr.name = "mr"
            K.new(tc.outputs["Object"], sp.inputs[0]); K.new(sp.outputs[2], mr.inputs[0]); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value = -length, 0, 0
            K.new(mr.outputs[0], em.inputs[1]); K.new(tr.outputs[0], ad.inputs[0]); K.new(em.outputs[0], ad.inputs[1]); K.new(ad.outputs[0], out.inputs[0])
            V = [(0.05 * cos(2 * pi * a / n), 0.05 * sin(2 * pi * a / n), 0) for a in range(n)] + [(r * cos(2 * pi * a / n), r * sin(2 * pi * a / n), -length) for a in range(n)]
            o = uv_mesh(f"beam_o{j}", V, [(a, (a + 1) % n, n + (a + 1) % n, n + a) for a in range(n)], [((0, 0), (1, 0), (1, 1), (0, 1))] * n, m)
            for q in ("shadow", "diffuse", "glossy", "transmission"): setattr(o, "visible_" + q, False)
            self.beams.append(o)
        o = self.beams[i]; o.location = loc; o.rotation_euler = (0, ang, 0); o.hide_render = k <= 0
        N = o.data.materials[0].node_tree.nodes; N["em"].inputs[0].default_value = (*col, 1); N["mr"].inputs[4].default_value = k


def inertia(f, kicks, w=7.0, damp=0.16, fps=15, sub=8):
    """Damped spring pushed by the train's acceleration. kicks = [(from, to, acceleration)] in frames. Same answer for any frame, in any process."""
    x = v = 0.0; dt = 1 / fps / sub
    for i in range(f * sub):
        q = i / sub; a = sum(k for lo, hi, k in kicks if lo <= q < hi)
        v += (a * w * w - w * w * x - 2 * damp * w * v) * dt; x += v * dt
    return x


def ride(f, legs, fps=15):
    """Distance travelled. legs = [(frame, speed)], linear in between."""
    d = 0.0
    for i in range(f):
        s = legs[-1][1]
        for (a, p), (b, q) in zip(legs, legs[1:]):
            if a <= i < b: s = p + (q - p) * (i - a) / (b - a); break
        d += s / fps
    return d


class Sweat:
    """Drops thrown off on every landing: real parabolas, one lossy bounce."""
    def __init__(self, n, mat, r=0.042):
        self.r = r; self.o = [ball(f"sweat{i}", (r, r, r), mat) for i in range(n)]

    def place(self, bursts, f, fps=15, g=9.8):
        """bursts = [(frame, (x, y, z), (vx, vy, vz))]"""
        live = [b for b in bursts if 0 <= f - b[0] < 13][-len(self.o):]
        for i, o in enumerate(self.o):
            o.hide_render = i >= len(live)
            if i >= len(live): o.location = (0, 0, -30); continue
            f0, p, v = live[i]; t = (f - f0) / fps; x, y, z = p; vx, vy, vz = v
            hit = (vz + math.sqrt(vz * vz + 2 * g * z)) / g
            if t > hit:
                t2 = t - hit; vb = 0.38 * (g * hit - vz); X, Y = x + vx * hit + vx * .5 * t2, y + vy * hit + vy * .5 * t2; Z = max(0.02, vb * t2 - g * t2 * t2 / 2); s = 0.7
            else: X, Y, Z, s = x + vx * t, y + vy * t, z + vz * t - g * t * t / 2, 1
            sp = abs(vz - g * t) * 0.05
            o.location = (X, Y, Z); s *= self.r; o.scale = (s * (1 - sp * .4), s * (1 - sp * .4), s * (1 + sp)) if Z > .03 else (1.3 * self.r, 1.3 * self.r, .2 * self.r)
