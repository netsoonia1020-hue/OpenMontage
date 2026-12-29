"""EP05's set: a dentist. Mint and coral, spotless, terrifying. And the inside of a mouth, hot pink, where the teeth have been having a party since the last sugar.
Dr. Broccoli tells people to eat vegetables for a living. The bad tooth is the only one in there who enjoys himself."""
import math
import numpy as np
import bpy
import retro, smile, foods
from retro import box, ball, lathe, empty, tube, set_tube, KINDS, Toy, material, to_image, ramp, fbm
from metro import mk
from outfit import cloth, garment, trim, sleeves, radius, CLOSED
from office import soft, poster
from gym import rod, printed
from foods import Food
from street import House, sign
sin, cos, pi = math.sin, math.cos, math.pi
KINDS["tooth"] = dict(R=.33, H=.66, lobes=0, top=.10, p=3.4); KINDS["cav"] = dict(R=.38, H=.76, lobes=0, top=.10, p=3.4)
MX = 40.0                                                                # the mouth is a long way from the chair


class Tooth(Toy):
    def __init__(self, i, bad=False):
        for n, a, b in (("tooth", (246, 244, 250), (255, 255, 255)), ("cav", (150, 96, 190), (196, 140, 226))):
            if not bpy.data.materials.get("m_" + n): material("m_" + n, to_image(n, np.clip(ramp(fbm(64, 128, (3, 6), 3, 7), (0, a), (1, b)), 0, 255).astype(np.uint8)), .22, .7)
        self.bad = bad; super().__init__("cav" if bad else "tooth", "cav" if bad else f"tth{i}")
        if bad:                                                              # shades, and a chain he cannot afford
            k = cloth("shade", (34, 24, 52)); g = cloth("gold", (255, 206, 60)); z = .46; r = radius(self, z)
            for s in (-1, 1): soft(box(f"cav_g{s}", (.27, .05, .17), (s * .155, -r - .03, z), k, 1, self.body), .03)
            rod("cav_gb", (-.32, -r + .02, z + .06), (.32, -r + .02, z + .06), .018, k, self.body); t = tube("cav_ch", .026, g, 9, self.body); P = [((radius(self, .20) + .05) * sin(u * .9), -(radius(self, .20) + .05) * cos(u * .9), .12 + .12 * abs(u) ** 1.6) for u in np.linspace(-1, 1, 9)]; set_tube(t, P); ball("cav_md", (.075, .03, .075), g, self.body, (0, P[4][1] - .03, .07), 14, 8)

    def _hat(self):
        m = retro.T("cav") if self.bad else retro.T("tooth"); r = self.R
        for i, (x, y) in enumerate(((-.5, -.35), (.5, -.35), (-.5, .4), (.5, .4))): ball(f"{self.name}_c{i}", (r * .50, r * .50, r * .30), m, self.crown, (x * r * .95, y * r * .95, -.05), 14, 8)
        if self.bad: ball("cav_hole", (.11, .11, .05), cloth("hole", (60, 34, 84)), self.crown, (.10, -.16, .045), 12, 6)


def doctor():
    c = Food("broc", "doc"); KINDS["broc"]["up"] = .060; c.expr("smug"); w = cloth("coat", (255, 255, 255)); t = cloth("coatt", (90, 200, 220)); trim(c, garment(c, w, CLOSED, "coat", .03), t, "coatr", .014); sleeves(c, w, t)
    z = .62; r = radius(c, z) + .02; lathe("doc_bd", [(r, -.02), (r + .012, 0), (r, .02)], cloth("hband", (60, 70, 120)), q := empty("doc_hb", c.body), 30); q.location = (0, 0, z); e = empty("doc_mr", c.body); e.location = (0, -r - .03, z + .05); e.rotation_euler = (pi / 2, 0, 0); lathe("doc_mm", [(.02, 0), (.10, 0), (.115, .02), (.09, .025), (.02, .01)], cloth("mirr", (226, 236, 250)), e, 24)
    return c


