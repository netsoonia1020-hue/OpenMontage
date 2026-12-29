"""Set for EP02: a neighbourhood gym after work. Everything in it has a face and wants you to do one more.
Colours are the real ones: speckled black rubber, bare concrete, black open ceiling with strip lights, a wall of mirror behind the
dumbbells, regulation plate colours (red 25, blue 20, yellow 15), plywood boxes, birch rings. The colour comes from the plates, the small
dumbbells, the posters, the sunset and the lamps; against all that grey the two red ones have never been redder."""
import math
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFont
import retro, smile
from retro import T, box, lathe, ball, uv_mesh, fbm, ramp, speck, empty, tube, set_tube
from metro import words, mk, tint, glass
from outfit import cloth
sin, cos, pi = math.sin, math.cos, math.pi
RB = [(255, 96, 128), (255, 158, 54), (255, 214, 60), (90, 170, 255), (150, 110, 250), (255, 120, 190)]
FARX = 50.0                                                              # where props wait when they are not on


def printed(name, size, loc, img, parent=None, rough=.5):
    o = box(name, size, loc, mk(name + "t", np.asarray(img).astype(float), rough=rough), 1, parent); o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, 1), (0, 1)) for c in p]); return o


def rod(name, a, b, r, m, parent=None):
    t = tube(name, r, m, 2, parent); t.data.bevel_resolution = 2; set_tube(t, [a, b]); return t


class Barbell:
    """Bar along x, with a foam pad in the middle. The pad is happy to be here."""
    def __init__(self, n, L=1.5, plates=(((255, 96, 128), .30), ((255, 214, 60), .25)), steel=None):
        q = self.o = empty(n); rod(n + "_b", (-L, 0, 0), (L, 0, 0), .026, steel, q); self.disc = []; self.L = L
        pad = empty(n + "_pd", q); pad.rotation_euler = (0, pi / 2, 0); lathe(n + "_pad", [(.075, -.27), (.10, -.25), (.10, .25), (.075, .27)], cloth("pad", (255, 120, 170)), pad, 18); smile.put(n, 0, -.112, 0, .26, q)
        for s in (-1, 1):
            x = L - .34
            for i, (c, r) in enumerate(plates):
                e = empty(f"{n}_p{s}{i}", q); e.location = (s * x, 0, 0); e.rotation_euler = (0, s * pi / 2, 0); m = cloth(f"pl{c}", c)
                lathe(f"{n}_d{s}{i}", [(r * .92, -.045), (r, -.03), (r, .03), (r * .92, .045)], m, e, 24); x += .11; self.disc.append(e)
            ball(f"{n}_c{s}", (.05, .05, .05), steel, q, (s * (x + .02), 0, 0), 10, 6)

    def add(self, i, on): 
        for o in self.disc[i].children: o.hide_render = not on

    def at(self, loc, roll=0.0, yaw=0.0, k=1.0): self.o.location = loc; self.o.rotation_euler = (0, roll, yaw); self.o.scale = (k,) * 3


