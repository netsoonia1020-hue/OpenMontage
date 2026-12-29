"""EP01 '저 내릴게요'. 150 BPM, 15 fps -> exactly 6 frames per beat, 26 beats, loops.

usage: ep01.py OUTDIR PERCENT SAMPLES FRAMES     FRAMES like 0-155 or 3,20,60 or 0-155:4:1 (every 4th from 1)
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import look, characters as C
from subway import Subway

FPS, FPB, TOTAL = 15, 6, 156
S2, S3, S4 = 30, 48, 144
X0 = Subway.X0
pi, sin, cos = math.pi, math.sin, math.cos


def lerp(a, b, t):
    t = max(0.0, min(1.0, t))
    return a + (b - a) * t


BOUNCE = [0.80, 0.90, 1.04, 1.10, 1.05, 0.93]       # squash per frame inside a beat
HOP = [0, 0.02, 0.09, 0.12, 0.08, 0.01]
DISCO = [(1, 0.35, 0.55), (0.35, 0.65, 1), (1, 0.75, 0.25), (0.45, 1, 0.65)]


# ---- choreography: every move returns Character.pose kwargs ----
def stand(f=0):
    return dict(squash=1.0 + 0.012 * sin(f * 0.5))


def move_point(f, flip=1):
    """꼭지춤 A: one hand circles over the spinning stalk, the other on the hip; hips swing."""
    b, k = divmod(f, FPB)
    side = flip * (1 if (b // 2) % 2 == 0 else -1)
    hip = flip * (1 if b % 2 == 0 else -1)
    a = f * 2 * pi / FPB
    up = (side * 1.15 + 0.35 * cos(a), -0.3 + 0.4 * sin(a), 1.25)
    dn = (-side * 1.6, -0.3, 0.20)
    h = (dn, up) if side > 0 else (up, dn)
    ease = [0.3, 0.8, 1.0, 1.0, 0.9, 0.6][k]
    foot = [(0, 0, 0, 0), (0, 0, 0, 0)]
    foot[0 if hip > 0 else 1] = (0, -0.05, 0.11 * (k in (2, 3, 4)), 0.1)
    return dict(squash=BOUNCE[k], sway=0.13 * hip * ease, lean=-0.24 * hip * ease, hands=h, feet=foot)


def move_twist(f, flip=1):
    """꼭지춤 B: arms stiff, whole body wrings left-right on every half beat."""
    k = f % FPB
    d = flip * (1 if (f // 3) % 2 == 0 else -1)
    e = [0.55, 1.0, 0.8][f % 3]
    z = 0.20 + 0.10 * (k % 3 == 0)
    return dict(squash=[0.86, 0.94, 1.0][f % 3], twist=0.62 * d * e, sway=0.09 * d * e, lean=0.10 * d,
                hands=((-1.7, -0.3 * d, z + 0.12), (1.7, 0.3 * d, z + 0.12)),
                feet=((0.03 * d, 0, 0.05 * (d > 0), 0.25 * d), (0.03 * d, 0, 0.05 * (d < 0), -0.25 * d)))


def move_jump(f, flip=1):
    """꼭지춤 C: helicopter take-off. Arms up, hop each beat, quarter turn, land square."""
    b, k = divmod(f, FPB)
    h = [0, 0.16, 0.34, 0.40, 0.28, 0.08][k]
    w = 0.25 * (1 if b % 2 else -1) * flip
    turn = flip * 2 * pi * lerp(0, 1, (k + 1) / 6) if b % 4 == 3 else 0
    return dict(squash=[0.72, 1.02, 1.12, 1.10, 1.04, 0.90][k], hop=h, lean=w * 0.6, twist=turn,
                hands=((-1.35 + w, -0.2, 1.05), (1.35 + w, -0.2, 1.05)),
                feet=((-0.07 * (h > .1), 0, 0, 0), (0.07 * (h > .1), 0, 0, 0)))


def crowd_move(f, i):
    k = (f + (i % 2) * 3) % FPB
    s = 1 if ((f + i * 6) // FPB) % 2 else -1
    return dict(squash=[0.86, 0.94, 1.03, 1.06, 1.02, 0.94][k], lean=0.13 * s, sway=0.08 * s,
                hands=((-1.45, -0.2, 1.0 if s > 0 else 0.15), (1.45, -0.2, 0.15 if s > 0 else 1.0)))


def crown_table():
    """angle of the stalk for every frame. Still -> creeping -> helicopter."""
    ang, a = [], 0.35
    for f in range(TOTAL + 1):
        ang.append(a)
        if f >= 46:
            v = 1.75
        elif f >= 35:
            v = 0.10 + 1.65 * ((f - 35) / 11) ** 2
        else:
            v = 0.0
        a += v
    return ang


class Episode:
    def __init__(self, pct, samples):
        self.s, self.cam, self.fl = look.reset(432, 768, samples=samples, scale=pct)
        self.set = Subway()
        self.tri = {k: C.Character(k) for k in ("ul", "bang", "to")}
        self.crowd = [C.Character(k) for k in ("scallion", "potato", "onion", "eggplant")]
        self.pig = C.Pigeon()
        self.s.render.use_motion_blur = True
        self.s.render.motion_blur_shutter = 0.45
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
        for j, c in enumerate(self.tri.values()):
            for f, a in enumerate(crown_table()):
                c.crown.rotation_euler = (0, 0, a * (1, 1, -1)[j] + j)
                c.crown.keyframe_insert("rotation_euler", index=2, frame=f)

    def trio(self, f, fn, pos, **kw):
        for i, (k, c) in enumerate(self.tri.items()):
            p = dict(fn(f, (1, 1, -1)[i]))
            x, y = pos[k]
            p.update(x=x, y=y, crown=None, crown_lift=0.06 if f >= 46 else 0.0, **kw)
            c.pose(**p)

    def people(self, f, dance, inside=True):
        """Four vegetables: a bench row behind the trio, or bystanders seen through the doors."""
        for i, c in enumerate(self.crowd):
            p = crowd_move(f, i) if dance else stand(f + i * 3)
            if inside:
                c.pose(x=X0 + (-1.14, -0.40, 0.42, 1.16)[i], y=0.88, z=0.45, crown=0, **p)
            else:
                x, y = [(-0.62, -1.7), (0.52, -1.9), (-0.02, -2.5), (0.95, -2.6)][i]
                c.pose(x=x, y=y, yaw=pi, crown=0, **p)

    def frame(self, f):
        s = self.s
        s.frame_set(f)
        A = lambda loc, tgt, lens, power, **k: look.aim(self.cam, self.fl, loc, tgt, lens, power, **k)
        IN = dict(box=(-1.3, 1.15, 3.2))
        line = dict(ul=(X0 - 0.80, -0.12), bang=(X0, -0.38), to=(X0 + 0.78, -0.30))
        perch = dict(x=X0 + 1.98, y=0.80, z=0.45)
        self.pig.pose(yaw=-0.1, **perch)
        if f < S2:                                   # A. doors shut in their faces
            op = 1.0 if f < 11 else lerp(1.0, 0.0, (f - 10) / 5)
            shake = {15: 0.05, 16: -0.04, 17: 0.02}.get(f, 0)
            go = max(0, f - 21)
            self.set.pose(opening=op, exterior=True, sway=0.02 * go)
            step = lerp(-0.42, 0, (f - 2) / 6)
            for i, (k, c) in enumerate(self.tri.items()):
                x = {"ul": 0.54, "bang": 0.0, "to": -0.55}[k]
                y = {"ul": -0.08, "bang": 0.72, "to": -0.02}[k] + step * (1 if k == "bang" else 0.5)
                p = stand(f)
                if k == "bang" and f < 15:
                    p["hands"] = ((-1.6, -0.1, 0.2), (1.2, -0.3, 1.0 + 0.25 * (f % 2)))
                if 2 <= f < 9:
                    p["squash"] = [0.92, 1.06][(f + i) % 2]
                    p["lean"] = 0.09 * (1 if (f + i) % 4 < 2 else -1)
                if f >= 15:
                    p["squash"] = {15: 0.80, 16: 1.10, 17: 0.95}.get(f, 1.0)
                c.pose(x=x, y=y, yaw=pi, crown=None, **p)
            self.people(f, False, inside=False)
            dx = 0.030 * go * go
            A((dx, 6.4 - 0.04 * min(f, 15), 1.25 + shake), (dx, 1.0, 0.92 + shake), 45, 210, roll=shake * 0.4)
        elif f < S3:                                 # B. silence. the stalk begins to turn
            g = f - S2
            self.set.pose(t=f / FPS, sway=0.05 * sin(f * 0.6))
            tremble = 0.030 * (1 if f % 2 else -1) if f >= 40 else 0
            self.trio(f, lambda ff, fl: dict(stand(0), lean=tremble, squash=1 - 0.018 * max(0, f - 40)), line)
            self.people(f, False)
            z = lerp(0, 1, (g - 6) / 11) ** 2
            A((X0, lerp(-4.3, -3.3, z), 0.95), (X0, 0, lerp(0.72, 0.62, z)), 45, 105, **IN)
        elif f < S4:                                 # C. dance
            d = f - S3
            bar, r = divmod(d, 24)
            beat = d // FPB
            col = [DISCO[beat % 4], DISCO[(beat + 2) % 4]] if bar >= 1 else None
            self.set.pose(t=f / FPS, sway=0.22 * sin(d * 2 * pi / 12), color=col, level=3.0 if col else 1.2)
            punch = [0.16, 0.08, 0.03, 0, 0, 0][d % FPB]
            if bar == 0:
                self.trio(d, move_point, line)
                self.people(f, False)
                A((X0, -5.9 + punch, 1.05), (X0, 0, 0.88), 45, 120, **IN)
            elif bar == 1:
                self.trio(d, move_point, line)
                self.people(d, True)
                a = lerp(-0.26, 0.26, r / 23)
                A((X0 + 6.3 * sin(a), -6.3 * cos(a) + punch, 1.45), (X0, 0.2, 0.92), 45, 105, **IN)
            elif bar == 2:
                who, x = ("to", 0.78) if r < 12 else ("ul", -0.80)
                self.trio(d, move_twist, line)
                self.people(d, True)
                A((X0 + x, -3.7 + punch, 0.75), (X0 + x * 0.97, 0, 0.60), 45, 95, roll=0.10 * (1 if r < 12 else -1), **IN)
            else:
                self.trio(d, move_jump, line)
                self.people(d, True)
                A((X0, -6.1 + punch * 1.6, 0.80), (X0, 0.1, 1.00), 45, 110, roll=0.06 * (1 if beat % 2 else -1), **IN)
        else:                                        # D. 마토 approves
            g = f - S4
            self.set.pose(t=f / FPS, sway=0.05 * sin(f))
            self.trio(f, move_jump, {k: (v[0] - 6, v[1]) for k, v in line.items()})
            self.people(f, False)
            bob = [0, 0, 1, 0.9, 0.35, 0, 0, 0, 1, 0.9, 0.35, 0][g]
            self.pig.pose(yaw=-0.06, bob=bob, **perch)
            A((perch["x"], -3.0, 1.25), (perch["x"], 0.8, 1.10), 45, 95, **IN)


def parse(spec):
    if "," in spec or spec.isdigit():
        return [int(x) for x in spec.split(",")]
    rng, *rest = spec.split(":")
    a, b = map(int, rng.split("-"))
    step, off = (int(rest[0]), int(rest[1])) if rest else (1, 0)
    return list(range(a + off, b + 1, step))


if __name__ == "__main__":
    out, pct, smp, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    os.makedirs(out, exist_ok=True)
    ep = Episode(pct, smp)
    for f in parse(spec):
        p = f"{out}/{f:04d}.png"
        if os.path.exists(p):
            continue
        ep.frame(f)
        ep.s.render.filepath = p
        bpy.ops.render.render(write_still=True)
