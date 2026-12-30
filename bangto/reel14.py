"""EP14, the day off. "저 오늘 연차입니다~!!" and the sand starts ringing. 180 BPM (P=5), 22 s. Surf rock, and a dance that is all front crawl.
First verse: they cannot hear it. Second: they dive; so does the signal, and so does the boss. Third: the buildings are a synchronised swimming team, and mostly you see the legs."""
import studio
from studio import *
P, END = 5, 315
RING, SAD, WORD, BUILD, DROP, V2, OUT, LEGS, JUMP, WIN = 22, 37, 60, 70, 75, 125, 175, 205, 230, 275
SHOTS = {0, RING, SAD, WORD, BUILD, DROP, 100, V2, OUT, LEGS, WIN, END}
SUBS = []
CAPTIONS = [(0, RING, "저 오늘", 132, WH), (0, RING, "연차입니다~!!", 176, WH), (RING, SAD, "(부장님 전화)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 4, 100, "(안 들리는 척)", 124, Y), (V2 + 1, V2 + 26, "(잠수 탐)", 124, Y), (OUT + 1, OUT + 28, "(건물도 연차 씀)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 9, END, "비행기모드", 170, Y)]
SAYS = [(3, RING - 1, "와 부럽다 ㅋㅋ", "bsun", -1.9), (RING + 4, SAD, "받아 ㅋㅋ", "phn", 1.75), (102, V2 - 1, "나도 연차임 ㅋㅋ", "crb", 1.0), (V2 + 5, V2 + 24, "여기 와이파이 됨", "phn", 1.6), (V2 + 28, OUT - 1, "찾았다 ㅋㅋ", "pump", 1.5), (OUT + 7, OUT + 27, "나 수영 못함 ㅋㅋ", "hcom", 8.6), (JUMP + 14, WIN - 1, "월요일에 봐 ㅋㅋ", "hcom", 8.8), (WIN + 13, END, "아무도 못 찾음 ㅋㅋ", "air", 2.45)]
CUT = dict(hook=(215, 235, "연차 쓴 날", "부장님 특"), y=396, seg=[(0, END)])
KIT = dict(looks=("suit", "polka"), arm=.42)
party = lambda f: f >= DROP
MISS = [(0, 0), (RING, 0), (RING + 2, 1), (SAD, 3), (DROP, 3), (V2, 17), (OUT, 48), (WIN, 99)]


def hud(d, f, font):
    """Missed calls. All of them from the same person."""
    from PIL import ImageFont
    v = next((int(lerp(u, w, (f - a) / max(1, b - a))) for (a, u), (b, w) in zip(MISS, MISS[1:]) if a <= f <= b), 99); t = f"{v}통" if f < WIN else "0통"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(20, 50, 90)); d.fontmode = "1"; x = 64 + (4 * sin(f * 5) if f % 5 < 2 and DROP <= f < WIN else 0)
    d.text((x, 276), "부재중", fill=(255, 255, 255), **k); d.text((x + d.textlength("부재중", font=ft) + 36, 276), t, fill=(255, 110, 100) if 0 < v and f < WIN else (190, 255, 210), **k)


LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={RING + 1: 5, RING + 5: 4, RING + 9: 4, DROP: 5, DROP + 1: 3, 100: 4, V2: 6, V2 + 25: 5, OUT: 5, LEGS: 6, JUMP: 8, JUMP + 1: 6, JUMP + 2: 4, WIN: 4}, flash={RING: .25, WORD: .3, DROP: .55, DROP + 1: .2, 100: .3, V2: .5, OUT: .55, LEGS: .35, JUMP: .35, WIN: .3})
# front crawl, hold your nose, wave at the shore
mir = lambda q: ((-q[1][0], *q[1][1:]), (-q[0][0], *q[0][1:]))
CR = ((-.45, -1.35, 1.45), (1.25, .1, .25)); CL = mir(CR); NO = ((-.12, -1.42, .72), (.95, -.4, 1.95)); NL = mir(NO); HI, LO = ((-1.2, -.5, 1.7), (1.2, -.5, 1.7)), ((-1.35, -.8, .35), (1.35, -.8, .35))
CRAWL = [CR, CL, CR, CL, NO, NO, NL, NL, CR, CL, CR, CL, HI, LO, HI, LO]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
REST = ((-1.25, -.7, .25), (1.25, -.7, .25))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, BE, DE, PO, CB, PH, AIR, ST, HALO, chief, staff, EX, BX, UX, SL, RG
    import beach, town, cast, feast, diet, office; from street import EX; from game import Mob
    BX, UX, SL = beach.BX, beach.UX, beach.SL; B = K.beat; C = cast.Cast(K, P, CRAWL, DROP); chief = K.boss(); BE, DE, PO, CB, AIR = beach.Beach(K.font), beach.Deep(), beach.Pool(), beach.Crab(), beach.plane(K.font); RG = [beach.ring(K.two[0], (255, 255, 255), (255, 84, 74)), beach.ring(K.two[1], (255, 255, 255), (60, 190, 230))]; chief.ARM = .36
    PH = Mob("phn", "부장님", 1.0, 1.8, (-.10, 1.05, .78), (255, 255, 255), (30, 60, 140), K.font, lz=.52); diet.soft(diet.box("phn_b", (1.12, .16, 1.75), (0, 0, .92), diet.cloth("phnb", (40, 60, 130)), 1, PH.b), .12); diet.soft(diet.box("phn_s", (.98, .02, 1.5), (0, -.085, .92), diet.glow("phns", (150, 255, 190)), 1, PH.b), .04); PH.arm = diet.Limbs("phn", .56, .85, .5, diet.cloth("phnb", (40, 60, 130)), PH.b)
    sn = K.retro.tube("snk", .055, diet.cloth("snkm", (255, 122, 104)), 4, chief.body); K.retro.set_tube(sn, [(.20, -.62, .42), (.55, -.52, .44), (.68, -.25, .80), (.66, -.2, 1.55)])
    ST = town.Town(K.font); feast.road(); HALO = cast.halo(K, "halo", 1.62, (255, 216, 76), (255, 122, 104))
    for h in (ST.com, ST.chick, ST.cu, *ST.flats):
        for o in (h.o, *h.o.children_recursive): o["far"] = 6.0
    for c in (*K.two, chief):
        for o in (c.root, *c.hands, *c.feet): o["far"] = 4.0
    PH.o["far"] = 3.0
    sky(K.bpy.data.objects["st_sky"], [(0, (40, 176, 230)), (.5, (110, 224, 236)), (.8, (255, 214, 180)), (1, (255, 160, 130))], 22, (255, 250, 240), 41)


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    C.gone(chief); K.hair.set((0,) * 4 if not a else (1,) * 4, B.sway(f, 2) * a); HALO[0].location = (70, 0, -30); AIR.at(70, 0, -30, 0, B, 0); PH.at(70, 0, -30, 0, B, 0); CB.at(70, 0, -30, 0, B); PH.arm.at(.4, .4)
    if f < V2: BE.pose(f, B, 1.0 if a else .5)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (BX, -1, .4), 1.25, pu=pu); shore(f, pu)
    elif f < OUT: dive(f, pu)
    else: swim(f, pu)


