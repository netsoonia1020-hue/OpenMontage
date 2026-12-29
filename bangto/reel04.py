"""EP04, Monday. "5분만 더 잘게요~" 180 BPM (P=5), 480 poses = 32 s. Euro disco and para para, which is what people dance when they refuse to look at reality.
One camera, no cuts. The bed goes to work so that nobody has to get up."""
import studio
from studio import *
P, END = 5, 480
SAD, WORD, BUILD, DROP, FLOCK, HALT, SNOOZE, AGAIN, RUN, WIN, LAST = 30, 51, 60, 80, 160, 240, 258, 270, 300, 435, 462
SHOTS = {0, RUN, END}
SUBS = [(0, 15, "월요일 아침 7시", 88)]
CAPTIONS = [(0, 26, "5분만 더 잘게요~!!", 118, WH), (31, WORD, "난 슬플 때...", 472, WH), (WORD, 70, "춤을 춰!!!", 104, Y), (DROP + 1, 104, "(현실 도피)", 104, Y), (HALT, SNOOZE - 1, "(5분 끝)", 104, WH), (SNOOZE + 2, AGAIN - 1, "(5분만 더)", 104, Y), (AGAIN + 1, RUN - 4, "침대 출발!!!", 104, Y), (RUN + 3, RUN + 24, "(누워서 출근)", 104, Y), (WIN + 1, LAST + 2, "오늘의 1등", 104, WH), (WIN + 8, LAST + 2, "이불", 150, Y)]
SAYS = [(110, 125, "못 나가 ㅋㅋ", "duv_f", .30), (128, 144, "연차 쓰자 ㄱㄱ", "pil1", .30), (164, 182, "우리 아직 100마리 남음", "shp1", .95), (190, 206, "알람 17개 다 씹음 ㅋㅋ", "rph", .72), (215, 231, "나 일부러 안 울림", "alm", 1.10), (276, 292, "허리 나감 ㅋㅋ", "fc_bed1", .25), (330, 350, "야 너 출근 안 함?", "hcom", 6.4), (356, 374, "침대째로 가는 중 ㅋㅋ", "bed_k-1.520.62", .25), (384, 402, "인정 ㄱㄱㄱ", "hcom", 6.4), (412, 430, "야 같이 가", "hchk", 3.8), (447, LAST, "5분만 더 ㅋㅋ", "duv_f", .55)]
dream = lambda f: DROP <= f < HALT or f >= AGAIN
sad = lambda f: SAD <= f < WORD
KIT = dict(looks=("sleep", "sleep"), arm=.40)
LOOK = dict(mood=lambda f: "sad" if sad(f) or f < SAD - 4 and f > 20 else "build" if BUILD <= f < DROP else "big" if f >= RUN else "party" if dream(f) else "cold" if HALT <= f < AGAIN else "day", haze=lambda f: .45 if sad(f) else .06,
            shake={DROP: 5, DROP + 1: 3, AGAIN: 5, AGAIN + 1: 3, RUN: 4, RUN + 1: 2, HALT: 4, HALT + 1: 2}, flash={WORD: .3, DROP: .55, DROP + 1: .25, AGAIN: .4, RUN - 1: .75, RUN: .9, RUN + 1: .45, WIN: .2, LAST + 15: .3, LAST + 16: .6, LAST + 17: .9})
# para para: sixteen beats, always the same, everybody at once
u_, d_, s_, f_, x_ = (1.1, -.3, 1.75), (1.4, -.5, .10), (1.9, -.3, .62), (.6, -1.6, .85), (-.5, -1.3, .55)
m_ = lambda p: (-p[0], p[1], p[2])
PARA = [(m_(d_), u_), (m_(u_), d_), (m_(d_), u_), (m_(u_), d_), (m_(s_), s_), (m_(x_), x_), (m_(s_), s_), (m_(u_), u_), (m_(f_), f_), (m_(d_), d_), (m_(f_), f_), (m_(d_), d_), (m_(s_), u_), (m_(u_), s_), (m_(x_), x_), (m_(u_), u_)]


def build(K):
    global R, ST, EX, B
    import bedroom; from town import Town; from street import EX
    B = K.beat; R = bedroom.Room(K.font); ST = Town(K.font); ST.gym = ST.com; sky(K.bpy.data.objects["st_sky"], [(0, (90, 190, 255)), (.45, (140, 224, 250)), (.70, (255, 232, 170)), (1, (255, 190, 130))], 24, (255, 255, 255), 9); globals().update(LOW=bedroom.LOW, TOP=bedroom.TOP)


