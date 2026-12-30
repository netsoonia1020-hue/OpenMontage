"""What EP11 to EP15 share on top of studio.py: one way to dance on the beat, the four bits every episode has (the crying, the shout, the wind-up, the first-prize disc) and the lights they are played under."""
from studio import *
REST = ((-1.25, -.7, .25), (1.25, -.7, .25))
NEON = [((1, .30, .75), (.30, .85, 1)), ((1, .85, .30), (.60, .40, 1)), ((.35, 1, .85), (1, .40, .60))]
hop = lambda g, n=5: abs(sin(pi * g / n))


class Cast:
    def __init__(s, K, P, T, drop):
        """T: the dance, one pair of hands a beat."""
        s.K, s.B, s.P, s.T, s.drop = K, K.beat, P, T, drop; s.t, s.r = K.two

    def gone(s, *L): [c.pose(x=70, y=0, z=-30) for c in L]

    def act(s, c, f, x, y, z=0.0, amt=1.0, k=1.0, e=("laugh", "tongue"), i=0, yaw=0.0, lean=0.0, hands=None, feet=None, spin=.7, T=None, sway=1.0, pitch=0.0):
        B = s.B; c.expr(e if isinstance(e, str) else e[(B.n(f) // 4 + i) % len(e)]); w = B.sway(f, 2); u = max(0, w), max(0, -w)
        c.pose(x=x + .05 * amt * w, y=y, z=z + amt * B.hop(f, .7) * k, yaw=yaw, scale=k, squash=B.sq(f, amt * 1.1), lean=lean + amt * .16 * w * sway, pitch=pitch, twist=.12 * amt * w * sway, hands=hands or moves(f, s.P, T or s.T), feet=feet or ((0, 0, .15 * amt * u[0], 0), (0, 0, .15 * amt * u[1], 0)), crown=f * spin * FL[i % 2] if amt and i < 2 else 0, crown_lift=.05 * bool(amt and i < 2))

    def put(s, c, x, e, **k): c.expr(e); c.pose(**{**dict(x=x, y=-.9, z=0, scale=1.1, squash=1, hands=REST), **k})

    def light(s, f, mode, at=(0, -1, 0), k=1.15, cols=None, q=0.0, pu=0.0):
        c = (cols or NEON)[(s.B.n(f) // 4) % 3]; W_ = (1, .95, .90); L = s.K.light
        if mode == "day": L(((1, .96, .92), .95), ((1, .92, .82), 1.4), ((1, .8, .6), (.8, .9, 1), .5), (W_, .5), at, k)
        elif mode == "cold": L(((.76, .84, 1.0), .80), ((.9, .95, 1), .7), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .98, .94), .9), at, k)
        elif mode == "sad": L(((.46, .54, 1.0), .50), ((.7, .8, 1), .28), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .95, .84), 1.0), at, k)
        elif mode == "build": L(((.62, .64, 1.0), .55), ((1, .8, .9), .5), (*c, .4 + 1.6 * q * (f % 2)), (W_, .5 + .6 * q), at, k)
        elif mode == "party": L(((.95, .90, 1), .90), ((1, .92, .88), 1.05), (*c, 1.0 + 1.8 * pu), (W_, .8), at, k)
        elif mode == "night": L(((.80, .78, 1), .80), ((1, .86, .84), 1.4), (*c, .9 + pu), ((1, .94, .92), 1.1), at, k)

    def cry(s, f, g, X=0.0, Y=0.0, Z=0.0, x=-.2):
        """A face that takes its time. Always him, always this close."""
        t = s.t; q = ease((g - 5) / 6); s.gone(s.r); tears(t, g); t.pose(x=X + x, y=Y - .9, z=Z, scale=1.1, squash=1 - .06 * q, hands=REST, lean=.03 * sin(g * .25)); s.K.aim(f, (X + x + .18, Y - 3.65 + .012 * g, Z + .72), (X + x + .02, Y - .9, Z + .56), 48, .04)

    def shout(s, f, g, X=0.0, Y=0.0, Z=0.0):
        r = s.r; u = over(g + 1, 4); s.gone(s.t); r.expr("laugh" if g % 4 < 3 else "smug"); h = sin(pi * clamp(g / 7)); r.pose(x=X + .10, y=Y - .9, z=Z + .55 * h, scale=1.15, squash={0: .84, 1: 1.14, 2: 1.05}.get(g, 1), hands=((-1.4, -.4, .2), (1.1, -.3, 1.9)), lean=.10 * sin(g)); s.K.aim(f, (X, Y + lerp(-4.3, -3.9, u), Z + .95), (X + .10, Y - .9, Z + .74 + .25 * h), 42, -.07)

    def wind(s, f, g, n, X=0.0, Y=0.0, Z=0.0, hands=((-.26, -1.45, .45), (.26, -1.45, .45))):
        q = g / n; j = .025 * q * (1 if f % 2 else -1)
        for c, x in ((s.t, -.62), (s.r, .66)): c.expr("smug" if f % 4 < 2 else "laugh"); c.pose(x=X + x + j, y=Y - .9, z=Z, scale=1.1, squash=1 - .28 * q, hands=hands)
        s.K.aim(f, (X, Y + lerp(-5.2, -6.6, q), Z + 1.25), (X, Y - .7, Z + lerp(.9, 1.3, q)), 42, 0)


def halo(K, name, r, col, ray):
    """A disc with a skirt of rays, for whoever wins."""
    from outfit import cloth
    q = K.retro.empty(name); w = K.retro.empty(name + "_w", q); K.retro.ball(name + "_d", (r, .05, r), cloth(name + "_dm", col), q, (0, 0, 0), 40, 20)
    for i in range(12): e = K.retro.empty(f"{name}_e{i}", w); e.rotation_euler = (0, i * pi / 6, 0); K.retro.ball(f"{name}_r{i}", (r * .17, .04, r * .24), cloth(name + "_rm", ray), e, (0, .02, r * 1.05), 14, 8)
    q.location = (70, 0, -30); return q, w