def story(f):
    t, r = K.two; X = BX; A = K.aim; C.light(f, "day" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (X, -1, 0), 1.25, q=1)
    if f < RING:
        g = f; w = sin(g * 1.2)
        for i, (c, x) in enumerate(((t, -.70), (r, .74))): C.put(c, X + x, "laugh" if (g + i) % 6 < 4 else "proud", z=.40 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (X, lerp(-7.4, -6.3, ease(g / 21)), 1.5), (X, 0, 1.22), 42, .03)
    elif f < SAD:                                                        # the sand is ringing
        g = f - RING; u = over(g, 4) if g else 0; j = .10 * (1 if f % 2 else -1) * (g % 4 < 3); PH.at(X + j, .15, -1.7 + 1.75 * u, 0, B, 0, 1.3, j * .9); PH.arm.at(1.1 + .5 * sin(g * 2), 1.1 - .5 * sin(g * 2)); [C.put(c, X + x, "blank" if g < 5 + i * 3 else "side", y=-1.1, scale=1.0, squash=1.12 if g < 2 else 1) for i, (c, x) in enumerate(((t, -1.0), (r, 1.02)))]; A(f, (X, lerp(-7.6, -7.0, g / 15), 1.7), (X, 0, 1.40), 40, 0)
    elif f < WORD: C.cry(f, f - SAD + 6, X)
    elif f < BUILD: C.shout(f, f - WORD, X)
    else: C.wind(f, 5 + 2 * (f - BUILD), 13, X, hands=CR)


def shore(f, pu):
    t, r = K.two; X = BX; s = B.sway(f)
    if f < 100:                                                          # it is right behind them
        PH.at(X + .15 * s, .7, 0, f, B, 1.2, 1.45); PH.arm.at(1.0 + .5 * B.sway(f, 1), 1.0 - .5 * B.sway(f, 1)); [C.act(c, f, X + x, -.95, 0, 1, 1.08, i=i) for i, (c, x) in enumerate(((t, -.78), (r, .80)))]; K.aim(f, (X + lerp(-.9, .9, ease((f - DROP) / 25)), -7.9 + pu, 1.75), (X, 0, 1.60), 41, .04 * s)
    else:
        g = f - 100; d = 1.1 * B.sway(f, 8); CB.at(X - 1.9 * B.sway(f, 8), -1.75, 0, f, B, .72); PH.at(X + 1.8 * B.sway(f, 8, .6), 1.6, 0, f, B, 1, 1.15); PH.arm.at(1.2, 1.2); [C.act(c, f, X + x + .35 * d, -.5, 0, 1, 1.12, i=i, yaw=.25 * s) for i, (c, x) in enumerate(((t, -.76), (r, .78)))]; K.aim(f, (X + .5 * s, -8.6 + pu, 2.1), (X, 0, 1.45), 41, -.05 * s)


def dive(f, pu):
    """No gravity, some reception."""
    t, r = K.two; X = UX; g = f - V2; s = B.sway(f); DE.pose(f, B); C.light(f, "party", (X, -1, .8), 1.3, [((.4, 1, .95), (1, .55, .5))] * 3, pu=pu); en = ease(g / 9)
    for i, (c, x) in enumerate(((t, -.82), (r, .84))): z = lerp(4.6, .85, en) + .28 * sin(2 * pi * f / (P * 4) + i * 1.6); C.act(c, f, X + x, -.7, z, .9, 1.10, i=i, sway=1.6, lean=.18 * B.sway(f, 4, i), hands=WOO if g < 7 else None, e="wince" if g < 5 else ("laugh", "tongue"), feet=((0, .25 * s, .1, .3), (0, -.25 * s, .1, .3)))
    u = ease((g - 3) / 7); PH.at(X + .2 * s, 1.0, lerp(5, 2.35, u) + .15 * s, f, B, .6, 1.0, .15 * s); PH.arm.at(1.0 + .5 * s, 1.0 - .5 * s)
    if g >= 25: q = over(g - 24, 6); C.act(chief, f, X + lerp(3.6, .1, q), .35, 2.05 + .2 * s, .8, 1.35, i=2, lean=.12 * s, hands=HI if B.n(f) % 2 else LO); PH.at(X - 1.55, 1.2, 2.9 + .2 * s, f, B, .6, .8, -.2)
    K.aim(f, (X + .5 * s, lerp(-7.6, -8.2, g / 50) + pu, 2.1), (X, 0, 2.05), 41, .06 * s)


