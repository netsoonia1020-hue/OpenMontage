# 방토리 & 방토렐라

Short looping dance reels in Blender (`bpy`), finished as chunky pixels.

Idea: something mildly annoying happens, the stalk on their head spins, they dance.
Faces never change, however hard they dance.

Current look: plain cherry tomatoes, early-3D-game textures, hard pixels, a milky haze over everything.
Both have the same small black eyes with one point of light; 방토렐라 also has lashes.

| File | What it does |
|---|---|
| `retro.py` | The leads, generated textures, pen-drawn faces, rooftop set, haze and sticker finish |
| `retrodance.py` | 16-beat dance loop with the fake-flashback haze gag |
| `metro.py`, `metroep.py`, `metrosound.py` | EP01: a subway where the seats, straps, poles, adverts and the train itself dance along |
| `blocks.py` | Block-game world and square versions of the leads (own textures) |
| `retrosheet.py` | Hero shot and expression sheet |
| `emoticons.py`, `pfp.py` | 360 px emoticons and profile pictures |
| `music.py` | Original 150 BPM chiptune, synthesised, no samples |
| `characters.py`, `moves.py`, `ep01.py` | Shared `pose()` rig and dance moves (`ep01.py` still has the first cast) |
| `duo.py`, `duo2.py`, `look.py`, `pixel.py`, `subway.py`, others | Earlier clay designs, kept for reference |

Timing: 15 fps at 150 BPM, so one beat is exactly 6 frames.

Needs Python 3.13 with `bpy`, `numpy`, `pillow`, plus `ffmpeg`. Lettering uses Galmuri (OFL).
Renders go to `projects/bangto-ep01/` (not committed).

    python retrodance.py OUTDIR 0-95
    python music.py song.wav 2 dream
