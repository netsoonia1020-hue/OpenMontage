"""What every episode shares: real in-between frames (15 poses a second -> 60 pictures) and the finishing pass.

class Tween(out, shots, which).run(frames, pose)   pose(f) sets the scene for pose f
finish(src, out, font, capfont, part, look)          look = dict of per-episode functions and lists, see reel02.py"""
import math, os, glob
sin = math.sin


def spline(p, a, b, n, t):                                               # Catmull-Rom, a little tighter so squashes do not overshoot
    m0, m1 = (b - p) * .42, (n - a) * .42; t2, t3 = t * t, t * t * t
    return a * (2 * t3 - 3 * t2 + 1) + m0 * (t3 - 2 * t2 + t) + b * (3 * t2 - 2 * t3) + m1 * (t3 - t2)


class Tween:
    """Follows every joint, lamp and lens through four neighbouring poses. Shots start at the frames in `shots`; the last pose of a shot is carried on, not blended into the next."""
    def __init__(self, scene, out, shots, which=""): self.s, self.out, self.shots, self.which, self.memo = scene, out, set(shots), which, {}

    def state(self):
        import bpy
        D = {}
        for o in bpy.data.objects:
            D[o.name] = [o.location.copy(), o.rotation_euler.to_quaternion(), o.scale.copy(), [tuple(p.co) for q in o.data.splines for p in q.bezier_points] if o.type == "CURVE" else None,
                         (o.data.energy, tuple(o.data.color)) if o.type == "LIGHT" else (o.data.lens,) if o.type == "CAMERA" else None]
        return D

    def shot(self, f): return max(q for q in self.shots if q <= f)

    def extend(self, A, B):
        D = {}
        for k, a in A.items():
            b = B[k]; q = b[1].copy(); q = -q if a[1].dot(q) < 0 else q
            D[k] = b if (b[0] - a[0]).length > 1.5 and k != "cam" else [b[0] * 2 - a[0], q * 2 - a[1], b[2] * 2 - a[2], [tuple(2 * j - i for i, j in zip(x, y)) for x, y in zip(a[3], b[3])] if a[3] else None, (b[4][0], b[4][1]) if len(b[4] or ()) == 2 else (2 * b[4][0] - a[4][0],) if b[4] else None]
        return D

    def between(self, P, A, B, N, t):
        import bpy
        for o in bpy.data.objects:
            p, a, b, n = P[o.name], A[o.name], B[o.name], N[o.name]; far = 1e9 if o.type == "CAMERA" else o.get("far", 1.5)
            L = [q[0].copy() for q in (p, a, b, n)]
            if (L[2] - L[1]).length > far: continue                                        # parked or wrapped round, not moving
            if (L[0] - L[1]).length > far: L[0], p = L[1], a
            if (L[3] - L[2]).length > far: L[3], n = L[2], b
            Q = [q[1].copy() for q in (p, a, b, n)]
            for i in (1, 2, 3):
                if Q[i - 1].dot(Q[i]) < 0: Q[i].negate()
            o.location = spline(*L, t); o.scale = spline(p[2], a[2], b[2], n[2], t)
            if max((Q[1] - q).magnitude for q in Q) > 1e-6: r = type(Q[0])([spline(*c, t) for c in zip(*Q)]); r.normalize(); o.rotation_euler = r.to_euler(o.rotation_euler.order)
            if a[3]:
                for h, *c in zip([h for z in o.data.splines for h in z.bezier_points], p[3], a[3], b[3], n[3]): h.co = [spline(*q, t) for q in zip(*c)]
            if o.type == "LIGHT": o.data.energy = max(0, a[4][0] + (b[4][0] - a[4][0]) * t); o.data.color = [i + (j - i) * t for i, j in zip(a[4][1], b[4][1])]
            if o.type == "CAMERA": o.data.lens = spline(p[4][0], a[4][0], b[4][0], n[4][0], t)

    def run(self, frames, pose):
        import bpy
        snap = lambda f: (pose(f), self.state())[1]
        for f in frames:
            if not self.which: pose(f); self.s.render.filepath = f"{self.out}/{f:04d}.png"; bpy.ops.render.render(write_still=True); continue
            todo = [c for c in self.which if not os.path.exists(f"{self.out}/{f:04d}{c}.png")]
            if not todo: continue
            same = lambda g: g >= 0 and self.shot(g) == self.shot(f)
            P = snap(f - 1) if same(f - 1) else None; B = snap(f + 1) if same(f + 1) else None; N = snap(f + 2) if B and same(f + 2) else None; A = snap(f)
            B = B or (self.extend(P, A) if P else A); N = N or self.extend(A, B); P = P or self.extend(B, A)
            for c in todo: self.between(P, A, B, N, "_abc".index(c) / 4); self.s.render.filepath = f"{self.out}/{f:04d}{c}.png"; bpy.ops.render.render(write_still=True); 


