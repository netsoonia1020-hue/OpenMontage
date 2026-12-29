"""EP06, the lift. "몇 층 가세요~?" 150 BPM (P=6), 432 poses = 28.8 s. Doors shut: jersey club. Doors open: bossa nova, hands folded, nobody has ever danced in their life.
The camera does not move (once, but there was a reason). If you want a close-up you have to come and get it.
That goes for the dancing. Being ignored is told in ordinary close-ups, because it has to be seen coming."""
import studio
from studio import *
P, END = 6, 432
SAD, WORD, BUILD, DROP, O7, C2, O13, C3, O20, C4, OUT, WALLS, SPACE, WIN, HOME = 30, 51, 60, 78, 126, 150, 198, 222, 270, 294, 342, 360, 390, 402, 426
SHOTS = {0, OUT, SPACE, HOME, END}
OPEN = ((0, 18, 0), (O7, C2, 1), (O13, C3, 2), (O20, C4, 3))
SUBS = [(0, 15, "모르는 사람이랑 엘리베이터", 88)]
CAPTIONS = [(0, 22, "몇 층 가세요~?", 118, WH), (31, WORD, "난 슬플 때...", 104, WH), (WORD, 62, "춤을 춰!!!", 104, Y), (DROP + 1, 98, "(문 닫힘)", 104, Y), (O7 + 1, C2, "(문 열림)", 104, WH), (O13 + 1, C3 - 1, "(부장님 탐)", 104, WH), (C3 + 3, C3 + 22, "(부장님도 춤)", 104, Y), (O20 + 1, C4 - 1, "(인턴 6명 탐)", 104, WH), (C4 + 1, C4 + 20, "(정원 초과)", 104, Y), (WALLS + 1, WALLS + 22, "(벽 퇴근함)", 104, Y), (SPACE + 1, WIN - 1, "(우주 도착)", 104, Y), (WIN + 1, HOME, "오늘의 1등", 104, WH), (WIN + 7, HOME, "닫힘 버튼", 150, Y), (HOME, END, "(1층입니다)", 104, WH)]
SAYS = [(86, 100, "나 좀 그만 눌러 ㅋㅋ", "cbtn", .22), (108, 122, "아무도 못 봄 ㄱㄱ", "ldsp", -.32), (135, 148, "계단으로 갈걸...", "leek", 1.42), (158, 172, "나도 추는 중 ㅋㅋ", "ldr1", 2.35), (178, 194, "나 원래 이런 애 아님", "leek", 1.3), (206, 220, "아 나 또 끼었네", "ldsp", -.32), (244, 262, "허리 살살 ㅋㅋ", "pump", 1.55), (280, 293, "껴도 됨? ㅋㅋ (탐)", "pea2", .55), (314, 330, "떨어지면 책임짐?", "lft_l1", -.25), (344, 358, "니가 왜 여기서 나와", "hcom", 5.3), (366, 384, "나 간다 ㅅㄱ", "lsd_e1", .35), (393, 401, "여기까지 옴? ㅋㅋ", "sat", 1.2), (411, HOME - 1, "나 다 지워짐 ㅋㅋ", "cbtn", .50)]
KIT = dict(looks=("suit", "tweed"), arm=.42)
shut = lambda f: DROP <= f < O7 or C2 <= f < O13 or C3 <= f < O20 or C4 <= f < HOME
sad = lambda f: SAD <= f < WORD
LOOK = dict(mood=lambda f: "sad" if sad(f) else "build" if BUILD <= f < DROP else "big" if OUT <= f < HOME else "party" if shut(f) else "cold" if O7 <= f < C4 else "day", haze=lambda f: .40 if sad(f) else .05,
            shake={DROP: 5, DROP + 1: 3, O7: 3, C2: 5, C2 + 1: 3, O13: 3, C3: 5, C3 + 1: 3, O20: 3, C4: 6, C4 + 1: 4, OUT: 4, WALLS: 6, WALLS + 1: 3, SPACE: 3}, flash={WORD: .3, DROP: .55, DROP + 1: .2, C2: .4, C3: .4, C4: .45, WALLS: .4, SPACE - 2: .4, SPACE - 1: .8, SPACE: 1.0, SPACE + 1: .5, WIN: .25, HOME: .7, HOME + 1: .3})
