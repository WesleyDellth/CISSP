"""Make 320x240 cow-spot chat backgrounds (dark and light) for the Xiaozhi theme."""
import random, sys, os
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
W, H = 320, 240

def cow(bg, spot, seed):
    rnd = random.Random(seed)
    img = Image.new("RGB", (W, H), bg)
    layer = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(layer)
    for _ in range(9):                      # a few big, blobby cow spots
        cx, cy = rnd.randint(-20, W+20), rnd.randint(-20, H+20)
        r = rnd.randint(18, 38)
        for _ in range(7):                  # each spot = cluster of ellipses
            ox, oy = rnd.randint(-r, r), rnd.randint(-r//2, r//2)
            rx, ry = rnd.randint(r//2, r), rnd.randint(r//3, r//1)
            d.ellipse((cx+ox-rx, cy+oy-ry, cx+ox+rx, cy+oy+ry), fill=255)
    layer = layer.filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 128 else 0)
    img.paste(Image.new("RGB", (W, H), spot), mask=layer)
    return img

os.makedirs(OUT, exist_ok=True)
cow((18, 28, 60), (28, 40, 78), 7).save(os.path.join(OUT, "bg_dark_320x240.png"))
cow((255, 248, 236), (240, 228, 212), 11).save(os.path.join(OUT, "bg_light_320x240.png"))
