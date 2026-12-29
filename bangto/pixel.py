"""Soft clay render -> chunky pixels. Colour steps are fixed (not per-frame), so nothing flickers."""
import numpy as np
from PIL import Image

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0 - 0.47


def pixelate(im, width=216, levels=18, dither=0.35, out_w=1080):
    """width = how many fat pixels across the frame (fewer = more retro)."""
    h = round(im.height * width / im.width)
    a = np.asarray(im.convert("RGB").resize((width, h), Image.BOX), np.float32) / 255
    # crisp the edges a touch so eyes and mouth survive the shrink
    b = np.asarray(im.convert("RGB").resize((width // 2, h // 2), Image.BOX).resize((width, h), Image.BILINEAR), np.float32) / 255
    a = np.clip(a + 0.35 * (a - b), 0, 1)
    g = a.mean(2, keepdims=True)
    a = np.clip(g + (a - g) * 1.12, 0, 1)
    d = np.tile(BAYER, (h // 4 + 1, width // 4 + 1))[:h, :width, None] * dither
    a = np.clip(np.round(a * levels + d) / levels, 0, 1)
    s = out_w // width
    return Image.fromarray((a * 255 + 0.5).astype(np.uint8)).resize((width * s, h * s), Image.NEAREST)