TEAM = [(-5.2, 3.0), (5.2, 3.0), (-8.4, 7.2), (-3.0, 8.0), (3.0, 8.0), (8.4, 7.2)]
def swim(f, pu):
    """In formation: arms, legs, and the lift."""
    t, r = K.two; s = B.sway(f); g = f - OUT; COL = [((.4, 1, .95), (1, .5, .45)), ((1, .85, .30), (.3, .9, 1)), ((1, .45, .5), (.4, 1, .85))]; ST.moon.location.z = -60
    [q.location.__setitem__(2, -20) for q in ST.tree]; ST.pole.location = (EX, 0, -40); ST.bar.location = (EX, 0, -40); [c.at(0, 0, -40) for c in ST.cars]; PO.pose(f, B); H = [ST.chick, ST.cu, ST.flats[0], ST.flats[1], ST.flats[3], ST.flats[4]]; ST.flats[2].pose(0, 40); [setattr(o, "location", (EX, 0, -30)) for o in PO.foam]
    legs = LEGS <= f < JUMP; big = 2 * (f - LEGS) / (P * 1.0)
    def up(h, x, y, i, sink, arms, hopz=0.0, lean=0.0, twist=0.0):
        h.pose(x, y, 1, 0, B.sq(f, .7), lean, twist, arms, 0, 1.2); h.o.location = (EX + x, y, SL - sink * h.h + hopz)
    def dn(h, x, y, i, e=1.0):
        """Upside down. Only the interesting half is showing."""
        k = B.sway(f, 2, 0 if i % 2 else pi); L = 2.7; h.pose(x, y, 1, 0, 1, 0, 0, (.2, .2), 0, L); q = h.w * .24
        for j, d in enumerate((-1, 1)): a = d * (.16 + .42 * abs(B.sway(f, 4))) + .22 * k * (1 if j else -1); fx, fz = d * q + L * sin(a), -L * cos(a); K.retro.set_tube(h.legs[j], [(d * q, 0, .1), ((d * q + fx) / 2, -.1, fz / 2), (fx, 0, fz)]); h.feet[j].location = (fx, .12, fz - .05)
        h.o.location = (EX + x, y, SL + 1.7 - 4.6 * (1 - e)); h.o.rotation_euler = (pi, .10 * B.sway(f, 4), 0)
    if f < WIN:
        C.light(f, "night", (EX, -1, 4), 2.7, COL, pu=pu)
        if f < LEGS:                                                     # arms: a wave goes round
            for i, (h, (x, y)) in enumerate(zip(H, TEAM)): v = .5 + .5 * B.sway(f, 4, i * 1.05); up(h, x, y, i, .30, (.25 + .85 * v, .25 + .85 * v), 1.2 * v, .16 * B.sway(f, 4, i * 1.05))
            v = .5 + .5 * s; up(ST.com, 0, 0, 0, .28, (.3 + .8 * v, 1.1 - .8 * v), .8 * B.hop(f, 1), .10 * s); top = ST.com
        elif legs:                                                       # legs
            q = f - LEGS; [dn(h, x, y, i, ease((q + 1) / 4)) for i, (h, (x, y)) in enumerate(zip(H, TEAM))]; dn(ST.com, 0, 0, 0, ease((q + 1) / 4)); [PO.splash(q + 2, x, y, 1.4, 3.4, 9 * i, 9) for i, (x, y) in enumerate(((0, 0), *TEAM[:3]))]
        else:                                                            # and the lift
            q = f - JUMP; z = 7.6 * 4 * (q / 26) * (1 - q / 26) if q < 26 else .8 * B.hop(f, 1)
            for i, (h, (x, y)) in enumerate(zip(H, TEAM)): v = .5 + .5 * B.sway(f, 2, i % 2 * pi); e = ease((q + 1) / 5); up(h, x * (1 + .12 * v), y, i, lerp(1.0, .22, e), (.55 + .5 * v, 1.05 - .5 * v), 1.6 * v * e, .16 * B.sway(f, 2, i % 2 * pi))
            up(ST.com, 0, 0, 0, .25, (1.08, 1.08) if q < 26 else (.4 + .35 * s + .3, 1.1 - .35 * s - .2), z, .10 * s, 2 * pi * ease(clamp((q - 3) / 20))); PO.splash(q + 1, 0, 0, 2.6, 6.5, 0, 24); PO.splash(q - 24, 0, 0, 3.0, 4.0, 0, 30) if q >= 25 else None
        ST.hold()
        if legs:                                                         # they are standing on the soles of its shoes
            for i, c in enumerate((t, r)): p = K.bpy.data.objects[ST.com.feet[1 - i].name]; o = ST.com.o; from mathutils import Euler; v = o.location + Euler(o.rotation_euler).to_matrix() @ p.location; C.act(c, f, v.x, v.y - .1, v.z + .30, 1, 1.35, i=i, sway=.6)
        else:
            from mathutils import Matrix, Vector
            o = ST.com.o; M = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
            for i, (c, d) in enumerate(((t, -1.0), (r, 1.0))): v = M @ Vector((d, -.4, ST.com.h + .10)); C.act(c, f, v.x, v.y, v.z, 1, 1.5, i=i, hands=WOO if f >= JUMP and f < JUMP + 26 else None)
        for i, (x, y) in enumerate(((0, 0), *TEAM)): PO.foam[i].location = (EX + x, y - .2, SL + .02); q = 1.9 + .25 * B.sway(f, 1, i); PO.foam[i].scale = (q, q * .75, .10)
        if f < LEGS: K.aim(f, (EX + lerp(-3, 2, ease(g / 30)), -19.5 + 2 * pu, 7.2), (EX, 2, 3.7), 33, .03 * s)
        elif legs: K.aim(f, (EX + lerp(2.5, -1.5, (f - LEGS) / 25), -14.2 + 2 * pu, 6.2), (EX, 1.5, 3.1), 33, .05 * s)
        else: q = f - JUMP; h = 5.6 * 4 * clamp(q / 26) * (1 - clamp(q / 26)); K.aim(f, (EX + 2.0 * sin(q * .05), -21.5 + 2 * pu, 6.4 + .35 * h), (EX, 1, 4.4 + .72 * h), 33, .03 * s)
    else:
        g = f - WIN; u = over(g + 1, 7); y = -8.4; C.light(f, "night", (EX, y, .5), 1.3, COL, pu=pu)
        for i, (h, (x, y_)) in enumerate(zip(H, TEAM)): v = .5 + .5 * B.sway(f, 2, i % 2 * pi); up(h, x, y_, i, .25, (.4 + .6 * v, 1.0 - .6 * v), .7 * v, .12 * s)
        up(ST.com, 0, 2, 0, .22, (.4 + .5 * abs(s), .9 - .5 * abs(s)), .5 * B.hop(f, 1), .08 * s); ST.hold(); PO.front[1].o.location.y = y + .9; PO.front[0].o.location.y = y + 2.2; PO.front[1].o.location.z -= .1
        AIR.at(EX, y, SL + lerp(-2.4, .12, u) + .10 * s, f, B, 1.0, 1.15); [setattr(e, "rotation_euler", (0, (-1) ** i * .35 * B.sway(f, 1), 0)) for i, e in enumerate(AIR.wing)]; [C.act(c, f, EX + x, y - .6, SL - .12, 1, .86, i=i) for i, (c, x) in enumerate(((t, -1.22), (r, 1.22)))]
        HALO[0].location = (EX, y + .7, SL + 1.30 + B.hop(f, .8)); HALO[1].rotation_euler = (0, f * .06, 0); HALO[0].scale = (B.sq(f, .5) * .98,) * 3; K.aim(f, (EX, y - lerp(5.8, 6.9, u) + pu, SL + 1.6), (EX, y, SL + 1.60), 36, .03 * s)


if __name__ == "__main__": main(sys.modules["__main__"])
