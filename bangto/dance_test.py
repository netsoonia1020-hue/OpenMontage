"""8 beats, seamless loop: 4 point, 2 bum-wiggle, 2 take-off."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, look, characters as C, duo
from ep01 import move_point, move_jump, parse, DISCO, BOUNCE, FPB
out, smp, spec = sys.argv[1], int(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)
s, cam, fl = look.reset(432, 768, smp, 100)
s.render.use_motion_blur, s.render.motion_blur_shutter = True, 0.35
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
prof = [(-14, 0)] + [(1.6 + 1.6 * math.sin(a), 1.6 - 1.6 * math.cos(a)) for a in [i * math.pi / 24 for i in range(13)]] + [(3.2, 14)]
bgm = C.mat("bg", (1, 1, 1), 0.9)
C.mesh_obj("bg", [(x, y, z) for y, z in prof for x in (-14, 14)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)], bgm)
bsdf = next(n for n in bgm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
BG = [(1.0, 0.62, 0.50), (0.50, 0.80, 0.86), (1.0, 0.80, 0.38), (0.66, 0.86, 0.56)]
two = dict(tori=duo.Lead("tori"), rella=duo.Lead("rella"))
# spin: 48 frames must add up to whole turns so the loop closes
rate = [0.0] * 6 + [0.35] * 6 + [0.7] * 12 + [1.3] * 24
k = 2 * math.pi * round(sum(rate) / (2 * math.pi)) / sum(rate)
ang = [0.0]
for r in rate: ang.append(ang[-1] + r * k)
for j, c in enumerate(two.values()):
    for f, a in enumerate(ang):
        c.crown.rotation_euler = (0, 0, a * (1, -1)[j]); c.crown.keyframe_insert("rotation_euler", index=2, frame=f)


def wiggle(f, flip):
    d = 1 if (f // 3) % 2 == 0 else -1
    e = [0.6, 1.0, 0.8][f % 3]
    return dict(twist=0.30 * d * e, sway=0.13 * d * e, lean=0.16 * d * e, squash=[0.84, 0.95, 1.02][f % 3], pitch=-0.16,
                hands=((-1.6, 0, 0.55), (1.6, 0, 0.55)))


for f in parse(spec):
    s.frame_set(f)
    beat, q = divmod(f, FPB)
    bsdf.inputs["Base Color"].default_value = (*BG[(beat // 2) % 4], 1)
    punch = [0.30, 0.15, 0.05, 0, 0, 0][q]
    for j, (n, c) in enumerate(two.items()):
        x, fl_ = (-0.60, 0.60)[j], (1, -1)[j]
        yaw = 0
        if beat < 4: p = move_point(f, fl_)
        elif beat < 6:
            p = wiggle(f, fl_); t = f - 24
            yaw = math.pi * fl_ * (min(1, (t + 1) / 3) if t < 9 else 1 + min(1, (t - 8) / 3))
        else: p = move_jump(f - 36 + 12, fl_)     # +12: ends on the spinning jump
        c.pose(x=x, y=0, yaw=yaw, crown=None, crown_lift=0.05 if beat >= 6 else 0, **p)
    look.aim(cam, fl, (0, -9.0 + punch, 1.7), (0, 0, 0.92), 68, 150, roll=0.035 * (1 if beat % 2 else -1) * (beat >= 4))
    s.render.filepath = f"{out}/{f:04d}.png"
    bpy.ops.render.render(write_still=True)
