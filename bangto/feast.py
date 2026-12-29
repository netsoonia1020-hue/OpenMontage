"""EP10's sets: a singing room, a tour coach, a bed that is three hours long, and the last train home.
Pink and violet the whole way down. The coach has the tasselled curtains, because they always do."""
import math
import numpy as np
import bpy
import smile, retro
from retro import box, ball, lathe, empty, tube, set_tube
from metro import mk
from outfit import cloth
from office import soft
from gym import rod
from street import sign, House
sin, cos, pi = math.sin, math.cos, math.pi
NX, BX, HX = -34.0, -60.0, -86.0                                        # singing room, coach, home
PINK, VIO, CYAN, YEL, WHITE, INK, RED = (255, 96, 170), (92, 52, 190), (90, 226, 255), (255, 216, 62), (255, 255, 255), (52, 40, 78), (244, 54, 76)
SONGS = ["집에 보내줘~", "막차 끊긴다~", "내일도 출근~", "서비스 +120분"]


def glow(n, c): return mk("gl_" + n, np.full((4, 4, 3), c, float), emit=True, haze=0)
def ghost(o): o.visible_shadow = o.visible_diffuse = False; return o


class Room:
    """노래방. Room 7, no windows, one hour that keeps growing."""
    def __init__(self, font):
        q = self.o = empty("nrb"); q.location = (NX, 0, 0); w = np.zeros((64, 64, 3)); w[:] = VIO; w[:, ::16] = (124, 78, 226); w[:, 1::16] = (124, 78, 226); ghost(box("nrb_w", (9, .2, 5.4), (0, 2.6, 2.7), mk("nrbw", w, rough=.8), 1.2, q)); f = np.zeros((64, 64, 3)); f[:] = (120, 60, 190); yy, xx = np.mgrid[0:64, 0:64]; f[((xx // 32 + yy // 32) % 2) == 0] = (236, 88, 176); box("nrb_f", (9, 12, .2), (0, -2.4, -.1), mk("nrbf", f, rough=.35, spec=.4), 1.6, q)
        t = self.tv = empty("ntv", q); soft(box("ntv_b", (3.1, .22, 1.62), (0, 0, 0), cloth("tvb", (44, 34, 84)), 1, t), .08); ghost(box("ntv_s", (2.9, .04, 1.42), (0, -.12, 0), glow("tv", (86, 150, 255)), 1, t)); smile.put("ntv", 0, -.15, .26, .80, t); self.lyr = []
        for i, s in enumerate(SONGS): e = empty(f"ntv_t{i}", t); sign(f"ntv_x{i}", s, .38, (0, -.16, -.42), (44, 34, 84), YEL if i < 3 else (255, 120, 150), font, e); self.lyr.append(e)
        self.neon = []
        for i, (s, c) in enumerate(((-1, PINK), (1, CYAN))): o = tube(f"neon{i}", .035, glow(f"neon{i}", c), 5, q); set_tube(o, [(s * 1.80, 2.42, .3), (s * 1.80, 2.42, 1.8), (s * 1.75, 2.42, 3.2), (s * 1.3, 2.42, 3.55), (s * .1, 2.42, 3.55)]); ghost(o); self.neon.append(o)
        self.sofa = []
        for s in (-1, 1): e = empty(f"sofa{s}", q); m = cloth(f"sofam{s}", (255, 84, 120) if s < 0 else (255, 170, 60)); soft(box(f"sofa_b{s}", (1.1, 1.0, .46), (0, 0, .23), m, 1, e), .12); soft(box(f"sofa_k{s}", (1.1, .28, 1.1), (0, .42, .62), m, 1, e), .12); smile.put(f"sofa{s}", 0, .265, .82, .62, e); e.location = (s * 1.42, 1.65, 0); self.sofa.append(e)
        self.ball = empty("nball", q); self.ball.location = (0, 1.0, 3.62); tiles = np.random.default_rng(2).choice([170, 220, 255], (16, 32, 1)) * np.array([[[1, .92, 1.0]]]); ball("nball_b", (.40, .40, .40), mk("nballm", tiles, rough=.15, spec=.9), self.ball, (0, 0, 0), 24, 16); self.bf = smile.put("nball", 0, -.45, 0, .5, self.ball)
        self.tamb = [Tamb(i) for i in range(3)]; self.mic = Mic()

    def show(self, i): [setattr(o, "hide_render", k != i) for k, e in enumerate(self.lyr) for o in e.children_recursive]

    def pose(self, f, b, amt, song=0):
        s = b.sway(f); q = b.sq(f, amt); self.show(song); self.tv.location = (0, 2.30, 2.34 + b.hop(f, amt * .8)); self.tv.rotation_euler = (0, .07 * amt * s, 0); self.tv.scale = (2 - q, 1, q)
        for i, e in enumerate(self.sofa): e.scale = (1, 1, b.sq(f + 3 * i, amt * 1.5)); e.rotation_euler = (0, .06 * s * amt, 0)
        self.ball.location.z = 3.62 + b.hop(f, amt); self.ball.rotation_euler = (0, .2 * s * amt, 0)


class Tamb:
    """탬버린. It did not ask for this."""
    def __init__(self, i):
        n = f"tamb{i}"; q = self.o = empty(n); d = empty(n + "_d", q); d.rotation_euler = (pi / 2, 0, 0); lathe(n + "_r", [(.27, -.07), (.33, -.07), (.33, .07), (.27, .07), (.27, -.07)], cloth(n + "_m", (RED, YEL, CYAN)[i % 3]), d, 32); lathe(n + "_f", [(.001, .02), (.27, .02), (.27, .03), (.001, .03)], cloth("tambs", (255, 250, 236)), d, 32)
        for k in range(6): a = k * pi / 3 + .3; ball(f"{n}_j{k}", (.07, .10, .07), cloth("jing", (255, 206, 80)), q, (.33 * cos(a), 0, .33 * sin(a)), 10, 8)
        smile.put(n, 0, -.10, .0, .42, q)

    def at(self, x, y, z, k=1.0, roll=0.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, roll, 0)


class Mic:
    def __init__(self):
        q = self.o = empty("nmic"); lathe("nmic_h", [(.05, -.42), (.09, 0), (.001, .02)], cloth("michm", (60, 50, 96)), q, 16); ball("nmic_b", (.15, .15, .15), cloth("micbm", (210, 214, 236)), q, (0, 0, .10), 18, 12); lathe("nmic_r", [(.10, -.03), (.12, 0), (.10, .03)], cloth("micr", PINK), q, 18); smile.put("nmic", 0, -.16, .11, .24, q)

    def at(self, x, y, z, k=1.0, roll=0.0): self.o.location = (x, y, z); self.o.scale = (k,) * 3; self.o.rotation_euler = (0, roll, 0)


class Coach:
    """관광버스, from the driver's side of things. Everybody is standing. Nobody is supposed to be standing."""
    ROWS = (0.5, 2.0, 3.5)
    def __init__(self, font):
        q = self.o = empty("cch"); q.location = (BX, 0, 0); f = np.zeros((64, 64, 3)); f[:] = (250, 120, 160); yy, xx = np.mgrid[0:64, 0:64]; f[((xx % 32 - 16) ** 2 + (yy % 32 - 16) ** 2) < 40] = (255, 214, 90); box("cch_f", (5.2, 14, .2), (0, 0, -.1), mk("cchf", f, rough=.5), 1.0, q)
        ghost(box("cch_b", (5.2, .2, 4.0), (0, 5.6, 2.0), cloth("cchb", (255, 196, 90)), 1, q)); ghost(box("cch_c", (5.2, 14, .1), (0, 0, 3.75), cloth("cchc", (150, 90, 230)), 1, q)); sk = np.stack([np.interp(np.linspace(0, 1, 64), (0, .6, 1), c) for c in ((70, 236, 255), (90, 120, 200), (210, 190, 110))], 1)[:, None].repeat(64, 1); self.skm = mk("cchs", sk, emit=True, haze=0)
        for s in (-1, 1): ghost(box(f"cch_l{s}", (.1, 14, 1.35), (s * 2.35, 0, .67), cloth("cchl", (255, 226, 120)), 1, q)); ghost(box(f"cch_w{s}", (.06, 14, 1.7), (s * 2.50, 0, 2.2), self.skm, 14, q)); ghost(box(f"cch_u{s}", (.1, 14, .8), (s * 2.35, 0, 3.4), cloth("cchl", (255, 226, 120)), 1, q))
        ghost(box("cch_r", (3.0, .05, 1.25), (0, 5.46, 2.35), self.skm, 3, q)); self.sun = empty("csun", q); self.sun.location = (0, 5.35, 2.25); ball("csun_b", (.55, .05, .55), glow("csun", (255, 226, 110)), self.sun, (0, 0, 0), 24, 14).visible_shadow = False; smile.put("csun", 0, -.08, 0, .8, self.sun)
        self.cur = []; cm, tm = cloth("curm", (226, 40, 90)), cloth("curt", YEL)
        for s in (-1, 1):
            for i in range(5): e = empty(f"cur{s}{i}", q); e.location = (s * 2.18, -1.6 + 1.6 * i, 3.02); soft(box(f"cur_b{s}{i}", (.10, .52, 1.30), (0, 0, -.65), cm, 1, e), .05); soft(box(f"cur_t{s}{i}", (.13, 1.5, .24), (0, .5, 0), cm, 1, e), .05); [ball(f"cur_p{s}{i}{k}", (.05, .05, .09), tm, e, (0, -.15 + .33 * k, -.18), 8, 6) for k in range(5)]; self.cur.append(e)
        self.led = [ghost(box(f"cled{i}", (4.6, .10, .06), (0, -1.5 + 1.1 * i, 3.66), glow(f"cled{i % 3}", (PINK, CYAN, YEL)[i % 3]), 1, q)) for i in range(7)]; self.seat = []
        for r, y in enumerate(self.ROWS):
            for s in (-1, 1): i = len(self.seat); e = empty(f"bst{i}", q); m = cloth(f"bstm{r}", ((60, 130, 250), (120, 90, 240), (40, 180, 200))[r]); soft(box(f"bst_s{i}", (1.10, .80, .55), (0, -.15, .30), m, 1, e), .12); soft(box(f"bst_k{i}", (1.10, .26, 1.35), (0, .30, .80), m, 1, e), .12); soft(box(f"bst_h{i}", (.74, .28, .30), (0, .28, 1.42), cloth("bsth", WHITE), 1, e), .08); smile.put(f"bst{i}", 0, .155, 1.05, .62, e); e.location = (s * 1.48, y, 0); self.seat.append(e)
        b = self.ban = empty("cban", q); sign("cban_t", "방토관광 회식투어", .44, (0, 0, 0), RED, YEL, font, b); b.location = (0, 3.2, 3.18)

    def pose(self, f, b, amt):
        s = b.sway(f); self.o.rotation_euler = (0, .035 * amt * s, 0); self.o.location.z = b.hop(f, .35 * amt)
        for i, e in enumerate(self.seat): e.scale = (1, 1, b.sq(f + 3 * (i % 2), amt * 1.4)); e.rotation_euler = (0, .07 * s * amt, 0)
        for i, e in enumerate(self.cur): e.rotation_euler = (.16 * b.sway(f, 4, i * .5) * amt, 0, 0)
        self.sun.location.z = 2.25 + b.hop(f, amt); self.sun.rotation_euler = (0, .2 * s, 0); self.ban.rotation_euler = (0, -.06 * s, 0)


def coach(font):
    """The same coach, outside, once it found out it has legs."""
    H = House("hbus", 6.8, 2.75, (255, 92, 150), rows=0, cols=0, face=(0, .40, .30), limb=YEL, d=2.2); f = -1.12; wm = glow("bwin", (255, 240, 170)); soft(box("hbus_s", (6.84, 2.24, .30), (0, 0, .95), cloth("busstr", WHITE), 1, H.o), .05)
    for i in range(5): soft(box(f"hbus_w{i}", (1.08, .06, .78), (-2.6 + 1.3 * i, f, 2.12), wm, 1, H.o), .06); [soft(box(f"hbus_c{i}{s}", (.18, .07, .80), (-2.6 + 1.3 * i + s * .46, f - .02, 2.12), cloth("curm", (226, 40, 90)), 1, H.o), .03) for s in (-1, 1)]
    for s in (-1, 1): e = empty(f"hbus_e{s}", H.o); e.location = (s * 2.3, f + .1, .12); e.rotation_euler = (pi / 2, 0, 0); lathe(f"hbus_t{s}", [(.001, .12), (.42, .12), (.46, 0), (.42, -.1)], cloth("tyre", (54, 46, 78)), e, 24)
    sign("hbus_n", "방토관광", .56, (-2.2, f - .06, .95), RED, YEL, font, H.o); sign("hbus_m", "무한 N차", .50, (2.25, f - .06, .95), (60, 130, 250), WHITE, font, H.o); [ball(f"hbus_l{s}", (.10, .22, .16), glow("blmp", (255, 250, 200)), H.o, (3.42, s * .7, .6), 12, 8) for s in (-1, 1)]; return H


def last(font):
    """막차. It has never once waited."""
    H = House("htrn", 2.1, 2.5, (230, 236, 250), rows=0, cols=0, face=(0, .36, .52), limb=(70, 200, 120), d=1.3); f = -.68; soft(box("htrn_w", (1.74, .06, .80), (0, f, 1.62), glow("twin", (120, 220, 255)), 1, H.o), .10); soft(box("htrn_s", (2.14, 1.34, .22), (0, 0, .36), cloth("tstr", (60, 200, 120)), 1, H.o), .04); sign("htrn_l", "막차", .42, (0, f - .06, 2.26), (44, 34, 70), (255, 170, 50), font, H.o)
    for s in (-1, 1): ball(f"htrn_h{s}", (.15, .06, .15), glow("thl", (255, 244, 180)), H.o, (s * .80, f - .02, .62), 14, 10)
    return H


def road():
    """The road takes the colour of the evening."""
    a = np.full((128, 128, 3), 0.) + (96, 72, 168); a += (np.random.default_rng(3).random((128, 128, 1)) - .5) * 20; o = bpy.data.objects["st_road"]; o.data.materials.clear(); o.data.materials.append(mk("roadv", a, rough=.7))


class Home:
    """Three hours of it."""
    def __init__(self, font):
        q = self.o = empty("hme"); q.location = (HX, 0, 0); w = np.zeros((32, 32, 3)); w[:] = (150, 190, 255); w[::8] = (170, 206, 255); ghost(box("hme_w", (9, .2, 7), (0, 2.0, 2.5), mk("hmew", w, rough=.9), 1.5, q)); soft(box("hme_f", (9, 9, .2), (0, -2.4, -.1), cloth("hmef", (255, 206, 160)), 1, q), .02); ghost(box("hme_s", (1.5, .06, 1.5), (-.62, 1.88, 2.35), glow("dawn", (255, 170, 130)), 1, q)); fr = cloth("frm", WHITE); [ghost(soft(box(f"hme_r{i}", a, b, fr, 1, q), .02)) for i, (a, b) in enumerate((((1.7, .08, .10), (-.62, 1.84, 3.12)), ((1.7, .08, .10), (-.62, 1.84, 1.58)), ((.10, .08, 1.6), (-1.42, 1.84, 2.35)), ((.10, .08, 1.6), (.18, 1.84, 2.35)), ((.06, .08, 1.5), (-.62, 1.84, 2.35))))]
        smile.put("dawn", -.62, 1.80, 2.35, .9, q); import bedroom; self.alarm = bedroom.Alarm("alm", (255, 214, 60), RED)


class Prize:
    """A winner from an earlier episode, small enough to come along: the door-close button, and 37 won."""
    def __init__(self, n, text, col, fg, font):
        q = self.o = empty(n); soft(box(n + "_b", (.86, .30, .80), (0, 0, .56), cloth(n + "_m", col), 1, q), .12); smile.put(n, 0, -.165, .72, .56, q); sign(n + "_t", text, .30, (0, -.18, .36), col, fg, font, q); self.feet = [ball(f"{n}_f{i}", (.12, .17, .08), cloth("shoe", WHITE), q, (s * .22, -.03, .07), 12, 8) for i, s in enumerate((-1, 1))]

    def pose(self, x, y, z, k=1.0, lean=0.0, squash=1.0, yaw=0.0, step=0.0): self.o.location = (x, y, z); self.o.rotation_euler = (0, lean, yaw); w = 1 / math.sqrt(squash); self.o.scale = (k * w, k * w, k * squash); self.feet[0].location.z, self.feet[1].location.z = .07 + .14 * max(0, step), .07 + .14 * max(0, -step)
