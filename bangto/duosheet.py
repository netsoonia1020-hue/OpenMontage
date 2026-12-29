import sys, math
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import look, characters as C, duo, bpy
out, pct, mode = sys.argv[1], int(sys.argv[2]), sys.argv[3]
s, cam, fl = look.reset(1440, 1080 if mode == "front" else 720, 40, pct)
prof = [(-14, 0)] + [(1.6 + 1.6 * math.sin(a), 1.6 - 1.6 * math.cos(a)) for a in [i * math.pi / 24 for i in range(13)]] + [(3.2, 9)]
v = [(x, y, z) for y, z in prof for x in (-14, 14)]
C.mesh_obj("bg", v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)], C.mat("bg", (0.98, 0.72, 0.50) if mode == "front" else (0.62, 0.84, 0.80), 0.9))
if mode == "front":
    a, b = duo.Lead("tori"), duo.Lead("rella")
    a.pose(x=-0.68, yaw=0.10, hands=((-1.5, -0.6, 0.15), (1.5, -0.1, 0.15)))
    b.pose(x=0.68, yaw=-0.10, lean=0.05, hands=((-1.5, -0.4, 0.2), (1.3, -0.5, 0.95)))
    look.aim(cam, fl, (0, -9.0, 1.9), (0, 0, 0.60), 104, 150)
else:
    P = [duo.Lead(k, k + str(i)) for i, k in enumerate(("tori", "rella", "tori", "rella"))]
    P[0].pose(x=-2.0, yaw=math.pi + 0.55, lean=0.20, sway=0.08, hands=((-1.6, 0, 0.8), (1.6, 0, 0.2)))
    P[1].pose(x=-0.68, yaw=0.35, squash=0.80, lean=-0.18, hands=((-1.4, -0.3, 1.1), (1.5, -0.3, 0.1)), crown=0.5)
    P[2].pose(x=0.68, yaw=-0.25, squash=1.10, hop=0.22, hands=((-1.3, -0.2, 1.1), (1.3, -0.2, 1.1)), crown=0.4, crown_lift=0.10)
    P[3].pose(x=2.0, yaw=math.pi - 0.45, lean=-0.18, sway=-0.08, hands=((-1.6, 0, 0.2), (1.6, 0, 0.9)))
    look.aim(cam, fl, (0, -9.0, 1.9), (0, 0, 0.66), 58, 150)
s.render.filepath = out; bpy.ops.render.render(write_still=True)