def when(name): return int(name[:4]) + {"a": .25, "b": .5, "c": .75}.get(name[4], 0)


def finish(src, out, font, capfont, part, L):
    """L: w (render width, if not 360), vig (edge darkening), safe (highest and lowest bubble centre, side margin: Instagram covers the top 270 and the bottom 400), confetti (how many: party, big), haze(f), mood(f) -> sad|cold|party|big|day, shake{f: px}, flash{f: 0-1}, cuts(set), notes[(f, x, y)], captions, subs, hud(draw, f, pixelfont)"""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import retro
    PAL = [(255, 84, 120), (40, 190, 164), (255, 206, 60), (120, 96, 250), (70, 170, 255)]; os.makedirs(out, exist_ok=True); k_, n_ = map(int, part.split("/")); rr = lambda i, k: (sin(i * 127.1 + k * 311.7) * 43758.5453) % 1
    fn = ImageFont.truetype(font, 48 if not L.get("w") else L["w"] * 48 // 360 // 24 * 24)
    for p in sorted(glob.glob(src + "/*.png"))[k_::n_]:
        nm = os.path.basename(p); f = when(nm); g = int(f); mood = L["mood"](f); im = retro.finish(Image.open(p), L["haze"](f), 1, 64)
        a = np.asarray(im, np.float32); h, w = a.shape[:2]; Z = 1080 // w; v_ = w / 360; yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; sh = L["shake"].get(g, 0)
        if sh: a = np.stack([np.roll(a[..., 0], round(sh * v_), 1), a[..., 1], np.roll(a[..., 2], -round(sh * v_), 1)], 2)
        a = a * (1 - (.30 if mood in ("sad", "build") else L.get("vig", .10)) * np.clip((xx ** 2 * .8 + yy ** 2 * .9 - .55), 0, 1))[..., None]
        F = L["flash"]; fl = F.get(g, 0) * (1 - f % 1) + (F.get(g + 1, 0) * (f % 1) if g + 1 not in L["cuts"] else 0); a = a + (255 - a) * fl
        l = a.mean(2, keepdims=True) / 255; sat = dict(sad=.80, cold=.90, party=1.16, big=1.16).get(mood, 1.08); tint = np.array(dict(sad=(-16, -2, 20), cold=(-8, -4, 14)).get(mood, (0, 0, 0)), np.float32)
        a = l * 255 + (a - l * 255) * sat + tint * (1 - abs(2 * l - 1)) + np.array((3, -3, 9), np.float32) * np.clip(.5 - l, 0, .5) * 2 + np.array((5, 2, -5), np.float32) * np.clip(l - .5, 0, .5) * 2
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.fontmode = "1"
        if mood in ("party", "big"):
            for i in range((L.get("confetti") or (80, 120))[mood == "big"]):
                q = f + 40 * rr(i, 3); y = (rr(i, 1) * h + q * (5 + 5 * rr(i, 2)) * v_) % (h + 20) - 10; x = (rr(i, 4) * w + 9 * v_ * sin(q * .3 + i)) % w; b = round((3 + (i % 3)) * v_); fl2 = (int(q) + i) % 4
                d.rectangle((int(x), int(y), int(x) + (b if fl2 else 1), int(y) + b + (fl2 == 0)), fill=PAL[i % 5])
        for i, (f0, x0, y0) in enumerate(L["notes"]):
            q = f - f0
            if 0 <= q < 8:
                m = Image.new("L", im.size); d2 = ImageDraw.Draw(m); d2.fontmode = "1"; d2.text(((x0 + 8 * (1 if (q // 2) % 2 else -1)) * v_, int((y0 - 14 * q + q * q) * v_)), "♪", font=fn, fill=255)
                im.paste((255, 255, 255), (0, 0), m.filter(ImageFilter.MaxFilter(5))); im.paste(PAL[i % 5], (0, 0), m)
        im = im.resize((w * Z, h * Z), Image.NEAREST); d = ImageDraw.Draw(im)
        def line(t, y, size, col, q=9.0, dx=0, dy=0):                       # round, plain, readable. pops in
            z = size * (1 - .45 * math.exp(-1.1 * q) * math.cos(1.5 * q)); d.text((im.width / 2 + dx, y * 3 + 54 + dy), t, font=ImageFont.truetype(capfont, max(8, round(z))), fill=col, anchor="mm", stroke_width=round(z * .11), stroke_fill=(26, 14, 16))
        for n_b, (a_, b_, t, T) in enumerate(L.get("bubbles", [])):          # what the furniture has to say for itself
            if a_ <= f < b_:
                p0 = T[g]; p1 = T.get(g + 1, p0) if g + 1 < b_ and abs(T.get(g + 1, p0)[0] - p0[0]) < 60 else p0; x, y = (i + (j - i) * (f % 1) for i, j in zip(p0[:2], p1[:2])); q = f - a_; dn = len(p0) > 2 and p0[2]
                k = 1 - .6 * math.exp(-1.2 * q) * math.cos(1.6 * q); z = max(8, round(76 * k)); ft = ImageFont.truetype(capfont, z); bw = d.textlength(t, font=ft) / 2 + 34 * k; bh = z * .5 + 24 * k
                X, Y_ = x * Z, y * Z; lo, hi, mg = L.get("safe", (500, 1560, 26)); lo = max([lo] + [y_ * 3 + 54 + 150 for c0, c1, _, y_, _ in L["captions"] if c0 <= f < c1 and y_ < 300]) if "safe" in L else lo
                cx = min(max(X, bw + mg), im.width - bw - mg); cy = min(max(Y_ + (bh + 46 if dn else -bh - 46), lo), hi) + (6 * math.sin(f * 2 * math.pi / 6) if not L.get("confetti") else 0); tx = min(max(X, cx - bw + 50), cx + bw - 50); ink = (26, 14, 16)
                tail = [(tx - 26, cy + bh - 8), (tx + 26, cy + bh - 8), (min(max(X, tx - 60), tx + 60), cy + bh + 44)]
                if dn: tail = [(a, 2 * cy - b) for a, b in tail]
                d.polygon([(a + (8 if i == 1 else -8 if i == 0 else 0), b + (0 if i < 2 else 12)) for i, (a, b) in enumerate(tail)] if not dn else [(tail[0][0] - 8, tail[0][1]), (tail[1][0] + 8, tail[1][1]), (tail[2][0], tail[2][1] - 12)], fill=ink); d.rounded_rectangle((cx - bw, cy - bh, cx + bw, cy + bh), radius=bh * .72, fill=(255, 255, 255), outline=ink, width=8); d.polygon(tail, fill=(255, 255, 255))
                d.text((cx, cy), t, font=ft, fill=ink, anchor="mm")
        if L.get("hud"): L["hud"](d, f, font)
        for a_, b_, t, y, col in L["captions"]:
            if a_ <= f < b_: loud = t.endswith("!!!"); line(t, y, 132 if loud else 112, col, f - a_, 7 * sin(f * 3.1) * loud, 7 * sin(f * 4.3 + 1) * loud)
        for a_, b_, t, y in L["subs"]:
            if a_ <= f < b_: line(t, y - 2, 68, (255, 190, 180))
        im.save(f"{out}/{nm}", compress_level=1)
