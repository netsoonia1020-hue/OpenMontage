"""EP19, the parcel. "택배 왔다아~!!" We open it. It is an XS. We try it on anyway, and it stops at the legs. 100 BPM (P=9), 23 s. Bounce.
First verse: hopping on one leg with the other one stuck, like everybody. Second: if it is too small, pull. Third: if that does not work, wash it. Get in."""
import studio
from studio import *
P, END = 9, 333
UNB, TINY, STUCK, SAD, WORD, BUILD, DROP, V2, SNAP, OUT, SPIN, WIN = 23, 40, 57, 76, 98, 109, 117, 162, 198, 207, 243, 297
SHOTS = {0, UNB, TINY, STUCK, SAD, WORD, BUILD, DROP, V2, OUT, SPIN, WIN, END}
SUBS = []
CAPTIONS = [(0, UNB, "택배 왔다~!!", 132, WH), (UNB, TINY, "(새 바지 샀음)", 124, Y), (TINY, STUCK, "(XS 시킴)", 124, Y), (STUCK, SAD, "(다리에서 멈춤)", 124, Y), (SAD, WORD, "난 슬플 때...", 472, WH), (WORD, DROP + 2, "춤을 춰!!!", 124, Y), (DROP + 3, V2 - 2, "(한 발로 버티는 중)", 124, Y), (V2 + 1, SNAP - 1, "(당기면 늘어남)", 124, Y), (SNAP + 1, OUT, "(안 늘어남)", 124, Y), (OUT + 1, SPIN - 1, "(빨면 늘어난다길래)", 124, Y), (SPIN + 28, WIN - 1, "(탈수 중)", 124, Y), (WIN + 1, END, "오늘의 1등", 124, WH), (WIN + 8, END, "모자", 170, Y)]
SAYS = [(3, UNB - 1, "뜯지 마 ㅋㅋ", "pcl0", 1.55), (TINY + 5, STUCK, "님 진심임? ㅋㅋ", "xs", 1.75), (STUCK + 6, SAD, "그만해 ㅋㅋ", "xs2", 1.2), (DROP + 8, V2 - 4, "다 이러고 입음 ㅋㅋ", "xs", 1.7), (V2 + 8, SNAP - 1, "살려줘 ㅋㅋ", "xs", 1.95), (OUT + 3, OUT + 24, "어서 와 ㅋㅋ", "wsh_e", 4.6), (SPIN + 4, SPIN + 26, "나 드라이만 된다고", "drm_f", -5.3), (SPIN + 32, WIN - 2, "개재밌네 ㅋㅋ", "drm_f", 6.2), (WIN + 12, END, "원래 바지임 ㅋㅋ", "xs", 1.45)]
CUT = dict(hook=(246, 264, "인터넷 쇼핑", "사이즈 특 ㅋㅋ"), y=404, seg=[(0, END)])
KIT = dict(looks=("sleep", "sleep"), arm=.42)
party = lambda f: f >= DROP
SIZE = ("XS", "S", "M", "L", "XL")


