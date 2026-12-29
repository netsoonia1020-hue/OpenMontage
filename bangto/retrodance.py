"""retrodance.py OUTDIR FRAMES : 16-beat loop. point / bum / 아련 (fake flashback in heavy haze) / take-off."""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPB = 6


def haze_at(f):
    """How milky each frame is. Swells for the flashback, snaps back on the tongue."""
    if 48 <= f < 69: return 0.75 + 1.05 * min(1, (f - 47) / 5)
    return 0.75


if __name__ == "__main__":
    import bpy, retro
    from ep01 import move_point, move_jump, parse
    from moves import wiggle
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    s, cam = retro.setup(samples=32); retro.rooftop()
    two = [retro.Toy("tori"), retro.Toy("rella")]
    rate = [0.0] * 12 + [0.5] * 12 + [0.8] * 24 + [0.12] * 21 + [0.9] * 27
    k = 2 * math.pi * round(sum(rate) / (2 * math.pi)) / sum(rate)
    for f in parse(sys.argv[2]):
        beat, q = divmod(f, FPB)
        spin = sum(rate[:f]) * k
        punch = [0.35, 0.16, 0.05, 0, 0, 0][q]
        loc, tgt, lens, roll = (0, -8.6 + punch, 1.75), (0, 0, 0.92), 67, 0.0
        for j, c in enumerate(two):
            x, fl, yaw = (-0.56, 0.56)[j], (1, -1)[j], 0
            if beat < 4: p, e = move_point(f, fl), "smug"
            elif beat < 8:
                t = f - 24
                p, e = wiggle(f, fl), "smug"
                yaw = math.pi * fl * (min(1, (t + 1) / 4) if t < 20 else 1 + min(1, (t - 19) / 4)); roll = 0.03 * (1 if beat % 2 else -1)
            elif beat < 12:
                t = f - 48
                e = "tongue" if f >= 69 else "sorry"
                p = dict(lean=0.07 * fl * math.sin(t / 24 * math.pi), squash=1 if f < 69 else 0.90, pitch=-0.04, hands=((-1.0, -1.0, 0.18), (1.0, -1.0, 0.18)))
                yaw = -0.16 * fl
            else: p, e = move_jump(f - 72, fl), "proud"
            c.expr(e); c.pose(x=x, yaw=yaw, crown=spin * fl, crown_lift=0.05 if beat >= 12 else 0, **p)
        if 8 <= beat < 12:
            t = f - 48; w = 0 if t < 11 else 1
            tx = (-0.58, 0.58)[w]
            loc, tgt, lens, roll = (tx * 0.6, -8.4, 1.05), (tx, 0, 0.56), 138 + 1.4 * (t % 11 if t < 21 else 14), 0
        retro.aim(cam, loc, tgt, lens, roll)
        s.render.filepath = f"{out}/{f:04d}.png"
        bpy.ops.render.render(write_still=True)
