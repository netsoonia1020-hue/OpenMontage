"""EP08's set: a neighbourhood hairdresser. Mint and violet, two pump-up chairs, two mirrors with opinions, and a ball on the ceiling nobody mentioned when booking.
The hairdresser is a broccoli. That should have been a warning."""
import math
import numpy as np
import bpy
import smile, retro, outfit
from retro import box, ball, lathe, empty, tube, set_tube, KINDS
from metro import mk
from outfit import cloth, garment, trim, radius, sleeves
from office import soft, poster
from gym import rod, printed
from street import sign, House
sin, cos, pi = math.sin, math.cos, math.pi
MINT, VIO, CREAM, GOLD = (134, 244, 204), (136, 96, 255), (255, 250, 236), (255, 206, 60)
SEAT, WALL, MIR = .62, 2.6, 1.02


def perm(n, parent, R, col, flat=1.0, z=0.0):
    """Two hours, fifty thousand won, and it will not come out before spring."""
    q = empty(n, parent); q.location = (0, 0, z); m = cloth(n + "_m", col); P = [(0, 0, .30, .62)] + [(.62 * cos(a), .58 * sin(a), .02 + .14 * (i % 2), .46) for i, a in enumerate(np.linspace(0, 2 * pi, 9)[:-1])] + [(.36 * cos(a), .34 * sin(a), .46, .40) for a in np.linspace(.4, .4 + 2 * pi, 6)[:-1]]
    for i, (x, y, h, r) in enumerate(P): ball(f"{n}_{i}", (r * R, r * R, r * R * flat), m, q, (x * R, y * R, h * R * flat), 14, 10)
    q.scale = (.001,) * 3; return q


def cape(c, col, dot):
    """The big bib. Everybody looks equally helpless in it."""
    R = max(p[0] for p in c.prof); m = outfit.dots(c.name + "_cape", col, dot); o = lathe(c.name + "_cp", [(radius(c, .15) + .028, .158), (R + .050, .10), (R + .120, .02), (R + .180, -.085), (R + .165, -.090), (R + .040, .08)], m, c.body, 48, rep=5)
    t = cloth(c.name + "_cpt", CREAM); lathe(c.name + "_cpn", [(radius(c, .16) + .012, .138), (radius(c, .16) + .046, .156), (radius(c, .16) + .012, .178)], t, c.body, 40); return o


class Sprig:
    """What used to be on top of him. Five petals, one stalk, two legs, and plans of its own."""
    def __init__(self, n="sprig"):
        q = self.o = empty(n); b = self.b = empty(n + "_b", q); g = retro.T("leaf", rough=.6)
        for i in range(5):
            a = pi / 2 + 2 * pi * i / 5; e = empty(f"{n}_p{i}", b); e.location = (.17 * cos(a), 0, .40 + .17 * sin(a)); e.rotation_euler = (0, -a, 0); ball(f"{n}_pb{i}", (.21, .062, .115), g, e, (0, 0, 0), 14, 10)
        ball(n + "_c", (.185, .085, .185), g, b, (0, -.01, .40), 18, 12); st = tube(n + "_st", .036, g, 3, b); set_tube(st, [(0, .02, .66), (.0, .02, .80), (.07, .02, .90)]); ball(n + "_kn", (.050,) * 3, g, b, (.07, .02, .90), 10, 8); smile.put(n, 0, -.112, .40, .34, b)
        self.legs = [tube(f"{n}_l{i}", .026, g, 3, q) for i in (0, 1)]; self.feet = [ball(f"{n}_f{i}", (.060, .085, .042), cloth("shoe", (250, 250, 252)), q, (0, 0, 0), 12, 8) for i in (0, 1)]

    def pose(self, x, y, z, hop=0.0, lean=0.0, squash=1.0, yaw=0.0, k=1.0, step=0.0, spin=0.0, legs=True):
        q = self.o; q.location = (x, y, z); q.rotation_euler = (0, 0, yaw); q.scale = (k,) * 3; self.b.location = (0, 0, hop); self.b.rotation_euler = (0, lean + spin, 0); w = 1 / math.sqrt(squash); self.b.scale = (w, w, squash)
        for i, s in enumerate((-1, 1)):
            up = .13 * max(0, s * step); f = (s * .10, -.03 - .10 * max(0, s * step), .04 + up + (0 if legs else hop)); self.feet[i].location = f; set_tube(self.legs[i], [(s * .07, 0, .27 * squash + hop), (s * .11, -.05, .15 + hop * .5), (f[0], 0, f[2])])
            self.feet[i].hide_render = self.legs[i].hide_render = not legs


