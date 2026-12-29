"""Things to wear. Everything hangs on the body empty, so it squashes and leans with the dance.
props(c): one silly item each (his tie round the head, her hair roller).  suit(c): the full office look, for comparison."""
import math
import numpy as np
from retro import lathe, ball, uv_mesh, to_image, material, empty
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


def tummy(c, m, top, name, grow=.018):
    P = [(r + grow, z - .006) for r, z in c.prof if z < top]
    return lathe(f"{c.name}_{name}", P + [(radius(c, top) + grow, top), (radius(c, top) - .02, top + .004)], m, c.body, 28, rep=3)


def suit(c):
    n = c.name; her = c.kind == "rella"; top = .15
    if her:
        tummy(c, cloth(n + "_kn", (255, 236, 196), (246, 214, 160), 8, 3), top, "knit"); gold = cloth(n + "_bt", (190, 120, 60)); y = -radius(c, .08) - .03
        for z in (.055, .11): ball(f"{n}_b{z}", (.018, .012, .018), gold, c.body, (0, -radius(c, z) - .022, z))
    else:
        tummy(c, cloth(n + "_jk", (38, 52, 96)), top, "jacket"); w = cloth(n + "_sh", (250, 250, 250)); y = lambda z: -radius(c, z) - .030
        ribbon(n + "_shirt", [(0, y(z), z) for z in (.155, .11, .06)], (.085, .05, .004), w, c.body, thick=.01)
        ribbon(n + "_ntie", [(0, y(z) - .014, z) for z in (.150, .12, .06, .03)], (.022, .022, .034, .004), cloth(n + "_tie2", (240, 190, 40), (200, 60, 40), 12, 4), c.body, thick=.01)


def props(c): return roller(c) if c.kind == "rella" else head_tie(c)
