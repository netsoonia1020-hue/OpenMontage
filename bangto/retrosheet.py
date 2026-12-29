"""retrosheet.py OUTDIR hero|faces"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, retro
out, what = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
def shot(s, n): s.render.filepath = f"{out}/{n}.png"; bpy.ops.render.render(write_still=True)
if what == "hero":
    s, cam = retro.setup(); retro.rooftop()
    a, b = retro.Toy("tori"), retro.Toy("rella")
    a.pose(x=-0.60, yaw=0.10, lean=-0.06, hands=((-1.5, -0.4, 0.05), (1.5, -0.3, 0.30)))
    b.pose(x=0.60, yaw=-0.10, lean=0.05, hands=((-1.5, -0.3, 0.30), (1.4, -0.4, 1.0)))
    retro.aim(cam, (0, -8.6, 1.75), (0, 0, 0.92), 67); shot(s, "hero")
else:
    s, cam = retro.setup(180, 180); retro.rooftop()
    two = [retro.Toy("tori"), retro.Toy("rella")]
    for e in retro.EXPR:
        for c in two:
            c.expr(e)
            for q in two: q.pose(x=0 if q is c else 50, hands=((-1.5, -0.4, 0.15), (1.5, -0.4, 0.15)))
            retro.aim(cam, (0, -8.0, 1.2), (0, 0, 0.44), 200); shot(s, f"{c.kind}_{e}")
