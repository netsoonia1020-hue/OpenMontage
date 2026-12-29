import sys, math
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import look, characters as C, bpy
out, pct = sys.argv[1], int(sys.argv[2])
s, cam, fl = look.reset(1440, 1080, 40, pct)
# seamless cream backdrop
prof = [(-9, 0)] + [(1.2 + 1.6 * math.sin(a), 1.6 - 1.6 * math.cos(a)) for a in [i * math.pi / 24 for i in range(13)]] + [(2.8, 9)]
v = [(x, y, z) for y, z in prof for x in (-14, 14)]
C.mesh_obj("bg", v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)], C.mat("bg", (0.98, 0.72, 0.50), 0.9))
K = {k: C.Character(k) for k in C.KINDS}
p = C.Pigeon()
K["ul"].pose(x=-1.22, y=0); K["bang"].pose(x=0, y=-0.1, crown=0.3); K["to"].pose(x=1.13, y=-0.15, crown=0.9); p.pose(x=2.08, y=0, yaw=-0.25)
for i, k in enumerate(("scallion", "potato", "onion", "eggplant")):
    K[k].pose(x=-1.05 + i * 1.0, y=1.0, z=0.0, scale=0.92)
look.aim(cam, fl, (0.42, -9.5, 4.3), (0.42, 0.3, 0.66), 70, 150)
s.render.filepath = out; bpy.ops.render.render(write_still=True)
