"""EP04's set: Monday, one minute to seven. A bunk bed the colour of butter in a blue room, a duvet that does not want you to leave, an alarm clock doing its job,
and a flock of sheep who were counted once and stayed. The wall can sink into the floor: behind it there is a pink sky, because you are still asleep."""
import math
import numpy as np
import bpy
import retro, smile
from retro import box, ball, lathe, empty, tube, set_tube, KINDS, Toy, material, to_image, ramp, fbm, uv_mesh
from metro import mk
from outfit import cloth
from office import soft
from gym import rod, printed
from street import sign
from studio import sky, exp
sin, cos, pi = math.sin, math.cos, math.pi
LOW, TOP = .52, 2.16                                                     # the two mattresses
KINDS["sheep"] = dict(R=.33, H=.62, lobes=0, top=-.16, p=2.1)


class Sheep(Toy):
    def __init__(self, i):
        if not bpy.data.materials.get("m_sheep"): material("m_sheep", to_image("sheep", np.clip(ramp(fbm(64, 128, (3, 6), 3, 7), (0, (255, 206, 180)), (1, (255, 224, 200))), 0, 255).astype(np.uint8)), .5, .3)
        super().__init__("sheep", f"shp{i}"); w = cloth("wool", (255, 252, 248)); q = self.body; R, Hh = self.R, self.H
        for k in range(9): a = pi / 2 + (k - 4) * .42; ball(f"{self.name}_w{k}", (.15, .13, .15), w, q, (R * .98 * cos(a), R * .80 * sin(a), .20 + .05 * (k % 2)), 12, 8)
        for k in range(7): a = pi / 2 + (k - 3) * .50; ball(f"{self.name}_v{k}", (.14, .13, .14), w, q, (R * .92 * cos(a), R * .72 * sin(a), .44 + .04 * (k % 2)), 12, 8)

    def _hat(self):
        w = cloth("wool", (255, 252, 248)); sk = cloth("shear", (255, 176, 160))
        for k, (x, y, z, r) in enumerate(((0, -.10, .02, .13), (-.14, -.06, -.02, .11), (.14, -.06, -.02, .11), (0, .06, .05, .14))): ball(f"{self.name}_c{k}", (r, r * .9, r * .85), w, self.crown, (x, y, z), 12, 8)
        for s in (-1, 1): ball(f"{self.name}_e{s}", (.11, .035, .055), sk, self.crown, (s * .31, -.02, -.12), 10, 6).rotation_euler = (0, s * .5, 0)


class Duvet:
    """이불. Seven soft bars in a chain, so that it can wave. It has never let anybody go on time."""
    N, L, W = 7, .19, 1.25
    def __init__(self):
        q = self.o = empty("duv"); m = cloth("duvm", (120, 232, 200), dots=(255, 255, 250)); e = cloth("duve", (255, 252, 244)); self.seg = []; p = q
        for i in range(self.N): s = empty(f"duv_s{i}", p); s.location = (0, 0, -self.L if i else 0); soft(box(f"duv_b{i}", (self.W, .15, self.L * 1.12), (0, 0, -self.L / 2), e if i == 0 else m, .55, s), .07, 4); self.seg.append(s); p = s
        self.fe = empty("duv_f", self.seg[3]); self.fe.location = (0, -.10, -.08); smile.put("duv", 0, 0, 0, .74, self.fe)

    def at(self, loc, roll=0.0, face=None, scale=1.0, wave=0.0, ph=0.0, bend=0.0, yaw=0.0):
        """roll 0: hangs down. pi/2: streams to the left like a flag. -pi/2: lies to the right."""
        self.o.location = loc; self.o.rotation_euler = (0, roll, yaw); self.o.scale = (scale,) * 3; self.fe.rotation_euler = (0, -roll if face is None else face, 0)
        for i, s in enumerate(self.seg): s.rotation_euler = (bend + wave * sin(ph - i * .9) * (.4 + .6 * min(1, i / 3)), 0, 0)