def nurse():
    c = Food("boil", "nur"); KINDS["boil"]["up"] = .060; c.expr("smug"); m = cloth("nurs", (255, 150, 180)); trim(c, garment(c, m, CLOSED, "nur", .03), cloth("coat", (255, 255, 255)), "nurt", .014); sleeves(c, m, cloth("coat", (255, 255, 255)))
    q = empty("nur_cp", c.crown); soft(box("nur_c", (.36, .16, .16), (0, -.16, .02), cloth("coat", (255, 255, 255)), 1, q), .04); r = cloth("cross", (236, 60, 80)); box("nur_x", (.10, .02, .03), (0, -.25, .03), r, 1, q); box("nur_y", (.03, .02, .10), (0, -.25, .03), r, 1, q); return c


class Clinic:
    def __init__(self, font):
        self.font = font; yy, xx = np.mgrid[0:128, 0:128]; w = np.zeros((128, 128, 3)); w[:] = (70, 206, 190)
        for cx, cy in ((32, 32), (96, 96)): d = (abs(xx - cx) / 11.0) ** 4 + (abs(yy - cy + 2) / 9.0) ** 4 < 1; w[d | ((abs(abs(xx - cx) - 6) < 4) & (yy > cy) & (yy < cy + 13))] = (106, 226, 210)
        box("cl_w", (12, .2, 6), (0, 2.6, 3.0), mk("clw", w, rough=.8, spec=.1), 1.7); soft(box("cl_r", (12, .12, 1.0), (0, 2.46, .5), cloth("clr", (255, 248, 236)), 1), .03); soft(box("cl_s", (12, .16, .10), (0, 2.42, 1.04), cloth("clt", (255, 120, 120)), 1), .03)
        box("cl_f", (16, 24, .2), (0, -6, -.1), mk("clf", np.where((((xx // 32) + (yy // 32)) % 2)[..., None], (255, 176, 156), (255, 156, 138)).astype(float), rough=.5, spec=.3), 2.2)
        f = font; self.sg = []
        for i, (x, z, w_, h, t, sz, bg, fg) in enumerate(((-1.35, 3.35, 1.5, .66, ["하루 양치 3번", "(난 1번)"], (150, 62), (255, 214, 70), [(200, 36, 50), (34, 44, 92)]), (1.35, 3.35, 1.4, .66, ["하나도 안 아픔", "(내가)"], (150, 62), (255, 116, 130), [(255, 255, 255), (255, 240, 170)]))): q = empty(f"cl_g{i}"); q.location = (x, 2.44, z); printed(f"cl_gb{i}", (w_, .05, h), (0, 0, 0), poster(f, t, sz, bg, fg), q); self.sg.append(q)
        q = self.num = empty("cnum"); q.location = (0, 2.42, 4.62); soft(box("cnum_b", (1.7, .16, .82), (0, 0, 0), cloth("cnm", (40, 60, 130)), 1, q), .05); sign("cnum_t", "대기 99명", .36, (0, -.06, -.16), (40, 60, 130), (255, 230, 90), f, q); smile.put("cnum", 0, -.10, .19, .40, q)
        self._chair(); self._friends()

    def _chair(self):
        q = self.chair = empty("chr"); y = cloth("chy", (255, 204, 60)); d = cloth("chd", (246, 160, 40)); s = cloth("chs", (236, 244, 252)); self.piston = lathe("chr_p", [(.16, 0), (.16, 1)], s, None, 20); lathe("chr_b", [(.55, 0), (.55, .08), (.40, .14), (.18, .16)], d, None, 32)
        soft(box("chr_s", (1.30, 1.15, .24), (0, 0, 0), y, 1, q), .09); soft(box("chr_k", (1.20, .24, 1.45), (0, .55, .72), y, 1, q), .10); soft(box("chr_h", (.70, .22, .40), (0, .52, 1.62), d, 1, q), .09); soft(box("chr_f", (1.10, .16, .42), (0, -.60, -.10), d, 1, q), .07); smile.put("chr", 0, -.70, -.08, .50, q)
        for s_ in (-1, 1): soft(box(f"chr_a{s_}", (.18, .80, .14), (s_ * .72, .05, .36), d, 1, q), .05); soft(box(f"chr_c{s_}", (.10, .14, .34), (s_ * .72, .30, .16), d, 1, q), .03)
        l = self.lamp = empty("dlp"); l.location = (0, .5, 5.0); a = self.larm = empty("dlp_a", l); rod("dlp_r", (0, 0, .9), (0, 0, 0), .045, s, a); h = self.lhead = empty("dlp_h", a); soft(box("dlp_b", (1.0, .40, .46), (0, 0, -.2), cloth("dlb", (255, 250, 240)), 1, h), .12)
        for s_ in (-1, 1): ball(f"dlp_g{s_}", (.17, .05, .17), mk("dlg", np.full((4, 4, 3), (255, 250, 190), float), emit=True, haze=0), h, (s_ * .30, -.21, -.2), 16, 10)
        smile.put("dlp", 0, -.27, -.22, .42, h)
        q = self.drill = empty("drl"); m = cloth("drm", (90, 130, 255)); lathe("drl_b", [(.02, .52), (.13, .48), (.15, .30), (.13, .10), (.07, .02), (.05, 0)], m, q, 24); self.bit = empty("drl_t", q); lathe("drl_n", [(.001, -.30), (.030, -.20), (.045, -.02), (.03, 0)], s, self.bit, 6, flat=True); smile.put("drl", 0, -.165, .30, .26, q)
        q = self.tongs = empty("tng"); g = cloth("tng", (214, 226, 240)); self.jaw = []
        for s_ in (-1, 1): e = empty(f"tng_e{s_}", q); rod(f"tng_a{s_}", (0, 0, 0), (s_ * .30, 0, -.45), .06, g, e); rod(f"tng_b{s_}", (s_ * .30, 0, -.45), (s_ * .10, 0, -.95), .06, g, e); rod(f"tng_c{s_}", (0, 0, 0), (-s_ * .16, 0, 1.6), .08, cloth("tngh", (255, 110, 140)), e); self.jaw.append(e)
        smile.put("tng", 0, -.10, .02, .30, q)

    def _friends(self):
        q = self.brush = empty("brs"); p = cloth("brp", (150, 110, 250)); soft(box("brs_h", (.26, .20, 1.7), (0, 0, .85), p, 1, q), .09); soft(box("brs_n", (.36, .20, .62), (0, 0, 1.95), p, 1, q), .09); soft(box("brs_b", (.30, .24, .52), (0, -.18, 1.95), cloth("brw", (255, 255, 255), (150, 230, 255), 16, 6), .4, q), .03); smile.put("brs", 0, -.115, 1.15, .30, q)
        q = self.paste = empty("pst"); w = cloth("psw", (255, 252, 246), (255, 110, 130), 32, 10); lathe("pst_c", [(.20, 0), (.22, .02), (.22, .22), (.16, .26)], cloth("psc", (255, 90, 110)), q, 24); o = lathe("pst_b", [(.16, .26), (.36, .40), (.38, 1.0), (.40, 1.45), (.42, 1.6)], w, q, 28, 2); o.scale = (1, .6, 1); smile.put("pst", 0, -.245, .92, .46, q)
        q = self.sofa = empty("sof"); c = cloth("sfc", (90, 130, 255)); soft(box("sof_s", (3.5, .9, .42), (0, 0, .30), c, 1, q), .10); soft(box("sof_b", (3.5, .28, .95), (0, .42, .75), c, 1, q), .10); smile.put("sof", 0, -.47, .30, .56, q)
        for s_ in (-1, 1): soft(box(f"sof_a{s_}", (.28, .95, .62), (s_ * 1.72, 0, .45), cloth("sfd", (64, 96, 226)), 1, q), .09)

    def dance(self, f, b, amt, lift=0.0, show="room"):
        s = b.sway(f); h = b.hop(f, amt); sq = b.sq(f, amt)
        for i, q in enumerate(self.sg): q.rotation_euler = (0, .09 * s * amt, 0)
        self.num.rotation_euler = (0, .06 * s * amt, 0); self.num.scale = (1, 1, sq); self.larm.rotation_euler = (0, .16 * s * amt, 0); self.lhead.rotation_euler = (0, -.30 * s * amt, 0)
        z = self.seat = .62 + lift; self.chair.location = (0, .1, z); self.chair.scale = (1, 1, 1 + .4 * (sq - 1)); self.piston.scale = (1, 1, max(.05, z - .10)); self.piston.location = (0, .1, 0)
        self.brush.location = (-1.75, 1.5, h); self.brush.rotation_euler = (0, .16 * s * amt, .1); self.brush.scale = (1.05, 1.05, 1.05 * sq); self.paste.location = (1.72, 1.5, h); self.paste.rotation_euler = (0, .18 * s * amt, 0); self.paste.scale = (1.1, 1.1, 1.1 * sq)
        for q in (self.drill, self.tongs): q.location = (0, 0, -30)
        self.sofa.location = (0, 0, -30); self.bit.rotation_euler = (0, 0, f * 2.0)


class Mouth:
    """The view from the lips. Everybody in here is related."""
    def __init__(self, font):
        q = self.o = empty("mth"); q.location = (MX, 0, 0); d = mk("mthw", ramp(fbm(64, 64, (4, 4), 3, 9), (0, (190, 26, 96)), (1, (226, 44, 118))), rough=.6, spec=.3)
        n = 28; o = lathe("mth_c", [(3.9, -14), (4.3, -4), (4.4, 0), (3.9, 3.0), (2.6, 4.9), (.3, 5.6)], d, e := empty("mth_e", q), n); e.rotation_euler = (-pi / 2, 0, 0); e.location = (0, 0, 2.1); o.visible_shadow = o.visible_diffuse = False
        g = cloth("gum", (255, 122, 160)); T_ = self.tongue = [ball(f"tng_t{i}", (1.75 - .10 * i, .85, .42), mk("tongue", ramp(fbm(64, 64, (8, 8), 3, 4), (0, (255, 104, 130)), (1, (255, 138, 158))), rough=.35, spec=.6), q, (0, -1.9 + .85 * i, .1), 28, 14) for i in range(5)]
        smile.put("tngu", 0, -2.72, .18, .80, q); self.P, self.U = [], []
        A = np.linspace(-1.12, 1.12, 9); c1 = tube("gumL", .42, g, 13, q); set_tube(c1, [(3.1 * sin(a), .2 + 2.9 * cos(a), .02) for a in np.linspace(-1.35, 1.35, 13)]); c2 = tube("gumU", .42, g, 13, q); set_tube(c2, [(3.1 * sin(a), .3 + 2.9 * cos(a), 4.65) for a in np.linspace(-1.35, 1.35, 13)])
        self.P = [(3.0 * sin(a), .1 + 2.8 * cos(a), .30, a) for a in A]; self.U = [(3.0 * sin(a), .1 + 2.8 * cos(a), 4.35, a) for a in np.linspace(-.95, .95, 7)]
        u = self.uv = empty("uvu", q); u.location = (0, 3.4, 4.1); lathe("uvu_b", [(.001, -1.0), (.26, -.92), (.34, -.66), (.24, -.36), (.16, 0), (.20, .5)], g, u, 24); smile.put("uvu", 0, -.35, -.64, .40, u)

    def dance(self, f, b, amt):
        s = b.sway(f); q = b.sq(f, amt)
        for i, o in enumerate(self.tongue): o.location.z = .1 + .16 * amt * sin(2 * pi * f / (b.P * 2) - i * .9); o.scale = (1.75 - .10 * i, .85, .42)
        self.uv.rotation_euler = (0, .35 * s * amt, 0); self.uv.scale = (1, 1, 1 + 1.4 * (q - 1))
