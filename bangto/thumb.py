"""thumb.py RAW.png PIXELFONT LOOK(a|b|c) [EPISODE]  render the cover picture
thumb.py text RAW.png OUT.png CAPFONT NUMBER TITLE   put the title on it

The series cover, same every episode: the two of them far too close to the lens with nothing on their minds, everything behind them losing it.
The profile grid crops to the middle 3:4 (y 240-1680), so title and eyes stay inside that."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if sys.argv[1] == "text":
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import retro
    raw, out, font, no, title = sys.argv[2:7]
    im = retro.finish(Image.open(raw), .10, 1, 64).convert("RGB"); im = im.resize((1080, 1920), Image.NEAREST)
    z = 250
    while ImageFont.truetype(font, z).getlength(title) > 900: z -= 4
    lay = Image.new("RGBA", (1300, 520)); d = ImageDraw.Draw(lay); ft = ImageFont.truetype(font, z); a = dict(anchor="mm", font=ft)
    d.text((650, 290), title, fill=(26, 14, 16), stroke_width=30, stroke_fill=(26, 14, 16), **a); d.text((650, 290), title, fill=(255, 226, 60), stroke_width=13, stroke_fill=(255, 255, 255), **a); d.text((650, 290), title, fill=(236, 48, 44), **a)
    fs = ImageFont.truetype(font, 62); t = f"{no}화"; w = fs.getlength(t) + 60; x = 650 - ft.getlength(title) / 2 - 6; y = 290 - z * .5 - 92
    d.rounded_rectangle((x - 9, y - 9, x + w + 9, y + 93), 50, fill=(26, 14, 16)); d.rounded_rectangle((x, y, x + w, y + 84), 42, fill=(84, 200, 90)); d.text((x + w / 2, y + 44), t, font=fs, fill=(255, 255, 255), anchor="mm")
    lay = lay.rotate(4, Image.BICUBIC); im.paste(lay, (540 - 650, 440 - 290), lay); im.save(out); sys.exit()

raw, font, look = sys.argv[1:4]
if sys.argv[4:] == ["2"]:                                                    # the gym
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reel02.py")).read().split("\nshow.Tween(")[0].split("\nif TRACK:")[0]
    sys.argv = ["reel02.py", os.path.dirname(raw) or ".", "0", font]; exec(compile(src, "reel02.py", "exec")); c_.samples = 40; c_.denoising_prefilter = "ACCURATE"
    f = AGAIN + 2; pose(f); sweat.place([], 0); crowd(f, 1, [(-1.25, -1.9), (1.25, -1.9), (-1.5, -1.2), (1.5, -1.2), (-.28, -1.1), (.28, -1.1), (-1.0, -.6), (1.0, -.6)], "laugh")
    pep.expr("laugh"); pep.pose(x=0, y=.10, z=.40, scale=1.15, flex=(1, 1), pecs=(1, 0), lean=.08, **ARM); G.bar2.at((0, .05, 2.02), .12)
    for i, o in enumerate(DB): w = 2 * pi * i / 6; o.location = (1.25 * sin(w), .3, 2.0 + .5 * cos(w)); o.rotation_euler = (0, w, .5)
    for j, c in enumerate(two): c.expr(dict(a=("blank", "blank"), b=("smug", "tongue"), c=("laugh", "laugh"))[look][j]); c.pose(x=(-.47, .47)[j], y=-2.55, z=.02, scale=1.12, yaw=(.16, -.16)[j], lean=(.10, -.10)[j], pitch=-.16, hands=((-1.35, -.6, .5), (1.35, -.6, .5)), crown=.4)
    retro.aim(cam, (0, -4.55, 1.42), (0, -2.0, .93), 24, .05); cam.data.clip_start = .02; rig.spot("pin", (-.3, -4.9, 2.9), (0, -2.5, .6), 900, (1, .95, .88), 60, .3, .4)
    s.render.filepath = raw; bpy.ops.render.render(write_still=True); sys.exit()
if sys.argv[4:] == ["3"]:                                                    # the meeting
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reel03.py")).read().split("\nif TRACK:")[0]
    sys.argv = ["reel03.py", os.path.dirname(raw) or ".", "0", font]; exec(compile(src, "reel03.py", "exec")); c_.samples = 24; c_.denoising_prefilter = "ACCURATE"
    f = AGAIN + 4; pose(f); sweat.place([], 0); O.table.location = (0, .6, 0)
    staff_dance(f, 1, [(-1.35, .3, .55), (3.5, 3, 0), (1.35, .3, .55)], scale=1.2, ups=True); leek.expr("laugh"); leek.pose(x=0, y=2.0, z=.6, scale=1.2); interns(f, y=-1.45, sc=.62, gap=.62, n=6, z=.25)
    boss(f, dict(lean=.08), "laugh", x=0, y=.10, z=.58, scale=1.35); hair.set((1,) * 4, .5); papers(f, AGAIN)
    for j, c in enumerate(two): c.expr(dict(a=("blank", "blank"), b=("smug", "tongue"), c=("laugh", "laugh"))[look][j]); c.pose(x=(-.47, .47)[j], y=-2.55, z=.02, scale=1.12, yaw=(.16, -.16)[j], lean=(.10, -.10)[j], pitch=-.16, hands=((-1.35, -.6, .5), (1.35, -.6, .5)), crown=.4)
    retro.aim(cam, (0, -4.55, 1.42), (0, -2.0, .93), 24, .05); cam.data.clip_start = .02; rig.spot("pin", (-.3, -4.9, 2.9), (0, -2.5, .6), 700, (1, .95, .88), 60, .3, .4)
    s.render.filepath = raw; bpy.ops.render.render(write_still=True); sys.exit()
if sys.argv[4:]:                                                             # four and up share one kit
    import importlib, studio
    ep = int(sys.argv[4]); m = importlib.import_module(f"reel{ep:02d}"); K = studio.Kit(m.P, font, 32, **m.KIT); m.build(K); K.clean(); m.K = K; f = {4: getattr(m, "AGAIN", 0) + 12, 5: getattr(m, "AGAIN", 0) + 9, 6: getattr(m, "C4", 0) + 13, 7: getattr(m, "AGAIN", 0) + 12, 8: getattr(m, "C2", 0) + 12, 9: getattr(m, "C2", 0) + 12, 10: getattr(m, "CLAP", 0) + 4, 11: 152, 12: getattr(m, "EQ", 0) + 6, 13: 93, 14: 88, 15: 90, 16: 90, 17: 124, 18: 126, 19: 130, 20: 164}[ep] if len(sys.argv) < 6 else int(sys.argv[5]); m.pose(f); K.sweat.place([], 0); ep == 4 and m.R.duvet.at((0, -.75, m.LOW + 1.02), .06, None, 1.35, .02, 0); X = {7: .2 * (f - getattr(m, "AGAIN", 0) + 144), 10: getattr(m, "BX", 0), 14: getattr(m, "BX", 0)}.get(ep, 0); Y = {6: .55, 7: -.2}.get(ep, 0); Z = m.C.top if ep == 9 else 0; ep == 9 and m.C.one.pose(0, -.95, Z + 1.35, .85, arms=.6)
    for j, c in enumerate(K.two): c.expr(dict(a=("blank", "blank"), b=("smug", "tongue"), c=("laugh", "laugh"))[look][j]); c.pose(x=X + (-.47, .47)[j], y=Y - 2.55, z=Z + .02, scale=1.12, yaw=(.16, -.16)[j], lean=(.10, -.10)[j], pitch=-.16, hands=((-1.35, -.6, .5), (1.35, -.6, .5)), crown=.4)
    K.retro.aim(K.cam, (X, Y - 4.55, Z + 1.42), (X, Y - 2.0, Z + .93), 24, .05); K.cam.data.clip_start = .02; K.rig.spot("pin", (X - .3, Y - 4.9, Z + 2.9), (X, Y - 2.5, .6), 700, (1, .95, .88), 60, .3, .4)
    K.s.render.resolution_x, K.s.render.resolution_y = 540, 960; K.s.render.filepath = raw; K.bpy.ops.render.render(write_still=True); sys.exit()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reel01.py")).read().split("\nfor f in frames():")[0]
sys.argv = ["reel01.py", os.path.dirname(raw) or ".", "0", font]; exec(compile(src, "reel01.py", "exec"))          # borrow the whole set, dressed and lit
c_.samples = 40; c_.denoising_prefilter = "ACCURATE"
f = f0 = DROP + 26; st = M.dance(f, 1.0, 1, 0, 0, 40.0); smile.set_all("party", 2); light(f, 0, 2, 0, True, st)
for q_ in (phone, cup): q_.location = (0, 0, -9)
for o in LOOT: o.hide_render = True
sweat.place([], 0); riders(9, 1.0, None, "seat")
chief.expr("laugh"); chief.pose(x=0, y=.10, z=.42, scale=1.15, hands=((-1.5, -.3, 1.3), (1.5, -.3, 1.3)), lean=.08, crown=0)
E_ = dict(a=("blank", "blank"), b=("smug", "tongue"), c=("laugh", "laugh"))[look]
for j, c in enumerate(two):
    c.expr(E_[j]); c.pose(x=(-.47, .47)[j], y=-2.55, z=.02, scale=1.12, yaw=(.16, -.16)[j], lean=(.10, -.10)[j], pitch=-.16, hands=((-1.35, -.6, .5), (1.35, -.6, .5)), crown=.4)
NECK.hide_render = True
retro.aim(cam, (0, -4.55, 1.42), (0, -2.0, .93), 24, .05); cam.data.clip_start = .02
rig.spot("pin", (-.3, -4.9, 2.9), (0, -2.5, .6), 900, (1, .95, .88), 60, .3, .4)
s.render.filepath = raw; bpy.ops.render.render(write_still=True)
