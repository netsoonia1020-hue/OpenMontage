"""EP05, the dentist. "아프면 손 드세요~" 129 BPM (P=7), 448 poses = 29.9 s. Drill techno. Raising your hand is the dance, and it has never made anybody stop.
Halfway through the camera goes in at the mouth: a party of teeth, hosted by the bad one."""
import studio
from studio import *
P, END = 7, 448
DRL, SAD, WORD, BUILD, DROP, TWO, ELLA, WAIT, IN, MOUTH, KEYS, CAV, WAVE, HALT, HIDE, PLUCK, AGAIN, FAKE, MORE, OUT, WALK, WIN = 16, 30, 51, 63, 84, 112, 126, 140, 168, 182, 210, 224, 238, 266, 280, 287, 294, 322, 329, 336, 350, 420
SHOTS = {0, DRL, SAD, WORD, BUILD, DROP, TWO, ELLA, WAIT, IN, MOUTH, KEYS, CAV, WAVE, HALT, HIDE, PLUCK, AGAIN, FAKE, OUT, WALK, WIN, END}
SUBS = [(0, 15, "치과 의자에 누웠다", 88)]
CAPTIONS = [(0, 22, "아프면 손 드세요~!", 118, WH), (31, WORD, "난 슬플 때...", 472, WH), (WORD, BUILD, "춤을 춰!!!", 104, Y), (BUILD + 1, DROP, "(손 올림)", 104, WH), (DROP + 1, 105, "(아무도 안 멈춤)", 104, Y), (IN + 1, MOUTH, "(아~ 하세요)", 104, WH), (HALT + 1, HIDE, "(걸림)", 104, WH), (HIDE, PLUCK, "(하얀 척)", 104, WH), (AGAIN + 1, 316, "(뽑힘)", 104, Y), (FAKE, MORE, "(치료 끝)", 104, WH), (MORE, OUT, "(옆에 3개 더 있음)", 104, Y), (WALK + 1, WALK + 22, "(치과도 땡땡이)", 104, Y), (WIN + 1, END, "오늘의 1등", 104, WH), (WIN + 9, END, "충치", 150, Y)]
SAYS = [(18, 30, "금방 끝남 ㅋㅋ", "drl", .10), (66, 83, "네~ 거의 다 됨 (구라)", "drl", .45), (106, 112, "어??", "chr", .3), (115, 126, "아프다고 ㅋㅋㅋㅋ", "tori", 1.35), (143, 164, "우리 언제 들어감", "sof", 1.5), (188, 206, "어서오고 ㅋㅋ", "cav", 1.25), (211, 223, "양치 안 해줘서 땡큐", "tth4", .95), (226, 238, "설탕 더 줘", "cav", 1.15), (242, 262, "나 목젖임 ㅋㅋ", "uvu", -1.2), (300, 318, "오늘 휴진 ㄱㄱ", "doc", 1.55), (366, 384, "신경치료 개비쌈 ㅋㅋ", "htth", 6.6), (394, 412, "보험 됨?", "hchk", 3.8), (434, END, "양치하지 마 ㅋㅋ", "cav", 2.0)]
party = lambda f: DROP <= f < HALT or AGAIN <= f < FAKE or f >= OUT
KIT = dict(looks=("suit", "gingham"), arm=.40)
LOOK = dict(mood=lambda f: "sad" if SAD <= f < WORD else "build" if BUILD <= f < DROP else "cold" if HALT <= f < AGAIN or FAKE <= f < OUT or DRL <= f < SAD else "big" if f >= OUT or AGAIN <= f < AGAIN + 14 else "party" if party(f) else "day", haze=lambda f: .40 if SAD <= f < WORD else .05,
            shake={DROP: 5, DROP + 1: 3, AGAIN: 6, AGAIN + 1: 3, HALT: 4, OUT: 5, OUT + 1: 3, WALK: 3}, flash={WORD: .3, DROP: .55, DROP + 1: .2, MOUTH - 1: .5, MOUTH: .6, MOUTH + 1: .25, AGAIN: .6, AGAIN + 1: .2, OUT: .5, WALK: .3, WIN: .3})
