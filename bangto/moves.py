"""Moves shared by the dance loops."""


def wiggle(f, flip):
    d = 1 if (f // 3) % 2 == 0 else -1
    e = [0.6, 1.0, 0.8][f % 3]
    return dict(twist=0.30 * d * e, sway=0.13 * d * e, lean=0.16 * d * e, squash=[0.84, 0.95, 1.02][f % 3], pitch=-0.16,
                hands=((-1.6, 0, 0.55), (1.6, 0, 0.55)))
