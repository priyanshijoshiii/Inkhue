import math
import random

from PIL import Image, ImageColor, ImageDraw, ImageFilter

WIDTH, HEIGHT = 1200, 800
PAPER = (246, 241, 231, 255)
NEUTRAL = "#B8B8B8"


def blob(cx, cy, rx, ry, rng):
    """Points of an uneven oval, so it looks hand painted."""
    points = []
    for i in range(24):
        angle = 2 * math.pi * i / 24
        wobble = rng.uniform(0.65, 1.3)
        points.append((cx + math.cos(angle) * rx * wobble,
                       cy + math.sin(angle) * ry * wobble))
    return points


def render(colours, path="painting.png"):
    """One watercolour patch per sentence, read from left to right."""
    rng = random.Random("".join(colours))  # same moods, same painting
    img = Image.new("RGBA", (WIDTH, HEIGHT), PAPER)
    step = WIDTH / max(len(colours), 1)

    for i, colour in enumerate(colours):
        # neutral sentences are faint, so feelings stand out
        alpha = 30 if colour == NEUTRAL else 85
        cx = (i + 0.5) * step
        cy = HEIGHT / 2 + rng.uniform(-150, 150)
        for _ in range(4):  # thin layers build up like paint
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            shape = blob(cx + rng.uniform(-30, 30), cy + rng.uniform(-70, 70),
                         max(step * 1.1, 80), rng.uniform(120, 260), rng)
            ImageDraw.Draw(layer).polygon(
                shape, fill=ImageColor.getrgb(colour) + (alpha,))
            layer = layer.filter(ImageFilter.GaussianBlur(14))
            img = Image.alpha_composite(img, layer)

    img.convert("RGB").save(path)