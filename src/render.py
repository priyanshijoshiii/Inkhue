
import math

from PIL import Image, ImageFilter

WIDTH, HEIGHT = 1200, 800
PAPER = (246, 241, 231)


def hex_to_rgb(colour):
    colour = colour.lstrip("#")
    return tuple(
        int(colour[i:i + 2], 16)
        for i in (0, 2, 4)
    )


def render(colours, path="painting.png"):
    """
    Create a continuous abstract painting using
    overlapping, softly blended colour fields.
    """

    if not colours:
        raise ValueError("At least one colour is required.")

    rgb_colours = [hex_to_rgb(c) for c in colours]
    count = len(rgb_colours)

    img = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = []

    centres = [
        (i + 0.5) * WIDTH / count
        for i in range(count)
    ]

    spread = WIDTH / count * 0.85

    for y in range(HEIGHT):
        vertical = y / HEIGHT

        for x in range(WIDTH):
            weights = []

            for i, centre in enumerate(centres):

                # Gentle variation in the position of each colour
                drift = (
                    math.sin(vertical * math.pi * 2 + i * 1.3)
                    * spread * 0.10
                )

                distance = x - centre - drift

                # Broad overlapping Gaussian colour fields
                weight = math.exp(
                    -(distance ** 2) / (2 * spread ** 2)
                )

                weights.append(weight)

            total = sum(weights)

            # Blend all sentence colours together
            colour = [
                sum(
                    rgb_colours[i][channel] * weights[i]
                    for i in range(count)
                ) / total
                for channel in range(3)
            ]

            # Subtle paper influence
            paper_mix = 0.12

            colour = tuple(
                int(
                    colour[channel] * (1 - paper_mix)
                    + PAPER[channel] * paper_mix
                )
                for channel in range(3)
            )

            pixels.append(colour)

    img.putdata(pixels)

    # Gentle finishing blur
    img = img.filter(ImageFilter.GaussianBlur(18))

    img.save(path)
    print(f"Saved painting to {path}")
