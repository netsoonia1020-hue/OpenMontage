"""What EP04 and later share. Every episode picks its own speed: P poses to a beat, 15 poses a second (P=5: 180 BPM, 6: 150, 7: 129, 8: 112).
An episode is a module with P, END, SHOTS, SUBS, CAPTIONS, SAYS, LOOK, build(K), pose(f).

reelNN.py DIR FRAMES FONT [b|ac]     reelNN.py track TRACK.json FONT     reelNN.py finish IN OUT FONT CAPFONT k/n TRACK.json"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import show
from ep01 import parse
sin, cos, pi, exp = math.sin, math.cos, math.pi, math.exp
W, H = 540, 960
Y, WH = (255, 226, 60), (255, 255, 255)
FL = (1, -1)
clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
lerp = lambda a, b, t: a + (b - a) * clamp(t)
mix = lambda p, q, u: tuple(lerp(i, j, u) for i, j in zip(p, q))
snap = lambda r, n=3: 1 - (1 - clamp(r / n)) ** 3
over = lambda r, n=5: 1 - exp(-3.2 * max(0, r) / n) * cos(2.6 * max(0, r) / n)
ease = lambda t: (lambda u: u * u * (3 - 2 * u))(clamp(t))
TS, TH = [.86, .97, 1.05, 1.06, 1.02, .95], [0, .08, .17, .19, .11, .01]
cyc = lambda T, u: lerp(T[int(u % 6)], T[(int(u % 6) + 1) % 6], u % 1)
UP, DOWN = ((-1.4, -.4, 1.05), (1.4, -.4, 1.05)), ((-1.5, -.4, .15), (1.5, -.4, .15))


class Beat:
    """The clock. Everything that moves asks it, so everything lands together."""
    def __init__(self, P): self.P = P
    def sq(self, f, amt=1.0, n=1): return 1 + amt * (cyc(TS, (f / (self.P * n)) % 1 * 6) - 1)
    def hop(self, f, amt=1.0, n=1): return amt * cyc(TH, (f / (self.P * n)) % 1 * 6)
    def sway(self, f, beats=4, ph=0.0): return sin(2 * pi * f / (self.P * beats) + ph)
    def pump(self, f): return .16 * exp(-1.1 * (f % self.P))
    def n(self, f): return int(f // self.P)


def moves(f, P, T, n=2):
    """T: one hand position per beat, reached in n poses and held. That is the whole secret of para para."""
    i = int(f // P); a, b = T[(i - 1) % len(T)], T[i % len(T)]; u = over(f % P + 1, n + 1); g = lambda p, q: tuple(x + (y - x) * u for x, y in zip(p, q)); return g(a[0], b[0]), g(a[1], b[1])


def path(f, K):
    """One camera, no cuts: K = [(pose, loc, target, lens, roll)], eased from one to the next."""
    if f <= K[0][0]: return K[0][1:]
    for a, b in zip(K, K[1:]):
        if a[0] <= f <= b[0]:
            u = ease((f - a[0]) / (b[0] - a[0])); return mix(a[1], b[1], u), mix(a[2], b[2], u), lerp(a[3], b[3], u), lerp(a[4], b[4], u)
    return K[-1][1:]


class Kit:
    """Scene, lights, the two of them."""
    def __init__(self, P, font, spp=2, looks=(None, "polka"), arm=.30):
        import bpy, retro, stage, outfit, smile
        self.bpy, self.retro, self.smile, self.font, self.beat = bpy, retro, smile, font, Beat(P)
        self.s, self.cam = retro.setup(W, H, samples=spp); c = self.c = self.s.cycles
        c.use_denoising, c.denoiser, c.denoising_input_passes, c.denoising_prefilter = True, "OPENIMAGEDENOISE", "RGB_ALBEDO_NORMAL", "FAST"
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 2, 1, 1; self.s.render.use_persistent_data = True
        self.sun = bpy.data.lights["sun"]; self.sun.angle = .30; self.rig = stage.Rig(self.s)
        self.tori, self.rella = self.two = [retro.Toy("tori"), retro.Toy("rella")]
        for q, l in zip(self.two, looks): outfit.pyjamas(q) if l == "sleep" else outfit.dress(q, l or "polka"); q.ARM = arm
        h0 = set(bpy.data.objects); outfit.head_tie(self.tori); self.band = [o for o in bpy.data.objects if o not in h0]; self.neck = [o for o in bpy.data.objects if o.name.endswith("tori_ntie")]
        self.sweat = stage.Sweat(12, retro.material("m_wet", retro.to_image("wet", __import__("numpy").full((4, 4, 3), (178, 226, 255), "uint8")), rough=.15, spec=.9)); self.sweat.place([], 0)

    def boss(self):
        import outfit, office
        c = self.chief = self.retro.Toy("pump"); outfit.boss(c); self.hair = office.Hair(c); self.hair.set((0,) * 4); return c

    def clean(self, near=26.0, far=95.0):
        for m in self.bpy.data.materials:
            for n in m.node_tree.nodes if m.use_nodes else []:
                if n.type == "MAP_RANGE" and n.inputs[1].default_value == 9.0: n.inputs[1].default_value, n.inputs[2].default_value = near, far

    def tie(self, on_head):
        for o in self.neck: o.hide_render = on_head
        for o in self.band: o.hide_render = not on_head

    def aim(self, f, loc, tgt, lens, roll=0.0, hand=1.0):
        n = lambda q, k: hand * (.022 * sin(f * .31 * k + q) + .008 * sin(f * 1.9 * k + 2 * q))
        self.retro.aim(self.cam, (loc[0] + n(1, 1), loc[1], loc[2] + n(4, 1.1)), (tgt[0] + n(2, .9), tgt[1], tgt[2] + n(5, 1)), lens, roll + n(3, .8) * .5)

    def light(self, amb, sun, rims=None, pin=None, at=(0, 0, 0), k=1.0):
        """amb, sun: (colour, power). rims: (left colour, right colour, power). pin: (colour, power). at: where the people are."""
        x, y, z = at; R = self.rig; R.ambient(*amb); self.sun.color, self.sun.energy = sun; r = rims or ((1, 1, 1), (1, 1, 1), 0)
        R.spot("rimL", (x - 2.6 * k, y + 2.0 * k, z + 3.0 * k), (x + .4, y, z + .8), 1500 * r[2] * k * k, r[0], 62, .15); R.spot("rimR", (x + 2.6 * k, y + 2.0 * k, z + 3.0 * k), (x - .4, y, z + .8), 1500 * r[2] * k * k, r[1], 62, .15)
        p = pin or ((1, 1, 1), 0); R.spot("pin", (x - .7 * k, y - 4.4 * k, z + 3.8 * k), (x, y, z + .9 * k), 2200 * p[1] * k * k, p[0], 48, .28, .5)

    def crowd(self, L, f, xs, y=0.0, z=0.0, amt=1.0, scale=1.0, e=("laugh", "tongue"), hands=None, yaw=0.0, lean=.20, n=1):
        """A row that does what everybody does."""
        b = self.beat; t = b.sway(f)
        for i, (c, x) in enumerate(zip(L, xs)):
            yy, zz = (q[i] if isinstance(q, (list, tuple)) else q for q in (y, z)); ex = e if isinstance(e, str) else e[(b.n(f) // 4 + i) % len(e)]; c.expr(ex)
            c.pose(x=x, y=yy, z=zz + b.hop(f, amt * .85, n), yaw=yaw, scale=scale, squash=b.sq(f, amt * 1.15, n), lean=amt * lean * t, hands=hands or ((-1.45, -.3, .1 + amt * (.5 - .45 * t)), (1.45, -.3, .1 + amt * (.5 + .45 * t))))


def sky(o, stops, clouds=0, col=(255, 240, 244), seed=5):
    """Repaint a flat sky. stops = [(0 top .. 1 bottom, colour)]"""
    import numpy as np
    from metro import mk
    h = 160; t = np.linspace(0, 1, h); g = np.stack([np.interp(t, [k for k, _ in stops], [c[i] for _, c in stops]) for i in range(3)], 1)[:, None].repeat(380, 1); rng = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:380]
    for _ in range(clouds):
        x, y, w = rng.integers(0, 380), rng.integers(15, 135), rng.integers(5, 12)
        for k in range(3): g[((xx - x - (k - 1) * w * .6) / w) ** 2 + ((yy - y + (k == 1) * 1.6) / (2 + (k == 1) * 1.6)) ** 2 < 1] = col
    o.data.materials.clear(); o.data.materials.append(mk(f"sky_{o.name}_{seed}", g, emit=True, haze=0))


def parade(S, f, beat, X, base=0.0, speed=1.0, twirl=0.0, lead=None):
    """The whole street runs to the right, one step a beat. S: a Town. lead: another tenant instead of the company."""
    P = beat.P; ph = pi * f / P; H, q = beat.hop(f, 1), beat.sq(f, .8); s = beat.sway(f); A = P * speed / pi * 1.55; arms = (.62 + .38 * s, .62 - .38 * s); g = lambda k, l: (ph, 1, 0, A * k, l); com = lead or S.com
    com.pose(X, base, 1, H * 3.0 + .9 * sin(pi * twirl), q, .13 * s + .05, .42 + .12 * s + 2 * pi * twirl, arms, 0, S.LEG, None, None if 0 < twirl < 1 else g(1, 1.3))
    for h_, ox in ((S.chick, -4.9), (S.cu, 4.9)): h_.pose(ox + X, base + 1.4, 1, H * 3.0, q, .14 * s + .05, .42, arms, 0, 1.3, None, g(.8, .9))
    for i, h_ in enumerate(S.flats): h_.pose((i - 2) * 4.5 + X, base + 7.6 + i % 2, 1, H * 2.4, 1 + (q - 1) * .8, .10 * s, .42, arms, 0, 1.6, None, g(1, 1.0))
    import street
    S.moon.location.x = street.EX + 3.6 + X * .9; S.moon.rotation_euler = (0, .3 * s, 0); S.pole.location = (street.EX - 60, 0, 0); S.bar.location = (street.EX + 60, 0, 0)
    for i, c in enumerate(S.cars): c.at(X + (-7.6, 7.6)[i], base - .4, H * 1.6, .5 * (-1) ** (i + 1), .1 * s)
    for t_ in S.tree: t_.rotation_euler = (0, .07 * s, 0)
    S.hold()


def splice(m):
    """Room to breathe. m.INS = [(at, skip, D, scene(g), mood(g))]: at pose `at` drop `skip` poses and play D new ones. Everything after moves along, captions, shakes and all.
    The seal account spends 5.6 s before the first step: a wish (2 s), the cause as a close-up of the thing that broke (1.2 s), then silence: face, onlookers, face (2.4 s)."""
    I = sorted(getattr(m, "INS", []), key=lambda q: q[0])
    if not I or os.environ.get("RAW"): return
    st = []; o = 0
    for a, k, D, fn, md in I: st.append((a + o, a, k, D, fn, md)); o += D - k
    def new(f):
        for a, k, D, *_ in reversed(I):
            if f >= a: return f + sum(d - j for b, j, d, *_ in I if b <= a)
        return f
    def old(f):
        """new pose -> (scene, g) or (None, old pose)"""
        g = int(f)
        for n, a, k, D, fn, md in reversed(st):
            if n <= g < n + D: return (fn, md), f - n
            if g >= n + D: return None, f - n - D + a + k
        return None, f
    p0, L = m.pose, m.LOOK
    def pose(f): q, g = old(f); return q[0](g) if q else p0(g)
    def wrap(h, d): return lambda f: (lambda q, g: h(g) if not q else d(q, g))(*old(f))
    S0 = set(m.SHOTS); m.pose = pose; hard = [q for q in st if not getattr(q[4], 'smooth', 0)]; m.SHOTS = {new(f) for f in S0} | {n for n, *_ in hard} | {n + D for n, a, k, D, *_ in hard} | {n + c for n, a, k, D, fn, md in st for c in getattr(fn, "cuts", ())}
    keep = lambda f: not any(a <= f < a + k for a, k, *_ in I); L["mood"] = wrap(L["mood"], lambda q, g: q[1](g)); L["haze"] = wrap(L.get("haze", lambda f: .06), lambda q, g: .05); L["shake"] = {new(f): v for f, v in L.get("shake", {}).items() if keep(f)}; L["flash"] = {new(f): v for f, v in L.get("flash", {}).items() if keep(f)}
    if "hud" in L: h0 = L["hud"]; L["hud"] = lambda d, f, font: (lambda q, g: h0(d, g, font) if not q else q[0].hud(d, g, font, h0))(*old(f))
    end = lambda b: new(b - 1) + 1; m.CAPTIONS = [(new(a), end(b), *q) for a, b, *q in m.CAPTIONS]; m.SUBS = [(new(a), end(b), *q) for a, b, *q in m.SUBS]; m.SAYS = [(new(a), end(b), *q) for a, b, *q in m.SAYS]
    for n, a, k, D, fn, md in st:
        m.CAPTIONS += [(n + x, n + y, *q) for x, y, *q in getattr(fn, "captions", [])]; m.SAYS += [(n + x, n + y, *q) for x, y, *q in getattr(fn, "says", [])]; L["shake"].update({n + x: v for x, v in getattr(fn, "shake", {}).items()}); L["flash"].update({n + x: v for x, v in getattr(fn, "flash", {}).items()})
    m.END += o; m.NEW, m.OLD, m.FRESH = new, old, sorted({f for n, a, k, D, *_ in st for f in range(n - (a not in S0), n + D)})      # the pose before a new cut has to be drawn again, it was on its way somewhere else


def scene(cuts=(), captions=(), says=(), shake={}, flash={}, hud=None, smooth=False):
    def d(fn): fn.smooth = smooth; fn.cuts, fn.captions, fn.says, fn.shake, fn.flash, fn.hud = cuts, captions, says, shake, flash, hud or (lambda d, g, font, h0: None); return fn
    return d


def tears(c, g, n=4):
    """A face that takes its time: nothing, a blink, it looks away, and then it does arrive."""
    c.expr("blank" if g < n or g == n + 1 else "wince" if g == n else "side" if g < n + 5 else "sorry")


def keep(m):
    """The short cut. m.CUT = dict(hook=(a, b, line, line), seg=[(a, b), ...]) in poses. Half of the people are gone after 6 s, so: 1.2 s of the third verse, why, "난 슬플 때", and the drop."""
    a, b, *t = m.CUT["hook"]; return (a, b), t, m.CUT["seg"]


def finish(m):
    if os.environ.get("HOOK"):                                           # the opening second says what this is about, and nothing else
        (a, b), t, _ = keep(m); m.SAYS, m.SUBS = [], []; m.CAPTIONS = [(a - 9, b + 1, x, m.CUT.get("y", 132) + 46 * i, (WH, Y)[i]) for i, x in enumerate(t)]; m.LOOK = {**m.LOOK, "flash": {}, "hud": None}
    src, out, font, capfont = sys.argv[2:6]; T_ = json.load(open(sys.argv[7])); L = dict(w=W, safe=(530, 1420, 70), vig=.20, confetti=(18, 30), haze=lambda f: .06, mood=lambda f: "day", shake={}, flash={}, notes=[]); L.update(m.LOOK)
    show.finish(src, out, font, capfont, sys.argv[6], dict(L, cuts=m.SHOTS, captions=m.CAPTIONS, subs=m.SUBS, bubbles=[(a, b, t, {int(k): v for k, v in T_[str(i)].items()}) for i, (a, b, t, *_) in enumerate(m.SAYS)]))


def main(m):
    splice(m)
    if sys.argv[1] == "cut":
        h, _, G = keep(m); L = [h, *G]; print(json.dumps(dict(hook=h, seg=G, poses=sorted({f for a, b in L for f in range(a, b)}), n=sum(b - a for a, b in L)))); return
    if sys.argv[1] == "fresh": print(",".join(map(str, m.FRESH)), m.END); return
    if sys.argv[1] == "merge":                                          # old pictures + new ones, under their new numbers
        a, b, o = sys.argv[2:5]; os.makedirs(o, exist_ok=True)
        for f in range(m.END):
            q, g = m.OLD(f)
            for k in ("", "a", "b", "c"): p = os.path.join(b, f"{f:04d}{k}.png") if f in m.FRESH else os.path.join(a, f"{g:04d}{k}.png"); d = os.path.join(o, f"{f:04d}{k}.png"); assert os.path.getsize(p) > 30000, p; os.path.lexists(d) and os.remove(d); os.symlink(p, d)
        print(m.END); return
    if sys.argv[1] == "finish": return finish(m)
    track = sys.argv[1] == "track"; font = sys.argv[3]; K = Kit(m.P, font, int(os.environ.get("SPP", 1)), **getattr(m, "KIT", {})); m.build(K); K.clean(); m.K = K
    if track:
        from bpy_extras.object_utils import world_to_camera_view
        from mathutils import Vector
        J = {i: {} for i in range(len(m.SAYS))}; bpy = K.bpy
        for f in range(m.END):
            L = [(i, q) for i, q in enumerate(m.SAYS) if q[0] <= f < q[1]]
            if not L: continue
            m.pose(f); bpy.context.view_layer.update()
            for i, (_, _, t, who, up) in L: v = world_to_camera_view(K.s, K.cam, bpy.data.objects[who].matrix_world.translation + Vector((0, 0, up))); J[i][f] = (round(v.x * W, 2), round((1 - v.y) * H, 2), 0)
        json.dump(J, open(sys.argv[2], "w")); print("off screen:", [(m.SAYS[i][2], len(b), b[0]) for i, v in J.items() if (b := [(k, q) for k, q in v.items() if not -20 < q[0] < W + 20 or not 60 < q[1] < H])]); return
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); show.Tween(K.s, out, m.SHOTS, sys.argv[4] if len(sys.argv) > 4 else "").run(parse(sys.argv[2]), m.pose)
