from PIL import Image
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
S = 4  # 16x16 grid -> 64x64

PAL = {
    'O': (255, 140, 40, 255),   # orange body
    'D': (150, 70, 20, 255),    # dark orange shade / outline
    'K': (25, 20, 35, 255),     # outline black
    'G': (150, 160, 175, 255),  # grey ears/antenna
    'Y': (255, 220, 60, 255),   # antenna light
    'S': (20, 30, 60, 255),     # face screen navy
    'c': (80, 230, 255, 255),   # cyan eyes/mouth
    'p': (255, 120, 170, 255),  # blush
    'r': (255, 50, 80, 255),    # red
    'b': (90, 160, 255, 255),   # tear blue
    'w': (255, 255, 255, 255),
    'k': (10, 10, 15, 255),     # sunglasses
}

BASE = [
    "................",
    ".......YY.......",
    ".......GG.......",
    "..KKKKKKKKKKKK..",
    ".KOOOOOOOOOOOOK.",
    ".KOSSSSSSSSSSOK.",
    "GKOSSSSSSSSSSOKG",
    "GKOSSSSSSSSSSOKG",
    "GKOSSSSSSSSSSOKG",
    "GKOSSSSSSSSSSOKG",
    ".KOSSSSSSSSSSOK.",
    ".KOSSSSSSSSSSOK.",
    ".KOOOOOOOOOOOOK.",
    ".KDDDDDDDDDDDDK.",
    "..KKKKKKKKKKKK..",
    "................",
]

# 10x7 screen faces (cols 3..12, rows 5..11). '.' = leave screen colour
F = {
 "neutral": ["..........","..cc..cc..","..cc..cc..","..........","...cccc...","..........",".........."],
 "happy":   ["..........","..c....c..",".c.c..c.c.","..........",".c......c.","..cccccc..",".........."],
 "laughing":["..........",".c.c..c.c.","..c....c..",".c.c..c.c.","..cccccc..","..crrrrc..","...cccc..."],
 "funny":   ["..........","..cc......","..cc..ccc.","..........","..cccccc..",".....rr...",".........."],
 "sad":     ["..........","..........",".cc....cc.","..cc..cc..","..........","...cccc...","..c....c.."],
 "angry":   [".c......c.","..c....c..","..rr..rr..","..rr..rr..","..........","...cccc...","..c....c.."],
 "crying":  ["..........",".cc....cc.","..........","..b....b..","..b.cc.b..","..bc..cb..","..b....b.."],
 "loving":  ["..........",".r.r..r.r.",".rrr..rrr.","..r....r..","..........","..cccccc..","...cccc..."],
 "embarrassed":["..........","..cc..cc..","..........","pp......pp","....cc....","..........",".........."],
 "surprised":["..........",".ccc..ccc.",".c.c..c.c.",".ccc..ccc.","....cc....","...c..c...","....cc...."],
 "shocked": [".ccc..ccc.",".c.c..c.c.",".ccc..ccc.","..........","...cccc...","...c..c...","...cccc..."],
 "thinking":["......ccc.",".ccc......","......cc..","......cc..","..........","....cccc..",".........."],
 "winking": ["..........","......cc..",".ccc..cc..","..........",".c......c.","..cccccc..",".........."],
 "cool":    ["..........","kkkkkkkkkk",".kkk..kkk.",".kwk..kwk.","..........","...cccc...","........c."],
 "relaxed": ["..........","..........",".ccc..ccc.","..........",".c......c.","..cccccc..",".........."],
 "delicious":["..........","..c....c..",".c.c..c.c.","..........","..cccccc..","....rrr...","....rr...."],
 "kissy":   ["..........","..........",".ccc..ccc.","..........",".....rr...","....r.....",".....rr..."],
 "confident":["..........",".ccc..ccc.","..cc...cc.","..........","......cc..","..cccc....",".........."],
 "sleepy":  ["..........","..........",".ccc..ccc.","..........","....cc....","....cc....",".........."],
 "silly":   ["..........","...cc..cc.","...cc.cc..","..........","..cccccc..",".....rr...",".....rr..."],
 "confused":["..........",".cc...ccc.",".cc...c.c.","......ccc.","..........","..c.cc.c..","...c..c..."],
}

# extra pixels outside screen: (x, y, colour)
EXTRA = {
 "sleepy":  [(13,0,'w'),(14,0,'w'),(15,0,'w'),(14,1,'w'),(13,2,'w'),(14,2,'w'),(15,2,'w')],
 "thinking":[(13,0,'w'),(14,0,'w'),(15,1,'w'),(14,2,'w')],
 "confused":[(13,0,'w'),(14,0,'w'),(15,1,'w'),(14,2,'w')],
 "shocked": [(14,0,'w'),(14,1,'w')],
 "embarrassed":[(14,1,'b'),(14,2,'b')],
}

def render(name):
    grid = [list(r) for r in BASE]
    for dy, row in enumerate(F[name]):
        assert len(row) == 10, (name, row)
        for dx, ch in enumerate(row):
            if ch != '.':
                grid[5+dy][3+dx] = ch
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
imgs = []
for n in names:
    im = render(n)
    im.save(os.path.join(OUT, f"{n}.png"))
    imgs.append(im)

# preview sheet on dark background, 2x scale
cols = 7
rows = (len(imgs)+cols-1)//cols
sheet = Image.new("RGBA", (cols*144, rows*144), (18, 28, 60, 255))
for i, im in enumerate(imgs):
    big = im.resize((128, 128), Image.NEAREST)
    sheet.alpha_composite(big, ((i % cols)*144+8, (i//cols)*144+8))
sheet.save(sys.argv[2])
print(len(names), "emotions:", ", ".join(names))
