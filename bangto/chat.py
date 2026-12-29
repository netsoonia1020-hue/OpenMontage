"""EP09's set: the inside of a group chat. Sky blue and message yellow. You climb it by hopping on what people said.
Rows go up for ever; the camera only ever scrolls. Somewhere there is a little 1 that refuses to go away."""
import math
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFont
import smile, retro, outfit
from retro import box, ball, lathe, empty, tube, set_tube
from metro import mk
from outfit import cloth
from office import soft
from gym import rod, printed
from street import sign, House
sin, cos, pi = math.sin, math.cos, math.pi
BLUE, YEL, WHITE, INK, RED = (140, 200, 250), (255, 224, 54), (255, 255, 255), (52, 44, 60), (255, 70, 80)
STEP, Z0, TH = 1.46, 1.05, .60                                          # a row, the first one, how thick words are
ROWS = [("야 여기 전체방임", 0), ("나 아님", 1), ("캡처함 ㅋㅋ", 0), ("오타임", 1), ("팝콘 가져옴", 0), ("해킹당함", 1), ("형 퇴사함?", 0), ("동생이 씀", 1), ("부장님 접속중", 0), ("살려줘", 1), ("ㅋㅋㅋㅋㅋㅋ", 0)]
AV = [(255, 140, 110), (150, 120, 250), (90, 214, 160), (255, 150, 200), (255, 190, 70), (110, 170, 255)]


def width(font, t, h): return ImageFont.truetype(font, 24).getlength(t) + 14, h / 32


class Row:
    """One thing somebody said: a slab you can stand on, a picture of who said it, and how many have not seen it."""
    def __init__(self, i, text, mine, font, z, one=True, h=.44):
        q = self.o = empty(f"msg{i}"); c = YEL if mine else WHITE; px, k = width(font, text, h); w = self.w = px * k + .16; self.mine, self.z = mine, z; x = self.x = 1.50 - w / 2 if mine else -1.08 + w / 2
        q.location = (x, 0, z); m = cloth(f"msgc{mine}", c); soft(box(f"msg_b{i}", (w, .95, TH), (0, .10, TH / 2), m, 1, q), .13); sign(f"msg_t{i}", text, h, (0, -.345, TH / 2 - h / 2 - .005 + h / 2), c, INK, font, q); s = 1 if mine else -1; e = ball(f"msg_k{i}", (.17, .20, .12), m, q, (s * (w / 2 + .01), .0, TH * .72), 12, 8); e.rotation_euler = (0, -s * .5, 0)
        if not mine: a = self.av = empty(f"ava{i}", q); a.location = (-w / 2 - .42, .1, .40); soft(box(f"ava_b{i}", (.56, .40, .56), (0, 0, 0), cloth(f"avac{i % 6}", AV[i % 6]), 1, a), .16); smile.put(f"ava{i}", 0, -.215, 0, .42, a)
        else: self.av = None
        if one: y_ = cloth("oney", YEL); d = -s * (w / 2 + .20); box(f"msg_1{i}", (.055, .05, .24), (d, -.2, .24), y_, 1, q); box(f"msg_2{i}", (.06, .05, .05), (d - .045, -.2, .315), y_, 1, q)

    def pose(self, f, b, amt, pop=1.0):
        s = b.sway(f); self.o.rotation_euler = (0, .030 * s * amt * (1, -1)[self.mine], 0); q = b.sq(f, amt * .5); k = max(.001, pop); self.o.scale = (k * (2 - q), k, k * q)
        if self.av: self.av.rotation_euler = (0, -.22 * s * amt, 0); self.av.location.z = .40 + b.hop(f, amt * .5)


class One:
    """The 1. Yellow, two legs, no intention of going anywhere."""
    def __init__(self, n="one"):
        q = self.o = empty(n); b = self.b = empty(n + "_b", q); m = cloth(n + "_m", YEL); soft(box(n + "_s", (.34, .24, .86), (0, 0, .66), m, 1, b), .06); soft(box(n + "_f", (.30, .24, .22), (-.24, 0, .90), m, 1, b), .06); soft(box(n + "_g", (.78, .24, .20), (0, 0, .24), m, 1, b), .06); smile.put(n, .0, -.135, .70, .34, b)
        self.arms = [tube(f"{n}_a{i}", .035, m, 3, q) for i in (0, 1)]; self.legs = [tube(f"{n}_l{i}", .035, m, 3, q) for i in (0, 1)]; self.hands = [ball(f"{n}_h{i}", (.065,) * 3, cloth("shoe", WHITE), q) for i in (0, 1)]; self.feet = [ball(f"{n}_t{i}", (.085, .12, .055), cloth("oshoe", RED), q) for i in (0, 1)]

    def pose(self, x, y, z, k=1.0, hop=0.0, lean=0.0, squash=1.0, yaw=0.0, step=0.0, arms=0.0):
        q = self.o; q.location = (x, y, z); q.rotation_euler = (0, 0, yaw); q.scale = (max(.001, k),) * 3; self.b.location = (0, 0, hop); self.b.rotation_euler = (0, lean, 0); w = 1 / math.sqrt(squash); self.b.scale = (w, w, squash)
        for i, s in enumerate((-1, 1)):
            u = max(0, s * step); f = (s * .20, -.03 - .10 * u, .05 + .16 * u); self.feet[i].location = f; set_tube(self.legs[i], [(s * .16, 0, .18 * squash + hop), (s * .22, -.05, .12 + hop * .5), (f[0], 0, f[2] + .02)])
            a = .5 + .5 * s * arms; h = (s * .44 + lean * .5, -.10, .36 + .75 * a + hop); set_tube(self.arms[i], [(s * .15 + lean * .6, -.02, .60 + hop), (s * .34 + lean * .5, -.08, .48 + .35 * a + hop), h]); self.hands[i].location = h


