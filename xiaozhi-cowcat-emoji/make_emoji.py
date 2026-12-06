"""Generate a 21-emotion pixel 'cow cat' (แมววัว) emoji set for Xiaozhi.

Usage: python3 make_emoji.py <out_dir> <preview.png> [scale]
Each emotion is a (16*scale)px square transparent PNG, named NN_<emotion>.png
in the order of the upload slots in the Xiaozhi customization tool.
"""
from PIL import Image
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
S = int(sys.argv[3]) if len(sys.argv) > 3 else 4  # 16x16 grid -> 16*S px

PAL = {
    'K': (20, 20, 28, 255),     # outline
    'W': (248, 248, 245, 255),  # white fur
    'B': (40, 40, 48, 255),     # black cow patches
    'P': (255, 165, 195, 255),  # inner ear pink
    'n': (255, 120, 155, 255),  # nose
    'g': (175, 175, 190, 255),  # whiskers
    'e': (35, 35, 45, 255),     # eyes / mouth lines
    'w': (255, 255, 255, 255),  # highlight
    'r': (240, 50, 80, 255),    # red (hearts, tongue)
    'p': (255, 140, 180, 255),  # blush
    'b': (90, 160, 255, 255),   # tears
    'k': (10, 10, 15, 255),     # sunglasses
    'z': (190, 210, 255, 255),  # Zz / ? / !
}

BASE = [
    "................",
    "..K..........K..",
    ".KPK........KBK.",
    ".KPPK......KBBK.",
    ".KWWWKKKKKKBBBK.",
    "KWWWWWWWWWWBBBBK",
    "KWWWWWWWWWWWWWWK",
    "KWWWWWWWWWWWWWWK",
    "KWWWWWWWWWWWWWWK",
    "gWWWWWWnnWWWWWWg",
    "BBBWWWWWWWWWWWWK",
    "KBBWWWWWWWWWWWWK",
    ".KBWWWWWWWWWWWK.",
    "..KKKKKKKKKKKK..",
    "................",
    "................",
]

# 10x6 face (cols 3..12, rows 6..11). '.' keeps base (row 3 holds the nose).
F = {
 "neutral":    ["..........",".ee....ee.",".ee....ee.","..........","...e..e...","....ee...."],
 "happy":      ["..e....e..",".e.e..e.e.","..........","..........","..e.ee.e..","...e..e..."],
 "laughing":   [".e......e.","..e....e..",".e......e.","..........","...eeee...","...erre..."],
 "funny":      ["..........",".ee...eee.",".ee.......","..........","...e..e...","....rr...."],
 "sad":        ["..........",".e......e.","..ee..ee..","..........","....ee....","...e..e..."],
 "angry":      [".e......e.","..e....e..",".ee....ee.","..........","....ee....","...e..e..."],
 "crying":     ["..........",".ee....ee.",".b......b.",".b......b.",".b.e..e.b.","....ee...."],
 "loving":     [".r.r..r.r.",".rrr..rrr.","..r....r..","..........","..e.ee.e..","...e..e..."],
 "embarrassed":["..........",".ee....ee.","..........","pp......pp","....ee....",".........."],
 "surprised":  [".ee....ee.",".we....we.",".ee....ee.","..........","....ee....","....ee...."],
 "shocked":    ["eee....eee","ewe....ewe","eee....eee","..........","...eeee...","...eeee..."],
 "thinking":   ["......eee.",".ee....ee.","..........","..........","......ee..","....ee...."],
 "winking":    ["..........",".......ee.",".eee...ee.","..........","..e.ee.e..","...e..e..."],
 "cool":       ["kkkkkkkkkk",".kkk..kkk.",".kwk..kwk.","..........","...e..e...","....eee..."],
 "relaxed":    ["..........","..........",".eee..eee.","..........","..e.ee.e..","...e..e..."],
 "delicious":  ["..e....e..",".e.e..e.e.","..........","..........","..e.ee.e..",".....rr..."],
 "kissy":      ["..........","..........",".eee..eee.","p........p",".....e....","....e....."],
 "confident":  ["..........",".eee..eee.","..ee...ee.","..........","......e...","...eee...."],
 "sleepy":     ["..........","..........",".eee..eee.","..........","..........","....ee...."],
 "silly":      ["..........",".ee....e..",".ee.......","..........","...eeee...",".....rr..."],
 "confused":   ["......ee..",".ee...e.e.",".ee....ee.","..........","..e.e.e...","...e.e.e.."],
}

QMARK = [(6,0,'z'),(7,0,'z'),(8,0,'z'),(8,1,'z'),(7,2,'z'),(7,3,'z')]
EXTRA = {
 "sleepy":   [(5,0,'z'),(6,0,'z'),(7,0,'z'),(8,0,'z'),(7,1,'z'),(6,2,'z'),(5,3,'z'),(6,3,'z'),(7,3,'z'),(8,3,'z')],
 "thinking": QMARK,
 "confused": QMARK,
 "shocked":  [(7,0,'z'),(7,1,'z'),(7,3,'z')],
 "kissy":    [(6,1,'r'),(8,1,'r'),(6,2,'r'),(7,2,'r'),(8,2,'r'),(7,3,'r')],
 "angry":    [(6,1,'r'),(8,1,'r'),(7,2,'r'),(6,3,'r'),(8,3,'r')],
}

def render(name):
    grid = [list(r) for r in BASE]
    for dy, row in enumerate(F[name]):
        assert len(row) == 10, (name, row)
        for dx, ch in enumerate(row):
            if ch != '.':
                grid[6+dy][3+dx] = ch
    for x, y, ch in EXTRA.get(name, []):
        grid[y][x] = ch
    img = Image.new("RGBA", (16*S, 16*S), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            for i in range(S):
                for j in range(S):
                    px[x*S+i, y*S+j] = PAL[ch]
    return img

names = list(F)
imgs = [render(n) for n in names]
for i, (n, im) in enumerate(zip(names, imgs), 1):
    im.save(os.path.join(OUT, f"{i:02d}_{n}.png"))

cols = 7
rows = (len(imgs)+cols-1)//cols
sheet = Image.new("RGBA", (cols*144, rows*144), (18, 28, 60, 255))
for i, im in enumerate(imgs):
    sheet.alpha_composite(im.resize((128, 128), Image.NEAREST if im.width <= 128 else Image.LANCZOS), ((i % cols)*144+8, (i//cols)*144+8))
sheet.save(sys.argv[2])
print(len(names), "emotions")
