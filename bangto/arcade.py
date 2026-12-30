"""EP18's third verse: whack-a-mole, seen by the moles. Turquoise and lime."""
import math
import numpy as np
from retro import box, ball, lathe, empty
from metro import mk
from outfit import cloth
from office import soft
from street import sign
from feast import glow, ghost
import smile
MX = 120.0
HOLES = dict(bl=(-2.45, 1.5), bc=(0, 1.5), br=(2.45, 1.5), fl=(-2.45, -1.5), fc=(0, -1.5), fr=(2.45, -1.5))
DOWN = -2.9


class Machine:
    """Six holes. No way out but up."""
    def __init__(self, font):
        q = self.o = empty("mch"); q.location = (MX, 0, 0); n = 128; yy, xx = np.mgrid[0:n, 0:n]; a = np.zeros((n, n, 3)); a[:] = (40, 190, 226); d = ((xx % 32 - 16) ** 2 + (yy % 32 - 16) ** 2) < 60; a[d] = (120, 226, 250); ghost(box("mch_w", (44, .2, 44), (0, 14, 6), mk("mchw", a, rough=.8), 11, q)); g = cloth("mchg", (150, 222, 70), (128, 204, 56), 16, 8); soft(box("mch_b", (8.0, 6.4, 12.0), (0, 0, -6.0), g, 3, q), .18); dk, rm = mk("mchd", np.full((4, 4, 3), (70, 36, 60), float), rough=.9), cloth("mchr", (240, 250, 200))
        for k, (x, y) in HOLES.items(): lathe("mch_h" + k, [(.001, .0), (1.02, .0), (1.02, .012), (.001, .012)], dk, q, 40).location = (x, y, 0); lathe("mch_r" + k, [(1.0, 0), (1.0, .10), (1.16, .10), (1.18, 0)], rm, q, 40).location = (x, y, 0)
        self.s = sign("mch_s", "두더지 잡기", .86, (0, -3.32, -1.15), (255, 84, 150), (255, 255, 255), font, q); smile.put("mch", 0, -3.30, -2.75, 2.0, q)
        self.l = [ghost(ball(f"mch_l{i}", (.16,) * 3, glow(f"mchl{i % 2}", ((255, 240, 120), (255, 120, 180))[i % 2]), q, (-3.85 + 1.1 * i, -3.25, -.12), 12, 8)) for i in range(8)]
    def pose(self, f, b): self.s.scale = (1 + .4 * (b.sq(f, 1.2) - 1),) * 3; self.s.rotation_euler = (0, .03 * b.sway(f, 2), 0); [setattr(o, "scale", (.16 * (1.5 if (i + b.n(f)) % 2 else 1),) * 3) for i, o in enumerate(self.l)]
