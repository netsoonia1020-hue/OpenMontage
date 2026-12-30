"""Things to wear. Everything hangs on the body empty, so it squashes and leans with the dance.
dress(c, look): his office suit; her hair roller plus a dress (polka | gingham | black) or tweed | trench | pyjama.  head_tie(c): the tie once it has been round a few bars."""
import math
import numpy as np
import bpy
from retro import lathe, ball, uv_mesh, to_image, material, empty, tube, set_tube, KINDS
sin, cos, pi = math.sin, math.cos, math.pi


def cloth(name, base, stripe=None, step=16, width=5, dots=None):
    a = np.zeros((64, 64, 3)); a[:] = base; yy, xx = np.mgrid[0:64, 0:64]
    if stripe: a[(xx + yy) % step < width] = stripe
    if dots: a[((yy % 8 - 4) ** 2 + ((xx + 4 * (yy // 8 % 2)) % 8 - 4) ** 2) < 4] = dots
    return material("m_" + name, to_image(name, a.astype("uint8")), 0.7, 0.2)


def radius(c, z): return float(np.interp(z, [p[1] for p in c.prof if p[0] > .02], [p[0] for p in c.prof if p[0] > .02]))


def ribbon(name, pts, wd, m, parent, side=(1, 0, 0), thick=.018):
    v, f, uv = [], [], []; n = len(pts)
    for (x, y, z), w in zip(pts, wd):
        for s in (-1, 1): v.append((x + s * w * side[0], y + s * w * side[1], z + s * w * side[2]))
    for j in range(n - 1): f.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)); uv.append(((0, j / n), (.5, j / n), (.5, (j + 1) / n), (0, (j + 1) / n)))
    o = uv_mesh(name, v, f, uv, m, parent, False); o.modifiers.new("t", "SOLIDIFY").thickness = thick
    return o


def head_tie(c):
    n = c.name; m = cloth(n + "_tie", (30, 52, 132), (255, 208, 70)); z = c.H * .77; r = radius(c, z) + .030
    q = empty(n + "_band", c.body); q.location = (0, 0, z); q.rotation_euler = (0, -.03, 0)
    lathe(n + "_bandm", [(radius(c, z - .046) + .026, -.046), (r + .012, 0), (radius(c, z + .046) + .022, .046)], m, q, 28, rep=5)
    a = -pi / 2 + .80; kx, ky = (r + .03) * cos(a), (r + .03) * sin(a); t = (-sin(a), cos(a))
    ball(n + "_knot", (.058, .050, .058), m, q, (kx, ky, 0))
    for i, (L, out, w) in enumerate(((.40, .20, .070), (.27, .30, .052))):                      # the two ends, sticking out like ears that gave up
        P = [(kx + t[0] * out * u + .02 * i, ky + t[1] * out * u - .06 * u - .02 * i, -L * u * u - .02 + .05 * u) for u in (0, .3, .62, .88, 1)]
        ribbon(f"{n}_tail{i}", P, (w * .35, w * .7, w, w * 1.05, .004), m, q)
    return q


def roller(c):
    n = c.name; m = cloth(n + "_roll", (176, 132, 255), dots=(122, 76, 222)); d = cloth(n + "_rolld", (104, 60, 200)); z = c.H * .80; r = radius(c, z)
    q = empty(n + "_rq", c.body); q.location = (0, -r - .035, z + .02); q.rotation_euler = (0, pi / 2, 0); q.rotation_mode = "XYZ"
    lathe(n + "_rm", [(.074, -.165), (.088, -.15), (.088, .15), (.074, .165)], m, q, 18, rep=3)
    for s in (-1, 1): ball(f"{n}_rh{s}", (.052, .052, .012), d, q, (0, 0, s * .166))
    return q


def garment(c, m, top, name, grow=.02, seg=56, rows=10, rep=6):
    """A shell that follows the body. top = [(angle from the front, height)]: low under the mouth, high at the sides and the back."""
    A = [2 * pi * s / seg for s in range(seg + 1)]; H = lambda a: float(np.interp(min(a, 2 * pi - a), [q[0] for q in top], [q[1] for q in top]))
    v, f, uv, edge = [], [], [], []
    for r in range(rows + 2):
        for a in A:
            h = H(a); z = .004 + (h - .004) * min(r, rows) / rows; q = radius(c, z) + (grow if r <= rows else -.03)
            v.append((q * sin(a), -q * cos(a), z))
            if r == rows: edge.append(v[-1])
    n = seg + 1
    for r in range(rows + 1):
        for s in range(seg):
            f.append((r * n + s, r * n + s + 1, (r + 1) * n + s + 1, (r + 1) * n + s)); u = lambda k, j: (k / seg * rep, min(j, rows) / rows)
            uv.append((u(s, r), u(s + 1, r), u(s + 1, r + 1), u(s, r + 1)))
    uv_mesh(f"{c.name}_{name}", v, f, uv, m, c.body); return edge


def trim(c, edge, m, name, r=.011):
    o = tube(f"{c.name}_{name}", r, m, len(edge), c.body); o.data.bevel_resolution = 1; set_tube(o, edge)


def sleeves(c, m, shoe=None):
    for o in c.arms: o.data.materials[0] = m; o.data.bevel_depth *= 1.22
    if shoe:
        for q in c.feet:
            for o in q.children: o.data.materials[0] = shoe


def button(c, z, a, m, r=.017, out=.028):
    q = radius(c, z) + out; ball(f"{c.name}_bt{z}{a}", (r, r * .8, r), m, c.body, (q * sin(a), -q * cos(a), z), 8, 6)


OPEN = [(0, .030), (.15, .100), (.32, .195), (.62, .235), (1.15, .40), (pi, .47)]             # jacket: a V down the front
CLOSED = [(0, .180), (.45, .200), (.70, .240), (1.15, .40), (pi, .47)]                          # buttoned up to the chin


def suit(c, jacket=(34, 50, 104), dark=(20, 30, 68), tie=((236, 52, 60), (255, 214, 80))):
    n = c.name; her = c.kind == "rella"; w = cloth(n + "_sh", (252, 252, 250)); jk = cloth(n + "_jk", jacket); dk = cloth(n + "_jkd", dark)
    garment(c, w, [(0, .200), (.5, .220), (1.1, .33), (pi, .36)], "shirt", .014)
    trim(c, garment(c, jk, OPEN, "jacket", .028), dk, "lapel", .013); sleeves(c, jk, cloth(n + "_shoe", (104, 58, 40)))
    y = lambda z: -radius(c, z) - .030
    ribbon(n + "_ntie", [(0, y(z), z) for z in (.200, .172, .162, .105, .045, .020)], (.036, .030, .020, .038, .046, .004), cloth(n + "_tie2", *tie, 16, 4), c.body, thick=.012)


def tweed(c):
    """Office lady: pink tweed with white piping, pearls, gold buttons."""
    n = c.name; a = np.zeros((64, 64, 3)); r = np.random.default_rng(3); yy, xx = np.mgrid[0:64, 0:64]
    a[:] = (255, 206, 218); a[(yy % 6 < 2)] = (244, 160, 186); a[(xx % 6 < 2)] = (255, 236, 240); a[r.random((64, 64)) < .07] = (206, 110, 150)
    m = material("m_" + n + "_tw", to_image(n + "_tw", a.astype("uint8")), .9, .1); white = cloth(n + "_pp", (255, 252, 248)); gold = cloth(n + "_gd", (240, 180, 60))
    trim(c, garment(c, m, CLOSED, "tweed", .026), white, "piping", .014); sleeves(c, m, cloth(n + "_pump", (252, 244, 238)))
    for z in (.05, .105): button(c, z, 0, gold, .021)
    for i in range(-5, 6): button(c, .172 + .011 * abs(i) ** 1.25, i * .115, cloth(n + "_pearl", (255, 250, 240)), .021, .036)


def trench(c):
    """The coat everyone on the train is wearing in October."""
    n = c.name; m = cloth(n + "_tr", (226, 182, 122)); d = cloth(n + "_trd", (150, 104, 60)); garment(c, cloth(n + "_kn", (250, 246, 236)), [(0, .200), (.5, .220), (1.1, .33), (pi, .36)], "knit", .014)
    trim(c, garment(c, m, OPEN, "coat", .030), m, "collar", .024); sleeves(c, m, cloth(n + "_loaf", (112, 62, 44)))
    belt = [((radius(c, .070) + .044) * sin(a), -(radius(c, .070) + .044) * cos(a), .070) for a in np.linspace(0, 2 * pi, 57)]; trim(c, belt, d, "belt", .015)
    ball(n + "_buckle", (.040, .016, .030), cloth(n + "_gd", (240, 190, 80)), c.body, (0, -radius(c, .07) - .062, .070), 8, 6)
    for z in (.125, .165):
        for a in (-.40, .40): button(c, z, a * (1 + (z - .115) * 3), d, .014, .036)


def pyjama(c):
    """She left the house like this. The roller finally makes sense."""
    n = c.name; m = cloth(n + "_pj", (150, 206, 255), dots=(255, 255, 255)); y = cloth(n + "_pjt", (255, 252, 246))
    trim(c, garment(c, m, CLOSED, "pj", .026), y, "pjtrim", .013); fluff = cloth(n + "_fl", (255, 170, 200)); sleeves(c, m, fluff)
    for q in c.feet: ball(q.name + "_pom", (.040, .040, .036), y, q, (0, -.080, .100), 8, 6)
    for z in (.045, .095): button(c, z, 0, y)


def pyjamas(c):
    """Bedtime for both of them, and a sleep mask pushed up on the forehead."""
    KINDS[c.kind]["up"] = .050; n = c.name
    for i in [q for q in bpy.data.images if q.name.startswith(f"face_{c.kind}_")]: i.name = "old_" + i.name
    c.expr("smug"); him = c.kind == "tori"
    if not him: roller(c)
    m = cloth(n + "_pj", (120, 214, 255) if him else (255, 214, 92), dots=(255, 255, 255)); y = cloth(n + "_pjt", (255, 252, 246)); trim(c, garment(c, m, CLOSED, "pj", .026), y, "pjtrim", .013); sleeves(c, m, cloth(n + "_fl", (255, 255, 250)))
    for q in c.feet: ball(q.name + "_pom", (.040, .040, .036), y, q, (0, -.080, .100), 8, 6)
    for z in (.045, .095): button(c, z, 0, y)


def onepiece(c, m, collar, accent, shoe, hem=None):
    """Fitted top, puff sleeves, round collar with a bow, and a skirt on its own pivot (c.skirt) so it can swing and flare."""
    n = c.name; edge = garment(c, m, CLOSED, "bodice", .024); trim(c, edge, collar, "neck", .016)
    q = c.skirt = empty(n + "_skirt", c.body); q.location = (0, 0, .150); seg, rows = 96, 7; R0 = radius(c, .150) + .024; v, f, uv, E = [], [], [], []
    for r in range(rows + 1):
        u = r / rows; rr = R0 + .115 * u ** .9; z = -.085 * u ** 1.1
        for s in range(seg + 1):
            a = 2 * pi * s / seg; w = u * (.020 * cos(12 * a)); v.append(((rr + w) * sin(a), -(rr + w) * cos(a), z + .010 * u * cos(12 * a + 1)))
            if r == rows: E.append(v[-1])
    k = seg + 1
    for r in range(rows):
        for s in range(seg): f.append((r * k + s, (r + 1) * k + s, (r + 1) * k + s + 1, r * k + s + 1)); uv.append(tuple((p / seg * 7, j / rows * .9) for p, j in ((s, r), (s, r + 1), (s + 1, r + 1), (s + 1, r))))
    uv_mesh(n + "_skm", v, f, uv, m, q).modifiers.new("t", "SOLIDIFY").thickness = .014
    h = tube(n + "_hem", .013, hem or collar, len(E), q); h.data.bevel_resolution = 1; set_tube(h, E)
    for s in (-1, 1):
        a = s * 1.40; r = radius(c, .36) - .015; ball(f"{n}_puff{s}", (.120, .135, .118), m, c.body, (r * sin(a), -r * cos(a), .350), 16, 12)
        for i, b in enumerate((.17, .40)): r = radius(c, .19) + .040; ball(f"{n}_col{s}{i}", (.082, .022, .044), collar, c.body, (r * sin(s * b), -r * cos(b), .172 + .022 * i), 12, 8).rotation_euler = (0, -s * .22, s * b)
        r = radius(c, .155) + .070; ball(f"{n}_bow{s}", (.058, .026, .040), accent, c.body, (s * .056, -r, .160), 10, 8).rotation_euler = (0, s * -.35, 0)
    ball(n + "_bowk", (.024, .026, .026), accent, c.body, (0, -radius(c, .155) - .085, .160), 8, 6)
    for o in c.feet:
        for p in o.children: p.data.materials[0] = shoe


def check(name, a_, b_):
    a = np.zeros((64, 64, 3)); yy, xx = np.mgrid[0:64, 0:64]; k = ((yy % 16 < 8) * 1.0 + (xx % 16 < 8))[..., None] / 2; a[:] = np.array(a_) * (1 - k) + np.array(b_) * k
    return material("m_" + name, to_image(name, a.astype("uint8")), .8, .1)


def dots(name, base, dot):
    a = np.zeros((64, 64, 3)); a[:] = base; yy, xx = np.mgrid[0:64, 0:64]; a[((yy % 32 - 16) ** 2 + ((xx + 16 * (yy // 32)) % 32 - 16) ** 2) < 46] = dot
    return material("m_" + name, to_image(name, a.astype("uint8")), .7, .2)


def polka(c): n = c.name; w = cloth(n + "_w", (255, 253, 248)); onepiece(c, dots(n + "_pk", (255, 206, 60), (255, 255, 250)), w, cloth(n + "_ac", (96, 60, 200)), w)
def gingham(c): n = c.name; w = cloth(n + "_w", (255, 253, 248)); onepiece(c, check(n + "_gg", (255, 255, 252), (84, 200, 176)), w, cloth(n + "_ac", (255, 104, 150)), cloth(n + "_sh", (255, 253, 248)))
def black(c): n = c.name; w = cloth(n + "_w", (255, 253, 248)); onepiece(c, cloth(n + "_bk", (46, 42, 60)), w, cloth(n + "_ac", (150, 96, 250)), cloth(n + "_sh", (30, 26, 34)))


def hanbok(c): n = c.name; w = cloth(n + "_w", (255, 253, 248)); onepiece(c, dots(n + "_hb", (236, 44, 84), (255, 206, 84)), w, cloth(n + "_ac", (40, 190, 160)), cloth(n + "_sh", (255, 206, 84)), cloth(n + "_hm", (255, 206, 84)))


LOOKS = dict(hanbok=hanbok, polka=polka, gingham=gingham, black=black, tweed=tweed, trench=trench, pyjama=pyjama)


def boss(c):
    """부장님: brown suit, gold tie, horn-rimmed glasses, a moustache, four hairs."""
    n = c.name; KINDS[c.kind]["up"] = .050
    for i in [q for q in bpy.data.images if q.name.startswith(f"face_{c.kind}_")]: i.name = "old_" + i.name
    c.expr("side"); suit(c, (122, 84, 62), (82, 54, 40), ((250, 190, 60), (150, 60, 50))); ink = cloth(n + "_ink", (46, 30, 28))
    on = lambda x, z, out: (x, -math.sqrt(max(.01, (radius(c, z) + out) ** 2 - x * x)), z)
    for s in (-1, 1):
        P = [on(s * .186 + .098 * cos(a), .376 + .088 * sin(a), .030) for a in np.linspace(0, 2 * pi, 17)]; o = tube(f"{n}_gl{s}", .015, ink, 17, c.body); o.data.bevel_resolution = 1; set_tube(o, P)
        o = tube(f"{n}_ms{s}", .024, ink, 3, c.body); o.data.bevel_resolution = 1; set_tube(o, [on(s * .012, .308, .018), on(s * .050, .306, .022), on(s * .098, .284, .018)])
        o = tube(f"{n}_ga{s}", .013, ink, 2, c.body); set_tube(o, [on(s * .28, .386, .030), on(s * .50, .40, .012)])
    o = tube(n + "_br", .014, ink, 2, c.body); set_tube(o, [on(-.09, .385, .032), on(.09, .385, .032)])
    for i in range(4):
        P = []
        for u in np.linspace(-.95, .75, 7): z = .735 - .28 * abs(u) ** 2.4; P.append((u * .46, -(.10 + .055 * i) - .02 * cos(3 * u), min(z + .015, .76 - .035 * i)))
        r_ = lambda x, y: float(np.interp(-math.hypot(x, y), [-p[0] for p in c.prof if p[1] > c.H * .5], [p[1] for p in c.prof if p[1] > c.H * .5]))
        o = tube(f"{n}_hr{i}", .012, ink, 7, c.body); o.data.bevel_resolution = 1; set_tube(o, [(x, y, r_(x, y) + .012) for x, y, _ in P])


def dress(c, look="polka"):
    KINDS[c.kind]["up"] = .050                                          # chin up: room for a collar
    for i in [q for q in bpy.data.images if q.name.startswith(f"face_{c.kind}_")]: i.name = "old_" + i.name
    c.expr("smug")
    if c.kind == "rella": roller(c); LOOKS[look](c)
    elif look == "hanbok": suit(c, (64, 168, 232), (255, 206, 84), ((236, 44, 84), (255, 206, 84)))
    else: suit(c)
