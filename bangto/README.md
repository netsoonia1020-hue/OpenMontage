# 방토리 & 방토렐라

Short looping dance reels in Blender (`bpy`), finished as chunky pixels.

Idea: something mildly annoying happens, the stalk on their head spins, they dance.
Faces never change, however hard they dance.

| File | What it does |
|---|---|
| `characters.py` | Shared rig, clay materials, vegetable extras, the pigeon 마토 |
| `duo.py` | The two leads |
| `look.py` | Render settings, softbox, camera |
| `subway.py` | Pastel subway set |
| `ep01.py` | EP01 shots and dance moves (still uses the earlier three-tomato cast) |
| `dance_test.py` | 8-beat dance loop with the leads |
| `sheet.py`, `duosheet.py` | Character sheets |
| `pixel.py` | Pixel finish: 216 px wide, 18 colour steps, scaled 5x |
| `music.py` | Original 150 BPM chiptune, synthesised, no samples |

Timing: 15 fps at 150 BPM, so one beat is exactly 6 frames.

Needs Python 3.13 with `bpy`, `numpy`, `pillow`, plus `ffmpeg`. Set `BANGTO_FONT` to a Korean
TTF for the signs in the subway. Renders go to `projects/bangto-ep01/` (not committed).

    python dance_test.py OUTDIR 20 0-47
    python music.py song.wav 3
