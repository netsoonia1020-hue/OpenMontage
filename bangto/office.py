"""Set for EP03: a meeting room at one minute past going home time.
Two colours do the work, like on a good stage: deep teal walls and warm honey wood, with sunset coming in at both sides, so that red
characters jump off the wall. No empty floor: the long cream table is the stage. Big props are for close-ups, one per shot.
Everything has a face. The plant has not been watered since spring."""
import math
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFont
import retro, smile, outfit
from retro import box, lathe, ball, uv_mesh, empty, tube, set_tube, KINDS, Toy, ramp, fbm
from metro import mk
from outfit import cloth, garment, trim, radius, sleeves
from gym import printed, rod, Gym
sin, cos, pi = math.sin, math.cos, math.pi
FARX = 50.0
TOP = .62                                                                # table height
SEATS = [(-1.05, .92), (0, 1.0), (1.05, .92), (-1.95, -.1), (1.95, -.1), (2.6, 1.2)]
CC = [(255, 116, 92), (255, 202, 64), (72, 132, 240), (255, 202, 64), (160, 112, 240), (255, 116, 92)]
SM = [.88, .96, 1.04, 1.06, 1.02, .95]; HOP = [0, .05, .16, .20, .12, .02]


def soft(o, w=.05, n=3): m = o.modifiers.new("b", "BEVEL"); m.width, m.segments = w, n; [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o


def poster(font, lines, size, bg, fg):
    im = Image.new("RGB", size, bg); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(font, 24); y = (size[1] - 27 * len(lines)) / 2
    for k, l in enumerate(lines): d.text(((size[0] - d.textlength(l, font=ft)) / 2, y), l, font=ft, fill=fg[k] if isinstance(fg, list) else fg); y += 27
    return im


class Chair:
    """Five wheels, no brakes."""
    def __init__(self, i, col):
        n = f"ch{i}"; q = self.o = empty(n); m = cloth(n, col); st = cloth("chst", (58, 62, 92)); b = self.b = empty(n + "_t", q)
        soft(box(n + "_s", (.66, .60, .13), (0, 0, .42), m, 1, b), .06); soft(box(n + "_k", (.64, .12, .62), (0, .30, .86), m, 1, b), .06); rod(n + "_n", (0, .28, .40), (0, .30, .62), .035, st, b); rod(n + "_p", (0, 0, .10), (0, 0, .40), .042, st, q)
        for j in range(5): a = 2 * pi * j / 5 + .3; rod(f"{n}_l{j}", (0, 0, .13), (.30 * cos(a), .30 * sin(a), .08), .030, st, q); ball(f"{n}_w{j}", (.05, .05, .05), st, q, (.31 * cos(a), .31 * sin(a), .05), 10, 6)
        smile.put(n, 0, .232, .90, .40, b); smile.put(n + "f", 0, -.305, .42, .20, b); o = smile.put(n + "b", 0, 0, 0, .44, e := empty(n + "_e", b)); e.location = (0, .368, .90); e.rotation_euler = (0, 0, pi)

    def at(self, x, y, yaw=0.0, z=0.0, k=1.0, lean=0.0): self.o.location = (x, y, z); self.o.rotation_euler = (0, lean, yaw); self.o.scale = (k,) * 3


class Office:
    def __init__(self, font):
        self.font = font; yy, xx = np.mgrid[0:256, 0:256]
        g = ramp(np.linspace(0, 1, 256), (0, (8, 72, 92)), (.45, (16, 116, 126)), (1, (30, 146, 146)))[:, None].repeat(8, 1); self.wall = mk("owall", g, rough=.8, spec=.1); self.wallm = mk("owall2", np.full((4, 4, 3), (10, 84, 104), float), rough=.8, spec=.1)
        w = np.zeros((256, 256, 3)); c1, c2 = np.array((246, 176, 96), float), np.array((236, 158, 80), float)
        for i in range(4):
            r = slice(i * 64, i * 64 + 64); w[r] = c1 if i % 2 else c2; w[r] += (fbm(64, 256, (6, 2), 3, 90 + i)[..., None] - .5) * 16; w[i * 64:i * 64 + 2] = (206, 128, 62); x = (i * 97) % 256; w[r, x:x + 2] = (206, 128, 62)
        self.floor = mk("ofloor", w, rough=.45, spec=.35); wood = self.wood = mk("oslat", np.where(((xx // 4) % 8 == 0)[..., None], (166, 92, 48), (222, 140, 74)).astype(float), rough=.6); self.cream = cloth("otop", (255, 238, 208)); self.edge = cloth("oedge", (232, 142, 70)); st = self.st = cloth("ost", (238, 242, 250)); self.navy = cloth("onavy", (34, 44, 92))
        box("of_floor", (9, 20, .2), (0, -6, -.1), self.floor, 2.2); b = self.back = empty("of_back"); b.location = (0, 2.7, 0)
        uvw = box("of_w", (9, .2, 4.6), (0, .1, 2.3), self.wall, 1, b); uvw.data.uv_layers[0].data.foreach_set("uv", [c for _ in range(6) for p in ((0, 0), (1, 0), (1, .999), (0, .999)) for c in p])
        box("of_p", (9, .06, .92), (0, -.02, .46), wood, .9, b); soft(box("of_r", (9, .12, .08), (0, -.03, .95), self.edge, 1, b), .02)
        for s in (-1, 1): box(f"of_s{s}", (.2, 14, 4.6), (s * 4.0, -3.6, 2.3), self.wallm, 2)
        self.ceil = box("of_c", (9, 14, .1), (0, -3.6, 4.5), self.wallm, 2)
        self._wall(b); self._table(); self._props(); self._plant(); self.lampset()
        self.chairs = [Chair(i, c) for i, c in enumerate(CC)]
        self.st, self.dark = st, self.navy; Gym._water(self); Gym._medal(self, font); self.wz, self.wk = .42, .86; self.cab.hide_render = True                             # last week's winner, transferred
        for o in bpy.data.objects:
            if o.name.startswith(("of_w", "of_c", "of_s-", "of_s1", "of_win")): o.visible_shadow = o.visible_diffuse = False

    def _wall(self, b):
        f = self.font; s = self.screen = empty("of_scr", b); s.location = (0, -.06, 2.05); soft(box("of_sb", (2.16, .10, 1.36), (0, .02, 0), self.navy, 1, s), .05)
        im = Image.new("RGB", (190, 116), (255, 246, 224)); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(f, 24); d.rectangle((0, 0, 190, 34), fill=(236, 66, 62)); d.text((23, 4), "오늘 회의 요약", font=ft, fill=(255, 255, 255)); d.text((22, 84), "내일 또 회의", font=ft, fill=(30, 60, 120))
        printed("of_st", (2.0, .03, 1.22), (0, -.05, 0), im, s, .5); smile.put("scr", 0, -.075, .02, .52, s)
        c = self.clock = empty("of_clk", b); c.location = (0, -.10, 3.22); d_ = empty("of_ckd", c); d_.rotation_euler = (pi / 2, 0, 0); lathe("of_ckr", [(.001, -.04), (.40, -.04), (.42, 0), (.38, .05), (.001, .05)], cloth("ckr", (255, 202, 64)), d_, 40); lathe("of_ckf", [(.001, .045), (.34, .045), (.34, .06), (.001, .06)], cloth("ckf", (255, 252, 244)), d_, 40)
        for i, (L, w, a) in enumerate(((.20, .035, pi), (.29, .026, 0))): q = empty(f"of_ch{i}", c); q.location = (0, -.075 - .008 * i, 0); q.rotation_euler = (0, a, 0); box(f"of_chb{i}", (w, .01, L), (0, 0, L / 2), cloth("ckh", (34, 44, 92)), 1, q)
        self.hand = bpy.data.objects["of_ch1"]; smile.put("clk", 0, -.10, -.02, .40, c)
        self.signs = []
        for i, (x, z, w, h, t, sz, bg, fg) in enumerate(((-1.02, 3.16, 1.08, .50, ["회의는 짧게", "(구라)"], (130, 60), (255, 202, 64), [(200, 36, 50), (34, 44, 92)]), (1.02, 3.16, 1.08, .50, ["가족같은 회사", "(집에 좀)"], (146, 60), (255, 116, 92), [(255, 255, 255), (255, 240, 170)]))):
            q = empty(f"of_sg{i}", b); q.location = (x, -.05, z); printed(f"of_sgb{i}", (w, .04, h), (0, 0, 0), poster(f, t, sz, bg, fg), q); self.signs.append(q)
        sk = ramp(np.linspace(0, 1, 96), (0, (255, 120, 96)), (.5, (255, 176, 84)), (1, (255, 226, 130)))[:, None].repeat(72, 1); rng = np.random.default_rng(4); x = 0
        while x < 72: bw, bh = int(rng.integers(12, 22)), int(rng.integers(18, 48)); sk[96 - bh:, x:x + bw] = ((214, 92, 96), (190, 80, 110), (232, 116, 90))[rng.integers(3)]; x += bw
        for k, y in enumerate(range(3, 96, 8)): sk[y:y + 2] = sk[y:y + 2] * .35 + np.array((255, 240, 214)) * .65                            # blinds, half open
        for s_ in (-1, 1): printed(f"of_win{s_}", (.92, .03, 1.62), (s_ * 1.72, -.03, 1.98), sk, b, .5); soft(box(f"of_wf{s_}", (1.04, .05, 1.74), (s_ * 1.72, .01, 1.98), self.cream, 1, b), .02)
        for m in [bpy.data.materials["m_of_win-1t"], bpy.data.materials["m_of_win1t"]]:
            n = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); t = next(q for q in m.node_tree.nodes if q.type == "TEX_IMAGE"); m.node_tree.links.new(t.outputs[0], n.inputs["Emission Color"]); n.inputs["Emission Strength"].default_value = .55
        self.door = empty("of_door", b); self.door.location = (2.75, 0, 0); soft(box("of_db", (1.0, .10, 2.3), (0, 0, 1.15), self.edge, 1, self.door), .03); smile.put("door", 0, -.07, 1.5, .60, self.door)

    def _table(self):
        t = self.table = empty("of_tab"); t.location = (0, -.3, 0); soft(box("of_tt", (2.9, 1.26, .11), (0, 0, TOP - .055), self.cream, 1, t), .05); soft(box("of_te", (2.78, 1.14, .10), (0, 0, TOP - .15), self.edge, 1, t), .03); soft(box("of_tl", (2.0, .6, .46), (0, 0, .23), self.edge, 1, t), .06)
        soft(box("of_tf", (2.5, .10, .44), (0, -.52, .25), self.edge, 1, t), .04); smile.put("tab", 0, -.585, .26, .54, t)

    def _props(self):
        f = self.font; red = cloth("pred", (236, 52, 60)); wd = cloth("pwood", (214, 130, 66)); wh = cloth("pwh", (255, 252, 246))
        # paper. so much paper
        q = self.pile = empty("pile"); a = np.full((64, 64, 3), 255.0); a[::4] = (206, 212, 230); a[:, :, 2] -= 10; pm = mk("sheets", a, rough=.8)
        for i in range(5): soft(box(f"pile{i}", (1.02 - .03 * (i % 2), .74, .15), ((-.02, .03, -.03, .02, 0)[i], 0, .075 + .152 * i), pm, .3, q, (.03, -.05, .04, -.02, .05)[i]), .012)
        printed("pilet", (.58, .02, .20), (0, -.392, .13), poster(f, ["검토 요망"], (100, 32), (236, 52, 60), (255, 255, 255)), q); smile.put("pile", 0, -.405, .47, .52, q)
        self.sheet = []
        lines = np.full((40, 30, 3), 255.0); lines[6:9, 4:20] = (236, 52, 60); [lines.__setitem__((slice(y, y + 2), slice(4, 26)), (120, 140, 190)) for y in range(13, 36, 5)]; sm = mk("sheet", lines, rough=.8)
        for i in range(12): o = uv_mesh(f"sheet{i}", [(-.15, 0, -.2), (.15, 0, -.2), (.15, 0, .2), (-.15, 0, .2)], [(0, 1, 2, 3)], [((0, 0), (1, 0), (1, 1), (0, 1))], sm); o["far"] = .8; self.sheet.append(o)
        # a stamp the size of a person
        q = self.stamp = empty("stmp"); lathe("stmp_h", [(.02, .62), (.12, .60), (.15, .50), (.11, .40), (.08, .30), (.10, .22), (.19, .20)], wd, q, 24); lathe("stmp_b", [(.19, .06), (.21, .08), (.21, .20), (.17, .22), (.02, .22)], cloth("stnavy", (40, 60, 140)), q, 28); lathe("stmp_r", [(.02, 0), (.18, 0), (.19, .03), (.18, .07), (.02, .07)], red, q, 28); smile.put("stmp", 0, -.222, .14, .26, q)
        q = self.doc = empty("doc"); im = Image.new("RGB", (90, 64), (255, 253, 246)); d = ImageDraw.Draw(im); d.fontmode = "1"; [d.line((8, y, 50, y), fill=(150, 166, 206), width=2) for y in range(12, 60, 9)]; self.docm = printed("docb", (.95, .02, .68), (0, 0, .34), im, q); q.rotation_euler = (-pi / 2 + .02, 0, 0)
        self.mark = lathe("docr", [(.13, 0), (.16, 0), (.16, .008), (.13, .008)], red, None, 28)
        # keyboard: ten keys and a lot of feelings
        q = self.keys = empty("kbd"); soft(box("kbd_b", (1.36, .62, .10), (0, 0, .05), self.navy, 1, q), .04); self.key = []
        KC = [(236, 66, 62), (255, 150, 60), (255, 208, 64), (90, 200, 110), (60, 140, 244), (156, 104, 240)]
        for i in range(12): o = soft(box(f"kbd_k{i}", (.19, .22, .12), (-.53 + .212 * (i % 6), -.14 + .27 * (i // 6), .14), cloth(f"kk{i % 6}", KC[(i + i // 6) % 6]), 1, q), .03); self.key.append(o)
        smile.put("kbd", 0, -.325, .055, .16, q)
        # instant coffee, and the spoon that sings
        q = self.mug = empty("mug"); lathe("mug_b", [(.19, 0), (.22, .03), (.235, .40), (.215, .42), (.20, .38), (.19, .33), (.001, .33)], cloth("mug", (255, 202, 64)), q, 28); t = tube("mug_h", .035, cloth("mug", (255, 202, 64)), 5, q); set_tube(t, [(.22, 0, .33), (.34, 0, .32), (.38, 0, .22), (.33, 0, .12), (.22, 0, .10)]); lathe("mug_c", [(.001, .355), (.205, .355), (.205, .36), (.001, .36)], cloth("coffee", (150, 84, 44)), q, 24); smile.put("mug", 0, -.243, .20, .32, q)
        self.spoon = empty("spn"); rod("spn_r", (0, 0, 0), (0, 0, .62), .022, self.st, self.spoon); ball("spn_b", (.055, .02, .07), self.st, self.spoon, (0, 0, .66), 12, 8)
        # the company card. it has never been out this late
        q = self.card = empty("card"); im = Image.new("RGB", (128, 76), (255, 206, 60)); d = ImageDraw.Draw(im); d.fontmode = "1"; ft = ImageFont.truetype(f, 24); d.rectangle((0, 12, 128, 24), fill=(60, 44, 60)); d.rectangle((10, 40, 30, 56), fill=(255, 244, 190)); d.text((74, 44), "법카", font=ft, fill=(200, 36, 50)); printed("card_b", (1.9, .10, .92), (0, 0, 0), im, q, .3); smile.put("card", .0, -.07, -.10, .42, q)
        q = self.phone = empty("phn"); soft(box("phn_b", (.22, .05, .40), (0, 0, 0), cloth("phn", (255, 130, 170)), 1, q), .03); box("phn_s", (.18, .01, .32), (0, -.026, 0), cloth("phs", (190, 240, 255)), 1, q); smile.put("phn", 0, -.036, 0, .17, q)
        self.laps = []
        for i in range(6):
            q = empty(f"lap{i}"); m = cloth(f"lap{i}", ((255, 252, 246), (255, 160, 190), (150, 214, 255))[i % 3]); soft(box(f"lap_b{i}", (.42, .28, .03), (0, 0, .015), m, 1, q), .01); l = empty(f"lap_l{i}", q); l.location = (0, .14, .03); l.rotation_euler = (-.25, 0, 0); soft(box(f"lap_s{i}", (.42, .025, .28), (0, 0, .14), m, 1, l), .01); smile.put(f"lap{i}", 0, -.02, .14, .22, l); self.laps.append(q)

    def _plant(self):
        """화분. Nobody has ever said its name."""
        q = self.plant = empty("plt"); lathe("plt_p", [(.02, 0), (.21, 0), (.24, .04), (.31, .44), (.34, .45), (.34, .54), (.29, .55), (.27, .50), (.02, .50)], cloth("pot", (240, 112, 72)), q, 32); smile.put("plt", 0, -.31, .27, .40, q)
        g = [cloth(f"lf{i}", c) for i, c in enumerate(((70, 190, 90), (120, 220, 90), (44, 160, 100)))]; self.leaf = []
        for i, (a, L, up) in enumerate(((0, .62, 1.35), (-.55, .60, 1.15), (.55, .60, 1.15), (-1.05, .56, .80), (1.05, .56, .80), (-.28, .50, 1.0), (.28, .50, 1.0))):
            e = empty(f"plt_e{i}", q); e.location = (0, .02 - .05 * (i > 4), .48); e.rotation_euler = (0, a, 0); rod(f"plt_r{i}", (0, 0, 0), (0, 0, L * .6), .022, g[2], e); ball(f"plt_l{i}", (.13, .035, .30), g[i % 3], e, (0, 0, L * .95), 16, 10); self.leaf.append((e, a))

    def lampset(self):
        self.lamp = []; ym = cloth("lmpy", (255, 176, 48)); gl = mk("lmpg", np.full((4, 4, 3), (255, 244, 190), float), emit=True, haze=0)
        for i, y in enumerate((-.3, 1.3)): q = empty(f"lmp{i}"); q.location = (0, y, 4.5); rod(f"lmp_r{i}", (0, 0, 0), (0, 0, -.72), .014, self.navy, q); lathe(f"lmp_s{i}", [(.34, -1.02), (.30, -.88), (.16, -.76), (.03, -.72)], ym, q, 28); ball(f"lmp_b{i}", (.13, .13, .10), gl, q, (0, 0, -1.0), 14, 8); self.lamp.append(q)

    def park(self):
        """Everything that is for one shot only waits outside."""
        for q in (self.pile, self.stamp, self.doc, self.mark, self.keys, self.mug, self.spoon, self.card, self.phone, *self.sheet, *self.laps): q.location = (FARX, 0, -9); q.scale = (1, 1, 1)
        for q in (self.pile, self.stamp, self.keys, self.mug, self.spoon, self.card, self.phone): q.rotation_euler = (0, 0, 0)
        self.table.location = (0, -.3, 0); self.table.rotation_euler = (0, 0, 0); self.plant.location = (-1.42, 2.1, 0); self.plant.scale = (1.15,) * 3; self.water.location.x, self.water.location.y = 1.50, 2.25; self.wz, self.wk = .0, .86
        for c, (x, y) in zip(self.chairs, SEATS): c.at(x, y, -.9 * (x > 1.5) + .9 * (x < -1.5))
        for o in self.key: o.location.z = .14

    def dance(self, f, amt=1.0, hero=None):
        """One slow swing under four beats, everything the same way and small. hero: whose turn it is."""
        k = f % 6; s = sin(f * 2 * pi / 24); sq = SM[k]; H = HOP[k]; A = amt; amt *= .40
        for q in self.signs: q.rotation_euler = (0, amt * .13 * s, 0)
        v = A if hero == "screen" else amt * .5; self.screen.rotation_euler = (0, .10 * v * s, 0); self.screen.scale = (1 + .10 * v * (1 - sq), 1, 1 + .5 * v * (sq - 1)); self.screen.location.z = 2.05 + .3 * v * H
        self.clock.rotation_euler = (0, amt * .3 * s, 0); self.clock.location.z = 3.22 + amt * H * .4
        for q in self.lamp: q.rotation_euler = (0, A * .10 * s, 0)
        for i, c in enumerate(self.chairs): c.b.rotation_euler = (0, amt * .10 * s, 0); c.b.scale = (1, 1, 1 + amt * .3 * (sq - 1))
        self.table.scale = (1, 1, 1 + amt * .10 * (sq - 1))
        v = A * 1.25 if hero == "plant" else amt; self.plant.location.z = v * H * 1.2; self.plant.scale = (1.15 * (1 + v * .3 * (1 - sq)),) * 2 + (1.15 * (1 + v * .7 * (sq - 1)),); self.plant.rotation_euler = (0, v * .16 * s, 0)
        for e, a in self.leaf: e.rotation_euler = (0, a * (1 + .35 * v * (sq - 1) * 6 * .5) + v * .42 * s, 0)
        w = self.water; w.location.z = self.wz + amt * H; w.rotation_euler = (0, amt * .20 * s, 0); w.scale = (self.wk,) * 3; self.jug.rotation_euler = (0, -amt * .2 * s, 0); self.door.rotation_euler = (0, amt * .05 * s, 0)
        return dict(s=s, sq=sq, H=H)


# ---- the people ----
KINDS["pea"] = dict(R=.32, H=.60, lobes=0, top=-.18, p=2.1)


def lanyard(c, col, z=.17):
    """사원증. Everybody forgets to take it off on the train."""
    n = c.name; cord = tube(n + "_ly", .014, cloth("ly%d_%d_%d" % col, col), 9, c.body); cord.data.bevel_resolution = 1; P = []
    for u in np.linspace(-1, 1, 9): a = u * .62; zz = z + .02 + (c.H * .22) * abs(u) ** 1.2; q = radius(c, zz) + .034; P.append((q * sin(a), -q * cos(a), zz))
    set_tube(cord, P); y = -radius(c, z) - .05; soft(box(n + "_id", (.13, .018, .15), (0, y, z - .06), cloth("idc", (255, 255, 255)), 1, c.body), .01); box(n + "_ip", (.06, .01, .06), (0, y - .012, z - .04), cloth("ly%d_%d_%d" % col, col), 1, c.body)


class Staff(Toy):
    """대파 대리, 양파 주임, 가지 과장, and eight peas on a three-month contract."""
    def __init__(self, who, name, shirt=None):
        if who == "pea" and not bpy.data.materials.get("m_pea"): retro.material("m_pea", retro.to_image("pea", np.clip(ramp(fbm(64, 128, (3, 6), 3, 7), (0, (128, 206, 60)), (1, (172, 232, 88))), 0, 255).astype(np.uint8)), .3, .6)
        super().__init__(who, name)
        if shirt:
            KINDS[who]["up"] = .050; self.expr("smug"); m = cloth(name + "_st", shirt); edge = garment(self, m, [(0, .19), (.6, .22), (1.2, .33), (pi, .38)], "vest", .022); trim(self, edge, cloth("stw", (255, 253, 248)), "vt", .016); sleeves(self, m, cloth("stsh", (60, 54, 90))); lanyard(self, (236, 52, 60) if shirt[0] < 200 else (40, 90, 220), .155)
        elif who == "pea": lanyard(self, (236, 52, 60), .14)

    def _hat(self):
        if self.kind != "pea": return super()._hat()
        g = cloth("sprt", (54, 150, 70)); t = tube(self.name + "_stem", .022, g, 3, self.crown); set_tube(t, [(0, 0, -.02), (.0, 0, .06), (.03, 0, .12)])
        for s in (-1, 1): ball(f"{self.name}_sp{s}", (.085, .04, .022), g, self.crown, (.03 + s * .075, 0, .13), 10, 6).rotation_euler = (0, -s * .35, 0)


class Hair:
    """부장님's four hairs. They have their own opinions, and one by one they stand up."""
    def __init__(self, chief):
        self.o = [bpy.data.objects[f"{chief.name}_hr{i}"] for i in range(4)]; self.p0 = [[tuple(p.co) for p in o.data.splines[0].bezier_points] for o in self.o]; self.H = chief.H
        for o in self.o: o.data.bevel_depth = .016

    def set(self, up, sway=0.0):
        """up[i]: 0 combed over, 1 standing to attention."""
        for i, (o, p) in enumerate(zip(self.o, self.p0)):
            u = up[i]; x = (-.27, -.09, .09, .27)[i]; Q = []
            for j, a in enumerate(p): v = j / 6; h = .44 * v; b = (x + (.10 * sin(v * 3) + .16 * v * v) * sway, -.12, self.H * .93 - .10 * abs(x) + h); Q.append(tuple(a[c] * (1 - u) + b[c] * u for c in range(3)))
            set_tube(o, Q)
