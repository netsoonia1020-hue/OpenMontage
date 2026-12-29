"""Set for EP01: a subway where everything dances. Every prop has its own pivot; dance(f, amount) moves them all.
Two places in one scene: the inside of the car around x=0, the platform side around x=EX."""
import math
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFont
import retro, smile
from retro import T, box, lathe, ball, uv_mesh, fbm, ramp, speck, to_image, material, empty, tube, set_tube

EX = 60.0
sin, cos, pi = math.sin, math.cos, math.pi
SEATS = [-1.62, -1.08, -0.54, 0.0, 0.54, 1.08, 1.62]
STRAPS = [-1.5, -0.9, -0.3, 0.3, 0.9, 1.5]


def words(name, lines, size, bg, fg, font, big=24):
    w, h = size
    im = Image.new("RGB", size, bg); d = ImageDraw.Draw(im); d.fontmode = "1"
    ft = ImageFont.truetype(font, big); y = (h - big * len(lines) * 1.15) / 2
    for k, t in enumerate(lines):
        d.text(((w - d.textlength(t, font=ft)) / 2, y), t, font=ft, fill=fg[k % len(fg)] if isinstance(fg, list) else fg); y += big * 1.15
    n = (fbm(h, w, (4, 8), 4, 31)[..., None] - 0.5) * 22
    return material("m_" + name, to_image(name, np.clip(np.asarray(im, float) + n, 0, 255).astype(np.uint8)), 0.6)


def mk(name, arr, **kw):
    return bpy.data.materials.get("m_" + name) or material("m_" + name, to_image(name, np.clip(arr, 0, 255).astype(np.uint8)), **kw)


def tint(name, lo, hi, seed, grid=(6, 6), specks=0, size=(128, 128), **kw):
    h, w = size
    a = ramp(fbm(h, w, grid, 5, seed), (0, lo), (1, hi))
    if specks: a -= speck(h, w, specks, 1.0, seed + 1) * 50
    return mk(name, a, **kw)


def glass():
    m = bpy.data.materials.get("m_glass")
    if m: return m
    m = bpy.data.materials.new("m_glass"); m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    tr, em, mx = N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeEmission"), N.new("ShaderNodeMixShader")
    em.inputs[0].default_value = (0.75, 0.88, 1, 1); mx.inputs[0].default_value = 0.16
    L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    return m


