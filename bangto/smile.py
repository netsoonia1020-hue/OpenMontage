"""Everything has a face. Pen-drawn like the cast: black dots, tiny glint, a mouth. set_all(mood, beat) changes the lot."""
import numpy as np
import bpy
from PIL import Image, ImageDraw
from retro import to_image, uv_mesh

INK, W, H = (0, 0, 0), 72, 54
FACES = []                                                               # (object, number)


def draw(e):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); L, R = 17, 55
    def eye(x, y=18, dx=0): d.ellipse((x - 6 + dx, y - 7, x + 6 + dx, y + 7), fill=(*INK, 255)); d.rectangle((x + 1 + dx, y - 4, x + 3 + dx, y - 2), fill=(255, 255, 255, 255))
    def happy(x): d.arc((x - 8, 11, x + 8, 29), 195, 345, fill=(*INK, 255), width=4)
    for x in (7, 65): d.ellipse((x - 6, 28, x + 6, 35), fill=(255, 120, 140, 255))
    if e == "smile": eye(L); eye(R); d.arc((24, 18, 48, 40), 20, 160, fill=(*INK, 255), width=4)
    elif e == "laugh": happy(L); happy(R); d.pieslice((22, 16, 50, 50), 0, 180, fill=(*INK, 255)); d.pieslice((26, 20, 46, 46), 0, 180, fill=(190, 40, 60, 255)); d.ellipse((30, 37, 42, 46), fill=(255, 130, 150, 255))
    elif e == "side": eye(L, dx=5); eye(R, dx=5); d.arc((28, 24, 50, 40), 10, 130, fill=(*INK, 255), width=4)
    elif e == "shock": eye(L, 15); eye(R, 15); d.ellipse((30, 30, 42, 47), fill=(*INK, 255)); d.ellipse((33, 34, 39, 44), fill=(190, 40, 60, 255))
    elif e == "wince":
        for x, s in ((L, 1), (R, -1)): d.line((x - 7 * s, 11, x + 6 * s, 18, x - 7 * s, 25), fill=(*INK, 255), width=4)
        d.line((26, 40, 31, 36, 36, 40, 41, 36, 46, 40), fill=(*INK, 255), width=4)
    return np.asarray(im)


def mat(e):
    m = bpy.data.materials.get("m_smile_" + e)
    if m: return m
    a = draw(e); m = bpy.data.materials.new("m_smile_" + e); m.use_nodes = True; nt = m.node_tree; N, K = nt.nodes, nt.links
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL"); N.remove(next(n for n in N if n.type == "BSDF_PRINCIPLED"))
    c, k = N.new("ShaderNodeTexImage"), N.new("ShaderNodeTexImage"); c.image = to_image("smc_" + e, a[..., :3].copy()); k.image = to_image("smk_" + e, np.repeat(a[..., 3:], 3, 2).copy()); c.interpolation = k.interpolation = "Closest"
    tr, em, mx = N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeEmission"), N.new("ShaderNodeMixShader")
    K.new(c.outputs[0], em.inputs[0]); K.new(k.outputs[0], mx.inputs[0]); K.new(tr.outputs[0], mx.inputs[1]); K.new(em.outputs[0], mx.inputs[2]); K.new(mx.outputs[0], out.inputs[0]); return m


def put(name, x, y, z, w, parent=None):
    """A flat face looking at the camera (-y), w wide."""
    h = w * H / W / 2; o = uv_mesh("fc_" + name, [(x - w / 2, y, z - h), (x + w / 2, y, z - h), (x + w / 2, y, z + h), (x - w / 2, y, z + h)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mat("smile"), parent)
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; FACES.append((o, len(FACES))); return o


def set_all(mood, beat=0):
    for o, i in FACES: o.data.materials[0] = mat(("laugh" if (beat + i) % 2 else "smile") if mood == "party" else mood)