class Alarm:
    """자명종. Two bells, one job."""
    def __init__(self, n, col, bell):
        q = self.o = empty(n); b = self.b = empty(n + "_b", q); m = cloth(n + "_m", col); g = cloth(n + "_g", bell); d = empty(n + "_d", b); d.location = (0, 0, .46); d.rotation_euler = (pi / 2, 0, 0)
        lathe(n + "_c", [(.001, -.15), (.34, -.15), (.40, -.08), (.40, .08), (.36, .15), (.001, .15)], m, d, 36); lathe(n + "_f", [(.001, .15), (.32, .15), (.32, .165), (.001, .165)], cloth("alf", (255, 252, 240)), d, 36); smile.put(n, 0, -.175, .47, .50, b)
        for s in (-1, 1): e = empty(f"{n}_be{s}", b); e.location = (s * .24, 0, .84); e.rotation_euler = (0, s * .45, 0); lathe(f"{n}_bl{s}", [(.20, -.04), (.19, .03), (.12, .11), (.03, .14)], g, e, 20); ball(f"{n}_ft{s}", (.09, .12, .07), g, q, (s * .20, -.02, .06), 12, 8)
        self.ham = empty(n + "_hm", b); self.ham.location = (0, 0, .82); rod(n + "_hr", (0, 0, 0), (0, 0, .17), .022, g, self.ham); ball(n + "_hb", (.05, .05, .05), g, self.ham, (0, 0, .19), 10, 8)

    def at(self, x, y, z, k=1.0, ring=0.0, f=0, lean=0.0, sq=1.0, yaw=0.0):
        self.o.location = (x, y, z + .05 * ring * (f % 2)); self.o.rotation_euler = (0, lean + .13 * ring * (1 if f % 2 else -1), yaw); self.o.scale = (k,) * 3; self.b.scale = (1, 1, sq); self.ham.rotation_euler = (0, .7 * ring * (1 if f % 2 else -1), 0)