u_, d_, s_, f_ = (.85, -.3, 1.9), (1.4, -.5, .05), (1.8, -.4, .9), (.7, -1.6, .9); m_ = lambda p: (-p[0], p[1], p[2])
HAND = [(m_(d_), u_), (m_(d_), s_), (m_(d_), u_), (m_(d_), s_), (m_(u_), d_), (m_(s_), d_), (m_(u_), d_), (m_(s_), d_), (m_(u_), u_), (m_(f_), f_), (m_(u_), u_), (m_(f_), f_), (m_(u_), d_), (m_(d_), u_), (m_(u_), u_), (m_(u_), u_)]


def build(K):
    global C, M, B, doc, nur, T, cav, pat, ST, EX, tth, MX
    import dental, town, street, office, foods; from street import EX, House, sign
    from metro import mk
    B = K.beat; MX = dental.MX; C = dental.Clinic(K.font); M = dental.Mouth(K.font); doc, nur = dental.doctor(), dental.nurse(); T = [dental.Tooth(i) for i in range(16)]; cav = dental.Tooth(0, True)
    pat = [foods.Food("yam", "yam"), K.retro.Toy("onion2", "onion2"), K.retro.Toy("leek", "leek"), K.retro.Toy("egg", "egg")]; ST = town.Town(K.font); ST.gym = ST.com
    for c in (doc, nur, *T, cav, *pat): c.ARM = .36
    sky(K.bpy.data.objects["st_sky"], [(0, (60, 60, 190)), (.40, (130, 90, 230)), (.68, (255, 130, 200)), (1, (255, 206, 160))], 20, (255, 190, 230), 15)
    h = tth = House("htth", 4.2, 5.4, (255, 250, 246), lit=(150, 226, 255), rows=5, cols=4, face=(0, .66, .56), limb=(120, 232, 214)); w = dental.cloth("tcusp", (255, 252, 248)); [dental.ball(f"htth_c{i}", (1.05, .75, .62), w, h.o, (x, y, 5.42), 24, 14) for i, (x, y) in enumerate(((-1.05, -.5), (1.05, -.5), (-1.05, .5), (1.05, .5)))]
    sign("ht1", "안아파 치과", .62, (0, -1.26, 1.75), (255, 110, 130), (255, 255, 255), K.font, h.o); sign("ht2", "(거짓말)", .42, (0, -1.26, 1.12), (255, 226, 90), (200, 36, 50), K.font, h.o); h.pose(0, 0)
    C.dance(0, B, 0); C.drill.rotation_mode = "XYZ"


def away(L): [c.pose(x=90 + 2 * i, y=0, z=-20) for i, c in enumerate(L)]


