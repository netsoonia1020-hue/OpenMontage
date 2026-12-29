"""Outside the gym, for the third verse. The building has had enough of standing still.
A Korean side street after work: signs on every floor, a chicken place, a corner shop, flats behind, one moon. EX keeps it far from the room."""
import math
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFont
import retro, smile
from retro import box, ball, uv_mesh, empty, tube, set_tube, lathe
from metro import mk
from gym import printed
from outfit import cloth
sin, cos, pi = math.sin, math.cos, math.pi
EX = 200.0
SQ = [.80, .92, 1.08, 1.12, 1.05, .92]; HOP = [0, .08, .17, .19, .11, .01]


def sign(n, text, h, loc, bg, fg, font, parent, vertical=False):
    ft = ImageFont.truetype(font, 24)
    if vertical: W, H = 32, 27 * len(text) + 6
    else: W, H = int(ft.getlength(text)) + 14, 32
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); d.fontmode = "1"
    if vertical: [d.text(((W - ft.getlength(c)) / 2, 1 + 27 * i), c, font=ft, fill=fg) for i, c in enumerate(text)]
    else: d.text((7, 1), text, font=ft, fill=fg)
    return printed(n, (h * W / H, .10, h), loc, im, parent)


def lerp_(a, b, t): return a + (b - a) * t


class House:
    """A building with a face, two arms, and legs it has been hiding under the pavement."""
    def __init__(self, n, w, h, col, lit=(255, 232, 150), rows=3, cols=4, face=(0, .72, .5), limb=None, d=2.4):
        self.n, self.w, self.h = n, w, h; q = self.o = empty(n); px = 30; im = np.zeros((int(h * px), int(w * px), 3)); im[:] = col; H, W = im.shape[:2]; rng = np.random.default_rng(len(n) * 7 + int(w * 10))
        im += (rng.random((H, W, 1)) - .5) * 10; im[::15] *= .94
        fz = face[1]; y0, y1 = int(H * (1 - fz - .17)), int(H * (1 - fz + .17))
        for r in range(rows):
            for c in range(cols):
                a, b = int(H * (.06 + .88 * r / rows)), int(W * (.07 + .88 * c / cols)); hh, ww = int(H * .88 / rows * .62), int(W * .88 / cols * .74)
                if a + hh > y0 and a < y1: continue                          # the face needs the room
                im[a:a + hh, b:b + ww] = 58; im[a + 2:a + hh - 2, b + 2:b + ww - 2] = lit if rng.random() < .7 else (120, 130, 190)
        printed(n + "_b", (w, d, h), (0, 0, h / 2), im, q, .7); box(n + "_r", (w + .16, d + .16, .16), (0, 0, h + .02), cloth(n + "_rf", tuple(int(x * .62) for x in col)), 1, q)
        smile.put(n, 0, -d / 2 - .03, h * fz, w * face[2] * 1.5, q); m = cloth(n + "_l", limb or tuple(int(x * .84) for x in col)); sh = cloth("shoe", (250, 250, 252))
        self.arms = [tube(f"{n}_a{i}", .17 * w / 3, m, 3, q) for i in (0, 1)]; self.hands = [ball(f"{n}_h{i}", (.30 * w / 3,) * 3, sh, q) for i in (0, 1)]; self.legs = [tube(f"{n}_g{i}", .20 * w / 3, m, 3, q) for i in (0, 1)]; self.feet = [ball(f"{n}_f{i}", (.40 * w / 3, .58 * w / 3, .26 * w / 3), cloth(f"{n}_sh", (240, 60, 80)), q) for i in (0, 1)]
        self.d = d

    def pose(self, x, y=0, up=1.0, hop=0.0, squash=1.0, lean=0.0, twist=0.0, arms=(.2, .2), step=0, leg=.95, grip=None, gait=None):
        """up: how far it has got up. arms: 0 hangs, 1 straight up.
        gait: (phase, world dx, world dy, stride, lift) = actually going somewhere. The foot on the ground stays where it was put."""
        L = leg * up; q = self.o; q.location = (EX + x, y, (L + hop) if up > .02 else 0); q.rotation_euler = (0, lean, twist); wd = 1 / math.sqrt(squash); q.scale = (wd, wd, squash)
        for i, s in enumerate((-1, 1)):
            a = -1.1 + arms[i] * 2.5; r = self.w * .36 * min(1, up * 1.4 + .001); p = (s * self.w * .49, -.3, self.h * .52); e = (p[0] + s * r * cos(a) * .55 + s * .05, p[1] - .15, p[2] + r * sin(a) * .5); h_ = (p[0] + s * r * cos(a) * .9, p[1] - .2, p[2] + r * 1.15 * sin(a))
            if gait: b = -s * cos(gait[0]) * .8; e = (e[0], e[1] - b * .5, e[2]); h_ = (h_[0], h_[1] - b, h_[2])
            if grip is not None: h_ = (s * self.w * .58, -.75, grip); e = (s * self.w * .70, -.7, lerp_(p[2], grip, .45))
            set_tube(self.arms[i], [p, e, h_]); self.hands[i].location = h_
            for o in (self.arms[i], self.hands[i], self.legs[i], self.feet[i]): o.hide_render = up <= .02
            lift = .32 * (step == s); bz = -(L + hop * .8) / squash + .12 + lift; fx = s * self.w * .24
            gx = gy = 0
            if gait: p_ = gait[0] + pi * i; d = -gait[3] * cos(p_); bz = -(L + hop * .5) / squash + .12 + gait[4] * max(0, sin(p_)); gx, gy = d * (gait[1] * cos(twist) + gait[2] * sin(twist)), d * (gait[2] * cos(twist) - gait[1] * sin(twist))
            set_tube(self.legs[i], [(fx, 0, .1), (fx + gx * .45, -.12 + gy * .45 - .25 * bool(gait), bz / 2), (fx + gx, gy, bz + .06)]); self.feet[i].location = (fx + gx, gy - .16 - .2 * (step == s), bz)