class Mill:
    """Treadmill with its console at the far end. Dance on it facing the wrong way and it delivers you to the camera."""
    def __init__(self, i, st, dark, font):
        n = f"tm{i}"; q = self.o = empty(n); c = RB[i % 6]; m = cloth(f"tmc{i}", c)
        box(n + "_d", (.92, 1.80, .16), (0, .35, .08), cloth("tmk", (62, 64, 76)), 1, q).modifiers.new("b", "BEVEL").width = .03; box(n + "_b", (.70, 1.74, .02), (0, .35, .165), dark, 1, q)
        self.slat = []
        for j in range(6): o = box(f"{n}_s{j}", (.68, .05, .012), (0, 0, .178), st, 1, q); o["far"] = .5; self.slat.append(o)
        for s in (-1, 1): rod(f"{n}_p{s}", (s * .44, 1.10, .12), (s * .44, 1.18, 1.22), .034, st, q); rod(f"{n}_h{s}", (s * .44, 1.18, .92), (s * .44, .42, .86), .026, st, q)
        h = self.head = empty(n + "_h", q); h.location = (0, 1.16, 1.30); box(n + "_hb", (1.02, .12, .46), (0, 0, 0), cloth("tmk", (62, 64, 76)), 1, h).modifiers.new("b", "BEVEL").width = .04; box(n + "_sc", (.90, .02, .36), (0, -.058, 0), mk(f"tms{i}", np.full((4, 4, 3), ((150, 226, 255), (255, 226, 120), (180, 244, 170), (255, 180, 200), (200, 190, 255))[i % 5], float), rough=.3), 1, h); [box(f"{n}_st{s_}", (.03, 1.70, .04), (s_ * .45, .35, .17), m, 1, q) for s_ in (-1, 1)]; smile.put(n, 0, -.076, .0, .44, h)

    def run(self, v):                                                      # v = distance the belt has moved, away from the console, as belts do
        for j, o in enumerate(self.slat): o.location.y = 1.18 - (v + j * .28) % 1.68

    def at(self, x, y, z=0.0, k=1.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3


class Gym:
    def __init__(self, font):
        q = 256; yy, xx = np.mgrid[0:q, 0:q]; n_ = (fbm(q, q, (8, 8), 4, 43)[..., None] - .5) * 16
        self.floor = mk("rubber", np.array((66, 68, 76), float) + n_ + speck(q, q, 520, 1.0, 44) * np.array((96, 98, 104)) + speck(q, q, 300, .9, 45) * np.array((20, 90, 170)) + speck(q, q, 200, .9, 46) * np.array((180, 150, 10)), rough=.6, spec=.3)
        pan = ramp(fbm(q, q, (6, 6), 5, 41), (0, (186, 190, 198)), (1, (222, 224, 228))); pan[:, :3] *= .86; self.wall = mk("gwall", pan, rough=.6)
        self.low = tint("glow", (42, 44, 54), (56, 58, 70), 52, rough=.5); self.ceil_m = tint("gceil", (58, 60, 70), (74, 76, 88), 53, rough=.7); self.led = mk("gled", np.full((4, 4, 3), (255, 214, 70), float), emit=True, haze=0)
        self.st = tint("gst", (206, 216, 232), (240, 244, 252), 42, (2, 20), rough=.25, spec=.8); self.dark = tint("gdark", (44, 46, 66), (62, 66, 90), 46, rough=.6); st, dark = self.st, self.dark
        box("g_floor", (16, 20, .2), (0, -6.5, -.1), self.floor, 1.8); b = self.back = empty("g_back"); b.location = (0, 2.3, 0)
        box("g_w", (16, .2, 4.6), (0, .1, 2.3), self.wall, 2.4, b); box("g_l", (16, .04, .16), (0, -.02, .08), self.low, 2, b); box("g_l2", (16, .03, .07), (0, -.02, 2.10), self.led, 2, b)
        self.ceil = box("g_c", (16, 13, .1), (0, -3.6, 4.45), self.ceil_m, 2); self.lampm = mk("glamp", np.full((4, 4, 3), 255.0), emit=True, haze=0); self.lamps_o = [box(f"g_lp{i}", (1.6, .16, .05), (x, y, 4.36), self.lampm) for i, (x, y) in enumerate(((-1.7, .6), (1.7, .6), (-1.7, -1.6), (1.7, -1.6)))]
        for s in (-1, 1): box(f"g_s{s}", (.2, 13, 4.6), (s * 5.2, -3.6, 2.3), self.wall, 2.4)
        # the wall
        smile.put("gym", 0, -.02, 2.46, .92, b)
        self.ads = []
        for i, (x, z, w, h, t, px, bg, fg) in enumerate(((-1.12, 2.88, 1.16, .54, ["마지막 하나", "(구라)"], (124, 56), (255, 214, 60), [(214, 40, 60), (60, 50, 90)]), (1.12, 2.88, 1.16, .54, ["오운완", "(구경만 함)"], (122, 56), (150, 120, 250), [(255, 255, 255), (255, 236, 120)]), (-2.45, 2.9, .95, .8, ["3대", "0"], (68, 57), (255, 120, 150), (255, 255, 255)), (-1.12, 2.40, 1.14, .25, ["아 개힘드네"], (124, 30), (255, 120, 180), (255, 255, 255)), (1.12, 2.40, 1.06, .26, ["헬린이 ㄱㄱ"], (124, 30), (255, 158, 54), (255, 255, 255)), (2.45, 2.9, .95, .8, ["회원권", "기부함"], (78, 60), (90, 180, 255), (255, 255, 255)))):
            g = empty(f"g_ad{i}", b); g.location = (x, -.03, z + h / 2); im = Image.new("RGB", px, bg); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(font, 24); y = (px[1] - 27 * len(t)) / 2
            for k, l in enumerate(t): d.text(((px[0] - d.textlength(l, font=ft)) / 2, y), l, font=ft, fill=fg[k] if isinstance(fg, list) else fg); y += 27
            printed(f"g_adb{i}", (w, .04, h), (0, 0, -h / 2), im, g); self.ads.append(g)
        self._window(b); self._hang(); self._rack(b); self._water(); self._medal(font); self._scale(font); self._floorstuff()
        self.mills = [Mill(i, st, dark, font) for i in range(5)]
        for i, m in enumerate(self.mills): m.at(FARX + 3 * i, 0)
        self.bar = Barbell("bar", 1.05, (((232, 52, 60), .30), ((44, 110, 232), .27), ((255, 208, 50), .23)), st); self.bar2 = Barbell("bar2", 1.30, (((232, 52, 60), .36), ((44, 110, 232), .30)), st)
        for o in bpy.data.objects:                                          # light walks through the walls, like in every set
            if o.name.startswith(("g_w", "g_c", "g_s-", "g_s1", "g_l", "g_ad")) and not o.name.startswith(("g_wat", "g_wb", "g_wd", "g_wt")): o.visible_shadow = o.visible_diffuse = False
        self.bench = []
        for i, x in enumerate((-1.16, 1.16)):
            e = empty(f"g_bn{i}"); e.location = (x, 1.22, 0); m = cloth("vinyl", (44, 104, 214)); box(f"g_bnb{i}", (.86, .58, .14), (0, 0, .36), m, 1, e).modifiers.new("b", "BEVEL").width = .04; box(f"g_bnl{i}", (.5, .3, .30), (0, 0, .15), st, 1, e); smile.put(f"bn{i}", 0, -.30, .355, .24, e); self.bench.append(e)

    def _window(self, b):
        """Second floor above a shopping street, evening. The letters on the glass, as always, face the wrong way for the people inside. We do not do that joke."""
        rng = np.random.default_rng(5); h, w = 96, 420; a = ramp(np.linspace(0, 1, h), (0, (120, 130, 240)), (.55, (255, 160, 190)), (1, (255, 206, 140)))[:, None].repeat(w, 1); x = 0; k = 0
        while x < w:
            bw, bh = int(rng.integers(34, 54)), int(rng.integers(34, 70)); c = np.array([(130, 96, 190), (96, 110, 200), (180, 100, 180), (90, 140, 200)][rng.integers(4)], float); a[h - bh:, x:x + bw] = c
            if k % 3 == 1 and x + 36 < w: fc = smile.draw("smile")[::2, ::2]; m = fc[..., 3] > 0; z = a[h - bh + 5:h - bh + 5 + fc.shape[0], x + 2:x + 2 + fc.shape[1]]; mm = m[:z.shape[0], :z.shape[1]]; z[mm] = fc[:z.shape[0], :z.shape[1], :3][mm]
            else:
                for y_ in range(h - bh + 6, h - 4, 9):
                    for x_ in range(x + 5, min(w, x + bw) - 7, 10):
                        if rng.random() < .75: a[y_:y_ + 5, x_:x_ + 6] = (255, 236, 150)
            x += bw + 3; k += 1
        o = printed("g_win", (7.4, .03, 1.15), (0, -.02, 1.42), a, b); m = o.data.materials[0]; self.win = o
        mm = bpy.data.materials.new("gmirror"); mm.use_nodes = True; N = mm.node_tree.nodes; g = N.new("ShaderNodeBsdfGlossy"); g.inputs["Color"].default_value = (.80, .86, .90, 1); g.inputs["Roughness"].default_value = 0.0; mm.node_tree.links.new(g.outputs[0], next(n for n in N if n.type == "OUTPUT_MATERIAL").inputs[0])
        box("g_wmir", (4.4, .03, 1.80), (-2.96, -.05, 1.12), mm, 1, b)
        im = np.zeros((92, 320, 3)); im[:] = (120, 124, 136); im[70:] = (70, 72, 82)                                  # lockers on the far side: only the mirror ever sees them
        for x_ in range(0, 320, 20):
            for y_ in (6, 38): im[y_:y_ + 30, x_ + 1:x_ + 19] = ((255, 206, 70), (236, 238, 244), (90, 150, 240))[(x_ // 20 + y_) % 3]; im[y_ + 12:y_ + 17, x_ + 14:x_ + 16] = (60, 62, 72)
        printed("g_wfar", (16, .1, 4.6), (0, -15.4, 2.3), im[:, ::-1], b).visible_camera = False
        for i in range(4): box(f"g_wms{i}", (.025, .02, 1.80), (-5.1 + 1.45 * i, -.07, 1.12), self.st, 1, b)
        for i in range(6): box(f"g_wf{i}", (.07, .06, 1.2), (-3.7 + 7.4 * i / 5, -.03, 1.42), self.st, 1, b)
        for z in (.83, 2.0): box(f"g_wh{z}", (7.5, .07, .07), (0, -.03, z), self.st, 1, b)

    def _hang(self):
        """Up in the air: a punching bag nobody has punched, two rings, and boxes nobody has jumped on."""
        red, wh = cloth("sbag", (240, 60, 90)), cloth("sbw", (255, 250, 245)); q = self.bag = empty("g_sb"); q.location = (-1.62, 1.55, 3.2)
        lathe("g_sbb", [(.02, -1.62), (.20, -1.60), (.235, -1.52), (.235, -.74), (.20, -.66), (.02, -.64)], red, q, 24); lathe("g_sbs", [(.240, -.92), (.243, -.88), (.240, -.84)], wh, q, 24); rod("g_sbr", (0, 0, -.66), (0, 0, 1.2), .018, self.st, q); smile.put("sbag", 0, -.245, -1.20, .36, q)
        self.ring = []
        for i, x in enumerate((1.45, 1.98)):
            q = empty(f"g_rg{i}"); q.location = (x, 1.5, 3.9); rod(f"g_rgs{i}", (0, 0, .5), (0, 0, -1.25), .016, cloth("rgs", (50, 52, 62)), q); t = tube(f"g_rgr{i}", .028, cloth("rgr", (226, 184, 126)), 9, q); set_tube(t, [(.13 * sin(a), 0, -1.38 + .13 * cos(a)) for a in np.linspace(0, 2 * pi, 9)]); self.ring.append(q)
        self.box = []
        for i, (x, c) in enumerate(((-1.80, 0), (1.80, 0))):
            q = empty(f"g_bx{i}"); q.location = (x, 1.72, 0); box(f"g_bxb{i}", (.74, .60, .62), (0, 0, .31), cloth("ply", (222, 180, 124)), 1, q).modifiers.new("b", "BEVEL").width = .04; smile.put(f"bx{i}", 0, -.31, .34, .40, q); self.box.append(q)

    def _rack(self, b):
        """Dumbbells in every colour, smallest ones clean, big ones cleaner."""
        self.dumb = []; e = self.rack = empty("g_rack"); e.location = (-2.55, 1.55, 0)
        for z in (.30, .78): box(f"g_rs{z}", (1.7, .42, .05), (0, 0, z), self.dark, 1, e)
        for s in (-1, 1): box(f"g_rl{s}", (.07, .46, 1.0), (s * .84, 0, .5), self.st, 1, e)
        for i in range(8):
            q = empty(f"g_db{i}", e); q.location = (-.62 + .41 * (i % 4), -.06, (.33, .81)[i // 4] + .13); self.dumbbell(f"g_dbb{i}", q, RB[i % 6], .8); smile.put(f"db{i}", 0, -.20, 0, .19, q); self.dumb.append(q)

    def dumbbell(self, n, q, c, k=1.0):
        m = cloth(f"dbc{c}", c)
        for s in (-1, 1): o = lathe(f"{n}{s}", [(.10 * k, -.08 * k), (.14 * k, -.05 * k), (.14 * k, .05 * k), (.10 * k, .08 * k)], m, q, 8, flat=True); o.location = (0, s * .13 * k, 0); o.rotation_euler = (pi / 2, 0, 0)
        o = lathe(n + "h", [(.035 * k, -.12 * k), (.035 * k, .12 * k)], self.st, q, 8); o.rotation_euler = (pi / 2, 0, 0)

    def _water(self):
        """정수기. The quiet one."""
        w = self.water = empty("g_wat"); w.location = (.60, 1.86, .42); w.scale = (.86,) * 3; self.cab = box("g_cab", (.62, .5, .42), (.60, 1.86, .21), self.st); body = cloth("wat", (252, 252, 255)); blue = mk("jug", ramp(fbm(64, 64, (4, 4), 3, 9), (0, (70, 160, 250)), (1, (130, 206, 255))), rough=.15, spec=.9)
        box("g_wb", (.56, .50, 1.05), (0, 0, .525), body, 1, w).modifiers.new("b", "BEVEL").width = .04; j = self.jug = empty("g_jug", w); j.location = (0, 0, 1.05)
        lathe("g_jg", [(.07, 0), (.08, .06), (.235, .14), (.245, .20), (.23, .27), (.245, .34), (.245, .46), (.20, .53), (.05, .55)], blue, j, 20)
        for s, c in ((-1, (60, 130, 250)), (1, (240, 60, 70))): box(f"g_wt{s}", (.07, .09, .07), (s * .11, -.28, .60), cloth(f"wt{s}", c), 1, w)
        box("g_wd", (.36, .10, .04), (0, -.27, .40), self.st, 1, w); smile.put("water", 0, -.262, .83, .46, w); self.cup = empty("g_pc", w); self.cup.location = (.40, -.05, .55)
        lathe("g_pcc", [(.05, 0), (.075, .16), (.08, .17)], body, self.cup, 12)

    def _medal(self, font):
        q = self.medal = empty("g_md", self.water); q.location = (0, -.31, .48); g = mk("gold", np.full((8, 8, 3), (255, 204, 50), float), rough=.25, spec=.9); r = cloth("mdr", (240, 50, 70))
        for s in (-1, 1): t = tube(f"g_mdr{s}", .022, r, 2, q); set_tube(t, [(s * .22, .02, .20), (s * .02, 0, .10)])
        d = empty("g_mdd", q); d.rotation_euler = (pi / 2, 0, 0); lathe("g_mdc", [(.001, -.02), (.125, -.02), (.135, 0), (.125, .02), (.001, .02)], g, d, 24)
        im = Image.new("RGB", (26, 26), (255, 204, 50)); dr = ImageDraw.Draw(im); dr.fontmode = "1"; dr.text((8, -1), "1", font=ImageFont.truetype(font, 24), fill=(170, 60, 20)); printed("g_md1", (.13, .01, .13), (0, -.024, 0), im, q)

    def _scale(self, font):
        """The body-composition machine. It has bad news and a lovely smile."""
        q = self.scale = empty("g_inb"); q.location = (FARX, 0, 0); v = cloth("inb", (246, 246, 255)); box("g_ib", (.80, .80, .14), (0, 0, .07), self.dark, 1, q); box("g_ip", (.20, .14, 1.3), (0, .36, .72), v, 1, q)
        im = Image.new("RGB", (96, 72), (30, 40, 90)); d = ImageDraw.Draw(im); d.fontmode = "1"; f = ImageFont.truetype(font, 24); d.text((24, 8), "근육", font=f, fill=(255, 226, 90)); d.text((12, 38), "그대로", font=f, fill=(255, 255, 255)); h = self.inbody = empty("g_ih", q); h.location = (0, .32, 1.55)
        box("g_ihb", (.98, .12, .80), (0, .05, 0), v, 1, h).modifiers.new("b", "BEVEL").width = .04; printed("g_iht", (.84, .03, .56), (0, -.03, -.06), im, h)

    def _floorstuff(self):
        self.balls = []; self.wz, self.wk = .42, .86
        for i, (x, y, r, c) in enumerate(((-1.95, .55, .36, RB[4]), (1.98, .50, .32, RB[2]), (2.6, -.4, .28, RB[0]))):
            q = empty(f"g_yb{i}"); q.location = (x, y, 0); o = ball(f"g_ybb{i}", (r,) * 3, cloth(f"yb{i}", c), q, (0, 0, r), 24, 16); smile.put(f"yb{i}", 0, -r - .01, r * 1.02, r * 1.05, q); q["r"] = r; self.balls.append(q)
        self.ket = []
        for i, (x, y, c) in enumerate(((-1.62, -.35, RB[1]), (1.62, -.40, RB[5]))):
            q = empty(f"g_kb{i}"); q.location = (x, y, 0); m = cloth(f"kb{i}", c); ball(f"g_kbb{i}", (.19, .19, .18), m, q, (0, 0, .18), 16, 10); t = tube(f"g_kbh{i}", .032, m, 5, q); set_tube(t, [(-.10, 0, .30), (-.12, 0, .42), (0, 0, .48), (.12, 0, .42), (.10, 0, .30)]); smile.put(f"kb{i}", 0, -.20, .18, .24, q); self.ket.append(q)

    def dance(self, f, amt=1.0, t=0.0):
        k, beat = f % 6, f // 6; s = 1 if beat % 2 == 0 else -1; sq = [.80, .92, 1.08, 1.12, 1.05, .92][k]; H = [0, .05, .16, .20, .12, .02]
        for i, q in enumerate(self.ads): q.rotation_euler = (0, amt * .13 * s * (-1) ** i, 0); q.scale = (1 + amt * .12 * (1.1 - sq), 1, 1 + amt * .3 * (sq - .95))
        for i, q in enumerate(self.dumb): j = (f + 3 * (i % 2)) % 6; q.location.z = (.33, .81)[i // 4] + .13 + amt * H[j] * .9; q.rotation_euler = (0, amt * .30 * s * (-1) ** i, 0)
        for i, q in enumerate(self.bench): q.scale = (1 + amt * .06 * (1.1 - sq), 1, 1 + amt * .16 * (sq - .95))
        for i, q in enumerate(self.balls): j = (f + 3 * (i % 2)) % 6; h = [.80, .95, 1.10, 1.08, 1.0, .88][j]; q.location.z = amt * H[j] * 3.2; q.scale = (1 + amt * .5 * (1 - h),) * 2 + (1 + amt * (h - 1),); q.rotation_euler = (0, amt * .25 * s, 0)
        for i, q in enumerate(self.ket): j = (f + 3 * i) % 6; q.location.z = amt * H[j] * 1.4; q.rotation_euler = (0, amt * .4 * s * (-1) ** i, 0)
        w = self.water; w.location.z = self.wz + amt * H[k] * 1.5; w.rotation_euler = (0, amt * .20 * s, 0); w.scale = (self.wk * (1 + amt * .30 * (1 - sq)),) * 2 + (self.wk * (1 + amt * .55 * (sq - .95)),); self.jug.rotation_euler = (0, amt * -.28 * s, amt * f * .5); self.jug.location.z = 1.05 + amt * H[(f + 5) % 6] * .8       # nobody goes harder
        self.bag.rotation_euler = (0, amt * .30 * sin(f * pi / 6), amt * f * .05)
        for i, q in enumerate(self.ring): q.rotation_euler = (0, amt * .26 * sin(f * pi / 6 + i), 0)
        for i, q in enumerate(self.box): j = (f + 3 * i) % 6; q.scale = (1 + amt * .08 * (1.1 - sq), 1, 1 + amt * .25 * ([.80, .92, 1.08, 1.12, 1.05, .92][j] - .95))
        for m in self.mills: m.head.rotation_euler = (0, amt * .10 * s, 0); m.head.location.z = 1.30 + amt * .10 * (sq - .9)
        self.back.scale = (1, 1, 1 + amt * .12 * (sq - .95)); self.back.rotation_euler = (0, amt * .014 * s, 0); self.inbody.rotation_euler = (0, amt * .12 * s, 0)
        return dict(s=s, hop=amt * H[k], squash=1 + amt * .55 * (sq - .95))

    def lamps(self, col, k=1.0):
        e = next(n for n in self.lampm.node_tree.nodes if n.type == "EMISSION")
        for l in list(e.inputs[0].links): self.lampm.node_tree.links.remove(l)
        e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = k