# floors: down, first, second, up. Everybody counts with their knees.
LV = [.70, .86, 1.0, 1.20, .70, 1.12, .70, 1.20]
A_, B_, C_, D_ = ((-1.5, -.6, .15), (1.5, -.6, .15)), ((-1.75, -.7, .70), (1.75, -.7, .70)), ((-1.2, -1.2, 1.25), (1.2, -1.2, 1.25)), ((-.9, -.3, 1.95), (.9, -.3, 1.95))
STEP = [A_, B_, C_, D_, A_, ((-1.8, -.4, 1.5), (1.4, -.6, .2)), A_, ((-1.4, -.6, .2), (1.8, -.4, 1.5))]
STAND = ((-1.25, -.7, .22), (1.25, -.7, .22))


def build(K):
    global L, B, ST, EX, leek, egg, onion, peas, chief, SP, FR
    import lift, town, office; from street import EX
    B = K.beat; chief = K.boss(); L = lift.Lift(K.font); SP = lift.SP; ST = town.Town(K.font); ST.gym = ST.com; leek, egg, onion = office.Staff("leek", "leek", (255, 116, 92)), office.Staff("egg", "egg", (255, 202, 64)), office.Staff("onion2", "onion2", (72, 132, 240)); peas = [office.Staff("pea", f"pea{i}") for i in range(6)]
    for c in (leek, egg, onion, *peas, chief): c.ARM = .36
    sky(K.bpy.data.objects["st_sky"], [(0, (40, 90, 220)), (.45, (90, 170, 255)), (.72, (255, 170, 160)), (1, (255, 214, 130))], 24, (255, 250, 250), 21)
    FR = K.bpy.data.objects; [setattr(FR[n], "hide_render", True) for n in ("cbtn_x",) if n in FR]


O = (0.0, 0.0, 0.0)
def put(c, f, x, y, z=0.0, amt=1.0, scale=1.0, e=("laugh", "tongue"), i=0, yaw=0.0, lean=0.0, hands=None):
    """amt 1: counting floors. amt 0: a stranger in a lift."""
    c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); n = B.n(f); u = over(f % P + 1, 3); lv = lerp(LV[(n - 1) % 8], LV[n % 8], u) if u <= 1 else LV[n % 8]; j = max(0, sin(pi * clamp((f % P) / 5))) * (.26 if LV[n % 8] > 1.05 else .05); s = B.sway(f)
    c.pose(x=O[0] + x, y=O[1] + y, z=O[2] + z + amt * j, yaw=yaw + .30 * amt * (1 if n % 4 < 2 else -1) * (LV[n % 8] > 1.05), scale=scale, squash=1 + amt * (lv - 1), lean=lean + .13 * s * amt, hands=hands or (moves(f, P, STEP) if amt > .5 else STAND), crown=(f * .8 * FL[i % 2]) if c in K.two and amt > .5 and f >= DROP else 0, crown_lift=.06 * (c in K.two and amt > .5 and f >= DROP))


def near(c, f, a, b, x=0.0, i=0, e=("laugh", "tongue"), roll=0.0, scale=1.0, top=False):
    """Somebody wants a close-up."""
    if not a <= f < b: return
    u = over(f - a + 1, 5) if f < b - 4 else 1 - snap(f - b + 5, 4); c.expr(e if isinstance(e, str) else e[(B.n(f) + i) % len(e)]); s = B.sway(f, 2); hz_ = (1 - u) * 1.9; c.pose(x=O[0] + x + .07 * s, y=O[1] - 4.55, z=O[2] + (1.02 - hz_ if not top else 1.30 + hz_), lean=(pi if top else 0) + roll + .16 * s, squash=B.sq(f, 1.1), scale=scale, hands=((-1.35, -.5, 1.1 - .5 * s), (1.35, -.5, 1.1 + .5 * s)), crown=f * .8 if c in K.two else 0, crown_lift=.05)