class Metro:
    def __init__(self, font, dusk=False, morning=False):
        # Colour plan. The leads are red, so the room is the opposite: 60 % cyan walls, 30 % lilac and cream floor,
        # 10 % loud accents (yellow poles, rainbow seats and rings). Warm colours come forward, cool ones step back.
        self.morning = morning
        if morning:
            tint("wallp", (92, 194, 216), (134, 218, 230), 41, rough=.6); tint("walllo", (44, 138, 178), (74, 168, 200), 52, rough=.6); tint("ceil", (255, 226, 208), (255, 240, 226), 53, rough=.7)
            tint("steel", (255, 196, 60), (255, 224, 116), 42, (2, 20), rough=.3, spec=.7); tint("line2", (0, 164, 84), (30, 196, 112), 44, rough=.4)
            q = 256; yy, xx = np.mgrid[0:q, 0:q]; n_ = (fbm(q, q, (8, 8), 4, 43)[..., None] - .5) * 18
            def chips(base, seed): return np.array(base, float) + n_ - speck(q, q, 420, .9, seed) * np.array((40, 52, 16)) + speck(q, q, 420, .9, seed + 5) * np.array((26, 26, 26))      # speckled vinyl, like every line in Seoul
            mk("lino", chips((224, 210, 242), 44), rough=.3, spec=.5); mk("lino2", chips((176, 158, 222), 46), rough=.35, spec=.5); mk("lino3", chips((255, 150, 182), 48), rough=.4, spec=.4)
            seam = (np.minimum(yy % 128, 127 - yy % 128) < 2)[..., None] | (np.minimum(xx % 128, 127 - xx % 128) < 2)[..., None]; mk("granite", np.where(seam, (176, 166, 200), chips((226, 218, 236), 50)), rough=.45, spec=.4)
            pan = ramp(fbm(q, q, (6, 6), 5, 41), (0, (92, 194, 216)), (1, (134, 218, 230))); pan[:, :3] *= .72; pan[:, 3:5] = np.minimum(255, pan[:, 3:5] + 34); bpy.data.materials.remove(bpy.data.materials["m_wallp"]); mk("wallp", pan, rough=.55)      # wall panels with seams
            tint("body", (176, 210, 228), (194, 224, 240), 55, (48, 2), rough=.3, spec=.8); tint("band", (0, 164, 84), (24, 192, 108), 56, rough=.4)      # brushed steel, line 2 green
        self.dusk = dusk
        self.wall = tint("wallp", (196, 200, 196), (228, 230, 224), 41, specks=30, rough=0.6)
        self.steel = tint("steel", (150, 156, 164), (214, 220, 226), 42, (2, 20), rough=0.25, spec=0.8)
        self.floor = tint("lino", (118, 122, 126), (160, 162, 162), 43, specks=900, size=(256, 256), rough=0.45, spec=0.5)
        self.green = tint("line2", (28, 142, 78), (60, 182, 104), 44, rough=0.4)
        self.cloth = tint("cloth", (34, 92, 128), (66, 142, 172), 45, (30, 30), rough=0.95)
        self.dark = tint("dark", (34, 36, 42), (58, 60, 68), 46, rough=0.7)
        self.low = bpy.data.materials.get("m_walllo") or self.wall; self.sky = bpy.data.materials.get("m_ceil") or self.wall
        self._inside(font)
        self._outside(font)

    # ---- inside ----
    def _inside(self, font):
        box("in_floor", (12, 16, 0.2), (0, -5.9, -0.1), self.floor, 1.6)
        if self.morning:
            m2, m3 = bpy.data.materials["m_lino2"], bpy.data.materials["m_lino3"]
            box("fl_seat", (12, 1.5, .012), (0, 1.15, .003), m2, 1.6); box("fl_edge", (12, .05, .014), (0, .39, .004), self.steel, 1); box("fl_far", (12, 1.3, .012), (0, -4.3, .003), m2, 1.6); box("fl_edge2", (12, .05, .014), (0, -3.64, .004), self.steel, 1)
            box("fl_mat", (.58, .74, .016), (-1.62, .55, .006), m3, 1)                 # the pink mat in front of the pink seat
        self.back = empty("in_back"); self.back.location = (0, 1.75, 0)
        b = self.back
        box("bk_low", (9, 0.1, 1.22), (0, 0.05, 0.61), self.low, 1.5, b)
        if self.morning: box("bk_line", (9, 0.03, 0.09), (0, -0.01, 1.20), self.steel, 1, b); box("bk_line2", (9, 0.03, 0.07), (0, -0.01, 2.20), self.green, 1, b)
        box("bk_top", (9, 0.1, 1.40), (0, 0.05, 2.86), self.wall, 1.5, b)
        for i, x in enumerate((-4.0, -1.66, 1.66 - 1.66, 1.66, 4.0)):
            if i != 2: box(f"bk_p{i}", (0.30 if abs(x) < 3 else 1.6, 0.1, 0.94), (x, 0.05, 1.69), self.wall, 1.5, b)
        box("bk_mid", (0.16, 0.12, 1.0), (0, 0.04, 1.70), self.steel, 1, b)
        smile.put("car", 0, -.02, 3.06 if self.morning else 2.66, .92 if self.morning else 1.15, b); self._fittings(font, b) if self.morning else None                                    # the carriage itself
        # the city outside, sliding past
        h, w = 192, 1024
        rng = np.random.default_rng(5)
        a = np.repeat(ramp(np.linspace(0, 1, h), (0, (120, 176, 238)), (1, (222, 234, 242)))[:, None], w, 1)
        if self.dusk: a = np.repeat(ramp(np.linspace(0, 1, h), (0, (98, 92, 168)), (.45, (232, 128, 132)), (.8, (255, 178, 104)), (1, (255, 214, 140)))[:, None], w, 1)
        if self.morning: a = np.repeat(ramp(np.linspace(0, 1, h), (0, (96, 176, 250)), (.40, (176, 212, 250)), (.72, (255, 214, 206)), (1, (255, 232, 180)))[:, None], w, 1)      # eight o'clock: blue above, peach where the sun is
        if self.morning: a = self._river(a, h, w)
        x = w if self.morning else 0
        while x < w:
            bw, bh = int(rng.integers(34, 90)), int(rng.integers(50, 140)); c = np.array([(196, 128, 104), (204, 200, 188), (150, 166, 186), (222, 190, 140)][rng.integers(4)], float)
            if self.dusk: c = np.array([(92, 62, 112), (116, 72, 110), (74, 66, 122), (134, 84, 108)][rng.integers(4)], float)
            if self.morning: c = np.array([(255, 142, 122), (255, 196, 92), (168, 140, 236), (250, 158, 196), (255, 238, 214), (108, 196, 186)][rng.integers(6)], float)
            a[h - bh:, x:x + bw] = c * (0.92 + 0.12 * rng.random())
            for yy in range(h - bh + 8, h - 8, 18):
                for xx in range(x + 7, min(w, x + bw) - 10, 16): a[yy:yy + 9, xx:xx + 8] = ((255, 222, 140) if rng.random() < .45 else c * 0.8) if self.dusk else np.array((255, 250, 226)) if self.morning and (xx + yy) % 3 else c * 0.62 + np.array((40, 56, 80))
            if self.morning and bw > 40 and x + bw < w:                                 # the neighbours are in a good mood too
                fc = smile.draw(("smile", "laugh")[int(x) % 2])[::2, ::2]; fh, fw = fc.shape[:2]; y0, x0 = h - bh + 6, x + (bw - fw) // 2; a[y0:y0 + fh + 4, x + 3:x + bw - 3] = c; z_ = a[y0:y0 + fh, x0:x0 + fw]; z_[fc[..., 3] > 0] = fc[..., :3][fc[..., 3] > 0]
            x += bw + int(rng.integers(0, 14))
        city = mk("city", a, emit=True, haze=0.25 if self.dusk or self.morning else 0.8)
        self.city = [uv_mesh(f"city{i}", [(0, 4.6, -0.6), (32, 4.6, -0.6), (32, 4.6, 4.4), (0, 4.6, 4.4)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], city) for i in (0, 1)]
        for q in self.city: q.visible_shadow = not self.dusk
        # ceiling with light panels
        c = self.ceil = box("in_ceil", (9, 9.0, 0.1), (0, -2.65, 3.62), self.sky, 1.5); c.visible_shadow = c.visible_diffuse = c.visible_glossy = False      # seen by the camera only
        self.lamps_o = []
        self.lamp = mk("lamp", np.full((8, 8, 3), 250.0), emit=True, haze=0)
        for i, x in enumerate((-1.2, 1.2)):
            o = box(f"lamp{i}", (1.7, 0.35, 0.05), (x, 0.2, 3.55), self.lamp); o.visible_shadow = False; self.lamps_o.append(o)
        # seven separate seats
        self.seats = []
        RB = [(255, 120, 170), (255, 146, 58), (255, 206, 62), (70, 198, 134), (60, 158, 246), (138, 104, 244), (250, 84, 96)]
        for i, x in enumerate(SEATS):
            ch = np.array(RB[i], float); seat_m = tint(f"seat{i}", ch * .90, np.minimum(255, ch * 1.0 + 24), 60 + i, (30, 30), rough=.95) if self.morning else self.cloth
            q = empty(f"seat{i}"); q.location = (x, 1.35, 0)
            box(f"st_leg{i}", (0.40, 0.34, 0.26), (0, 0.10, 0.13), self.steel, 1, q)
            for nm, sz, lo in (("c", (0.50, 0.62, 0.17), (0, 0, 0.35)), ("b", (0.50, 0.15, 0.58), (0, 0.28, 0.72))):
                o = box(f"st_{nm}{i}", sz, lo, seat_m, 0.5, q)
                bv = o.modifiers.new("b", "BEVEL"); bv.width, bv.segments = 0.06, 2
            smile.put(f"seat{i}", 0, .185, .79, .38, q); self.seats.append(q)
        # overhead rail with hanging straps
        self.rail = tube("rail", 0.028, self.steel, 5); self.rail.data.bevel_resolution = 1
        self.straps = []
        for i, x in enumerate(STRAPS):
            q = empty(f"strap{i}")
            box(f"sp_b{i}", (0.055, 0.02, 0.42), (0, 0, -0.21), T("cheese"), 0.5, q)
            v, f, uv, n, m = [], [], [], 14, 6                     # chunky ring
            for a in range(n):
                for k in range(m):
                    r = 0.120 + 0.030 * cos(2 * pi * k / m); v.append((r * cos(2 * pi * a / n), 0.030 * sin(2 * pi * k / m), -0.53 + r * sin(2 * pi * a / n)))
                    f.append((a * m + k, a * m + (k + 1) % m, ((a + 1) % n) * m + (k + 1) % m, ((a + 1) % n) * m + k)); uv.append(((0, 0), (1, 0), (1, 1), (0, 1)))
            uv_mesh(f"sp_r{i}", v, f, uv, tint(f"ring{i}", np.array(RB[(i * 2) % 7], float) * .94, np.minimum(255, np.array(RB[(i * 2) % 7], float) + 26), 47 + i, rough=.35, spec=.5) if self.morning else tint("ring", (236, 170, 40), (255, 214, 90), 47, rough=0.4), q)
            if self.morning: ch = np.array(RB[(i * 2) % 7], float); o = ball(f"sp_f{i}", (.108, .012, .108), tint(f"ringf{i}", ch * .45 + 140, np.minimum(255, ch * .45 + 150), 80 + i, rough=.6), q, (0, .008, -.53)); smile.put(f"strap{i}", 0, -.034, -.53, .19, q)
            self.straps.append(q)
        # two poles that go to jelly
        self.poles = [tube(f"pole{i}", 0.036, self.steel, 7) for i in (0, 1)]
        for p in self.poles: p.data.bevel_resolution = 1
        # adverts and the sign
        self.ads = []
        for i, (x, ln, bg, fg) in enumerate(((-1.12, ["급구", "춤출 토마토"], (255, 226, 120), [(200, 30, 30), (60, 30, 30)]), (1.12, ["꼭지가", "돌았습니까?"], (170, 222, 240), [(30, 60, 140), (200, 40, 40)]))):
            q = empty(f"ad{i}"); q.location = (x, 1.70, 3.53)
            box(f"ad_p{i}", (1.12, 0.03, 0.50), (0, 0, -0.25), words(f"adt{i}", ln, (160, 73), bg, fg, font), 1, q)
            o = bpy.data.objects[f"ad_p{i}"]
            o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p])
            self.ads.append(q)

    def _board(self, name, size, loc, lines, px, bg, fg, font, big, parent=None):
        """A printed board facing the camera."""
        o = box(name, size, loc, words(name + "t", lines, px, bg, fg, font, big), 1, parent); o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p]); return o

    def _fittings(self, font, b):
        """What makes it Seoul: route map, luggage rack, bench ends, the pink seat's sign."""
        w, h = 400, 34; im = Image.new("RGB", (w, h), (250, 252, 248)); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(font, 12); names = ["집", "신도림", "사당", "교대", "강남", "회사", "야근", "막차"]
        d.rectangle((8, 8, w - 9, 13), fill=(0, 168, 84))
        for i, n in enumerate(names):
            x = 26 + i * (w - 52) // (len(names) - 1); hot = n == "회사"; d.ellipse((x - 6, 4, x + 6, 16), fill=(232, 40, 60) if hot else (0, 120, 60)); d.ellipse((x - 3, 7, x + 3, 13), fill=(255, 255, 255)); d.text((x - d.textlength(n, font=ft) / 2, 18), n, font=ft, fill=(210, 30, 50) if hot else (30, 40, 50))
        o = box("map", (3.5, .03, .30), (0, -.02, 2.50), mk("mapt", np.asarray(im).astype(float), rough=.5), 1, b); o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p])
        self._board("preg", (.50, .03, .30), (-1.62, -.04, 1.40), ["임산부", "배려석"], (80, 48), (255, 92, 150), (255, 255, 255), font, 20, b)
        self.rack = q = empty("rack", b); q.location = (0, 0, 2.24); st = bpy.data.materials["m_body"]
        for i, y in enumerate((-.10, -.24, -.38)): t = tube(f"rk{i}", .017, st, 2, q); t.data.bevel_resolution = 1; set_tube(t, [(-1.95, y, 0), (1.95, y, 0)])
        for x in (-1.9, -.65, .65, 1.9): box(f"rk_b{x}", (.03, .44, .03), (x, -.20, -.02), st, 1, q)
        self.bags = []
        for i, (x, sz, c) in enumerate(((-1.05, (.46, .24, .34), (60, 120, 220)), (1.22, (.40, .24, .26), (255, 140, 60)))):
            g = empty(f"bag{i}", q); g.location = (x, -.24, .02); m = tint(f"bag{i}", np.array(c) * .9, np.minimum(255, np.array(c) + 24), 70 + i, (20, 20), rough=.9); o = box(f"bg{i}", sz, (0, 0, sz[2] / 2), m, .5, g); bv = o.modifiers.new("b", "BEVEL"); bv.width, bv.segments = .07, 2
            t = tube(f"bgh{i}", .016, m, 3, g); set_tube(t, [(-.08, 0, sz[2] - .01), (0, 0, sz[2] + .09), (.08, 0, sz[2] - .01)]); smile.put(f"bag{i}", 0, -sz[1] / 2 - .012, sz[2] * .5, .28, g); self.bags.append(g)
        for s_ in (-1, 1):                                                       # bench ends
            box(f"pt{s_}", (.035, .70, .72), (s_ * 1.97, -.42, .72), glass(), 1, b).visible_shadow = False
            t = tube(f"pte{s_}", .024, st, 4, b); set_tube(t, [(s_ * 1.97, -.08, 1.10), (s_ * 1.97, -.66, 1.10), (s_ * 1.97, -.78, 1.0), (s_ * 1.97, -.78, .05)])

    def _river(self, a, h, w):
        """Line 2 crossing the Han: water, flats, Namsan with its tower, a gold skyscraper, a swan boat."""
        rng = np.random.default_rng(11); sh = 112; yy, xx = np.mgrid[0:h, 0:w]
        hill = sh - 34 * np.exp(-((xx - 300) / 90.) ** 2) - 22 * np.exp(-((xx - 820) / 120.) ** 2) - 6; a[yy > hill] = (126, 196, 170)
        def face(x, y, kind, k=2):
            fc = smile.draw(kind)[::k, ::k]; m = fc[..., 3] > 0; z = a[y:y + fc.shape[0], x:x + fc.shape[1]]; z[m] = fc[..., :3][m]
        a[sh - 78:sh - 34, 298:303] = (250, 250, 250); a[sh - 62:sh - 52, 291:310] = (255, 120, 110); a[sh - 66:sh - 62, 294:307] = (250, 250, 250); a[sh - 90:sh - 78, 300:302] = (232, 60, 70)      # N Seoul Tower
        x = 0; k = 0
        while x < w - 30:
            bw, bh = int(rng.integers(38, 52)), int(rng.integers(30, 46)); c = np.array([(255, 236, 214), (255, 170, 150), (196, 176, 244), (255, 210, 120), (250, 180, 208), (176, 220, 240)][rng.integers(6)], float)
            if 268 < x + bw and x < 330: x = 330; continue
            if x + bw > w: break
            if k % 5 == 3: bw, bh = 30, 62; a[sh - bh:sh, x:x + bw] = (244, 184, 66); a[sh - bh:sh, x:x + bw:5] = (214, 146, 40); face(x - 3, sh - 54, "smile")      # the gold one
            else:
                a[sh - bh:sh, x:x + bw] = c; a[sh - bh:sh - bh + 3, x:x + bw] = c * .82
                if bw > 40 and k % 2 == 0: face(x + (bw - 36) // 2, sh - bh + 5, ("laugh", "smile")[k // 2 % 2])
                else:
                    for y_ in range(sh - bh + 8, sh - 5, 8):
                        for x_ in range(x + 5, x + bw - 6, 9): a[y_:y_ + 4, x_:x_ + 6] = c * .62 + np.array((30, 50, 70))
            x += bw + int(rng.integers(2, 12)); k += 1
        wat = ramp(np.linspace(0, 1, h - sh), (0, (92, 178, 240)), (.3, (64, 146, 226)), (1, (44, 112, 204))); a[sh:] = wat[:, None]; a[sh:sh + 2] = (236, 246, 250)
        for _ in range(420): y, x = int(rng.integers(sh + 4, h - 1)), int(rng.integers(0, w - 14)); a[y, x:x + int(rng.integers(4, 13))] = (214, 240, 255)
        for x0 in (170, 560, 900):                                               # swan boats
            m = ((xx - x0 - 14) / 17.) ** 2 + ((yy - sh - 14) / 7.) ** 2 < 1; a[m] = (255, 252, 246); a[sh - 6:sh + 12, x0:x0 + 5] = (255, 252, 246); a[((xx - x0 - 2) ** 2 + (yy - sh + 7) ** 2) < 30] = (255, 252, 246); a[sh - 7:sh - 4, x0 - 8:x0 - 3] = (255, 160, 50); a[sh - 9:sh - 7, x0:x0 + 2] = (0, 0, 0); a[sh + 13:sh + 15, x0 + 8:x0 + 10] = a[sh + 13:sh + 15, x0 + 20:x0 + 22] = (0, 0, 0); a[sh + 17:sh + 18, x0 + 12:x0 + 18] = (0, 0, 0)
        return a

    def _station(self, font):
        """An above-ground line 2 stop: half-height platform doors, name board, painted queue lines."""
        st = bpy.data.materials["m_body"]; gr = bpy.data.materials["m_band"]
        for s_ in (-1, 1):
            q = empty(f"psd{s_}"); q.location = (EX + s_ * 2.52, -.60, 0); box(f"psd_l{s_}", (2.6, .14, .62), (0, 0, .31), st, 1.4, q); box(f"psd_g{s_}", (2.5, .03, .52), (0, 0, .88), glass(), 1, q).visible_shadow = False
            box(f"psd_t{s_}", (2.6, .16, .09), (0, 0, 1.17), gr, 1, q); box(f"psd_p{s_}", (.10, .17, 1.22), (-s_ * 1.27, 0, .61), st, 1, q); self._board(f"psd_n{s_}", (.34, .02, .24), (-s_ * .90, -.08, .40), ["3-2"], (54, 38), (0, 168, 84), (255, 255, 255), font, 24, q)
        n = self.nameb = empty("nameb"); n.location = (EX + .42, -.95, 3.66)
        w, h = 260, 74; im = Image.new("RGB", (w, h), (252, 252, 250)); d = ImageDraw.Draw(im); d.fontmode = "1"; d.rectangle((0, 48, w, h), fill=(0, 168, 84)); d.ellipse((10, 6, 46, 42), fill=(0, 168, 84)); d.text((21, 10), "2", font=ImageFont.truetype(font, 24), fill=(255, 255, 255)); d.text((94, 6), "회사", font=ImageFont.truetype(font, 36), fill=(24, 30, 40)); f_ = ImageFont.truetype(font, 12)
        f2 = ImageFont.truetype(font, 24); d.text((8, 47), "← 집", font=f2, fill=(255, 255, 255)); t = "야근 →"; d.text((w - 8 - d.textlength(t, font=f2), 47), t, font=f2, fill=(255, 255, 255))
        o = box("nb", (1.90, .10, .54), (0, 0, 0), mk("nbt", np.asarray(im).astype(float), rough=.5), 1, n); o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p])
        for x in (-.7, .7): box(f"nb_h{x}", (.03, .03, 1.2), (x, .02, .85), st, 1, n)
        x0, x1, y0, y1 = EX - .72, EX + .72, -2.42, -1.72; uv_mesh("mind", [(x0, y0, .012), (x1, y0, .012), (x1, y1, .012), (x0, y1, .012)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], words("mindt", ["발 빠짐 주의"], (160, 40), (255, 214, 64), (210, 30, 40), font, 24))
        for s_ in (-1, 1):                                                      # stand here, in two rows
            for j in range(3): 
                for e in (-1, 1): ball(f"ft{s_}{j}{e}", (.055, .11, .006), gr, None, (EX + s_ * .80 + e * .075, -2.5 - j * .62, .004)); 

    # ---- outside ----
    def _outside(self, font):
        box("pf", (24, 18, 0.2), (EX, -9.45, -0.1), bpy.data.materials.get("m_granite") or self.floor, 1.6)
        yel = np.zeros((64, 64, 3)); yel[:] = (238, 190, 50); yy, xx = np.mgrid[0:64, 0:64]
        yel[((yy % 16 - 8) ** 2 + (xx % 16 - 8) ** 2) < 16] = (255, 222, 110); yel[:, :2] = yel[:2] = (190, 146, 34)
        box("tact", (12, 0.55, 0.03), (EX, -1.25, 0.005), mk("tactile", yel, rough=0.8), 0.55)
        box("gap", (12, 0.25, 0.5), (EX, -0.33, -0.36), self.dark, 1)
        if self.morning:
            h, w = 128, 256; g_ = np.repeat(ramp(np.linspace(0, 1, h), (0, (92, 172, 250)), (.55, (186, 216, 250)), (1, (255, 220, 200)))[:, None], w, 1); yy, xx = np.mgrid[0:h, 0:w]
            for cx, cy, r in ((40, 40, 13), (58, 36, 17), (78, 42, 12), (170, 62, 12), (188, 57, 16), (208, 63, 12), (120, 22, 9), (134, 20, 11)): g_[((xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2 < r * r) & (yy < cy + r * .45)] = (255, 250, 244)
            uv_mesh("sky", [(EX - 11, 6, .5), (EX + 11, 6, .5), (EX + 11, 6, 11), (EX - 11, 6, 11)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mk("skyw", g_, emit=True, haze=0)).visible_shadow = False
        self.train = empty("train"); self.train.location = (EX, 0, 0); t = self.train
        W = 0.98
        for s in (-1, 1): box(f"tr_s{s}", (2.6, 0.12, 2.9), (s * (W + 1.3), 0, 1.45), bpy.data.materials["m_body"] if self.morning else self.steel, 1.4, t).visible_shadow = False
        box("tr_t", (2 * W, 0.12, 0.70), (0, 0, 2.55), bpy.data.materials["m_body"] if self.morning else self.steel, 1.4, t)
        for z, h in ((0.52, 0.30), (2.62, 0.16)):
            for s in (-1, 1): box(f"tr_g{s}{z}", (2.6, 0.02, h), (s * (W + 1.3), -0.07, z), self.green, 1, t)
        for s in (-1, 1): box(f"tr_w{s}", (1.3, 0.03, 0.85), (s * (W + 1.15), -0.065, 1.55), T("tank"), 3, t)
        o = lathe("tr_roof", [(0.42, -4.0), (0.42, 4.0)], bpy.data.materials["m_body"] if self.morning else self.steel, t, 14); o.rotation_euler = (0, pi / 2, 0); o.location = (0, 0.30, 2.84)
        box("tr_floor", (2 * W + 2, 2.4, 0.1), (0, 1.15, -0.051), self.floor, 1.6, t)
        box("tr_back", (4, 0.1, 2.9), (0, 2.2, 1.45), tint("inpink", (255, 176, 186), (255, 204, 206), 54, rough=.7) if self.morning else self.wall, 1.5, t)
        o = box("tr_sign", (1.9, 0.10, 0.36), (0, -0.10, 2.46), words("sign", ["이번 역 : 회사"], (250, 47), (22, 24, 28), (255, 150, 40), font), 1, t)
        o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p])
        if self.morning:
            smile.put("train", 0, -.15, 2.94, 1.0, t)
            sun_ = ball("sunny", (1.0, .05, 1.0), mk("sunm", np.full((8, 8, 3), (255, 214, 84), float), emit=True, haze=0), None, (EX - 2.3, 5.6, 5.7)); sun_.visible_shadow = False; self.sunny = smile.put("sun", 0, 0, 0, 1.3); self.sunny.location = (EX - 2.3, 5.45, 5.7)
            self._station(font)
            self.posts = []
            for i, (x, c1, c2) in enumerate(((-1.64, (255, 206, 62), (255, 226, 120)), (1.70, (244, 92, 128), (255, 140, 164)))):
                q = empty(f"post{i}"); q.location = (EX + x, -.78, 0); m = tint(f"post{i}", c1, c2, 90 + i, rough=.5); lathe(f"post{i}", [(.24, 0), (.24, .12), (.17, .16), (.17, 4.6)], m, q, 18); smile.put(f"post{i}", 0, -.185, 1.45, .32, q); self.posts.append(q)
            q = self.clock = empty("clock", self.posts[0]); q.location = (.02, -.24, 2.28); o = lathe("clk", [(.0, -.05), (.30, -.05), (.30, .05), (.0, .05)], self.dark, q, 24); o.rotation_euler = (pi / 2, 0, 0)
            o = lathe("clkf", [(.0, .0), (.26, .0), (.26, .06), (0, .06)], mk("clkw", np.full((8, 8, 3), (255, 250, 236), float), rough=.5), q, 24); o.rotation_euler = (pi / 2, 0, 0); smile.put("clock", 0, -.066, -.03, .36, q)
        self.doors = []
        for i, s in enumerate((-1, 1)):
            q = empty(f"door{i}", t); q.location = (0, -0.02, 0); w = W
            for nm, sz, lo in (("l", (0.13, 0.07, 2.2), (-w / 2 + 0.065, 0, 1.1)), ("r", (0.13, 0.07, 2.2), (w / 2 - 0.065, 0, 1.1)),
                               ("b", (w - 0.26, 0.06, 0.22), (0, 0, 0.11)), ("t", (w - 0.26, 0.06, 0.42), (0, 0, 1.99))):
                box(f"dr{i}{nm}", sz, lo, self.green if nm == "b" else bpy.data.materials["m_body"] if self.morning else self.steel, 1.4, q).visible_shadow = False
            box(f"dr{i}g", (w - 0.24, 0.02, 1.60), (0, 0, 1.0), glass(), 1, q).visible_shadow = False
            smile.put(f"door{i}", 0, -.035, .115, .26, q)
            self.doors.append(q)

    def door(self, op):
        for q, s in zip(self.doors, (-1, 1)): q.location.x = s * (0.49 + 0.96 * op)

    # ---- everybody up ----
    def dance(self, f, amt=1.0, t=0.0, air=0.0, swing=0.0, far=None):
        """f: frames since the drop. amt 0 = a normal, miserable subway. air: how high things jump with the leads."""
        k, beat = f % 6, f // 6
        s = 1 if beat % 2 == 0 else -1
        sq = [0.80, 0.92, 1.08, 1.12, 1.05, 0.92][k]; hop = [0, .05, .13, .16, .10, .02][k]
        idle = 0.05 * sin(t * 2.2) + swing
        for i, q in enumerate(self.seats):                     # piano keys
            j = (f + 3 * (i % 2)) % 6; a = amt
            q.scale = (1 + a * 0.10 * (1 - sq), 1, 1 + a * ([0.70, 0.88, 1.16, 1.28, 1.12, 0.86][j] - 1))
            q.location.z = a * [0, .05, .16, .20, .12, .02][j] * (1 + air); q.rotation_euler = (0, a * 0.10 * s * (1 if i % 2 else -1), 0)
        for i, q in enumerate(self.straps):                    # chorus line: full swing, all together, then a mexican wave
            ang = amt * 0.95 * sin(f * 2 * pi / 12 + (0 if (beat // 4) % 2 == 0 else i * 0.8)) + idle
            zz = 2.98 + amt * 0.05 * sin(STRAPS[i] * 2 + f * pi / 6)
            q.location = (STRAPS[i], 0.62, zz); q.rotation_euler = (0, ang, 0); q.scale = (1, 1, 1 + amt * 0.30 * (sq - 0.95))
        set_tube(self.rail, [(x, 0.62, 2.98 + amt * 0.05 * sin(x * 2 + f * pi / 6)) for x in (-3, -1.5, 0, 1.5, 3)])
        for i, p in enumerate(self.poles):                     # jelly
            x0 = (-1, 1)[i] * 1.36
            set_tube(p, [(x0 + amt * 0.16 * sin(j * 1.25 + f * 2 * pi / 12 + i * pi) * sin(pi * j / 6), 0.55, 3.6 * j / 6) for j in range(7)])
        for i, q in enumerate(self.ads):
            q.rotation_euler = (amt * -0.25 * (k in (2, 3)), amt * 0.13 * s * (-1) ** i, 0); q.scale = (1 + amt * 0.12 * (1.1 - sq), 1, 1 + amt * 0.35 * (sq - 0.95))
        self.back.scale = (1, 1, 1 + amt * 0.030 * (sq - 0.95) * 4); self.back.rotation_euler = (0, amt * 0.018 * s, 0)
        x = -((t * 5.0 if far is None else far) % 32)
        for i, q in enumerate(self.city): q.location.x = x + 32 * i - 8
        # the whole train, from outside
        for i, q in enumerate(getattr(self, 'bags', [])): q.location.z = .02 + amt * [0, .06, .17, .20, .11, .01][(f + 3 * i) % 6]; q.rotation_euler = (0, amt * .22 * s * (-1) ** i, 0)
        if hasattr(self, 'nameb'): self.nameb.rotation_euler = (0, amt * .10 * s, 0)
        self.train.scale = (1 + amt * 0.22 * (1 - sq), 1, 1 + amt * 0.55 * (sq - 0.95))
        for i, q in enumerate(getattr(self, "posts", [])): q.scale = (1 + amt * .25 * (1.05 - sq), 1 + amt * .25 * (1.05 - sq), 1 + amt * .30 * (sq - .95)); q.rotation_euler = (0, amt * .07 * s * (1, -1)[i], 0)
        self.train.location.z = amt * hop * 1.1; self.train.rotation_euler = (0, amt * 0.075 * s * [0.4, .8, 1, 1, .8, .4][k], 0)
        return dict(squash=1 + amt * 0.55 * (sq - 0.95), hop=amt * hop * 1.1, s=s)

    def lamps(self, col, strength=1.0):
        e = next(n for n in self.lamp.node_tree.nodes if n.type == "EMISSION")
        for l in list(e.inputs[0].links): self.lamp.node_tree.links.remove(l)
        e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = strength
