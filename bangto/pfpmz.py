"""pfpmz.py OUT.png VARIANT(a-d) : her profile picture. Phone held high, 0.5x lens, the roller comes out for this one."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy, retro, outfit
from retro import set_tube
from mathutils import Vector
out, v = sys.argv[1:3]
s, cam = retro.setup(360, 360, samples=48); c = s.cycles; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"
bg = retro.material("m_bg", retro.to_image("bg", np.full((4, 4, 3), (255, 255, 255), "uint8")), .9, .05, haze=0)
retro.box("floor", (80, 80, .2), (0, 0, -.1), bg).is_shadow_catcher = True; s.render.film_transparent = True; s.render.image_settings.color_mode = "RGBA"      # white paper, only the shadow stays
r = retro.Toy("rella"); outfit.dress(r, "gingham")
# expression, distance from the centre, elevation, side, look-at height, lens (negative = fisheye mm), roll, pitch, lean, phone arm
e, D, el, az, tz, lens, roll, pitch, lean, sel = dict(
    a=("smug", .63, .62, .20, .505, 16.5, .20, -.34, .05, 1),
    b=("laugh", .62, .66, -.20, .505, 16.5, -.22, -.36, -.05, 0),
    c=("smug", .59, .74, -.24, .505, 15.5, -.26, -.42, -.05, 0),
    d=("tongue", .62, .62, .22, .505, 16.5, .26, -.36, .05, 1))[v]
tgt = Vector((0, -.06, tz)); loc = tgt + D * Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
r.expr(e); r.pose(yaw=az * 1.1, pitch=pitch, lean=lean, hands=((-1.0, -1.7, .75), (1.0, -1.7, .75)), crown=.5, crown_lift=.03, stance=.5); r.crown.scale = (1.1, 1.1, 1.2); [setattr(q, "hide_render", True) for q in bpy.data.objects["rella_rq"].children]
retro.aim(cam, loc, tgt, abs(lens), roll); cam.data.clip_start = .01
if lens < 0: cam.data.type = "PANO"; cam.data.panorama_type = "FISHEYE_EQUISOLID"; cam.data.fisheye_lens = -lens; cam.data.fisheye_fov = 3.14159; cam.data.sensor_width = 36
bpy.context.view_layer.update(); M = cam.matrix_world; sx = 1 if sel else -1                      # the arm runs out of the bottom corner of the frame, towards the lens
far = M @ Vector((sx * .25, -.30, -.17)); sh = Vector(r.arms[sel].data.splines[0].bezier_points[0].co); r.arms[sel].data.bevel_depth *= .8
set_tube(r.arms[sel], [sh, (sh + far) / 2 + Vector((sx * .04, 0, .02)), far]); r.hands[sel].location = far
bpy.data.lights["sun"].energy = 1.15; bg_ = s.world.node_tree.nodes["Background"]; bg_.inputs[0].default_value = (1, .93, .88, 1); bg_.inputs[1].default_value = .60
k = bpy.data.objects.new("ring", bpy.data.lights.new("ring", "AREA")); s.collection.objects.link(k); k.location = Vector(loc) * 1.08; k.rotation_euler = cam.rotation_euler; k.data.energy, k.data.size, k.data.shape = 1.3, .5, "DISK"      # ring light, obviously
s.render.filepath = out; bpy.ops.render.render(write_still=True)