def reach(c, i, to, u):
    """A hand that has somewhere to be."""
    h = c.hands[i]; p = tuple(h.location); q = tuple(o + t for o, t in zip(O, to)); r = tuple(lerp(a, b, u) for a, b in zip(p, q)); h.location = r; m = c.root.location; w = (m.x + (-.40, .40)[i] * u, m.y - .10, m.z + .42); K.retro.set_tube(c.arms[i], [w, tuple((a + b) / 2 + (0, 0, .10 * u)[k] for k, (a, b) in enumerate(zip(w, r))), r])


def number(f):
    if f < 60: return "1"
    if f < O7: return str(int(lerp(2, 6.9, (f - 60) / 64)))
    if f < C2: return "7"
    if f < O13: return str(int(lerp(8, 12.9, (f - C2) / 48)))
    if f < C3: return "13"
    if f < O20: return str(int(lerp(14, 19.9, (f - C3) / 48)))
    if f < C4: return "20"
    if f < OUT: return ("37", "64", "99")[min(2, (f - C4) // 16)]
    return "밖" if f < SPACE else "우주" if f < HOME else "1"


def pose(f):
    global O
    t, r = K.two; a = 1.0 if shut(f) else 0.0; K.smile.set_all("party" if a else "side" if any(p <= f < q for p, q, _ in OPEN[1:]) else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP and f < HOME); pu = B.pump(f) * a
    for c in (leek, egg, onion, *peas, chief): c.pose(x=70, y=0, z=-30)
    O = (0, 0, 0); X = 0
    if OUT <= f < SPACE: X = (f - OUT) * .30; O = (EX + X, -9.0, 1.5 + 10 * ease((f - 376) / 13) ** 2)
    elif SPACE <= f < HOME: O = (SP, 0, 2.0 + .25 * sin(f * .16))
    hall, op = None, 0.0
    for p, q, h in OPEN:
        if p <= f < q + 3: hall = h; op = (1 if p == 0 else over(f - p + 1, 4) if f < p + 8 else 1) * (1 - snap(f - q + 4, 5)); op = clamp(op, 0, 1)
    if f >= HOME: hall, op = 0, snap(f - HOME, 5)
    if OUT <= f < HOME: op = over(f - OUT + 1, 5)
    wings = clamp(over(f - WALLS + 1, 6), 0, 1.1) if WALLS <= f < HOME else 0; fall = clamp((f - WALLS) / 9) if WALLS <= f < HOME else 0; pr = 0.0
    for p, q, h in OPEN[1:]:
        if p + 13 <= f < q: pr = 1.0 if (f - p) % 3 == 0 else .2
    L.pose(f, B, a, min(1, op), hall, O, wings, fall, pr, tilt=.03 * B.sway(f) * (f >= WALLS and f < HOME)); L.show(number(f)); [setattr(o, "hide_render", True) for o in ()]
    # light: the same four lamps the whole way, only their opinion changes
    c1 = [((1, .36, .55), (.35, .75, 1)), ((.45, 1, .75), (1, .45, .80)), ((1, .75, .25), (.60, .45, 1))][(B.n(f) // 8) % 3]
    amb, sun, rims, pin = ((1, .96, .90), .80), ((1, .95, .88), .9), ((1, .9, .7), (1, .9, .7), .4), ((1, .97, .90), .55)
    if sad(f): amb, sun, rims, pin = ((.46, .54, 1.0), .42), ((.7, .8, 1), .25), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .84), .95)
    elif BUILD <= f < DROP: q = (f - BUILD) / 18; amb, sun, rims, pin = ((.62, .62, 1.0), .42), ((1, .8, .8), .4), (*c1, .4 + 1.8 * q * (f % 2)), ((1, .95, .9), .5 + .6 * q)
    elif OUT <= f < SPACE: amb, sun, rims, pin = ((.90, .92, 1), .80), ((1, .92, .80), 1.9), (*c1, .7), ((1, .95, .90), .7)
    elif SPACE <= f < HOME: amb, sun, rims, pin = ((.72, .62, 1), .70), ((1, .86, .95), 1.3), (*c1, 1.4 + 1.5 * pu), ((1, .95, .95), .7)
    elif a: amb, sun, rims, pin = ((.90, .82, 1), .56), ((1, .90, .85), .65), (*c1, 1.3 + 2.6 * pu), ((1, .96, .92), .60)
    K.light(amb, sun, rims, pin, (O[0], O[1] - .2, O[2] + .5), 1.0)
    TX, RX, Y0 = -.68, .68, -.70
    if f < SAD:                                                          # the most polite place on earth
        e = "smug" if f < 4 else ("laugh" if f % 5 < 3 else "smug") if f < 18 else "side"; put(t, f, TX, Y0, 0, 0, 1.12, e); put(r, f, RX, Y0, 0, 0, 1.12, "smug" if f < 20 else "side", 1); reach(t, 0, (-1.41, 1.06, 1.16), clamp((f - 2) / 5) * (1 - clamp((f - 20) / 5)) * (.93 + .07 * (f % 2)))
    elif f < BUILD:
        put(t, f, TX, Y0, 0, 0, 1.12, "sorry" if f < WORD else "smug", hands=((-1.3, -.6, .1), (1.3, -.6, .1))); t.pose(x=TX * (1 - .7 * ease((f - SAD) / 8)), y=-.7 - .8 * ease((f - SAD) / 9) * (1 - snap(f - WORD, 4)), z=0, scale=1.12, squash=.95 + .012 * sin(f), hands=((-1.3, -.6, .1), (1.3, -.6, .1)), lean=.05 * sin(f * .2)); put(r, f, RX, Y0, 0, 0, 1.12, "side", 1)
        if f >= WORD: g = f - WORD; u = over(g + 1, 4); r.expr("laugh" if f % 4 < 3 else "smug"); r.pose(x=RX * (1 - u), y=lerp(-.7, -4.3, u), z=lerp(0, .95, u), scale=1.0, squash={0: .84, 1: 1.14, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .2), (1.0, -.3, 1.9)), lean=.08 * sin(g))
    elif f < DROP: q = (f - BUILD) / 18; j = .03 * q * (1 if f % 2 else -1); [(c.expr("side" if f < 69 else "smug" if f % 4 < 2 else "laugh"), c.pose(x=x + j, y=Y0, z=0, scale=1.12, squash=1 - .28 * q, yaw=(.35, -.35)[i] * (f < 69), hands=A_, crown=(f - BUILD) ** 2 * .02 * FL[i], crown_lift=.05 * q)) for i, (c, x) in enumerate(((t, TX), (r, RX)))]
    elif f < SPACE: ride(f, a, TX, RX, Y0)
    elif f < HOME: float_(f)
    if f >= HOME: put(t, f, TX, Y0, 0, 0, 1.12, "smug"); put(r, f, RX, Y0, 0, 0, 1.12, "smug", 1)
    if OUT <= f < SPACE: parade(ST, f, B, X, 0, .9); ST.com.o.location.x -= .0; ST.hold()
    if OUT <= f < WALLS: ST.com.o.rotation_euler = (0, 0, 0)
    u = over(f - WALLS + 1, 9) if WALLS <= f < SPACE else 1 - ease((f - SPACE) / 12) if SPACE <= f < HOME else 0                    # fine. Once.
    K.retro.aim(K.cam, (O[0], O[1] - 7.6 - 6.2 * u, O[2] + 1.55 + .3 * u), (O[0], O[1], O[2] + 1.50 + .55 * u), 46, 0)


def ride(f, a, TX, RX, Y0):
    t, r = K.two; st = "smug" if f % 24 < 18 else "side"; op = not a and f < HOME
    e = ("laugh", "tongue") if a else "blank" if any(p <= f < p + 5 for p, _, _ in OPEN[1:]) else st; sq = f >= C4                                  # squeezed
    tx, rx = (TX, RX) if not sq else (-.80, .80); put(t, f, tx, Y0 - .25 * sq, 0, a, 1.12, e, 0); put(r, f, rx, Y0 - .25 * sq, 0, a, 1.12, e, 1)
    if op: g = f - [p for p, q, _ in OPEN if p <= f < q][0]; reach(t, 0, (-1.41, 1.06 + (.0 if (g % 3 == 0) else -.22), 1.16), clamp((g - 9) / 3) if g >= 9 else 0)
    if f >= O7: v = ease((f - O7 - 4) / 9); put(leek, f, lerp(.3, .98 if f < O13 else 1.12, v), lerp(3.6, .30, v), .10 * v, a, 1.32, ("laugh", "wince") if a else "blank" if f < O7 + 16 else "side", 2)
    if f >= O13: v = ease((f - O13 - 4) / 10); up = ease((f - C3 - 4) / 20); K.hair.set((up,) * 4, B.sway(f, 2) * up); put(chief, f, lerp(0, -.02, v), lerp(3.8, .42, v), .22 * v, a, 1.42, ("laugh", "tongue") if a and f > C3 + 6 else "smug" if a else "blank", 3)
    if f >= O20:
        v = [ease((f - O20 - 3 - i * 1.5) / 8) for i in range(6)]; S = [(-1.18, -.05, .92), (-.55, .25, 1.62), (.12, .30, 1.72), (.70, .20, 1.40), (1.20, -.1, 1.62), (0, -1.15, .02)]
        for i, c in enumerate(peas): x, y, z = S[i]; put(c, f, lerp((i - 2.5) * .34, x, v[i]), lerp(3.6, y, v[i]), z * v[i] + .5 * sin(pi * v[i]), a, .74, ("laugh", "tongue") if a else "laugh", i)
    if f >= C4: put(onion, f, -1.25, .55, .15, a, 1.05, ("tongue", "laugh"), 4); put(egg, f, 1.28, .85, .20, a, 1.0, ("laugh", "tongue"), 5)
    near(r, f, 102, 125, .0, 1); near(leek, f, 172, 196, .10, 0, ("laugh", "wince"), -.12, .92); near(t, f, 156, 170, -.05, 0, "laugh", .1); near(chief, f, 246, 268, 0, 0, ("tongue", "laugh"), 0, .80); near(peas[5], f, 318, 338, -.28, 0, "laugh", .1, 1.15); near(peas[2], f, 322, 340, .30, 1, "tongue", -.1, 1.15, True)


def float_(f):
    """Nothing weighs anything. Nobody minds."""
    t, r = K.two; g = f - SPACE; Z = [(t, -.78, -.6, .55, 1.12), (r, .78, -.6, .70, 1.12), (chief, 0, .8, 1.55, 1.40), (leek, 1.35, .7, 1.7, 1.2), (onion, -1.35, .7, 1.75, 1.05), (egg, .62, .9, 2.75, 1.0)] + [(c, 1.55 * cos(i * 1.05 + f * .05), .3, 1.9 + 1.55 * sin(i * 1.05 + f * .05), .72) for i, c in enumerate(peas)]
    v = ease((f - WIN) / 6)
    for i, (c, x, y, z, k) in enumerate(Z):
        if i < 2: x, z = x * (1 + .30 * v), z - .35 * v
        if i == 2: z = lerp(z, .05, v)
        w = .35 * sin(f * .14 + i * 1.7) * (1 - .5 * v); put(c, f, x, y, z + .16 * sin(f * .2 + i), .8, k, ("laugh", "tongue"), i, lean=w)
    K.hair.set((1,) * 4, B.sway(f, 2)); P_ = B.sway(f); arms = (.62 + .38 * P_, .62 - .38 * P_)
    for h, x, y, z, w in ((ST.com, -4.6, 13, 1.2, .20), (ST.chick, 4.4, 11, -1.8, -.25)): h.pose(x, y, 1, 0, B.sq(f, .8), w + .10 * P_, .2 * P_, arms, 0, 2.0, None, (pi * f / P, 1, 0, 1.0, 1.2)); h.o.location = (SP + x, y, z + 2.2 + .4 * sin(f * .13 + x))
    ST.hold()
    if f >= WIN:                                                         # the hardest working button in the building
        u = over(f - WIN + 1, 6); b = L.btn["cbtn"]; b.parent = None; k = lerp(1, 2.6, u); b.location = (O[0] + lerp(-1.2, 0, u) + .08 * P_, O[1] - 1.2, O[2] + lerp(1.2, 1.55, u) + B.hop(f, .8)); b.rotation_euler = (0, .16 * P_, 0); b.scale = (k * (2 - B.sq(f)), k, k * B.sq(f))
    elif L.btn["cbtn"].parent is None: L.btn["cbtn"].parent = L.pan


@scene(cuts=(18, 34, 46, 59), captions=[(1, 18, "(대답 기다리는 중)", 104, WH), (20, 34, "(대답 없음)", 104, Y)], says=[(35, 46, "내가 다 민망함 ㅋㅋ", "ldsp", -.62)])
def ignored(g):
    """He asked a question. In a lift. Out loud."""
    pose(29); t, r = K.two; TX, RX, Y0 = -.68, .68, -.70; aim = lambda a, b, l, w=0: K.retro.aim(K.cam, a, b, l, w); K.smile.set_all("smile" if g < 34 else "side"); st = ((-1.25, -.7, .22), (1.25, -.7, .22)); br = .012 * sin(g * .5)
    K.light(((1, .95, .90), .74) if g < 34 else ((.62, .68, 1.0), .56), ((1, .95, .88), .8 if g < 34 else .45), ((1, .9, .7), (1, .9, .7), .4), ((1, .97, .90), .55 if g < 59 else .85), (0, -.2, .5), 1.0)
    t.expr("laugh" if g < 34 else "blank"); t.pose(x=TX, y=Y0, z=0, scale=1.12, yaw=.34, lean=.10 * (g < 34), squash=1 + br, hands=((-1.25, -.7, .22), (1.0, -.7, 1.35 + .10 * sin(g * .9))) if g < 34 else st); r.expr("smug"); r.pose(x=RX, y=Y0, z=0, scale=1.12, squash=1 - br, hands=st)
    if g < 18: aim((TX + .55, -4.6 + .015 * g, 1.10), (TX + .28, Y0, .84), 46, .03)
    elif g < 34: h = g - 18; q = ease((h - 5) / 6); r.expr("smug" if h < 3 else "side"); r.pose(x=RX, y=Y0, z=0, scale=1.12, yaw=.75 * q, squash=1 - .03 * q, hands=st); aim((RX - .55, -4.5, 1.05), (RX - .22, Y0, .84), 46, -.03)
    elif g < 46: h = g - 34; aim((.0, -3.6 + .02 * h, 2.55), (0, 1.0, 2.85), 42, 0)
    elif g < 59: r.expr("side"); r.pose(x=RX, y=Y0, z=0, scale=1.12, yaw=.6, hands=st); t.pose(x=TX, y=Y0, z=0, scale=1.12, squash=.98, hands=st)
    else: h = g - 59; q = ease((h - 5) / 6); tears(t, h); t.pose(x=TX, y=Y0, z=0, scale=1.12, squash=1 - .06 * q, hands=st); r.expr("side"); r.pose(x=RX + .3, y=Y0, z=0, scale=1.12, yaw=.6, hands=st); aim((TX + .35, -3.75 + .02 * h, .82), (TX + .06, Y0, .74), 48, .05)


INS = [(SAD, 0, 76, ignored, lambda g: "day" if g < 34 else "cold" if g < 59 else "sad")]


if __name__ == "__main__": main(sys.modules["__main__"])
