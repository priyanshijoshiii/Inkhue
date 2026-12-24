from PIL import Image, ImageDraw  #PIL is python image library
WIDTH, HEIGHT = 600, 400

def render(colours, path ="painting.png"):
    """Draw one vertical stripe per colour and save the image."""
    img = Image.new("RGB", (WIDTH,HEIGHT), "white")
    draw = ImageDraw.Draw(img)
    for i, colour in enumerate(colours):
        left = i * WIDTH // len(colours)
        right = (i + 1) * WIDTH // len(colours)
        draw.rectangle([left, 0, right - 1, HEIGHT - 1], fill=colour)
    img.save(path)    