class Car:
    def __init__(self, i, col):
        n = f"car{i}"; q = self.o = empty(n); m = cloth(n, col); g = mk("cgl", np.full((4, 4, 3), (170, 214, 250), float), rough=.15, spec=.9); k = cloth("tyre", (44, 46, 58))
        box(n + "_b", (1.15, 1.7, .48), (0, 0, .46), m, 1, q).modifiers.new("b", "BEVEL").width = .12; box(n + "_c", (.95, .95, .42), (0, .12, .86), m, 1, q).modifiers.new("b", "BEVEL").width = .12; box(n + "_w", (.80, .03, .28), (0, -.365, .88), g, 1, q)
        for x in (-.52, .52):
            for y in (-.5, .5): e = empty(f"{n}_w{x}{y}", q); e.location = (x, y, .24); e.rotation_euler = (0, pi / 2, 0); lathe(f"{n}_t{x}{y}", [(.12, -.09), (.24, -.08), (.24, .08), (.12, .09)], k, e, 16)
        smile.put(n, 0, -.87, .47, .66, q)

    def at(self, x, y, z, yaw=0, roll=0, k=1.0): self.o.location = (EX + x, y, z); self.o.rotation_euler = (0, roll, yaw); self.o.scale = (k,) * 3


class Street:
    LEG = 1.55
    def __init__(self, font):
        q = 256; rng = np.random.default_rng(3); a = np.full((q, q, 3), 84.0) + (rng.random((q, q, 1)) - .5) * 34; a[..., 2] += 12; asphalt = mk("asph", a, rough=.8); o = box("st_road", (190, 70, .2), (EX, 10, -.1), asphalt, 2.2)
        box("st_walk", (190, 5.2, .10), (EX, .6, .02), mk("walk", np.stack([np.where((np.add.outer(np.arange(64) // 16, np.arange(64) // 16) % 2)[..., None], (206, 200, 210), (186, 180, 194))[..., i] for i in range(3)], 2).astype(float), rough=.8), 1.2)
        wh = cloth("zebra", (250, 250, 250))
        for i in range(9): uv_mesh(f"st_z{i}", [(EX - 4.4 + i * 1.1, -6.4, .012), (EX - 3.8 + i * 1.1, -6.4, .012), (EX - 3.8 + i * 1.1, -3.2, .012), (EX - 4.4 + i * 1.1, -3.2, .012)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], wh)
        ye = cloth('lane', (255, 206, 60)); [box(f'st_y{i}', (190, .12, .02), (EX, y, .008), ye) for i, y in enumerate((-7.6, -7.9))]
        h = 160; t = np.linspace(0, 1, h)[:, None, None]; c = [np.array(x, float) for x in ((66, 60, 160), (150, 96, 200), (255, 150, 170), (255, 206, 140))]; g = np.where(t < .68, c[0] + (c[1] - c[0]) * t / .68, np.where(t < .855, c[1] + (c[2] - c[1]) * (t - .68) / .175, c[2] + (c[3] - c[2]) * (t - .855) / .145)).repeat(380, 1)
        for _ in range(170): y, x = rng.integers(0, 112), rng.integers(0, 380); g[y, x] = (255, 250, 220)
        sky = uv_mesh("st_sky", [(EX - 95, 34, -6), (EX + 95, 34, -6), (EX + 95, 34, 80), (EX - 95, 34, 80)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], mk("skyd", g, emit=True, haze=0)); sky.visible_shadow = sky.visible_diffuse = False
        G = self.gym = House("hgym", 4.0, 5.8, (188, 192, 204), rows=5, cols=4, face=(0, .70, .52), limb=(255, 206, 60)); f = -1.26
        sign("sg1", "하나더 헬스", .62, (0, f, 2.92), (30, 32, 44), (255, 220, 60), font, G.o); sign("sg2", "2년 등록시 할인", .34, (0, f, 2.38), (240, 60, 80), (255, 255, 255), font, G.o); sign("sg3", "분식", .50, (-.9, f, .98), (255, 120, 60), (255, 255, 255), font, G.o); sign("sg4", "약국", .50, (.9, f, .98), (50, 180, 110), (255, 255, 255), font, G.o)
        sign("sg5", "노래방", 1.5, (2.22, -1.0, 4.5), (150, 90, 250), (255, 250, 160), font, G.o, True); sign("sg6", "PC방", 1.5, (2.22, -1.0, 2.7), (40, 120, 240), (255, 255, 255), font, G.o, True)
        self.chick = House("hchk", 2.9, 3.5, (255, 176, 84), rows=3, cols=3, face=(0, .74, .52)); sign("sg7", "24시 치킨", .56, (0, f, 1.55), (220, 44, 50), (255, 240, 130), font, self.chick.o)
        self.cu = House("hcu", 2.9, 3.1, (150, 226, 214), rows=3, cols=3, face=(0, .74, .52)); sign("sg8", "편의점", .56, (0, f, 1.35), (90, 70, 210), (255, 255, 255), font, self.cu.o)
        self.flats = [House(f"hap{i}", w, h_, c_, rows=7, cols=4, face=(0, .80, .55), d=2) for i, (w, h_, c_) in enumerate(((3.4, 8.2, (206, 160, 220)), (3.2, 10.4, (150, 170, 236)), (3.4, 9.0, (246, 168, 180)), (3.2, 10.8, (170, 200, 240)), (3.4, 7.8, (226, 190, 240))))]
        m = self.moon = empty("st_moon"); m.location = (EX + 3.6, 26, 21); o = ball("st_mb", (2.3, .3, 2.3), mk("moonm", np.full((8, 8, 3), (255, 240, 170), float), emit=True, haze=0), m, (0, 0, 0), 32, 20); o.visible_shadow = o.visible_diffuse = False; smile.put("moon", 0, -.34, 0, 2.9, m)
        self.cars = [Car(0, (255, 206, 60)), Car(1, (90, 170, 255))]; p = self.pole = empty("st_pole"); st = cloth("polem", (90, 94, 112)); retro.lathe("st_pp", [(.07, 0), (.06, 3.4)], st, p, 10); box("st_tl", (1.25, .22, .50), (.55, 0, 3.4), cloth("tlb", (52, 54, 70)), 1, p)
        for i, c_ in enumerate(((255, 70, 80), (255, 206, 60), (70, 226, 130))): ball(f"st_tl{i}", (.17, .06, .17), mk(f"tlm{i}", np.full((4, 4, 3), c_, float), emit=True, haze=0), p, (.16 + .39 * i, -.12, 3.4), 14, 8)
        self.bar = empty("st_bar"); b = tube("st_brod", .10, cloth("lampm", (220, 226, 238)), 2, self.bar); set_tube(b, [(-3.3, 0, 0), (3.3, 0, 0)]); self.dance(0, 0, 0)

    def dance(self, f, amt, stand=1.0, lift=False):
        """Big things move slowly: one landing every two beats, everybody leaning the same way.
        amt: the neighbours. stand: how far the gym has got to its feet. lift: with the cars."""
        u = (f % 12) / 2; at = lambda T: lerp_(T[int(u)], T[(int(u) + 1) % 6], u % 1); H, q = at(HOP), 1 + (at(SQ) - 1) * .75 * stand; s = sin(f * 2 * pi / 24); foot = (1 if (f // 12) % 2 else -1) if 1.5 <= u <= 4.5 else 0
        up = (1.0, 1.0) if lift else (.55 + .45 * s, .55 - .45 * s)
        self.gym.pose(0, .4, stand, H * 2.4 * stand, q, (.05 if lift else .14) * s * stand, 0, up, foot, self.LEG, self.gym.h + .75 if lift else None)
        for h_, x in ((self.chick, -4.0), (self.cu, 4.0)): h_.pose(x, .7, amt, H * 2.6 * amt, 1 + (at(SQ) - 1) * amt, .145 * s * amt, 0, up, foot)
        for i, h_ in enumerate(self.flats): h_.pose((i - 2) * 4.3, 9.5 + (i % 2), 0, 0, 1 + .75 * (at(SQ) - 1) * amt, .07 * s * amt); h_.o.location.z = H * 2 * amt
        self.moon.rotation_euler = (0, .30 * s * amt, 0); self.moon.location.z = 21; self.pole.location = (EX - 5.9, -2.3, 0); self.pole.rotation_euler = (0, .10 * s * amt, 0)
        z = self.gym.o.location.z + self.gym.h * q + .85; tl = .05 * s
        if lift:
            self.bar.location = (EX, -.5, z); self.bar.rotation_euler = (0, tl, 0)
            for i, c in enumerate(self.cars): x = (-2.75, 2.75)[i]; c.at(x * cos(tl), -.5, z - x * sin(tl) - .62, 0, tl)
        else:
            self.bar.location = (EX + 60, 0, 0)
            for i, c in enumerate(self.cars): c.at((-4.9, 4.9)[i], -4.3, H * 1.6 * amt, .5 * (-1) ** (i + 1), .10 * s * amt)
        return z