def hud(d, f, font):
    """What it says on the label."""
    from PIL import ImageFont
    t = "?" if f < TINY else "XS" if f < V2 else SIZE[min(4, int((f - V2) // P) + 1)] if f < SNAP else "XS" if f < OUT else "XS" if f < SPIN + 9 else "XXS" if f < SPIN + 27 else "XXXS" if f < WIN else "모자"; ft = ImageFont.truetype(font, 60); k = dict(font=ft, stroke_width=9, stroke_fill=(24, 40, 120)); d.fontmode = "1"
    d.text((64, 276), "사이즈", fill=(255, 255, 255), **k); d.text((64 + d.textlength("사이즈", font=ft) + 32, 276), t, fill=(255, 226, 70) if f >= TINY else (190, 255, 190), **k)


LOOK = dict(mood=lambda f: "sad" if STUCK + 12 <= f < WORD else "big" if f >= OUT else "party" if party(f) else "day", haze=lambda f: .30 if SAD <= f < WORD else .04, hud=hud,
            shake={UNB + 3: 5, TINY + 3: 4, STUCK + 13: 7, STUCK + 14: 4, DROP: 5, DROP + 1: 3, V2: 5, SNAP: 11, SNAP + 1: 7, SNAP + 2: 3, OUT: 5, OUT + 28: 8, SPIN: 4, SPIN + 27: 7, WIN: 4}, flash={UNB: .25, WORD: .3, DROP: .55, DROP + 1: .2, V2: .5, SNAP: .45, OUT: .55, SPIN: .3, SPIN + 27: .25, WIN: .3})
PULL, PUSH = ((-1.05, -.3, .18), (1.05, -.3, .18)), ((-1.15, -.2, .62), (1.15, -.2, .62))
KNEE, HEAD = ((-.8, -1.1, .15), (.8, -1.1, .15)), ((-.7, -.4, 1.9), (.7, -.4, 1.9))
TWK = [KNEE, KNEE, HEAD, HEAD]
WOO = ((-.65, -.4, 2.1), (.65, -.4, 2.1))
hop = lambda g, n=5: abs(sin(pi * g / n))


def build(K):
    global B, C, HL, FT, PC, XS, TG, GM, WR, WM, DR, laundry, FXX, TAG
    import jeans, cast, laundry
    FXX = jeans.FX_; B = K.beat; C = cast.Cast(K, P, TWK, DROP); HL, FT = jeans.Hall(K.font), jeans.Fit(K.font); PC = [jeans.Parcel(0, 1.25, .95, "바지", K.font), jeans.Parcel(1, .9, .6), jeans.Parcel(2, 1.0, .8), jeans.Parcel(3, .8, .5), jeans.Parcel(4, 1.1, .55)]
    XS = jeans.Pair("xs", "XS", (110, 160, 250), (62, 104, 206), K.font, .72, 1.05); XS.o["far"] = 12.0; TG = [jeans.Pair(f"tg{i}", s, c, (255, 255, 255), K.font, w, h) for i, (s, c, w, h) in enumerate((("S", (120, 200, 255), .8, 1.1), ("M", (150, 130, 255), .95, 1.2), ("L", (255, 150, 90), 1.1, 1.3)))]; GM = jeans.Pair("gom", "고무줄", (255, 206, 90), (255, 110, 160), K.font, 1.7, 1.9)
    t, r = K.two; WR = [jeans.Worn(t), jeans.Worn(r)]; TAG = K.retro.empty("xs2"); WM, DR = laundry.Washer(K.font), laundry.Drum()
    for o in [o for h in (XS, *TG) for o in (h.o, *h.o.children_recursive)]: o["far"] = 9.0
    for c in K.two:
        for o in (c.root, *c.hands, *c.feet): o["far"] = 9.0


def pose(f):
    t, r = K.two; a = 1.0 if party(f) else 0.0; K.smile.set_all("party" if a else "smile", B.n(f) // 4); K.sweat.place([], f); K.tie(f >= DROP); pu = B.pump(f) * a
    [x.at(70, 0, -60, 0, B, 0) for x in (*PC, XS, *TG, GM)]; TAG.location = (70, 0, -30)
    lv = -1 if f < STUCK or f >= V2 else 0 if f < DROP else (0, 1, 0, 1, 1)[int((f - DROP) // P)]; WR[0].on(lv); WR[1].on(lv if f >= SAD else -1)
    HL.pose(f, B, a if f < V2 else 0)
    if f < DROP: story(f)
    elif f < V2: C.light(f, "party", (0, -1, .4), 1.25, [((1, .7, .85), (.5, .7, 1))] * 3, pu=pu); one_leg(f, pu)
    elif f < OUT: tug(f, pu)
    else: street(f, pu)


def story(f):
    t, r = K.two; A = K.aim; C.light(f, "day" if f < STUCK + 12 else "cold" if f < SAD else "sad" if f < WORD else "day" if f < BUILD else "build", (0, -1, 0), 1.25, q=1)
    if f < UNB:                                                          # the best part of owning anything
        g = f; w = sin(g * 1.2); PC[0].at(0, .3, .10 + .30 * hop(g, 5), 0, B, 0, 1.05, .08 * w); PC[1].at(-1.75, 1.5, 0, 0, B, 0); PC[2].at(1.75, 1.4, 0, 0, B, 0)
        for i, (c, x) in enumerate(((t, -.92), (r, .96))): C.put(c, x, "laugh" if (g + i) % 6 < 4 else "proud", z=.24 * hop(g + 2 * i, 6), squash=1 + .09 * sin(g * 1.05 + i), lean=.08 * sin(g * .5 + i), hands=((-1.0, -.5, 1.75 + .2 * w), (1.0, -.5, 1.75 - .2 * w)))
        A(f, (0, lerp(-7.2, -6.3, ease(g / 23)), 1.6), (0, 0, 1.32), 42, .03)
    elif f < TINY:                                                       # look at that. LOOK at that
        g = f - UNB; u = over(g + 1, 5); XS.at(0, -.1, lerp(.2, .95, u) + .10 * hop(g, 5) * (g > 5), g, B, 0, 1.0, .10 * sin(g * .9)); PC[0].at(0, .3, 0, 0, B, 0, 1.0)
        for i, (c, x) in enumerate(((t, -.92), (r, .96))): C.put(c, x, "laugh", y=-1.0, z=.20 * hop(g + 2 * i, 6), yaw=(.3, -.3)[i], hands=((-.8, -.8, 1.7), (.8, -.8, 1.7)))
        A(f, (0, lerp(-7.0, -6.4, g / 17), 1.6), (0, 0, 1.34), 41, .02)
    elif f < STUCK:                                                      # it is for a tomato, but not this one
        g = f - TINY; u = ease(g / 4); XS.at(0, -1.25, lerp(.9, .12, u), 0, B, 0, .80); [C.put(c, x, "blank" if g < 11 or i == 0 else "side", y=-1.0, scale=1.12, yaw=(.12, -.12)[i], hands=PUSH) for i, (c, x) in enumerate(((t, -.86), (r, .88)))]; A(f, (0, -6.2 + .02 * g, 1.35), (0, 0, 1.06), 41, 0)
    elif f < SAD:                                                        # both feet are in. That is as far as it goes
        g = f - STUCK; j = g < 12; q = g % 6; up = sin(pi * q / 6) if j else 0; fell = over(g - 12, 4) if g >= 12 else 0; C.put(t, -.10, ("wince" if q < 4 else "proud") if j else "blank" if g < 16 else "sorry", y=-.95, z=.42 * up, scale=1.18, squash=1 + .14 * up - (.10 * exp(-(g - 12) * .5) if g >= 12 else 0), lean=.10 * sin(g * 1.1) * j, hands=PULL); C.put(r, 1.30, "side" if g < 13 else "blank", y=.2, scale=.9, yaw=-.4); TAG.location = (-.10, -.95, .55 + .4 * up); PC[0].at(-1.35, 1.2, 0, 0, B, 0, .9); A(f, (.05, -5.2 + .016 * g, 1.05), (.05, -.6, .92), 42, 0)
    elif f < WORD: C.cry(f, f - SAD + 6)
    elif f < BUILD: C.shout(f, f - WORD)
    else: C.wind(f, 4 + 2 * (f - BUILD), 12, hands=PULL)


def one_leg(f, pu):
    """Everybody has done this. Nobody has ever been filmed."""
    t, r = K.two; s = B.sway(f, 2); g = f - DROP; q = (g % (P / 2)) / (P / 2); h = 4 * q * (1 - q); n = int(g // (P / 2)); u = ease((g % 45) / 45)
    for i, (c, d) in enumerate(((t, -1), (r, 1))):
        a = pi * g / 45 + (pi if i == 0 else 0); x, y = .92 * cos(a), -.85 - .75 * sin(a) * (1 if i else 1); w = sin(2 * pi * g / 18 + i * 1.7); lf = .30 + .10 * w; c.expr(("wince", "laugh", "tongue")[(n // 2 + i) % 3]); c.pose(x=x, y=y, z=.34 * h, yaw=.55 * -d + .25 * w, scale=1.12, squash=.90 + .20 * h, lean=.42 * w, hands=((-1.05, -.6, .22 + .3 * h), (1.05, -.6, .22 + .3 * h)), feet=((0, 0, 0, 0), (.02, -.22, lf, 0)) if i == 0 else ((-.02, -.22, lf, 0), (0, 0, 0, 0)), crown=f * .6 * d, crown_lift=.05)
    XS.at(-1.7, 1.5, 1.0, f, B, 1, 1.0); PC[0].at(0, 1.8, 0, f, B, 1, 1.05); PC[1].at(-1.75, 1.6, 0, f, B, 1, 1, ph=1); PC[2].at(1.75, 1.4, 0, f, B, 1, 1, ph=2); PC[3].at(0, 1.8, 1.05 + .3 * B.hop(f, 1), f, B, 1, 1, ph=1.4); PC[4].at(1.75, 1.4, .84 + .3 * B.hop(f, 1), f, B, 1, .9, ph=2.4); K.aim(f, (lerp(-.5, .5, u), lerp(-7.8, -7.0, u) + .7 * pu, 1.55), (0, 0, 1.30), 41, .05 * s)


def tug(f, pu):
    """He takes one leg, she takes the other. The label has seen worse."""
    t, r = K.two; X = FXX; g = f - V2; s = B.sway(f, 2); C.light(f, "party", (X, -1, .8), 1.35, [((1, .7, .85), (.6, .75, 1))] * 3, pu=pu); FT.pose(f, B); T_ = (0, .4, .9, 1.4, 1.9); n = min(3, int(g // P)); w = lerp(T_[n], T_[n + 1], 1) if f >= SNAP else T_[n] + (T_[n + 1] - T_[n]) * over(g % P + 1, 5); [q.at(X + x, 2.4, .05, f, B, 1, 1.15) for q, x in zip(TG, (-1.5, 0, 1.5))]
    if f < SNAP:
        half = .36 * 1.35 * (1 + w); tr = .02 * w * sin(f * 5); d_ = 1 if n % 2 else -1; sh = .16 * d_ * exp(-(g % P) * .3); XS.at(X + sh, -1.0, .30 + tr, f, B, 0, 1.35, 0, w); XS.b.scale[2] *= 1 - .07 * w; XS.arm.at(1.2, 1.2)
        for i, (c, d) in enumerate(((t, -1), (r, 1))): me = d == d_; c.expr("wince" if me else ("laugh", "tongue")[n % 2]); c.pose(x=X + sh + d * (half + .20), y=-1.45, z=.28 if 0 else .05 * hop(g + 4 * i, 9), yaw=-d * .55, scale=1.02, squash=B.sq(f, .6), lean=d * (.20 + (.26 if me else .06) * exp(-(g % P) * .2)), hands=((-1.0, -.7, .9), (1.35, -.6, .75)) if d < 0 else ((-1.35, -.6, .75), (1.0, -.7, .9)), feet=((0, 0, .10 * me, 0), (0, 0, .10 * (not me), 0)), crown=f * .4 * d)
        dist = lerp(-7.4, -10.8, w / 1.9)
    else:                                                                # physics
        g = f - SNAP; v = over(g + 1, 4); q = exp(-g * .5); XS.at(X, -1.05, 1.02 + 1.1 * sin(pi * clamp(g / 6)), f, B, 0, .92, .5 * sin(g * 1.4) * q)
        for i, (c, d) in enumerate(((t, -1), (r, 1))): c.expr("wince" if g < 5 else "blank"); c.pose(x=X + d * lerp(1.9, .47 + .10 * q, clamp(v)), y=-1.05, z=0, yaw=-d * .15, scale=1.10, squash=1 + .28 * q * cos(g * 1.2), lean=-d * .12 * q, hands=PUSH)
        dist = lerp(-10.8, -6.9, clamp(v))
    K.aim(f, (X, dist + .6 * pu, 1.6), (X, 0, 1.45), 41, .03 * s)


def leap(g, a, b, p, q, h):
    """From here into there. None before, 1 once it is gone."""
    v = clamp((g - a) / (b - a)); return (lerp(p[0], q[0], v), lerp(p[1], q[1], v), lerp(p[2], q[2], v) + 4 * h * v * (1 - v)), v
def street(f, pu):
    """Somebody online said it would come out bigger."""
    t, r = K.two; s = B.sway(f, 2); g = f - OUT; COL = [((1, .7, .85), (.6, .8, 1)), ((1, .85, .5), (.6, .7, 1)), ((.7, .9, 1), (1, .7, .8))]; X = laundry.WX
    if f >= WIN:                                                         # it fits
        g = f - WIN; u = over(g + 1, 7); WM.pose(f, B, .9, 1); q = B.sq(f, 1); w = B.sway(f, 2); C.act(t, f, X - .62, -4.2, 0, 1, 1.42, i=0, hands=((-1.0, -.5, 1.7 + .3 * w), (1.0, -.5, 1.7 - .3 * w)), spin=0); C.act(r, f, X + 1.22, -3.9, 0, 1, 1.12, i=1, hands=((-1.3, -.5, 1.1), (.4, -1.3, .9)), e=("laugh", "tongue")); ln = .16 * w
        top = 1.42 * (B.hop(f, .7) + 1.06 * q); XS.at(X - .62 + 1.35 * sin(ln), -4.3, lerp(4.6, 0, u) + top - .10, f, B, 0, .98, ln, .20 + .06 * B.sway(f, 1)); XS.arm.at(1.0 + .4 * w, 1.0 - .4 * w); [q_.at(X + x, -1.0, 0, f, B, 1, 1.05) for q_, x in ((TG[0], -2.35), (TG[2], 2.5))]
        C.light(f, "night", (X, -4.2, .2), 1.5, COL, pu=pu); K.aim(f, (X, -4.2 - lerp(7.4, 8.8, u) + .6 * pu, 2.3), (X, -3.6, 1.75), 38, .03 * s); return
    if f < SPIN:
        door = 1 if g < 26 else 1 - ease((g - 25) / 3); sh = clamp((g - 28) / 3); WM.pose(f, B, door, .8, sh); IN = (0, .9, 1.9)
        for i, (c, d) in enumerate(((t, -1), (r, 1))):
            a = 13 + 6 * i; p, v = leap(g, a, a + 7, (d * 2.05, -3.0, 0), IN, 1.9)
            if v >= 1: C.gone(c); continue
            if v <= 0: C.act(c, f, X + p[0], p[1], .2 * hop(g - a, 4) * (g > a - 4), 1, 1.6, i=i, yaw=-d * .15); continue
            c.expr("laugh"); c.pose(x=X + p[0], y=p[1], z=p[2], scale=lerp(1.6, 1.15, v), lean=-d * 1.1 * v, pitch=.9 * v, hands=WOO, crown=f * .8)
        p, v = leap(g, 8, 14, (0, -3.6, .1), IN, 1.6); XS.at(X + p[0], p[1], p[2], f, B, 1 if v <= 0 else 0, 1.5 - .4 * v, .8 * v) if v < 1 else None; XS.o.rotation_euler[2] = 0; [q_.at(X + x, -.9, 0, f, B, 1, 1.25, 0) for q_, x in ((TG[1], -3.9), (TG[2], 3.9))]
        C.light(f, "night", (X, -2.4, 1.2), 2.4, COL, pu=pu); w = ease(g / 36); K.aim(f, (X + lerp(1.3, -.6, w), -17.8 + 1.0 * pu + 2.2 * ease((g - 24) / 10), 3.4), (X, 0, 3.55), 40, .03 * s); return
    X = laundry.DX; b = f - SPIN; fast = b >= 27; c0 = b - 27; R = laundry.Drum.R - .08; ang = 1.35 * sin(2 * pi * b / 36) if not fast else 1.35 * sin(2 * pi * 27 / 36) + 2 * pi * (c0 / 18 - .5 * (1 - exp(-c0 * .30)) / 18 / .30 * 2)
    DR.pose(f, B, ang * (.8 if not fast else 1)); L = [(t, 0.0, 2.15), (r, pi * .62, 2.0)]
    for i, (c, o, k) in enumerate(L):
        a = (1.55 * sin(2 * pi * b / 36 + i * pi) if not fast else ang + (i * pi + (0 if i == 0 else 0))); q = B.sway(f, 1, i); zz = .28 * hop(b + 4 * i, 9) if not fast else 0; rr = R - zz; c.expr(("laugh", "tongue")[(B.n(f) // 2 + i) % 2] if not fast else ("wince" if (c0 // 9 + i) % 2 else "laugh")); c.pose(x=X + rr * sin(a), y=-.9 - .5 * i * (not fast), z=-rr * cos(a), scale=k, squash=B.sq(f, .8) if not fast else .80, lean=-a + (.12 * q if not fast else 0), hands=WOO if not fast else ((-1.6, -.3, .7), (1.6, -.3, .7)), crown=f * .5 * FL[i])
    a = (1.75 * sin(2 * pi * b / 36 + pi / 2) if not fast else ang + pi / 2); k = lerp(1.75, .95, ease(b / 50)); h = R - .5 * hop(b, 9) * (not fast); XS.at(X + h * sin(a), .6, -h * cos(a), f, B, 0, k, -a); XS.arm.at(1.2 + .5 * s, 1.2 - .5 * s)
    a = (-1.9 * sin(2 * pi * b / 36 + pi / 2) if not fast else ang - pi / 2); TG[0].at(X + R * sin(a), 1.5, -R * cos(a), f, B, 0, 1.6, -a); C.light(f, "night", (X, -1.2, -.4), 2.2, COL, pu=pu); K.aim(f, (X + .3 * s, -17.6 + 1.0 * pu + 1.6 * ease(b / 50), .8), (X, 0, 1.0), 40, .03 * s + (.02 * sin(f * 2.2) if fast else 0))
if __name__ == "__main__": main(sys.modules["__main__"])