class Room:
    def __init__(self, font):
        yy, xx = np.mgrid[0:256, 0:256]; w = np.zeros((256, 256, 3)); w[:] = (84, 100, 220); w[xx % 64 < 32] = (96, 114, 232)
        for x, y in ((48, 40), (16, 104), (48, 168), (16, 232)): w[(abs(xx % 64 - x) + abs(yy - y)) < 7] = (255, 226, 110)
        self.wall = empty("rm_w"); box("rm_wb", (9, .2, 5.2), (0, 0, 2.6), mk("rwall", w, rough=.8, spec=.1), 2.4, self.wall); soft(box("rm_wr", (9, .1, .30), (0, -.14, .15), cloth("rskirt", (255, 250, 240)), 1, self.wall), .02)
        self.floor = box("rm_f", (60, 60, .2), (0, 0, -.1), mk("rfloor", np.where((((xx // 32) + (yy // 32)) % 2)[..., None], (190, 150, 250), (176, 134, 240)).astype(float), rough=.8), 3.0); self._wall(font); self._bed(); self._dream()
        self.duvet = Duvet(); self.clock = Alarm("alm", (255, 116, 150), (255, 214, 70)); self.phone = empty("rph"); soft(box("rph_b", (.36, .07, .62), (0, 0, .31), cloth("rphm", (60, 50, 110)), 1, self.phone), .05); printed("rph_s", (.30, .02, .54), (0, -.035, .31), self._screen(font), self.phone, .4); smile.put("rph", 0, -.055, .22, .26, self.phone)
        self.sheep = [Sheep(i) for i in range(10)]

    def _screen(self, font):
        from PIL import Image, ImageDraw, ImageFont
        im = Image.new("RGB", (60, 108), (190, 236, 255)); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(font, 12); d.rectangle((3, 6, 57, 36), fill=(255, 255, 255)); d.text((8, 8), "알람", font=ft, fill=(236, 52, 60)); d.text((8, 21), "17개", font=ft, fill=(30, 40, 90)); return im

    def _wall(self, font):
        w = self.wall; q = self.win = empty("rm_win", w); q.location = (-1.55, -.13, 3.55); t = np.linspace(0, 1, 64)[:, None]; g = np.stack([np.interp(t[:, 0], (0, .6, 1), c) for c in ((70, 170, 255), (90, 120, 160), (190, 150, 150))], 1)[:, None].repeat(48, 1)
        printed("rm_wg", (1.15, .03, 1.35), (0, 0, 0), g, q, .5); soft(box("rm_wf", (1.35, .06, 1.55), (0, .03, 0), cloth("rframe", (255, 250, 240)), 1, q), .03); self.sun = ball("rm_sun", (.26, .03, .26), mk("rsun", np.full((4, 4, 3), (255, 226, 110), float), emit=True, haze=0), q, (0, -.03, -.35), 24, 14); smile.put("rsun", 0, -.07, -.35, .32, q)
        for s in (-1, 1): soft(box(f"rm_cu{s}", (.42, .10, 1.75), (s * .72, -.10, -.02), cloth("rcur", (255, 150, 180)), 1, q), .05)
        c = self.cal = empty("rm_cal", w); c.location = (1.62, -.14, 3.55); im = np.full((60, 52, 3), 255.0); im[:16] = (236, 60, 66); printed("rm_cb", (1.0, .05, 1.16), (0, 0, 0), im, c); sign("rm_cs", "월", .52, (0, -.06, -.22), (255, 255, 255), (236, 60, 66), font, c); smile.put("cal", 0, -.045, .42, .30, c); g = self.page = empty("rm_pg", c); g.location = (0, -.10, .30); im = np.full((44, 52, 3), 255.0); printed("rm_pb", (1.0, .02, .88), (0, 0, -.44), im, g); sign("rm_ps", "일", .52, (0, -.03, -.52), (255, 255, 255), (236, 60, 66), font, g); g.scale = (.001,) * 3

    def _bed(self):
        B = self.bed = empty("bed"); m = cloth("bedm", (255, 190, 50)); d = cloth("bedd", (246, 150, 40)); s = cloth("sheet", (255, 252, 244)); p = cloth("pillow", (255, 170, 200), dots=(255, 214, 228))
        for x in (-1.52, 1.52):
            for y in (-.62, .62): soft(box(f"bed_p{x}{y}", (.17, .17, 2.95), (x, y, 1.50), m, 1, B), .05); ball(f"bed_k{x}{y}", (.12, .12, .12), d, B, (x, y, 3.02), 14, 10)
        for j, z in enumerate((LOW, TOP)):
            soft(box(f"bed_d{j}", (3.0, 1.30, .16), (0, 0, z - .22), m, 1, B), .04); soft(box(f"bed_m{j}", (2.86, 1.22, .20), (0, 0, z - .09), s, 1, B), .07); soft(box(f"bed_r{j}", (2.92, .09, .30), (0, -.66, z - .24), d, 1, B), .04); smile.put(f"bed{j}", 0, -.712, z - .235, .40, B); soft(box(f"bed_b{j}", (2.95, .08, .62), (0, .62, z + .26), d, 1, B), .04)
        self.pil = []
        for j, z in enumerate((LOW, TOP)): q = empty(f"pil{j}", B); q.location = (1.02, .06, z); o = ball(f"pil_b{j}", (.40, .34, .17), p, q, (0, 0, .13), 20, 12); smile.put(f"pil{j}", 0, -.345, .13, .26, q); self.pil.append(q)
        self.leg = [tube(f"bed_l{i}", .10, m, 3, B) for i in range(4)]; self.foot = [ball(f"bed_f{i}", (.20, .30, .14), cloth("bedsh", (236, 60, 80)), B) for i in range(4)]

    def stand(self, up=0.0, ph=None, stride=.8, lift=.55, hop=0.0):
        """The bed's own legs. up: how long they are. ph: the phase of a run to the right."""
        B = self.bed; B.location.z = up + hop
        for i, (x, y) in enumerate(((-1.4, -.55), (1.4, -.55), (-1.4, .55), (1.4, .55))):
            a = pi * ((i in (1, 2))) + (ph or 0); gx, gz = (-stride * cos(a), lift * max(0, sin(a))) if ph is not None else (0, 0); z = -B.location.z + .13 + gz; set_tube(self.leg[i], [(x, y, .3), (x + gx * .5 + .10, y - .06, (z + .3) / 2), (x + gx, y, z)]); self.foot[i].location = (x + gx, y - .06, z)
            for o in (self.leg[i], self.foot[i]): o.hide_render = up < .05

    def _dream(self):
        o = self.dome = uv_mesh("rm_sky", [(-60, 26, -14), (60, 26, -14), (60, 26, 44), (-60, 26, 44)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mk("dsky", np.zeros((4, 4, 3)), emit=True, haze=0)); o.visible_shadow = o.visible_diffuse = False
        sky(o, [(0, (120, 96, 250)), (.40, (210, 120, 250)), (.62, (255, 140, 190)), (.80, (255, 200, 170)), (1, (255, 232, 170))], 26, (255, 236, 246)); c = cloth("cloud", (255, 226, 244)); self.cloud = []
        for i in range(9):
            q = empty(f"cld{i}"); [ball(f"cld_b{i}{k}", (r * 1.2, r, r * .8), c, q, (x, 0, z), 18, 12) for k, (x, z, r) in enumerate(((-.72, 0, .46), (0, .12, .66), (.72, 0, .50)))]
            if i % 2 == 0: smile.put(f"cld{i}", 0, -.67, .06, .55, q)
            self.cloud.append(q)
        self.star = []
        for i in range(8):
            q = empty(f"str{i}"); m = mk(f"starm{i % 3}", np.full((4, 4, 3), ((255, 232, 100), (255, 170, 210), (150, 240, 230))[i % 3], float), emit=True, haze=0); P = [((.30 if k % 2 == 0 else .15) * sin(pi * k / 5), (.30 if k % 2 == 0 else .15) * cos(pi * k / 5)) for k in range(10)]
            uv_mesh(f"str_m{i}", [(x, 0, z) for x, z in P] + [(0, -.06, 0)], [(k, (k + 1) % 10, 10) for k in range(10)], [((0, 0), (1, 0), (1, 1))] * 10, m, q, False); smile.put(f"str{i}", 0, -.075, -.01, .24, q); self.star.append(q)

    def dream(self, f, beat, u, amt=1.0):
        """u 0: a room. 1: the wall has gone and nobody minds."""
        w = 2.3 - 0; self.wall.location = (0, w, -5.6 * u); s = beat.sway(f); h = beat.hop(f, amt)
        P = [(-2.5, 1.5, -.1), (2.5, 1.5, -.1), (-1.5, 3.4, 3.7), (1.5, 3.4, 3.7), (0, 4.2, 4.6), (-3.6, 4, 2.2), (3.6, 4, 2.2), (-3.0, -1.2, -.2), (3.0, -1.2, -.2)]
        for i, q in enumerate(self.cloud): x, y, z = P[i]; q.location = (x, y, z - 7 * (1 - u) + h * .5 + .10 * s * (-1) ** i); q.scale = (1 + .05 * s * amt,) * 3
        for i, q in enumerate(self.star): a = 2 * pi * i / 8 + f * .012; q.location = (2.5 * cos(a), 2.9, 5.0 + 1.0 * sin(a) + 9 * (1 - u)); q.rotation_euler = (0, .35 * s, 0); q.scale = (1 + h,) * 3
        self.cal.rotation_euler = (0, .10 * s * amt, 0); self.win.rotation_euler = (0, .05 * s * amt, 0)