class Scissors:
    def __init__(self, n="sci"):
        q = self.o = empty(n); st = mk("scis", np.full((4, 4, 3), (226, 236, 250), float), rough=.25, spec=.9); self.h = []
        for s in (-1, 1):
            e = empty(f"{n}_h{s}", q); e.location = (0, -.03 * s, 0); outfit.ribbon(f"{n}_bl{s}", [(0, 0, -.12), (s * .02, 0, .10), (s * .035, 0, .62), (-s * .015, 0, 1.05)], (.055, .085, .070, .004), st, e, thick=.035); c = cloth(n + "_hm", (255, 92, 130)); a = tube(f"{n}_r{s}", .050, c, 17, e); set_tube(a, [(-s * .20 + .165 * cos(t), 0, -.40 + .21 * sin(t)) for t in np.linspace(0, 2 * pi, 17)]); rod(f"{n}_s{s}", (0, 0, -.08), (-s * .12, 0, -.24), .045, c, e); self.h.append(e)
        ball(n + "_pv", (.15, .075, .15), cloth(n + "_pm", GOLD), q, (0, -.02, 0), 18, 12); smile.put(n, 0, -.105, 0, .25, q)

    def pose(self, x, y, z, open_=.4, roll=0.0, k=1.0, yaw=0.0):
        self.o.location = (x, y, z); self.o.rotation_euler = (0, roll, yaw); self.o.scale = (k,) * 3
        for i, e in enumerate(self.h): e.rotation_euler = (0, (-1, 1)[i] * open_, 0)


