"""House look v3: early-3D-game toys. Photo-ish generated textures, low-poly shapes, flat pen-drawn faces,
hard stair-stepped pixels, and a milky negative-dehaze finish. Every texture is generated here."""
import math
import bpy
import numpy as np
from PIL import Image, ImageDraw
from mathutils import Vector
import characters as C
from characters import Character, KINDS, empty, tube, set_tube, superellipse_profile

W, H = 270, 480                     # real render size; shown at 4x
HAZE = (0.80, 0.84, 0.90)


# ---------- textures ----------
def fbm(h, w, base, octaves=4, seed=0):
    """Tileable value noise, 0..1. base = (rows, cols) of the coarsest grid."""
    rng, out, amp, tot = np.random.default_rng(seed), np.zeros((h, w)), 1.0, 0.0
    for o in range(octaves):
        gy, gx = min(h, base[0] * 2 ** o), min(w, base[1] * 2 ** o)
        g = rng.random((gy, gx))
        y, x = np.arange(h) * gy / h, np.arange(w) * gx / w
        y0, x0 = y.astype(int), x.astype(int)
        fy, fx = (y - y0)[:, None], (x - x0)[None]
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        a, b = g[y0][:, x0], g[y0][:, (x0 + 1) % gx]
        c, d = g[(y0 + 1) % gy][:, x0], g[(y0 + 1) % gy][:, (x0 + 1) % gx]
        out += amp * ((a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy)
        tot += amp; amp *= 0.55
    out /= tot
    return (out - out.min()) / (out.max() - out.min())


def ramp(t, *stops):
    """stops: (position, (r, g, b) in 0-255)"""
    p = [s[0] for s in stops]
    return np.stack([np.interp(t, p, [s[1][k] for s in stops]) for k in range(3)], -1)


def speck(h, w, n, size, seed):
    rng, m = np.random.default_rng(seed), Image.new("L", (w, h))
    d = ImageDraw.Draw(m)
    for _ in range(n):
        x, y, r = rng.random() * w, rng.random() * h, size * (0.4 + rng.random())
        d.ellipse((x - r, y - r, x + r, y + r), fill=int(120 + 135 * rng.random()))
    return np.asarray(m, float)[..., None] / 255


def tex(name):
    """All images: row 0 = top."""
    if name in ("tomato", "tomato2"):
        h, w = 256, 512
        v = np.linspace(1, 0, h)[:, None]
        t = 0.45 * fbm(h, w, (3, 24), 4, 1) + 0.55 * fbm(h, w, (6, 8), 4, 2)
        a = ramp(t, (0, (188, 26, 14)), (0.5, (222, 44, 22)), (1, (240, 84, 40))) if name == "tomato" else \
            ramp(t, (0, (214, 66, 66)), (0.5, (240, 100, 92)), (1, (250, 146, 124)))
        sh = np.clip((v - 0.62) / 0.38, 0, 1) * (0.35 + 0.65 * fbm(h, w, (2, 30), 3, 3))
        a = a * (1 - 0.6 * sh[..., None]) + np.array((236, 150, 60)) * 0.6 * sh[..., None]
        a += speck(h, w, 520, 0.9, 4) * np.array((22, 40, 24)) - speck(h, w, 26, 1.5, 5) * np.array((60, 22, 12))
    elif name in ("leek", "egg", "onion2"):   # the other passengers
        h, w = 128, 256
        lo, hi = dict(leek=((206, 212, 176), (250, 250, 232)), egg=((66, 34, 104), (116, 72, 160)), onion2=((196, 128, 58), (240, 186, 104)))[name]
        a = ramp(0.7 * fbm(h, w, (2, 40), 3, 51) + 0.3 * fbm(h, w, (6, 8), 4, 52), (0, lo), (1, hi)) - speck(h, w, 40, 1.0, 53) * 30
    elif name == "pump":                       # the head of department: an old pumpkin
        h, w = 128, 512; g_ = np.cos(np.linspace(0, 2 * np.pi * 12, w))[None, :]
        a = ramp(np.clip(.62 * fbm(h, w, (3, 24), 4, 61) + .30 * (g_ * .5 + .5) + .06, 0, 1), (0, (196, 92, 22)), (.5, (236, 138, 40)), (1, (250, 178, 76))) - speck(h, w, 60, 1.1, 62) * 34
    elif name == "acorn":
        h, w = 128, 512
        a = ramp(fbm(h, w, (6, 24), 4, 6), (0, (112, 70, 34)), (1, (176, 122, 70)))
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        for r in range(9):
            for c in range(33):
                x, y = (c + 0.5 * (r % 2)) * 16, r * 16
                d.line([(x - 8, y), (x, y + 13), (x + 8, y)], fill=(66, 38, 18), width=2)
                d.line([(x - 6, y + 1), (x, y + 10)], fill=(200, 150, 94), width=1)
        a = np.asarray(im, float)
    elif name == "cheese":
        h, w = 256, 512
        a = ramp(fbm(h, w, (4, 10), 5, 7), (0, (226, 214, 184)), (0.6, (246, 240, 222)), (1, (255, 253, 244)))
        a -= speck(h, w, 120, 1.7, 8) * np.array((14, 26, 52))
    elif name == "leaf":
        h, w = 64, 64
        a = ramp(fbm(h, w, (4, 4), 4, 9), (0, (44, 96, 30)), (1, (112, 170, 62)))
        a[:, 31:33] += 34
    elif name == "stem":
        a = ramp(fbm(64, 64, (3, 16), 3, 10), (0, (78, 48, 24)), (1, (140, 96, 54)))
    elif name == "roof":                     # green waterproof paint, every Korean rooftop
        h, w = 512, 512
        a = ramp(fbm(h, w, (4, 4), 6, 11), (0, (46, 108, 74)), (0.5, (64, 136, 92)), (1, (92, 164, 116)))
        worn = np.clip((fbm(h, w, (5, 5), 6, 12) - 0.66) * 7, 0, 1)[..., None]
        a = a * (1 - worn * 0.75) + np.array((158, 160, 146)) * worn * 0.75
        a -= speck(h, w, 260, 1.4, 13) * 46
    elif name == "stucco":
        h, w = 256, 512
        a = ramp(fbm(h, w, (8, 16), 5, 14), (0, (150, 142, 130)), (1, (208, 202, 190)))
        run = np.clip(fbm(h, w, (1, 40), 3, 15) - 0.5, 0, 1) * np.linspace(1, 0.1, h)[:, None]
        a -= run[..., None] * 90
        a -= speck(h, w, 700, 1.0, 16) * 40
    elif name == "brick":
        h, w = 256, 256
        a = np.zeros((h, w, 3)); n = fbm(h, w, (16, 16), 4, 17); rng = np.random.default_rng(18)
        a[:] = ramp(n, (0, (150, 142, 132)), (1, (182, 176, 166)))
        for r in range(16):
            for c in range(-1, 9):
                x0, y0 = int(c * 32 + 16 * (r % 2)), r * 16
                s = slice(y0 + 1, y0 + 15), slice(max(0, x0 + 1), max(0, x0 + 31))
                a[s] = ramp(n, (0, (126, 58, 44)), (1, (178, 96, 74)))[s] * (0.86 + 0.24 * rng.random())
    elif name == "tank":
        h, w = 128, 256
        a = ramp(fbm(h, w, (4, 8), 5, 19), (0, (22, 74, 156)), (1, (58, 124, 206)))
        a *= (0.86 + 0.22 * (np.sin(np.arange(h) / h * 2 * math.pi * 7) > 0))[:, None, None]
        a -= np.clip(fbm(h, w, (1, 30), 3, 20) - 0.6, 0, 1)[..., None] * 80
    elif name == "onggi":
        h, w = 128, 256
        a = ramp(fbm(h, w, (12, 3), 4, 21), (0, (58, 30, 20)), (1, (118, 66, 42)))
        a[40:44] += 26; a[52:55] += 20
    elif name == "towel":
        h, w = 128, 128
        a = ramp(fbm(h, w, (30, 30), 2, 22), (0, (236, 172, 178)), (1, (255, 206, 208)))
        a[92:98] = a[104:107] = (250, 246, 238)
    elif name == "sky":
        h, w = 256, 512
        v = np.linspace(0, 1, h)
        a = np.repeat(ramp(v, (0, (92, 146, 226)), (0.7, (168, 204, 242)), (1, (222, 232, 240)))[:, None], w, 1)
        cl = np.clip((fbm(h, w, (5, 4), 6, 23) - 0.52) * 3.6, 0, 1)[..., None] * 0.9
        a = a * (1 - cl) + np.array((252, 252, 255)) * cl
    return np.clip(a, 0, 255).astype(np.uint8)


def to_image(name, arr):
    if arr.shape[-1] == 3:
        arr = np.concatenate([arr, np.full(arr.shape[:2] + (1,), 255, np.uint8)], -1)
    im = bpy.data.images.new(name, arr.shape[1], arr.shape[0], alpha=True)
    im.pixels.foreach_set((arr[::-1].astype(np.float32) / 255).ravel())
    im.pack()
    return im


def material(name, image, rough=0.7, spec=0.3, face=None, emit=False, haze=1.0):
    """Textured surface that fades into HAZE with distance. face = (R, H): adds a pen-drawn face layer."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL"); b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    t = N.new("ShaderNodeTexImage"); t.image = image; t.interpolation = "Closest"
    if emit:
        N.remove(b); sh = N.new("ShaderNodeEmission"); L.new(t.outputs[0], sh.inputs[0]); sh = sh.outputs[0]
    else:
        b.inputs["Roughness"].default_value = rough
        b.inputs["Specular IOR Level"].default_value = spec
        L.new(t.outputs[0], b.inputs["Base Color"]); sh = b.outputs[0]
    if face:
        R, Hh = face
        tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
        mr = [N.new("ShaderNodeMapRange") for _ in (0, 1)]
        for q, ax, lo, hi in ((mr[0], 0, -R, R), (mr[1], 2, 0, Hh)):
            q.clamp = False; L.new(sep.outputs[ax], q.inputs[0]); q.inputs[1].default_value, q.inputs[2].default_value = lo, hi
        cb = N.new("ShaderNodeCombineXYZ"); L.new(mr[0].outputs[0], cb.inputs[0]); L.new(mr[1].outputs[0], cb.inputs[1])
        fi = N.new("ShaderNodeTexImage"); fi.name = "face"; fi.interpolation = "Closest"; fi.extension = "CLIP"; L.new(cb.outputs[0], fi.inputs[0])
        fr = N.new("ShaderNodeMath"); fr.operation = "LESS_THAN"; fr.inputs[1].default_value = 0; L.new(sep.outputs[1], fr.inputs[0])
        mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; L.new(fi.outputs[1], mu.inputs[0]); L.new(fr.outputs[0], mu.inputs[1])
        em = N.new("ShaderNodeEmission"); em.inputs[1].default_value = 0.9; L.new(fi.outputs[0], em.inputs[0])
        mx = N.new("ShaderNodeMixShader"); L.new(mu.outputs[0], mx.inputs[0]); L.new(sh, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
    if haze:
        cd = N.new("ShaderNodeCameraData"); mr = N.new("ShaderNodeMapRange")
        L.new(cd.outputs["View Distance"], mr.inputs[0])
        for i, v in enumerate((9.0, 34.0, 0.0, 0.72 * haze)): mr.inputs[i + 1].default_value = v
        em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (*[c ** 2.2 for c in HAZE], 1)
        mx = N.new("ShaderNodeMixShader"); L.new(mr.outputs[0], mx.inputs[0]); L.new(sh, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
    L.new(sh, out.inputs[0])
    return m


def T(name, **kw):
    return bpy.data.materials.get("m_" + name) or material("m_" + name, to_image(name, tex(name)), **kw)


# ---------- shapes with UVs ----------
def uv_mesh(name, verts, faces, uvs, m, parent=None, smooth=True):
    o = C.mesh_obj(name, verts, faces, m, parent, smooth)
    lay = o.data.uv_layers.new(name="uv")
    lay.data.foreach_set("uv", [c for f in uvs for p in f for c in p])
    return o


def lathe(name, prof, m, parent=None, seg=20, rep=1, flat=False, wob=None):
    """prof: [(r, z)] bottom to top. UV wraps once round (rep times), seam at the back."""
    v, f, uv, n = [], [], [], len(prof)
    for i, (r, z) in enumerate(prof):
        for s in range(seg):
            a = math.pi / 2 + 2 * math.pi * s / seg
            k = wob(a, i / (n - 1)) if wob else 1
            v.append((r * k * math.cos(a), r * k * math.sin(a), z))
    for i in range(n - 1):
        for s in range(seg):
            a, b = i * seg + s, i * seg + (s + 1) % seg
            f.append((a, b, b + seg, a + seg))
            u0, u1, v0, v1 = s / seg * rep, (s + 1) / seg * rep, i / (n - 1), (i + 1) / (n - 1)
            uv.append(((u0, v0), (u1, v0), (u1, v1), (u0, v1)))
    f += [tuple(reversed(range(seg))), tuple((n - 1) * seg + s for s in range(seg))]
    uv += [((0.5, 0.0),) * seg, ((0.5, 0.999),) * seg]
    return uv_mesh(name, v, f, uv, m, parent, not flat)


def ball(name, r, m, parent=None, loc=(0, 0, 0), seg=12, rings=8):
    o = lathe(name, [(max(1e-4, math.sin(math.pi * i / rings)), -math.cos(math.pi * i / rings)) for i in range(rings + 1)], m, parent, seg)
    o.scale, o.location = r, loc
    return o


def box(name, size, loc, m, tile=1.0, parent=None, rot=0.0):
    x, y, z = (s / 2 for s in size)
    v = [(sx * x, sy * y, sz * z) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    f = [(0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6), (4, 5, 7, 6), (2, 3, 1, 0)]
    d = [(size[0], size[2]), (size[1], size[2])] * 2 + [(size[0], size[1])] * 2
    uv = [((0, 0), (a / tile, 0), (a / tile, b / tile), (0, b / tile)) for a, b in d]
    o = uv_mesh(name, v, f, uv, m, parent, False)
    o.location = loc; o.rotation_euler = (0, 0, rot)
    return o


def bar(name, a, b, r, m):
    a, b = Vector(a), Vector(b)
    o = lathe(name, [(r, 0), (r, (b - a).length)], m, seg=6)
    o.location, o.rotation_euler = a, (b - a).to_track_quat("Z", "Y").to_euler()
    return o


# ---------- faces: black pen on skin ----------
INK, WHITE, PINK, TONGUE = (20, 14, 14, 255), (250, 246, 238, 255), (255, 128, 120, 255), (255, 116, 132, 255)
EXPR = ("smug", "tongue", "side", "blank", "proud", "sorry", "angry", "laugh", "wince")


def draw_face(who, expr):
    """Pen drawing in body units (x from the middle, z from the ground up). Small, low and close together."""
    R, Hh, P = KINDS[who]["R"], KINDS[who]["H"], 560
    slim = min(1.0, R / 0.42)
    im = Image.new("RGBA", (int(2 * R * P), int(Hh * P))); d = ImageDraw.Draw(im)
    F, z0 = 1.24 * slim, 0.345                              # whole-face zoom, about this height
    X, Y = lambda x: (x * F + R) * P, lambda z: (Hh - z0 - KINDS[who].get("up", 0) - (z - z0) * F) * P

    def line(pts, w=0.023, col=INK):
        w = w * 1.08
        p = [(X(x), Y(z)) for x, z in pts]
        d.line(p, fill=col, width=int(w * P), joint="curve")
        for x, y in p: d.ellipse((x - w * P / 2, y - w * P / 2, x + w * P / 2, y + w * P / 2), fill=col)

    def arc(x, z, w, h, a0, a1, wd=0.023): line([(x + w * math.cos(a), z + h * math.sin(a)) for a in np.linspace(a0, a1, 14)], wd)
    def dot(x, z, rx, rz, col=INK): d.ellipse((X(x - rx), Y(z + rz), X(x + rx), Y(z - rz)), fill=col)

    her = who == "rella"
    g, e = (0.150, 0.330) if not her else (0.128, 0.365)
    m = e - (0.084 if not her else 0.092)

    def eyes(dx=0.0, sz=1.0):
        for s in (-1, 1):
            dot(s * g + dx, e, 0.043 * sz, 0.039 * sz, (0, 0, 0, 255))                                   # both: small, round, jet black
            dot(s * g + dx + 0.022 * sz, e + 0.015 * sz, 0.0074, 0.0074, (255, 255, 255, 255))     # one pin-prick of light, nobody home
        lashes(dx)

    def lashes(dx=0.0, kind="open"):                                                     # hers are shameless, and survive every expression
        if not her: return
        fans = dict(open=((.022, .038, .038, .074), (.036, .024, .070, .052), (.043, .004, .086, .016)),
                    shut=((.022, -.016, .040, -.052), (.040, -.004, .074, -.034), (.046, .010, .092, -.004)),
                    arch=((.022, .020, .044, .054), (.038, .006, .076, .030), (.044, -.010, .092, -.004)),
                    cross=((.044, .034, .074, .066), (.046, .030, .092, .040), (.046, -.032, .088, -.046)))[kind]
        for s in (-1, 1):
            for ax, az, bx, bz in fans:
                line([(s * (g + ax) + dx, e + az), (s * (g + (ax + bx) / 2 + .003) + dx, e + (az + bz) / 2 - .004), (s * (g + bx) + dx, e + bz)], 0.016)

    def brow(s, lift=0.0, tilt=0.0):                                                     # tilt > 0: worried, < 0: cross
        if her: z = e + 0.112 + lift; tilt += 0.006; w = 0.028
        else: z = e + 0.082 + lift; w = 0.046
        line([(s * (g - w), z + tilt), (s * g, z + (0.010 if not her else 0.004)), (s * (g + w), z - tilt)], 0.023 if not her else 0.018)

    def gape(x=0.0, w=0.050, h=0.074):                                                   # open mouth with a tongue in it
        box_ = (X(x - w), Y(m + h), X(x + w), Y(m - h))
        d.pieslice(box_, 0, 180, fill=(112, 18, 24, 255)); d.chord((X(x - w * .62), Y(m - h * .30), X(x + w * .62), Y(m - h * .98)), 0, 360, fill=TONGUE)
        d.arc(box_, 0, 180, fill=INK, width=int(0.014 * P)); line([(x - w, m), (x + w, m)], 0.017)

    def tongue(x=0.022):
        d.rounded_rectangle((X(x - 0.034), Y(m + 0.004), X(x + 0.034), Y(m - 0.082)), int(0.034 * P), fill=TONGUE, outline=INK, width=int(0.014 * P))
        line([(-0.062, m + 0.008), (-0.030, m), (0.040, m), (0.066, m + 0.008)])

    def cross():
        for s in (-1, 1): line([(s * (g + 0.042), e + 0.034), (s * (g - 0.036), e), (s * (g + 0.042), e - 0.034)])
        lashes(0, "cross")

    if who in ("tori", "rella"):
      for s in (-1, 1): dot(s * (g + (0.112 if her else 0.095)), m + (0.010 if her else 0.018), 0.044, 0.028, PINK if her else (255, 112, 84, 255))
    if expr == "smug":
        eyes()
        if not her: brow(-1); brow(1, 0.026)
        gape() if her else line([(-0.050, m), (-0.010, m - 0.010), (0.030, m - 0.004), (0.062, m + 0.020)])
    elif expr == "tongue":
        cross() if her else eyes()
        brow(-1, 0.012); brow(1, 0.012); tongue()
    elif expr == "side":
        eyes(0.055); brow(-1, -0.008, -0.004); brow(1, -0.008, -0.004); line([(0.030, m), (0.085, m)])
    elif expr == "blank":
        eyes(0, 0.86); dot(0, m, 0.018, 0.022)
    elif expr == "proud":
        for s in (-1, 1): arc(s * g, e + 0.008, 0.044, 0.026, math.pi, 2 * math.pi)
        lashes(0, "shut"); brow(-1, 0.004); brow(1, 0.004); arc(0, m + 0.012, 0.060, 0.026, math.pi, 2 * math.pi)
    elif expr == "sorry":
        eyes(0, 1.1); brow(-1, 0.006, 0.018); brow(1, 0.006, 0.018)
        line([(-0.044, m - 0.006), (-0.022, m + 0.006), (0, m - 0.006), (0.022, m + 0.006), (0.044, m - 0.006)], 0.020)
        dot(-g - 0.020, e - 0.062, 0.019, 0.030, (150, 208, 255, 255))
    elif expr == "angry":
        eyes(); brow(-1, -0.018, -0.024); brow(1, -0.018, -0.024); arc(0, m - 0.016, 0.034, 0.018, 0.15, math.pi - 0.15)
    elif expr == "laugh":
        for s in (-1, 1): arc(s * g, e - 0.012, 0.044, 0.034, 0.1, math.pi - 0.1)
        lashes(0, "arch"); brow(-1, 0.010); brow(1, 0.010); gape(0, 0.062, 0.078)
    else:
        cross(); brow(-1, 0, 0.012); brow(1, 0, 0.012)
        line([(-0.036, m), (-0.012, m + 0.012), (0.012, m - 0.004), (0.036, m + 0.010)], 0.020)
    return np.asarray(im)


# ---------- the leads ----------
KINDS.update({"leek": dict(R=0.27, H=0.98, lobes=0, top=-0.10, p=2.6), "egg": dict(R=0.36, H=0.92, lobes=0, top=-0.26, p=2.2), "onion2": dict(R=0.45, H=0.70, lobes=0, top=-0.10, p=2.1)})
KINDS["pump"] = dict(R=0.60, H=0.76, lobes=0, top=-0.16, p=2.4)
KINDS.update({"tori": dict(R=0.53, H=0.76, lobes=0, top=-0.17, p=2.3), "rella": dict(R=0.46, H=0.86, lobes=0, top=-0.20, p=2.3)})


class Toy(Character):
    """Same pose() as every other character; much simpler body."""
    ARM, LEG = 0.155, 0.075      # barely there

    def __init__(self, who, name=None):
        k = KINDS[who]
        self.kind, self.R, self.H, self.dim, self.fat = who, k["R"], k["H"], 0.0, 1.0
        n = self.name = name or who
        self.root = empty(n); self.body = empty(n + "_body", self.root)
        self.prof = superellipse_profile(self.R, self.H, k["top"], n=18, p=k["p"])
        skin_tex = dict(tori="tomato", rella="tomato2").get(who, who)
        plain = T(skin_tex, rough=0.34, spec=0.55)
        self.skin = material(n + "_skin", plain.node_tree.nodes["Image Texture"].image, 0.34, 0.55, face=(self.R, self.H))
        self.mesh = lathe(n + "_mesh", self.prof, self.skin, self.body, 28)
        self.crown = empty(n + "_crown", self.body); self.crown.location = (0, 0, self.H)
        self._hat()
        lr = 0.062
        self.arms = [tube(f"{n}_arm{i}", lr, plain, 3) for i in (0, 1)]
        self.hands = [ball(f"{n}_hand{i}", (lr * 1.12,) * 3, plain) for i in (0, 1)]
        self.legs = [tube(f"{n}_leg{i}", lr, plain, 3) for i in (0, 1)]
        self.feet = []
        for i in (0, 1):
            q = empty(f"{n}_foot{i}"); ball(f"{n}_ft{i}", (0.078, 0.098, 0.055), plain, q, (0, -0.025, 0.052)); self.feet.append(q)
        for t in self.arms + self.legs: t.data.bevel_resolution = 1
        self.expr("smug")

    def expr(self, e):
        key = f"face_{self.kind}_{e}"
        self.skin.node_tree.nodes["face"].image = bpy.data.images.get(key) or to_image(key, draw_face(self.kind, e))

    def _leafs(self, count, L, wd, droop, z, parent, off=0.0):
        for i in range(count):
            a = 2 * math.pi * i / count + off
            pts = [(0.0, 0), (0.35, 1), (0.72, 0.62), (1.0, 0)]
            v, uv = [], []
            for q, w in pts:
                r, zz = q * L, z - droop * q * q
                for s in (-1, 1): v.append((r * math.cos(a) - s * w * wd * math.sin(a), r * math.sin(a) + s * w * wd * math.cos(a), zz - 0.02 * abs(w)))
            f = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(3)]
            uv = [((0, j / 3), (0, (j + 1) / 3), (1, (j + 1) / 3), (1, j / 3)) for j in range(3)]
            o = uv_mesh(f"{self.name}_lf{i}", v, f, uv, T("leaf"), parent, False)
            o.modifiers.new("t", "SOLIDIFY").thickness = 0.022

    def _hat(self):
        """Just the calyx: five fat petals and a stubby stalk, solid enough for a keyring. This is the part that spins."""
        c, leaf = self.crown, T("leaf", rough=0.6)
        if self.kind == "leek":
            for i, (dx, h) in enumerate(((-0.17, 0.42), (0.19, 0.38), (0.02, 0.56))):
                t = tube(f"{self.name}_lf{i}", 0.072, leaf, 3, c); t.data.bevel_resolution = 1
                set_tube(t, [(dx * 0.4, 0, -0.10), (dx * 0.8, 0, h * 0.55), (dx * 1.6, 0, h)])
            return
        if self.kind == "pump":                                              # a dry stalk and four hairs, combed over with great care
            t = tube(self.name + "_stem", 0.055, T("acorn"), 3, c); t.data.bevel_resolution = 1; set_tube(t, [(0, 0, -.04), (0, 0, .06), (.05, 0, .13)]); return
        if self.kind == "onion2":
            ball(self.name + "_tip", (0.10, 0.10, 0.15), T("onion2"), c, (0, 0, 0.0)); ball(self.name + "_spr", (0.04, 0.04, 0.11), leaf, c, (0, 0, 0.15)); return
        for i in range(5):
            h = empty(f"{self.name}_ph{i}", c); h.rotation_euler = (0, 0, 2 * math.pi * i / 5 + 0.32)
            ball(f"{self.name}_pt{i}", (0.150, 0.078, 0.036), leaf, h, (0.140, 0, 0.004), 10, 6).rotation_euler = (0, 0.24, 0)
        st = tube(self.name + "_stem", 0.040, leaf, 3, c); st.data.bevel_resolution = 1
        set_tube(st, [(0, 0, 0.0), (0.0, 0, 0.08), (0.045, 0, 0.145)])
        ball(self.name + "_kn", (0.052,) * 3, leaf, c, (0.045, 0, 0.150), 8, 6)


# ---------- the rooftop ----------
def rooftop():
    sky = material("m_sky", to_image("sky", tex("sky")), emit=True, haze=0)
    uv_mesh("sky", [(-26, 40, -6), (26, 40, -6), (26, 40, 24), (-26, 40, 24)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], sky)
    box("floor", (18, 16, 0.2), (0, 2.0, -0.1), T("roof", rough=0.55, spec=0.4), 4.0)
    box("wall", (18, 0.3, 1.05), (0, 5.2, 0.52), T("stucco", rough=0.9), 2.4)
    box("wall_top", (18.2, 0.46, 0.12), (0, 5.2, 1.10), T("stucco"), 1.7)
    for i, (x, y, w, h) in enumerate([(-8.0, 19, 5.5, 5.0), (-2.2, 24, 5.0, 3.6), (3.6, 21, 5.2, 4.6), (9.6, 18, 5.0, 6.4)]):
        box(f"b{i}", (w, 3, 14), (x, y, h - 7), T("brick" if i % 2 == 0 else "stucco", rough=0.9), 2.6)
        for r in range(3):
            for c in (-1, 0, 1):
                box(f"b{i}w{r}{c}", (0.85, 0.1, 0.75), (x + c * w * 0.30, y - 1.52, h - 1.0 - r * 1.5), T("tank"), 6)
        box(f"b{i}r", (w + 0.3, 3.3, 0.18), (x, y, h), T("roof"), 4)
    t = lathe("tank", [(0.95, 0.0), (1.02, 0.1), (1.02, 1.55), (0.9, 1.72), (0.35, 1.9), (0.33, 2.02), (0.05, 2.05)], T("tank", rough=0.4), seg=14)
    t.location = (2.35, 3.7, 0.35)
    box("tank_base", (2.1, 2.1, 0.35), (2.35, 3.7, 0.17), T("stucco"), 2)
    for i, (x, y, s) in enumerate([(-2.75, 3.9, 1.0), (-2.05, 4.25, 0.78), (-1.62, 3.75, 0.55)]):
        o = lathe(f"jar{i}", [(0.30, 0), (0.50, 0.28), (0.54, 0.55), (0.40, 0.86), (0.36, 0.92), (0.46, 0.94), (0.40, 1.02), (0.10, 1.08), (0.09, 1.15)], T("onggi", rough=0.25, spec=0.6), seg=12)
        o.location, o.scale = (x, y, 0), (s,) * 3
    for x in (-3.4, 3.7): bar(f"pole{x}", (x, 3.0, 0), (x, 3.0, 2.75), 0.045, T("stucco"))
    bar("line", (-3.4, 3.0, 2.68), (3.7, 3.0, 2.68), 0.014, T("cheese"))
    for i, (x, w, h) in enumerate([(-1.15, 0.95, 1.15), (0.25, 0.8, 0.85)]):
        n = 8
        v = [(x + w * (j / n - 0.5), 3.0 + 0.07 * math.sin(j * 1.7 + i), 2.70 - h * k) for k in (1, 0) for j in range(n + 1)]
        uv_mesh(f"towel{i}", v, [(j, j + 1, j + n + 2, j + n + 1) for j in range(n)],
                [((j / n, 0), ((j + 1) / n, 0), ((j + 1) / n, 1), (j / n, 1)) for j in range(n)], T("towel" if i == 0 else "cheese", rough=0.9))


# ---------- camera, light, finish ----------
def setup(w=W, h=H, samples=40):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device, c.samples, c.use_adaptive_sampling, c.use_denoising = "CPU", samples, False, False
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 3, 2, 1
    c.sample_clamp_indirect = c.sample_clamp_direct = 3
    c.pixel_filter_type, c.filter_width = "BLACKMAN_HARRIS", 0.01        # one point per pixel: stair-stepped edges
    c.use_animated_seed = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.view_settings.view_transform = "Standard"
    s.render.image_settings.file_format = "PNG"
    wd = bpy.data.worlds.new("w"); s.world = wd; wd.use_nodes = True
    bg = next(n for n in wd.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.74, 0.84, 1.0, 1), 0.75
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); s.collection.objects.link(cam); s.camera = cam
    sun = bpy.data.lights.new("sun", "SUN"); sun.energy, sun.angle, sun.color = 2.7, 0.10, (1.0, 0.93, 0.82)
    so = bpy.data.objects.new("sun", sun); s.collection.objects.link(so)
    so.rotation_euler = Vector((0.50, 0.75, -0.85)).to_track_quat("-Z", "Y").to_euler()
    return s, cam


def aim(cam, loc, target, lens=50, roll=0.0):
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if roll: cam.rotation_euler.rotate_axis("Z", roll)
    cam.data.lens = lens


def finish(im, haze=0.5, scale=4, levels=40):
    """haze 0..1 = how far the dehaze slider is dragged to the left. Pixels stay hard; only tone goes milky."""
    a = np.asarray(im.convert("RGB"), np.float32) / 255
    h, w = a.shape[:2]
    # pen strokes are flat emission, so their colour is exact: that is how we find them
    ink = np.any([np.all(abs(a - np.array(c) / 255) < 0.012, 2) for c in ((0, 0, 0), (19, 13, 13))], 0)[..., None].astype(np.float32)
    near = sum(np.roll(ink, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1))
    ink = ink * (near >= 4)                                              # ignore stray black specks in creases
    g = Image.fromarray((np.clip((a - 0.55) / 0.45, 0, 1) * 255).astype(np.uint8))
    glow = sum(np.asarray(g.resize((max(1, w // k), max(1, h // k)), Image.BOX).resize((w, h), Image.BICUBIC), np.float32) / 255 for k in (6, 16, 34)) / 3
    a = 1 - (1 - a) * (1 - glow * 0.42 * haze * (1 - 0.85 * ink))
    veil = np.array((0.86, 0.87, 0.89), np.float32)
    k = 0.36 * haze * (1 - 0.78 * ink)                                   # blacks lift to grey, but eyes and pen lines stay black
    a = a * (1 - k) + veil * k                       
    l = a.mean(2, keepdims=True)
    a = l + (a - l) * (1 + 0.10 * haze)                                  # win back a little colour
    a = np.round(np.clip(a, 0, 1) * levels) / levels
    return Image.fromarray((a * 255 + 0.5).astype(np.uint8)).resize((w * scale, h * scale), Image.NEAREST)


def sticker(im, text=None, font=None, haze=0.35, scale=3, at="bottom"):
    """Transparent render -> 360 px emoticon: hard pixels, white die-cut border, optional pixel lettering."""
    from PIL import ImageFilter, ImageFont
    a = np.asarray(im.convert("RGBA")); on = Image.fromarray(((a[..., 3] > 110) * 255).astype(np.uint8))
    tone = finish(Image.fromarray(a[..., :3]), haze, 1)
    if text:
        ft = ImageFont.truetype(font, 12); lay = Image.new("L", im.size); d = ImageDraw.Draw(lay); d.fontmode = "1"
        w = d.textlength(text, font=ft); y = im.height - 16 if at == "bottom" else 3
        d.text(((im.width - w) // 2, y), text, font=ft, fill=255)
    grow = on.filter(ImageFilter.MaxFilter(5))
    if text: grow = Image.fromarray(np.maximum(np.asarray(grow), np.asarray(lay.filter(ImageFilter.MaxFilter(5)))))
    out = Image.new("RGBA", im.size); out.paste((196, 186, 184, 255), (0, 0), grow.filter(ImageFilter.MaxFilter(3)))
    out.paste((255, 255, 255, 255), (0, 0), grow); out.paste(tone, (0, 0), on)
    if text: out.paste((58, 30, 30, 255), (0, 0), lay)
    return out.resize((im.width * scale, im.height * scale), Image.NEAREST)
