"""The house look: soft clay toys under a big softbox, everything pastel."""
import math
import bpy
from mathutils import Vector


def reset(w=1080, h=1920, samples=24, scale=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    c.samples = samples
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.05
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.max_bounces = 4
    c.diffuse_bounces = 2
    c.glossy_bounces = 2
    c.transmission_bounces = 2
    c.sample_clamp_indirect = 4
    c.caustics_reflective = c.caustics_refractive = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, scale
    s.view_settings.view_transform = "Standard"
    s.render.image_settings.file_format = "PNG"
    wd = bpy.data.worlds.new("w")
    s.world = wd
    wd.use_nodes = True
    bg = next(n for n in wd.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (1.0, 0.95, 0.92, 1)
    bg.inputs[1].default_value = 0.55
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    s.collection.objects.link(cam)
    s.camera = cam
    fl = bpy.data.lights.new("flash", "AREA")
    fl.shape = "DISK"
    fl.size = 2.2
    fl.color = (1.0, 0.94, 0.86)
    fo = bpy.data.objects.new("flash", fl)
    s.collection.objects.link(fo)
    return s, cam, fo


def aim(cam, flash, loc, target, lens=45, power=150, roll=0.0, box=(-1.7, 2.3, 3.0)):
    loc, target = Vector(loc), Vector(target)
    q = (target - loc).to_track_quat("-Z", "Y")
    cam.location = loc
    cam.rotation_euler = q.to_euler()
    if roll:
        cam.rotation_euler.rotate_axis("Z", roll)
    cam.data.lens = lens
    # softbox: fixed distance from the subject, up and to the left of the lens
    m = q.to_matrix()
    pos = target + m @ Vector(box)
    flash.location = pos
    flash.rotation_euler = (target - pos).to_track_quat("-Z", "Y").to_euler()
    flash.data.energy = power