class Chat:
    def __init__(self, font):
        self.font = font; w = np.zeros((64, 64, 3)); w[:] = BLUE; yy, xx = np.mgrid[0:64, 0:64]; w[((yy % 32 - 16) ** 2 + ((xx + 16 * (yy // 32)) % 32 - 16) ** 2) < 7] = (176, 220, 255); o = box("cht_w", (12, .2, 60), (0, 1.5, 24), mk("chtw", w, rough=.9, haze=0), 4.0); o.visible_shadow = o.visible_diffuse = False
        self.floor = soft(box("cht_f", (5.0, 5.0, .40), (0, -1.0, -.20), cloth("chtf", WHITE), 1), .10); self.rows = [Row(i, t, m, font, Z0 + STEP * i) for i, (t, m) in enumerate(ROWS)]; self.top = Z0 + STEP * len(ROWS) + .5
        self.sent = Row(40, "부장님 진짜 별로 ㅋㅋ", 1, font, 1.95, False, .30); self.typ = Row(41, "부장님 입력중...", 0, font, 1.9, False, .34); self.cnt = {}
        for t in "76531": a = set(bpy.data.objects); sign(f"cnt{t}", "안읽음 " + t, .42, (0, -.35, 2.72), YEL, INK, font, None); self.cnt[t] = [o for o in bpy.data.objects if o not in a]
        h = self.head = empty("hdr"); soft(box("hdr_b", (3.2, .30, 1.30), (0, 0, 0), cloth("hdrb", WHITE), 1, h), .14); sign("hdr_t", "우리팀 전체방", .40, (.0, -.16, .20), WHITE, INK, font, h); sign("hdr_n", "부장님 외 7명", .28, (.30, -.16, -.34), WHITE, (240, 60, 80), font, h); smile.put("hdr", -.95, -.165, -.32, .56, h)
        st = self.stage = empty("cstg"); st.location = (0, 0, self.top); soft(box("cstg_b", (3.7, 2.6, .5), (0, -.35, -.25), cloth("chtf", WHITE), 1, st), .14); g = printed("cstg_g", (3.3, .04, .30), (0, -1.66, -.25), np.full((4, 4, 3), WHITE), st); sign("cstg_t", "사진 1장", .30, (0, -1.68, -.25), WHITE, (150, 150, 170), font, st)
        p = self.pill = empty("pill"); soft(box("pill_b", (3.1, .20, .50), (0, 0, 0), cloth("pillm", (92, 130, 190)), 1, p), .10); sign("pill_t", "부장님이 들어왔음", .38, (0, -.11, 0), (92, 130, 190), WHITE, font, p)
        self.tile = []
        for i in range(6): e = empty(f"til{i}"); soft(box(f"til_b{i}", (1.62, .16, 1.62), (0, 0, 0), cloth(f"tilc{i}", ((255, 236, 120), (255, 196, 214), (190, 240, 214), (206, 196, 255), (255, 214, 170), (190, 230, 255))[i]), 1, e), .14); soft(box(f"til_s{i}", (1.62, .7, .10), (0, -.35, -.80), cloth("chtf", WHITE), 1, e), .04); self.tile.append(e)
        self.one = One(); ph = self.phone = empty("hph"); soft(box("hph_b", (.62, .10, 1.05), (0, 0, 0), cloth("hphb", (60, 52, 90)), 1, ph), .05); box("hph_s", (.52, .02, .90), (0, -.055, 0), mk("hphs", np.full((4, 4, 3), BLUE, float), emit=True, haze=0), 1, ph); smile.put("hph", 0, .075, .1, .40, ph)

    def park(self):
        for q in (self.head, self.stage, self.pill, *self.tile, self.phone, self.sent.o, self.typ.o): q.location.z = -40
        self.sent.o.scale = self.typ.o.scale = (1, 1, 1); self.one.pose(0, 0, -40); self.count(None)

    def count(self, t):
        for k, L in self.cnt.items(): [setattr(o, "hide_render", k != t) for o in L]


def phonehouse(font):
    """The phone, once it has had enough of being held."""
    H = House("hpho", 3.7, 6.6, (70, 60, 112), rows=1, cols=1, face=(0, .72, .55), limb=YEL, d=.9); f = -.46; soft(box("hpho_s", (3.3, .06, 5.9), (0, f, 3.3), mk("hphos", np.full((4, 4, 3), BLUE, float), emit=True, haze=0), 1, H.o), .10)
    for i, (t, m, z) in enumerate((("부장님 별로 ㅋㅋ", 1, 2.95), ("ㅇㅈ", 0, 2.25), ("나도 ㅋㅋ", 0, 1.55), ("야 그만해", 1, .85))): c = YEL if m else WHITE; px, k = width(font, t, .50); w = px * k + .1; sign(f"hpho_t{i}", t, .50, ((1.5 - w / 2) * (1 if m else -1), f - .06, z), c, INK, font, H.o)
    for o in smile.FACES:
        if o[0].name.startswith("fc_hpho"): o[0].location.y -= .09
    return H


def badge(font, H, t):
    """99+. Every building has one now."""
    q = empty(H.n + "_bdg", H.o); q.location = (H.w * .46, -H.d / 2 - .15, H.h * .97); ball(H.n + "_bd", (.62, .18, .46), cloth("bdg", RED), q, (0, 0, 0), 24, 14); sign(H.n + "_bt", t, .44, (0, -.18, 0), RED, WHITE, font, q); return q