class Salon:
    def __init__(self, font):
        self.font = font; yy, xx = np.mgrid[0:128, 0:128]; w = np.zeros((128, 128, 3)); w[:] = MINT; w[xx % 32 < 2] = (108, 226, 184); w[yy > 92] = VIO; w[(yy > 88) & (yy <= 92)] = CREAM
        o = box("sal_w", (14, .2, 5.2), (0, WALL + .1, 2.6), mk("salw", w, rough=.8), 1, None); o.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (3, 0), (3, 1), (0, 1)) for c in p])
        box("sal_f", (14, 12, .2), (0, -2.4, -.1), mk("salf", np.where((((xx // 32) + (yy // 32)) % 2)[..., None], CREAM, (176, 246, 222)).astype(float), rough=.35, spec=.5), 2.0); k = box("sal_c", (14, 12, .2), (0, -2.4, 5.2), cloth("salce", CREAM), 1)
        for q in (o, k): q.visible_shadow = q.visible_diffuse = False
        self.chair = [self._chair(i, x) for i, x in enumerate((-.86, .86))]; self.mir = [self._mirror(i, x) for i, x in enumerate((-MIR, MIR))]; sh = soft(box("sal_sh", (4.6, .46, .10), (0, WALL - .22, 1.52), cloth("salsh", CREAM), 1), .03); self.bot = []
        for i, (x, c, h) in enumerate(((-2.02, (255, 92, 130), .42), (-.17, GOLD, .50), (.17, (90, 170, 255), .40), (2.02, (255, 140, 70), .46), (-2.32, (90, 170, 255), .34), (2.32, (255, 92, 130), .36))):
            e = empty(f"bot{i}"); e.location = (x, WALL - .26, 1.57); lathe(f"bot_b{i}", [(.001, 0), (.125, 0), (.13, .03), (.13, h * .72), (.06, h * .84), (.06, h), (.001, h)], cloth(f"botm{i}", c), e, 20); lathe(f"bot_c{i}", [(.075, h * .94), (.075, h * 1.18), (.001, h * 1.18)], cloth("botcap", CREAM), e, 16); smile.put(f"bot{i}", 0, -.138, h * .40, .22, e); self.bot.append(e)
        self.hood = [self._hood(i, x) for i, x in enumerate((-.86, .86))]; self._pole(); self._ball(); self.sci = Scissors(); self.sprig = Sprig()
        self.pr = printed("sal_p", (3.3, .05, .50), (0, WALL - .03, 4.22), poster(font, ["커트 15,000 / 꼭지 별도"], (290, 42), CREAM, [VIO]))
        self.steam = [ball(f"stm{i}", (.17 + .03 * (i % 3),) * 3, cloth("stm", (255, 255, 255)), None, (0, 0, -20), 12, 8) for i in range(14)]

    def _chair(self, i, x):
        q = empty(f"sch{i}"); q.location = (x, 0, 0); ch = mk("schr", np.full((4, 4, 3), (228, 236, 250), float), rough=.2, spec=.9); v = cloth("schv", VIO); lathe(f"sch_b{i}", [(.001, 0), (.52, 0), (.52, .05), (.20, .10), (.10, .13), (.10, .22)], ch, q, 32)
        st = empty(f"sch_s{i}", q); po = lathe(f"sch_p{i}", [(.075, -1.2), (.075, 0)], ch, st, 16); soft(box(f"sch_c{i}", (1.12, .96, .24), (0, 0, -.13), v, 1, st), .09); soft(box(f"sch_k{i}", (1.02, .20, .80), (0, .50, .36), v, 1, st), .09)
        for s in (-1, 1): soft(box(f"sch_a{i}{s}", (.13, .72, .11), (s * .64, .05, .20), cloth("scha", GOLD), 1, st), .04); rod(f"sch_r{i}{s}", (s * .64, .1, -.1), (s * .64, .1, .18), .035, ch, st)
        soft(box(f"sch_f{i}", (.62, .26, .06), (0, -.66, -.36), ch, 1, st), .02); smile.put(f"sch{i}", 0, -.492, -.13, .30, st); return q, st

    def _mirror(self, i, x):
        q = empty(f"smr{i}"); q.location = (x, WALL - .02, 2.72); soft(box(f"smr_f{i}", (1.62, .12, 2.10), (0, 0, 0), cloth("smrf", GOLD), 1, q), .10); g = np.zeros((64, 64, 3)); yy, xx = np.mgrid[0:64, 0:64]; g[:] = (186, 236, 250); g[((xx + yy) % 40) < 6] = (226, 250, 255); printed(f"smr_g{i}", (1.36, .02, 1.84), (0, -.066, 0), g, q, .3); self.bulb = getattr(self, "bulb", [])
        for k in range(12): a = k / 12 * 2 * pi; bx, bz = max(-.745, min(.745, 1.2 * cos(a))), max(-.985, min(.985, 1.45 * sin(a))); self.bulb.append(ball(f"smr_b{i}{k}", (.062,) * 3, mk(f"bulb{k % 2}", np.full((4, 4, 3), ((255, 250, 214), (255, 226, 140))[k % 2], float), emit=True, haze=0), q, (bx, -.09, bz), 10, 8))
        return q

    def _hood(self, i, x):
        q = empty(f"shd{i}"); lathe(f"shd_b{i}", [(.76, -.02), (.80, .06), (.76, .36), (.56, .66), (.22, .80), (.001, .82)], cloth("shdm", (255, 130, 170)), q, 36); lathe(f"shd_r{i}", [(.77, -.05), (.84, .02), (.77, .09)], cloth("shdr", CREAM), q, 36); rod(f"shd_p{i}", (0, 0, .8), (0, 0, 5), .06, mk("schr", np.zeros((4, 4, 3))), q); smile.put(f"shd{i}", 0, -.80, .32, .56, q); q.location = (x, 0, 9); return q

    def _pole(self):
        q = self.pole = empty("spole"); q.location = (-1.86, 1.5, 1.35); yy, xx = np.mgrid[0:96, 0:96]; a = np.zeros((96, 96, 3)); a[:] = (255, 255, 255); k = (xx + yy) % 48; a[k < 14] = (236, 50, 70); a[(k >= 24) & (k < 38)] = (50, 110, 240)
        e = self.spin = empty("spole_s", q); lathe("spole_b", [(.17, -.55), (.17, .55)], mk("spolem", a, rough=.3), e, 28, rep=2); c = cloth("spolec", GOLD)
        for s in (-1, 1): ball(f"spole_c{s}", (.23, .23, .14), c, q, (0, 0, s * .60), 20, 12)
        lathe("spole_l", [(.05, -1.4), (.05, -.6)], c, q, 12); lathe("spole_f", [(.34, -1.35), (.30, -1.28), (.05, -1.25)], c, q, 24); smile.put("spole", 0, -.19, .02, .34, q)

    def _ball(self):
        q = self.dis = empty("sball"); r = np.random.default_rng(6); g = np.zeros((24, 48, 3)); C = ((255, 255, 255), (190, 236, 255), (255, 206, 236), (255, 240, 170), (190, 180, 255))
        for a in range(24):
            for b in range(48): g[a, b] = C[r.integers(5)]
        g = g.repeat(6, 0).repeat(6, 1); g[::6] = g[:, ::6] = (120, 110, 190); self.bs = empty("sball_s", q); ball("sball_b", (.46,) * 3, mk("sballm", g, rough=.2, spec=.9, haze=0), self.bs, (0, 0, 0), 32, 20); rod("sball_r", (0, 0, .4), (0, 0, 4), .025, cloth("spolec", GOLD), q); smile.put("sball", 0, -.475, 0, .52, q); q.location = (0, .6, 9)

    def pose(self, f, b, amt, hood=1.0, ball_=0.0, up=(0, 0), turn=(0, 0), hero=None):
        """hood 1 out of the way, 0 on your head. ball_: how far the ceiling has given in. up: the foot pump. turn: the chairs, on their axis."""
        s = b.sway(f); h, q = b.hop(f, amt), b.sq(f, amt)
        for i, (o, st) in enumerate(self.chair): st.location = (0, 0, SEAT + up[i]); st.rotation_euler = (0, 0, turn[i]); st.scale = (1, 1, 1 + .5 * (q - 1))
        for i, o in enumerate(self.mir): o.rotation_euler = (0, .05 * s * amt * (1, -1)[i], 0)
        for i, o in enumerate(self.bulb): o.scale = (.062 * (1 + amt * .45 * ((b.n(f) + i) % 2)),) * 3
        for i, e in enumerate(self.bot): v = amt * (1.6 if hero == "bot" else 1); e.location.z = 1.57 + v * b.hop(f, .8); e.rotation_euler = (0, v * .20 * s * (1, -1)[i % 2], 0); e.scale = (1, 1, 1 + v * .8 * (q - 1))
        for i, o in enumerate(self.hood): o.location.z = SEAT + up[i] + .42 + 4.2 * hood; o.rotation_euler = (0, .04 * sin(f * 2.1), 0)
        self.spin.rotation_euler = (0, 0, f * .28); self.pole.rotation_euler = (0, .10 * s * amt, 0); self.dis.location = (0, .7, 5.9 - 2.2 * ball_ + .3 * h); self.bs.rotation_euler = (0, 0, f * .12); self.pr.rotation_euler = (0, .07 * s * amt, 0)

    def puff(self, f, on, at=((-.86, 0, 1.2), (.86, 0, 1.2))):
        for i, o in enumerate(self.steam):
            u = (on + i * .37) % 1.0 if on is not None else 0; a = i * 2.4; x, y, z = at[i % 2]; o.location = (x + (.5 + .7 * u) * cos(a), y - .3 + .4 * sin(a), z + 1.0 * u) if on is not None else (0, 0, -20); k = .20 * (1 - u) + .01; o.scale = (k,) * 3


def barber(c):
    """브로콜리 원장. Does everybody the way she does herself."""
    n = c.name; KINDS[c.kind]["up"] = .050; c.expr("smug"); m = cloth(n + "_ap", VIO); trim(c, garment(c, m, [(0, .19), (.6, .22), (1.2, .33), (pi, .38)], "vest", .022), cloth(n + "_apt", GOLD), "vt", .016); sleeves(c, cloth(n + "_sl", CREAM), cloth(n + "_sh", (255, 92, 130))); c.ARM = .40


def shop(font):
    """The building, for later."""
    H = House("hsal", 4.0, 6.0, MINT, lit=(255, 244, 180), rows=6, cols=4, face=(0, .70, .55), limb=VIO); f = -1.26; sign("sh1", "방토헤어", .74, (0, f, 2.75), VIO, (255, 240, 120), font, H.o); sign("sh2", "꼭지 전문", .46, (0, f, 2.05), (255, 92, 130), (255, 255, 255), font, H.o); sign("sh3", "네일", .46, (-1.2, f, 1.02), GOLD, VIO, font, H.o); sign("sh4", "세탁소", .46, (1.0, f, 1.02), (90, 170, 255), (255, 255, 255), font, H.o); return H