def hero(c, f, x, y, z, side=1, e=("laugh", "tongue"), scale=1.0, amt=1.0, yaw=0.0, pitch=0.0):
    h = moves(f, P, HAND, 3); c.expr(e if isinstance(e, str) else e[(B.n(f) // 2 + (side < 0)) % len(e)]); s = B.sway(f, 4)
    c.pose(x=x + .10 * s, y=y, z=z, yaw=yaw, pitch=pitch, scale=scale, squash=B.sq(f, 1.05 * amt), hop=B.hop(f, .8 * amt), lean=.20 * s * amt, twist=.12 * s * amt, hands=h, feet=((0, 0, .12 * max(0, s), 0), (0, 0, .12 * max(0, -s), 0)), crown=f * .8 * side * (party(f)) if c in K.two else 0, crown_lift=.07 * (c in K.two and party(f)))


def gums(f, amt=1.0, e=("laugh", "tongue"), hold=None):
    """The whole choir. Lower row jumps up, upper row jumps down."""
    b = f if hold is None else hold; h = moves(b, P, HAND, 3); s = B.sway(b, 4)
    for i, c in enumerate(T):
        low = i < 9; x, y, z, a = (M.P if low else M.U)[i if low else i - 9]; run = max(0, sin(pi * ((f - KEYS) / 3.5 - i * .25))) if KEYS <= f < CAV else 0; j = B.hop(b, 1.1 * amt) if KEYS > f or f >= CAV else .30 * run * low; c.expr(e if isinstance(e, str) else e[(B.n(b) // 4 + i) % 2])
        c.pose(x=MX + x, y=y, z=z + j if low else z - j, yaw=-a * .75, scale=1.18 if low else 1.05, squash=B.sq(b, amt), lean=(.18 * s * amt if low else pi - .18 * s * amt), hands=h if low else h, pitch=0)


def pose(f):
    t, r = K.two; p = party(f); a = 1.0 if p else 0.0; s = B.sway(f); pu = B.pump(f) * a; K.smile.set_all("party" if p else "shock" if HALT <= f < AGAIN else "side" if FAKE <= f < OUT else "smile", B.n(f) // 4); K.tie(f >= DROP); K.sweat.place([], f)
    K.bpy.data.objects['chr_b'].hide_render = False; away([t, r, doc, nur, cav, *T, *pat]); C.dance(f, B, a, lift=.38 * (.5 - .5 * cos(2 * pi * f / (P * 4))) * a)
    if f >= OUT: return out(f)
    c1 = [((1, .40, .62), (.35, .95, 1)), ((1, .80, .30), (.45, .55, 1)), ((.5, 1, .7), (1, .45, .85))][(B.n(f) // 4) % 3]
    amb, sun, rims, pin = ((.86, .98, 1.0), .78), ((1, .97, .92), 1.35), ((1, .8, .7), (.7, 1, 1), .5), ((1, .97, .90), .5)
    if SAD <= f < WORD: amb, sun, rims, pin = ((.50, .68, 1.0), .46), ((.8, .9, 1), .4), ((.5, .7, 1), (.5, .7, 1), .3), ((1, .97, .88), .9)
    elif BUILD <= f < DROP: q = (f - BUILD) / 21; amb, sun, rims, pin = ((.60, .76, 1.0), .46), ((1, .9, .9), .5), (*c1, .5 + 1.6 * q * (f % 3 == 0)), ((1, .95, .9), .6 + .5 * q)
    elif p: amb, sun, rims, pin = ((.95, .92, 1), .66), ((1, .95, .92), 1.25), (*c1, 1.5 + 2.4 * pu), ((1, .97, .92), .5)
    elif HALT <= f < AGAIN or FAKE <= f < OUT: amb, sun, rims, pin = ((.64, .74, 1.0), .60), ((.9, .95, 1), .8), ((.6, .8, 1), (.6, .8, 1), .3), ((1, .98, .94), .7)
    K.light(amb, sun, rims, pin, (0, 0, .7), 1.15); Z = C.seat + .12
    if f < DRL:                                                          # what you see from the chair
        u = over(f + 1, 6); n = .10 * abs(sin(f * .5)); doc.expr("laugh" if f % 6 < 3 else "smug"); doc.pose(x=-.42, y=1.15, z=.0, scale=1.25, lean=.16 - .05 * u, pitch=.10, squash=1 - n * .4, hands=((-1.4, -.4, .2), (1.2, -.6, 1.6))); nur.expr("smug"); nur.pose(x=.62, y=1.25, z=0, scale=1.12, lean=-.16, pitch=.10, squash=1 + .02 * sin(f * .7), hands=DOWN)
        C.chair.location = (0, 0, -20); C.piston.location = (0, 0, -20); K.bpy.data.objects['chr_b'].hide_render = True; C.lamp.location = (0, 2.0, 3.55); K.aim(f, (0, -2.9 + .5 * u, .30), (0, 1.15, .86), 40, .10 * (1 - u), .6)
    elif f < SAD:
        g = f - DRL; u = ease(g / 13); C.lamp.location = (0, .5, 5.0); t.expr("blank" if g < 7 else "side" if g < 10 else "sorry"); t.pose(x=0, y=.0, z=Z, squash=1 - .05 * u, pitch=-.05, hands=DOWN); C.drill.location = (.86 - .16 * u, -.95, Z + 1.18 - .30 * u + .02 * (f % 2)); C.drill.rotation_euler = (.25, .55, 0); C.drill.scale = (1.15,) * 3; doc.expr("smug"); doc.pose(x=1.35, y=-.35, z=.25, scale=1.05, lean=-.2, hands=((-1.6, -.8, 1.3), (1.4, -.4, .2))); K.aim(f, (.10, -3.7 + .5 * u, Z + .75), (.10, 0, Z + .55), 46, -.05)
    elif f < WORD:
        g = f - SAD; C.lamp.location = (0, .5, 5.0); t.expr(("sorry", "blank")[(f // 3) % 2] if g > 5 else "sorry"); t.pose(x=0, y=0, z=Z, squash=.92 + .015 * sin(f), hands=DOWN); C.drill.location = (.62, -.72, Z + .78 + .015 * (f % 2)); C.drill.rotation_euler = (.2, .7, 0); K.aim(f, (-.45 + g * .02, -2.9 + .02 * g, Z + .42), (.02, 0, Z + .46), 50, -.07 + .003 * g)
    elif f < BUILD:
        g = f - WORD; r.expr("laugh" if f % 4 < 3 else "smug"); r.pose(x=0, y=-.6, z=0, squash={0: .84, 1: 1.12, 2: 1.05}.get(g, 1.0), hands=((-1.4, -.4, .1), (.8, -.3, 1.9)) if g > 1 else DOWN, lean=.06 * sin(g)); nur.expr("side"); nur.pose(x=-1.15, y=1.1, z=0, hands=DOWN); C.chair.location.x = C.piston.location.x = 9; K.aim(f, (.25, lerp(-3.9, -2.95, over(g, 4)), .62), (0, -.6, .62), 46, .07)
    elif f < DROP:
        g = f - BUILD; q = g / 21; u = over(g - 2, 6); t.expr("blank" if g < 8 else ("wince", "blank")[(f // 2) % 2]); t.pose(x=.02 * (1 if f % 2 else -1) * q, y=0, z=Z, squash=1 - .08 * q, hands=((-1.4, -.4, .1), (lerp(1.4, .8, u), -.35, lerp(.1, 1.95, u))), crown=g * g * .02)
        C.drill.location = (lerp(-.95, -.55, q), -.80, Z + 1.0 - .25 * q + .03 * (f % 2)); C.drill.rotation_euler = (.2, -.6, 0); C.drill.scale = (1.2,) * 3; doc.expr("laugh"); doc.pose(x=-1.42, y=-.45, z=.35, scale=1.1, lean=.20, squash=1 - .03 * (f % 2), hands=((-1.4, -.4, .2), (1.7, -.7, 1.1))); K.aim(f, (0, lerp(-5.9, -3.5, q), Z + .85), (-.10 * (1 - q), 0, Z + .62), 46, .05 * (1 if f % 2 else -1) * q)
    elif f < MOUTH:
        g = f - DROP
        if f < TWO:                                                      # everybody has something to say
            u = over(g + 1, 7); hero(t, f, 0, .05, Z, 1); hero(r, f, .02, -1.55, 0, -1, scale=.0 + 1.0); r.root.location.x += 0; hero(doc, f, -1.12, -.65, 0, 1, scale=1.05); hero(nur, f, 1.12, -.65, 0, -1, scale=1.0); K.crowd(pat[:4], f, (-2.1, 2.1, -.95, .95), (.5, .5, 1.6, 1.6), (0, 0, .75, .75), 1, 1.0, hands=moves(f, P, HAND, 3))
            r.pose(x=60, z=-20); r_ = 0; hero(r, f, 0, -1.75, 0, -1, scale=.92); K.aim(f, (.2 * s, lerp(-4.6, -9.2, u) + pu, lerp(1.9, 2.0, u)), (0, 0, lerp(1.9, 1.62, u)), lerp(40, 46, u), .03 * s)
        elif f < ELLA: hero(t, f, 0, -.05, Z, 1, ("laugh", "wince"), 1.05); K.crowd([doc, nur], f, (-1.6, 1.6), .9, .6, 1, 1.1, hands=moves(f, P, HAND, 3)); u = over(f - TWO + 1, 6); K.aim(f, (-.5 + .06 * (f - TWO), lerp(-4.4, -3.3, u) + pu, Z + .55), (0, 0, Z + .58), 45, .05 * s)
        elif f < WAIT: hero(r, f, 0, -.9, 0, -1, ("laugh", "smug"), 1.08); C.brush.location = (-1.0, .1, B.hop(f, 1)); C.paste.location = (1.0, .1, B.hop(f, 1)); C.chair.location.x = C.piston.location.x = 9; u = over(f - ELLA + 1, 6); K.aim(f, (.5 - .05 * (f - ELLA), lerp(-5.2, -4.1, u) + pu, .72), (0, -.6, .82), 45, -.05 * s)
        elif f < IN:                                                     # the waiting room
            g = f - WAIT; C.chair.location.x = C.piston.location.x = 9; C.sofa.location = (0, .3, B.hop(f, .5)); C.sofa.rotation_euler = (0, .03 * s, 0); C.brush.location.x, C.paste.location.x = -2.4, 2.4; h = moves(f, P, HAND, 3)
            for i, c in enumerate(pat): v = over(g - i * P * .5, 4); c.expr("laugh" if g > i * 4 else "blank"); c.pose(x=(-1.2, -.4, .4, 1.2)[i], y=.15, z=.50 + B.hop(f, 1.1), scale=.98, squash=B.sq(f), lean=.16 * s, hands=h if g > i * 4 else DOWN)
            K.crowd(T[:5], f, [(i - 2) * .72 for i in range(5)], -1.35, 0, 1, .85, hands=h); K.aim(f, (lerp(-.5, .5, g / 27), -7.2 + pu, 1.0), (0, .1, 1.25), 46, .04 * s)
        else:                                                            # aah
            g = f - IN; u = ease(g / 13) ** 1.6; t.expr("laugh"); t.pose(x=0, y=0, z=Z, squash=1 + .06 * u, scale=1 + .15 * u, hands=((-1.5, -.3, 1.2), (1.5, -.3, 1.2)), pitch=-.12 * u); K.aim(f, (0, lerp(-3.4, -.92, u), Z + lerp(.50, .34, u)), (0, 0, Z + lerp(.50, .34, u)), lerp(46, 40, u), .30 * u, .3)
    elif f < AGAIN:                                                      # inside
        g = f - MOUTH; X = MX; hold = None if f < HALT else HALT - 3; M.dance(f if f < HALT else HALT, B, a); gums(f, a if f < HALT else .3, "blank" if f >= HALT else ("laugh", "tongue"), hold)
        c2 = [((1, .85, .4), (.35, .9, 1)), ((.5, 1, .8), (1, .5, .9))][(B.n(f) // 4) % 2]; K.light(((1, .80, .92), .78 if f < HALT else .55), ((1, .95, .95), .55 if f < HALT else .3), (*c2, (1.5 + 2.4 * pu) if f < HALT else .3), ((1, .97, .94), .75 if f < HALT else 1.0), (X, -.3, .9), 1.35)
        if f < KEYS:
            u = over(g + 1, 8); hero(cav, f, X, -.7, .52, 1, "smug", 1.15)
            for j, c in enumerate(K.two): hero(c, f, X + (-1.02, 1.02)[j], -1.3, .16, FL[j], scale=.74)
            K.aim(f, (X + .3 * s, lerp(-3.4, -8.2, u) + pu, lerp(1.2, 1.9, u)), (X, 0, lerp(1.2, 2.10, u)), lerp(38, 42, u), .10 * (1 - u) + .03 * s)
        elif f < CAV: g = f - KEYS; K.aim(f, (X + lerp(-1.2, 1.2, g / 13), -2.6, 1.15), (X + lerp(-.7, .7, g / 13), 2.6, .95), 40, .04 * s)          # a keyboard with opinions
        elif f < WAVE: g = f - CAV; hero(cav, f, X, -1.2, .50, 1, "smug", 1.2); u = over(g + 1, 6); K.aim(f, (X + .5 - .06 * g, lerp(-5.4, -4.4, u) + pu, 1.0), (X, -1.0, 1.02), 46, .08 * s)
        elif f < HALT:
            g = f - WAVE
            for i, c in enumerate((t, cav, r)): zz = .52 + .34 * sin(2 * pi * f / (P * 2) - i * .8); hero(c, f, X + (-1.0, 0, 1.0)[i], -1.0 + .3 * (i == 1), zz, 1 if i < 2 else -1, scale=.95 if i != 1 else 1.05)
            K.aim(f, (X + 2.0 * sin(lerp(-.5, .5, g / 27)), -6.6 + pu, lerp(2.6, 1.3, g / 27)), (X, .3, 1.95), 40, .06 * s)
        elif f < HIDE: g = f - HALT; u = over(g - 1, 5); C.tongs.location = (X, -.9, lerp(6.5, 3.1, u)); C.tongs.scale = (1.3,) * 3; [setattr(q, "rotation_euler", (0, .22 * (1 if i else -1) * -1, 0)) for i, q in enumerate(C.jaw)]; cav.expr("blank"); cav.pose(x=X, y=-.9, z=.5, scale=1.1, hands=((-1.4, -.4, 1.5), (1.4, -.4, .1)), lean=.1); K.aim(f, (X, -7.0, 1.6), (X, 0, 2.0), 42, 0, .3)
        elif f < PLUCK: cav.expr("side"); cav.pose(x=X + .02, y=2.45, z=.30, scale=1.12, squash=.92, hands=DOWN); T[4].pose(x=60, z=-20); C.tongs.location = (X, .9, 2.9); C.tongs.scale = (1.1,) * 3; K.aim(f, (X, -2.2, 1.3), (X, 2.4, 1.05), 44, 0, .3)
        else: g = f - PLUCK; T[4].pose(x=60, z=-20); q = g / 6; cav.expr("blank" if g < 3 else "wince"); cav.pose(x=X, y=2.2 - .5 * q, z=.30, scale=1.12, squash=1 + .30 * q, hands=UP); C.tongs.location = (X, 1.55, 1.95 + .25 * q); C.tongs.scale = (1.1,) * 3; [setattr(o, "rotation_euler", (0, 0, 0)) for o in C.jaw]; K.aim(f, (X, lerp(-1.8, -.6, q), 1.3), (X, 2.4, 1.05), 44, .05 * (1 if f % 2 else -1), .3)
    elif f < FAKE:                                                       # out it comes, and it is the size of a sofa
        g = f - AGAIN; u = over(g + 1, 7); v = min(1, g / 5); hero(cav, f, 0, .05, Z + 2.2 * v * (1 - v), 1, "smug", 1.75); hero(t, f, -.78, -1.6, 0, 1, scale=.95); hero(r, f, .78, -1.6, 0, -1, scale=.95); hero(doc, f, -1.5, -.4, 0, 1, ("laugh", "wince"), 1.1); hero(nur, f, 1.5, -.4, 0, -1, scale=1.0); K.crowd(T[:4] + pat[:2], f, (-2.0, 2.0, -1.2, 1.2, -.6, .6), (.7, .7, 1.7, 1.7, 1.9, 1.9), (0, 0, .8, .8, 1.3, 1.3), 1, .95, hands=moves(f, P, HAND, 3))
        C.brush.location.x, C.paste.location.x = -2.3, 2.3; K.aim(f, (.25 * s, lerp(-4.2, -9.0, u) + pu, lerp(1.4, 1.7, u)), (0, 0, lerp(1.9, 1.62, u)), lerp(40, 46, u), .04 * s)
    else:
        g = f - FAKE; t.expr("smug" if f < MORE else "blank" if f < MORE + 3 else "sorry"); t.pose(x=0, y=0, z=Z, squash=1.0 if f < MORE else .92, hands=DOWN); doc.expr("smug" if f < MORE else "laugh"); doc.pose(x=1.15, y=-.45, z=.2, scale=1.05, lean=-.14, hands=((-1.5, -.6, .3 if f < MORE else 1.4), (1.4, -.4, .2))); r.expr("side"); r.pose(x=-1.15, y=-.5, z=0, hands=DOWN)
        C.drill.location = (.55, -.75, Z + .95) if f >= MORE else (0, 0, -30); C.drill.rotation_euler = (.2, .6, 0); K.aim(f, (0, lerp(-6.2, -5.0, g / 14), Z + .6), (0, 0, Z + .48), 46, 0, .3)


NEAR = [(-1.55, -5.2, 1.35), (1.55, -5.2, 1.35), (-2.9, -4.4, 1.25), (2.9, -4.4, 1.2), (-3.9, -3.2, 1.1), (3.9, -3.2, 1.1), (-4.9, -2.6, 1.1), (4.9, -2.6, 1.1)]


def out(f):
    """The practice raises its hand and leaves."""
    g = f - OUT; s = B.sway(f); pu = B.pump(f); X = max(0, f - WALK) * .30; win = f >= WIN; tw = snap(f - 392, 10) if 392 <= f < 402 else 0; K.light(((1, .84, .98), .74), ((1, .84, .80), 1.8), ((1, .5, .7), (.5, .7, 1), .6), ((1, .94, .90), .8), (EX + X, -4.5, 1.6), 2.2)
    parade(ST, f, B, X, 0, .8, tw, tth); ST.com.pose(X - 60, 40); ST.hold(); st = over(g, 7) if f < WALK else 1; h = moves(f, P, HAND, 3); up = [clamp((p[2] - .1) / 1.7) for p in h]
    ph = pi * f / P; tth.pose(X, 0, max(.05, st), B.hop(f, 3.0) + .9 * sin(pi * tw), B.sq(f, .8), .13 * s, (.30 + .10 * s) * (f >= WALK) + 2 * pi * tw, up, 0, 2.15, None, (ph, 1, 0, P * .8 / pi * 1.4, 1.2) if f >= WALK and not tw else None)
    for i, c in enumerate([*K.two, doc, nur, *pat]):
        x, y, z = NEAR[i]; hero(c, f, EX + X + x, y, 0, FL[i % 2], scale=z, yaw=.25 * (f >= WALK))
        if f >= WALK: w = ph + pi * (i % 2); c.pose(x=EX + X + x, y=y, z=B.hop(f, 2.2), yaw=.40, scale=z, squash=B.sq(f), lean=.18 * s, hands=h, crown=f * .8 * FL[i % 2] if i < 2 else 0, crown_lift=.06 * (i < 2), feet=[(-.18 * cos(w + pi * j), 0, .24 * max(0, sin(w + pi * j)), 0) for j in (0, 1)])
    from mathutils import Matrix, Vector
    o = tth.o; v = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale) @ Vector((0, 0, 5.95)); hero(cav, f, v.x, v.y - .3, v.z + B.hop(f, 1), 1, "smug", 2.1)
    if win:
        for j, c in enumerate(K.two): hero(c, f, v.x + (-1.5, 1.5)[j], v.y - .35, v.z - .12, FL[j], scale=1.35)
    K.crowd(T, f, [EX + X + (i - 7.5) * .95 for i in range(16)], -7.0 + 0, B.hop(f, 1.5), 1, .95, hands=h, yaw=.3)
    if f < WALK: K.aim(f, (EX, lerp(-9, -15.5, over(g, 7)) + pu, 1.5), (EX, 0, lerp(3.0, 5.4, over(g, 7))), 36, .05 * s)
    elif not win: u = ease((f - WALK) / 70); w = lerp(-.32, .34, u); K.aim(f, (EX + X + 17 * sin(w), 1.0 - 17 * cos(w) + pu, 1.2 + 1.2 * sin(pi * u)), (EX + X, 0, 5.2), 34, .05 * s)
    else: u = over(f - WIN + 1, 8); K.aim(f, (v.x, lerp(-8.4, -9.8, u) + pu, 9.4), (v.x, 0, 9.75), 40, .04 * s)


@scene(cuts=(18, 36, 47, 59), captions=[(4, 18, "(바로 손 들었음)", 104, WH), (24, 36, "(봄)", 104, WH), (37, 47, "(안 멈춤)", 104, Y)], says=[(26, 36, "어 봤어 ㅋㅋ", "doc", 1.35)], shake={37: 3, 39: 3, 41: 3})
def hand(g):
    """You were told what to do. You did it. It was seen."""
    pose(DRL + 13); t, r = K.two; Z = C.seat + .12; K.smile.set_all("smile" if g < 47 else "side"); K.sweat.place([], g); u = over(g - 3, 6) if g > 3 else 0; wave = .16 * sin(g * 1.1) * (g < 36); raised = ((-1.4, -.4, .1), (lerp(1.4, .85, u) + wave, -.35, lerp(.1, 1.95, u)))
    K.light(((.80, .94, 1), .68) if g < 47 else ((.54, .70, 1.0), .52), ((1, .97, .92), 1.1 if g < 47 else .55), ((1, .8, .7), (.7, 1, 1), .4), ((1, .97, .90), .6 if g < 59 else .85), (0, 0, .7), 1.15)
    C.drill.location = (-.80, -.80, Z + 1.05 + .015 * (g % 2)); C.drill.rotation_euler = (.2, -.6, 0); doc.pose(x=-1.45, y=-.45, z=.35, scale=1.1, lean=.12, hands=((-1.4, -.4, .2), (1.7, -.7, 1.1))); r.expr("side"); nur.expr("side")
    if g < 18: t.expr("wince" if g < 4 else "laugh"); t.pose(x=0, y=0, z=Z, squash=1 + .10 * exp(-.4 * max(0, g - 4)) * (g > 3), hands=raised, lean=.05 * sin(g * .8)); K.aim(0, (.35, -4.6 + .02 * g, Z + .95), (.05, 0, Z + .72), 46, .04, 0)
    elif g < 36: h = g - 18; t.expr("laugh"); t.pose(x=0, y=0, z=Z, hands=raised); doc.expr("smug" if h < 4 else "side" if h < 8 else "laugh"); doc.pose(x=-1.45, y=-.45, z=.35, scale=1.1, lean=.12 + .10 * over(h - 4, 5) * (h > 4), yaw=.25 * ease((h - 3) / 4), squash=1 + .05 * sin(h * .9) * (h > 8), hands=((-1.4, -.4, .2), (1.7, -.7, 1.1))); K.aim(0, (-1.0, -4.3 + .02 * h, 1.45), (-1.18, -.4, 1.22), 46, -.04, 0)
    elif g < 47: h = g - 36; q = ease(h / 9); t.expr("laugh" if h < 4 else "blank"); t.pose(x=0, y=0, z=Z, squash=1 - .05 * q, hands=((-1.4, -.4, .1), (.85, -.35, 1.95))); C.drill.location = (lerp(-.95, -.50, q), -.85, Z + lerp(1.15, .82, q) + .04 * (h % 2)); C.drill.scale = (1.35,) * 3; doc.expr("laugh"); K.aim(0, (.10, -3.5, Z + .80), (-.05, 0, Z + .66), 46, .03 * (1 if h % 2 else -1), 0)
    elif g < 59: h = g - 47; t.expr("blank"); t.pose(x=0, y=0, z=Z, hands=((-1.4, -.4, .1), (.85, -.35, 1.95))); doc.expr("side"); nur.pose(x=1.35, y=.25, z=0, scale=1.0, yaw=-.2, hands=DOWN); r.pose(x=1.1, y=-1.3, z=0, yaw=-.35, hands=DOWN); K.crowd(pat[:2], 0, (-2.0, 2.05), (.6, .9), 0, 0, .95, "side", hands=DOWN); K.aim(0, (0, -8.0 + .02 * h, 1.7), (0, 0, 1.55), 46, 0, 0)
    else: h = g - 59; q = ease((h - 5) / 6); tears(t, h); t.pose(x=0, y=0, z=Z, squash=1 - .06 * q, hands=((-1.4, -.4, .1), (lerp(.85, 1.35, q), -.35, lerp(1.95, .1, q)))); C.drill.location = (-.75, -.70, Z + .95 + .01 * (h % 2)); K.aim(0, (.35, -3.3 + .02 * h, Z + .62), (.04, 0, Z + .56), 48, .05, 0)


INS = [(SAD, 0, 76, hand, lambda g: "day" if g < 47 else "cold" if g < 59 else "sad")]


if __name__ == "__main__": main(sys.modules["__main__"])