def para(c, f, x, y, z, side=1, scale=1.0, amt=1.0, e=None, yaw=0.0):
    h = moves(f, P, PARA); st = sin(pi * f / P); lift = max(0, st), max(0, -st); c.expr(e or ("laugh", "tongue", "proud", "laugh")[(B.n(f) // 4 + (side < 0)) % 4])
    c.pose(x=x + .10 * B.sway(f, 2), y=y, z=z, yaw=yaw, scale=scale, squash=B.sq(f, 1.0), hop=B.hop(f, .7), lean=.15 * B.sway(f, 2), twist=.10 * B.sway(f, 4), hands=h, feet=((0, 0, .16 * lift[0], 0), (0, 0, .16 * lift[1], 0)), crown=f * .9 * side * (f >= DROP), crown_lift=.07 * (f >= DROP))


def flock(f, amt=1.0, e=("laugh", "tongue"), up=1.0, ox=0.0, oy=0.0, n=10):
    h = moves(f, P, PARA) if amt else None; v = aside(f)
    S = [(-1.25 - 1.6 * v, -2.0 + 1.1 * v, 0), (-.42 - 1.55 * v, -2.15 + 1.6 * v, 0), (.42 + 1.55 * v, -2.15 + 1.6 * v, 0), (1.25 + 1.6 * v, -2.0 + 1.1 * v, 0), (-1.75, 3.2, 4.15), (1.75, 3.2, 4.15), (0, 4.0, 5.2), (-1.0, 3.6, 4.4), (1.0, 3.6, 4.4), (2.4, 1.3, .5)]
    K.crowd(R.sheep[:n], f, [s[0] + ox for s in S], [s[1] + oy for s in S], [s[2] * 1.0 - (9 * (1 - up) if s[2] else 0) for s in S], amt, .95, e, h or DOWN)


aside = lambda f: max(ease((f - a) / 7) * (1 - ease((f - b) / 8)) for a, b in ((100, 146), (184, 230)))                # close-ups: the front row makes way


def lying(c, x, y, z, e, br=0.0, lean=1.42): c.expr(e); c.pose(x=x - .42, y=y, z=z + .47, lean=lean, squash=1 + br, hands=((-1.0, -.9, .5), (1.0, -.9, .6)), crown=0)


CAM = [(0, (-.98, -3.1, .62), (-.98, -1.2, .52), 44, .08), (3, (-.98, -3.1, .62), (-.98, -1.2, .52), 44, .06), (12, (.05, -4.2, .95), (.05, 0, .88), 50, 0), (24, (.10, -4.0, 1.0), (.08, 0, .94), 50, -.03), (32, (.12, -3.25, 1.02), (.10, 0, 1.00), 50, -.10), (46, (.10, -3.0, 1.02), (.08, 0, 1.00), 50, -.06), (54, (.12, -3.3, 2.55), (.08, 0, 2.62), 50, .06), (62, (.10, -3.5, 2.5), (.05, 0, 2.55), 46, 0), (79, (0, -4.6, 1.9), (0, 0, 1.75), 48, 0),
       (86, (0, -9.4, 2.1), (0, 0, 2.20), 50, 0), (100, (-1.2, -8.8, 1.9), (0, 0, 2.05), 50, -.03), (112, (-1.5, -4.0, 1.15), (-.10, 0, 1.08), 46, -.05), (124, (1.0, -4.2, 2.9), (.15, 0, 2.70), 46, .05), (138, (1.3, -4.3, 2.8), (.20, 0, 2.68), 46, .03), (156, (.2, -9.6, 2.7), (0, 0, 2.35), 48, 0),
       (170, (-.6, -5.4, .75), (-.1, -2.0, .72), 42, .04), (182, (.8, -5.2, .75), (.2, -2.0, .74), 42, -.04), (194, (1.50, -4.2, .70), (1.22, -1.4, .62), 46, -.04), (206, (1.35, -4.0, .70), (1.18, -1.4, .62), 46, 0), (218, (-1.1, -4.0, .72), (-.98, -1.3, .60), 46, .05), (228, (-.9, -4.4, .85), (-.80, -1.2, .75), 46, .02), (239, (0, -8.8, 1.9), (0, 0, 2.05), 48, 0),
       (246, (0, -8.4, 1.9), (0, 0, 2.0), 48, 0), (257, (-.55, -4.7, 1.0), (-.45, -.5, .92), 46, 0), (269, (-.50, -4.4, 1.0), (-.45, -.5, .92), 46, 0), (276, (0, -9.8, 1.2), (0, 0, 2.5), 46, 0), (299, (-.5, -9.4, .8), (0, 0, 2.7), 46, 0)]
RIDE = [(RUN, (0, -9.4, .8), (0, 0, 2.7), 44, 0), (314, (2.6, -13.8, 1.3), (-.4, 0, 4.0), 40, .03), (332, (4.4, -13.0, 1.2), (-1.1, 0, 4.7), 38, .05), (352, (2.0, -9.2, 3.2), (0, 0, 3.9), 40, -.04), (372, (-3.4, -10.0, 3.4), (0, 0, 3.6), 42, -.05), (390, (-2.2, -15.0, 1.2), (-.2, 1, 5.2), 38, 0), (412, (2.8, -15.6, 1.2), (.2, 1, 5.0), 38, .04), (432, (1.4, -10.0, 3.6), (0, 0, 4.0), 42, 0), (442, (.2, -5.6, 4.0), (0, 0, 3.95), 44, 0), (458, (0, -6.0, 4.1), (0, 0, 4.0), 44, 0), (471, (0, -1.58, 3.72), (0, -.56, 3.67), 44, .06), (END, (0, -1.53, 3.72), (0, -.56, 3.67), 44, .08)]


def pose(f):
    K.smile.set_all("party" if dream(f) else "shock" if HALT <= f < SNOOZE else "side" if SNOOZE <= f < AGAIN else "smile", B.n(f) // 4); K.tie(False)
    for o in K.neck + K.band: o.hide_render = True
    K.sweat.place([], f); t, r = K.two; a = 1.0 if dream(f) else 0.0
    if f >= RUN: return ride(f)
    u = 0 if f < DROP else snap(f - DROP + 1, 5) if f < HALT else 1 - snap(f - HALT + 1, 3) if f < AGAIN else snap(f - AGAIN + 1, 5); R.dream(f, B, u, a); R.phone.location = (1.20, -1.35, .02) if FLOCK - 5 <= f < HALT else (1.20, -1.35, .02); R.phone.scale = (1.35,) * 3; R.phone.rotation_euler = (0, .18 * B.sway(f) * a, 0); R.phone.location.z = .02 + B.hop(f, a)
    ring = 1.0 if f < 22 or BUILD + 6 <= f < DROP or HALT <= f < SNOOZE + 3 else 0.0; hit = {22: .55, 23: .75, 24: .95, SNOOZE + 3: .5, SNOOZE + 4: .75, SNOOZE + 5: .95}.get(f, 1.0); R.clock.at(-.98, -1.25, B.hop(f, a), .95, ring, f, .20 * B.sway(f) * a, hit * B.sq(f, a))
    R.bed.location = (0, 0, 0); R.bed.rotation_euler = (0, .02 * B.sway(f) * a, 0); up = 0 if f < AGAIN else 1.0 * over(f - AGAIN - 5, 8); R.stand(up, None, hop=.3 * B.hop(f, a) * (f >= AGAIN))
    for j, q in enumerate(R.pil): q.location = (1.02 if not dream(f) else 1.12, .06 + .2 * dream(f), (LOW, TOP)[j] + B.hop(f, a)); q.rotation_euler = (0, .25 * B.sway(f, 4, j) * a, 0); q.scale = (1, 1, B.sq(f, a))
    amb, sun = ((.62, .70, 1.0), .62), ((1, .86, .66), 1.1); rims, pin = ((1, .66, .40), (.5, .7, 1), .6), ((1, .92, .80), .55)
    if sad(f): amb, sun, rims, pin = ((.48, .58, 1.0), .46), ((.7, .8, 1), .35), ((.5, .6, 1), (.5, .6, 1), .3), ((1, .94, .84), .75)
    elif BUILD <= f < DROP: q = (f - BUILD) / 20; amb, sun, rims, pin = ((.72, .56, 1.0), .45), ((1, .7, .8), .4), ((1, .3, .6), (.4, .5, 1), .5 + 1.4 * q * (f % 2)), ((1, .9, .9), .5 + .6 * q)
    elif dream(f): c = [((1, .36, .62), (.40, .70, 1)), ((1, .70, .30), (.80, .40, 1)), ((.40, .95, .90), (1, .40, .70))]; q = c[(B.n(f) // 8) % 3]; amb, sun, rims, pin = ((1, .82, .92), .78), ((1, .88, .84), 1.7), (*q, 1.5 + 2 * B.pump(f)), ((1, .95, .92), .45)
    elif HALT <= f < AGAIN: amb, sun, rims, pin = ((.55, .66, 1.0), .62), ((.9, .92, 1), .9), ((.6, .7, 1), (.6, .7, 1), .3), ((1, .96, .92), .5)
    K.light(amb, sun, rims, pin, (0, 0, 1.0), 1.25)
    if f < WORD + 9:                                                     # still in bed
        br = .02 * sin(f * .5); wake = f >= WORD; e = "wince" if f < 4 else ("sorry" if f % 4 < 2 else "laugh") if f < 20 else "blank" if f < SAD else "sorry" if f < WORD else "smug"; lying(t, 0.02, -.12, LOW, e, br); g = f - 22
        if 18 <= f < 28: t.hands[0].location = [lerp(p, q, snap(f - 17, 4) if f < 25 else 1 - snap(f - 24, 4)) for p, q in zip(t.hands[0].location, (-.92, -1.12, .92))]; import retro; retro.set_tube(t.arms[0], [(-.12, -.45, LOW + .5), (-.5, -.85, LOW + .75), tuple(t.hands[0].location)])
        lying(r, .02, -.12, TOP, "blank" if f < 46 else "side" if f < WORD else "laugh", -br); R.duvet.at((-1.32, -.62, LOW + .42), -pi / 2, 0, .82, .10, f * .4); flock(0, 0, "smug", 0, 0, 40)
    elif f < DROP:
        g = f - BUILD; q = g / 20; j = .03 * (1 if f % 2 else -1) * q
        for c, z, s in ((t, LOW, 1), (r, TOP, -1)): c.expr("smug" if f % 4 < 2 or g < 8 else "laugh"); v = 1 - snap(g + 1, 8); c.pose(x=lerp(0, -.40, 1 - v) + j, y=-.12, z=z + .47 * v, lean=1.42 * v, squash=1 - .10 * q * (f % 2), hands=((-1.4, -.4, .2 + 1.3 * q), (1.4, -.4, .2 + 1.3 * q)), crown=g * g * .02 * s, crown_lift=.05 * q)
        R.duvet.at((lerp(-1.32, -.5, q), -.75 - .2 * q, LOW + .42 + .9 * q), lerp(-pi / 2, 0, snap(g, 14)), None, .82, .10 + .25 * q, f * .8); flock(0, 0, "smug", 0, 0, 40)
    elif f < HALT:
        hero = 100 <= f < 126
        for c, z, s in ((t, LOW, 1), (r, TOP, -1)): para(c, f, -.42 if c is t and hero else -.30 if c is t else -.05, -.12, z, s)
        x, y, z = (.78, -.62, LOW + 1.42) if f < 150 else (0, 1.5, 4.55); R.duvet.at((x + .12 * B.sway(f), y, z + B.hop(f, .8)), .14 * B.sway(f), None, .84 if f < 150 else 1.1, .30, f * 2 * pi / (P * 2)); flock(f, 1, up=snap(f - DROP - 2, 8), oy=0 if f >= 92 or f < 80 else -.0)
        if f < 126 and f > 96: flock(f, 1, oy=1.0, n=0)
    elif f < AGAIN:                                                      # seven o' five
        g = f - HALT; e = "blank" if f < SNOOZE - 4 else "side" if f < SNOOZE + 1 else "smug"; h = 80 + 7 * P + 3
        for c, z, s in ((t, LOW, 1), (r, TOP, -1)): c.expr(e); c.pose(x=-.30 if c is t else -.05, y=-.12, z=z, squash={0: .88, 1: 1.05}.get(g, 1.0), hands=moves(h, P, PARA), lean=.10 * s)
        if f >= SNOOZE: v = snap(f - SNOOZE, 4) if f < SNOOZE + 6 else 1 - snap(f - SNOOZE - 6, 4); import retro; p0 = tuple(t.hands[0].location); t.hands[0].location = [lerp(p, q, v) for p, q in zip(p0, (-.94, -1.15, .94))]; retro.set_tube(t.arms[0], [(-.62, -.35, LOW + .42), [lerp(p, q, v) for p, q in zip((-.75, -.4, LOW + .7), (-.85, -.85, 1.25))], tuple(t.hands[0].location)])
        R.duvet.at((.78, -.62, LOW + 1.42), 0, None, .84, .04, 0); v = ease((f - HALT - 5) / 8); K.crowd(R.sheep, 0, (-1.25 - 1.6 * v, -.42 - 1.6 * v, .42 + 1.55 * v, 1.25 + 1.6 * v, *[60] * 6), (-2.0 + 1.1 * v, -2.15 + 1.6 * v, -2.15 + 1.6 * v, -2.0 + 1.1 * v, *[0] * 6), 0, 0, .95, "blank" if f < SNOOZE else "side", moves(h, P, PARA))
    else:
        for c, z, s in ((t, LOW, 1), (r, TOP, -1)): para(c, f, -.30 if c is t else -.05, -.12, z + R.bed.location.z, s)
        R.duvet.at((.0 + .1 * B.sway(f), .9, 4.3 + R.bed.location.z), .14 * B.sway(f), None, .95, .30, f * 2 * pi / (P * 2)); flock(f, 1, up=snap(f - AGAIN, 8))
    l, g_, n, o = path(f, CAM); pu = B.pump(f) * a; K.aim(f, (l[0], l[1] + pu, l[2]), g_, n, o + .025 * B.sway(f) * a, .6)


def ride(f):
    """Monday, from the outside."""
    X = (f - RUN) * .40; by = -5.4; s = B.sway(f); hop = B.hop(f, 1.7); ph = pi * f / P; chase = -2.6 if f < 384 else lerp(-2.6, 0, (f - 384) / 10); parade(ST, f, B, X, 1.0); ST.com.o.location.x += chase; ST.hold()
    if f < 384: ST.com.o.rotation_euler = (0, .16 + .06 * s, .30)
    R.bed.location = (EX + X, by, 0); R.stand(1.15, ph, 1.05, .62, hop); R.bed.rotation_euler = (0, .05 * s, .26); bz = R.bed.location.z; t, r = K.two; win = f >= WIN
    R.wall.location = (0, 0, -40); [setattr(q, "location", (0, 0, -40)) for q in R.cloud + R.star]
    K.light(((.92, .92, 1.0), .82), ((1, .93, .78), 2.2), ((1, .7, .4), (.5, .8, 1), .8), ((1, .95, .88), .8), (EX + X, by, 2.5), 2.0)
    para(t, f, EX + X - .15, by - .12, LOW + bz, 1, yaw=.26); x = -.92 if win else -.05
    para(r, f, EX + X + x, by - .12 - .24 * win, TOP + bz, -1, .95, yaw=.26)
    if win: para(t, f, EX + X + .92, by + .10, TOP + bz, 1, .95, yaw=.26); R.duvet.at((EX + X + .06 * s, by + .15, TOP + bz + 1.42), .12 * s, None, .92, .34, f * 2 * pi / (P * 2), yaw=.1)
    else: R.duvet.at((EX + X - 1.45, by, TOP + bz + 1.25), pi / 2 + .12 * s, 0, 1.15, .26, f * 2 * pi / (P * 2))
    for j, q in enumerate(R.pil): q.location = (1.05, .10, (LOW, TOP)[j] + B.hop(f, 1.4)) if not (win and j) else (0, 0, -60); q.rotation_euler = (0, .25 * s, 0)
    R.clock.at(EX + X + .30, by - .56, TOP + bz + B.hop(f, .7), .50, 0, f, .15 * s, B.sq(f, 1), .10) if win else R.clock.at(EX + X + .95, by - .35, LOW + bz + B.hop(f, 1), .72, 0, f, .15 * s, B.sq(f, 1), .26)
    R.phone.location = (EX, 0, -40); w = [0, .5, 1, 1.5]
    for i, c in enumerate(R.sheep): x = (-2.6, -1.75, 1.9, 2.75, -3.5, 3.6, -4.4, 4.5, -5.2, 5.4)[i]; c.expr(("laugh", "tongue")[(i + B.n(f) // 4) % 2]); w_ = ph + pi * (i % 2); c.pose(x=EX + X + x, y=by - 1.0 + .5 * (i % 3), z=B.hop(f, 2.0), yaw=.5, scale=1.0, squash=B.sq(f), hands=moves(f, P, PARA), feet=[(-.18 * cos(w_ + pi * j), 0, .20 * max(0, sin(w_ + pi * j)), 0) for j in (0, 1)])
    l, g, n, o = path(f, RIDE); pu = B.pump(f) * 1.2 * (f < LAST)
    if f >= WIN: q = ease((f - WIN) / 8) * (1 if f < LAST else 1); g = (g[0] + .30 * ease((f - LAST) / 9), g[1], g[2] + (hop - .15) * ease((f - LAST) / 9)); l = (l[0] + .30 * ease((f - LAST) / 9), l[1], l[2])
    K.aim(f, (EX + X + l[0], by + l[1] + pu, l[2]), (EX + X + g[0], by + g[1], g[2]), n, o + .03 * s * (f < LAST), .5)


@scene(cuts=(20, 36, 48, 59), captions=[(1, 20, "(오늘 일요일인 줄)", 104, WH), (29, 36, "(월요일임)", 104, Y)], says=[(50, 59, "일어나야 되는 거 아님?", "duv_f", .30)], shake={28: 5, 29: 3})
def monday(g):
    """Why anybody would be sad."""
    pose(29); K.smile.set_all("smile"); t, r = K.two; R.clock.at(-.98, -1.25, 0, .95, 0, 0); br = .02 * sin(g * .45); R.page.scale = (1,) * 3 if 20 <= g < 31 else (.001,) * 3; R.page.location = (0, -.10, .30); R.page.rotation_euler = (0, 0, 0); lying(t, .02, -.12, LOW, "laugh", br); lying(r, .02, -.12, TOP, "laugh", -br); D0 = ((-1.32, -.62, LOW + .42), -pi / 2, 0, .82)
    if g < 20: R.duvet.at(*D0, .10, g * .4); t.pose(x=-.40 + .02 * sin(g * .35), y=-.12, z=LOW + .47, lean=1.42 + .05 * sin(g * .35), squash=1 + br, hands=((-1.0, -.9, .5), (1.0, -.9, .6))); K.aim(g, (.12, -3.9 + .015 * g, 1.0), (.02, 0, .96), 50, -.04)
    elif g < 36:
        h = g - 20; z = over(h - 8, 4) if h >= 8 else 0; K.aim(g, (1.62, lerp(-.55, .35, z), 3.52), (1.62, 2.1, 3.52), 40, .02 * z, .4)
        if h >= 6: q = (h - 6); R.page.rotation_euler = (min(1.9, .55 * q), .12 * q, 0); R.page.location = (.05 * q, -.10 - .10 * q, .30 - .045 * q * q)
        K.smile.set_all("smile" if h < 8 else "laugh")
    elif g < 48: h = g - 36; lying(t, .02, -.12, LOW, "laugh" if h < 3 else "blank"); R.duvet.at(*D0, 0, 0); K.aim(36, (.12, -3.5, 1.02), (.08, 0, 1.0), 50, -.05, 0)
    elif g < 59: lying(t, .02, -.12, LOW, "blank"); lying(r, .02, -.12, TOP, "side"); K.smile.set_all("side"); R.duvet.at((.62, -.62, LOW + 1.45), .10, None, .84, .02, 0); K.aim(48, (0, -8.0 + .02 * (g - 48), 1.85), (0, 0, 1.85), 48, 0, 0)
    else: h = g - 59; lying(t, .02, -.12, LOW, "blank", .012 * sin(h * 1.3) * (h > 9)); tears(t, h); R.duvet.at(*D0, 0, 0); K.aim(59, (.10, -3.1 + .02 * h, 1.02), (.08, 0, 1.00), 50, -.06, 0)
    c = "cold" if 36 <= g < 59 else "sad"; amb, sun = (((.70, .72, 1), .66), ((1, .9, .8), .9)) if g < 36 else (((.52, .60, 1.0), .52), ((.8, .86, 1), .5)); K.light(amb, sun, ((1, .7, .5), (.5, .7, 1), .4), ((1, .94, .84), .6 if g < 48 else .75), (0, 0, 1.0), 1.25)


@scene(smooth=True, says=[(1, 9, "한 번만 더 ㅋㅋ", "tori", 1.0)])
def hover(g): pose(263); K.two[0].expr("side" if g < 4 else "smug")


INS = [(SAD, 0, 76, monday, lambda g: "day" if g < 36 else "cold" if g < 59 else "sad"), (264, 0, 9, hover, lambda g: "cold")]


if __name__ == "__main__": main(sys.modules["__main__"])
