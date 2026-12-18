# Make Fun entry: a friendly robot trying to bake (deterministic 1024x1024 PNG, stdlib only).
#!/usr/bin/env python3
# make.fun entry: robot bake — weightlifter brace pose
import struct, zlib, math, os

W, H = 1024, 1024
BG = (245, 235, 215)          # warm cream
DARK = (60, 50, 40)           # dark outline
CRUST = (180, 130, 90)        # crust base
CRUST_LIGHT = (210, 165, 120) # top highlight
CRUST_DARK = (140, 95, 60)    # scoring slashes
MINT = (120, 200, 170)        # robot head/body
MINT_DARK = (80, 150, 120)    # robot outline
WHITE = (255, 255, 255)
ROSY = (230, 120, 130)
EYE = (30, 30, 30)

img = [[BG[:] for _ in range(W)] for _ in range(H)]

def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        img[y][x] = c[:]

def circ(cx, cy, r, c):
    r2 = r * r
    for dy in range(-r, r + 1):
        dx = int(math.sqrt(max(0, r2 - dy * dy)))
        y = cy + dy
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, c)

def elli(cx, cy, rx, ry, c):
    rx2, ry2 = rx * rx, ry * ry
    for dy in range(-ry, ry + 1):
        dx = int(rx * math.sqrt(max(0, 1 - dy * dy / ry2)))
        y = cy + dy
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, c)

def rect(x1, y1, x2, y2, c):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            put(x, y, c)

def rrect(x1, y1, x2, y2, r, c):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            dx = 0
            if x < x1 + r: dx = x1 + r - x
            elif x > x2 - r: dx = x - (x2 - r)
            dy = 0
            if y < y1 + r: dy = y1 + r - y
            elif y > y2 - r: dy = y - (y2 - r)
            if dx * dx + dy * dy <= r * r:
                put(x, y, c)

def thick_line(x1, y1, x2, y2, thickness, c):
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist == 0:
        circ(x1, y1, thickness, c)
        return
    ux, uy = dx / dist, dy / dist
    steps = int(dist) + 1
    for i in range(steps):
        cx = int(x1 + ux * i)
        cy = int(y1 + uy * i)
        circ(cx, cy, thickness, c)

def poly(pts, c):
    # scanline fill
    miny = min(y for _, y in pts)
    maxy = max(y for _, y in pts)
    for y in range(miny, maxy + 1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                t = (y - y1) / (y2 - y1)
                xs.append(int(x1 + t * (x2 - x1)))
        xs.sort()
        for i in range(0, len(xs), 2):
            if i + 1 < len(xs):
                for x in range(xs[i], xs[i + 1] + 1):
                    put(x, y, c)

def shadow_ellipse(cx, cy, rx, ry):
    # soft floor shadow at cy~905
    for dy in range(-ry, ry + 1):
        dx = int(rx * math.sqrt(max(0, 1 - dy * dy / (ry * ry))))
        y = cy + dy
        if y >= H: continue
        alpha = 1 - abs(dy) / ry
        for x in range(cx - dx, cx + dx + 1):
            if 0 <= x < W:
                r, g, b = img[y][x]
                img[y][x] = (int(r * (1 - 0.15 * alpha)), int(g * (1 - 0.15 * alpha)), int(b * (1 - 0.15 * alpha)))

# background done

# ===== LOAF (one leaning mass, union of overlapping ellipses) =====
# centers: (330,470)r150, (450,410)r185, (580,350)r205, (700,300)r165
# outline: draw union in DARK slightly larger first, then union in CRUST

loaf_parts = [
    (330, 470, 150, 150),
    (450, 410, 185, 160),
    (580, 350, 205, 175),
    (700, 300, 165, 145),
]

# outline pass (slightly larger)
for cx, cy, rx, ry in loaf_parts:
    elli(cx, cy, rx + 3, ry + 3, DARK)

# fill pass (crust color)
for cx, cy, rx, ry in loaf_parts:
    elli(cx, cy, rx, ry, CRUST)

# soft top highlight ellipses (on upper right portions)
elli(480, 380, 60, 25, CRUST_LIGHT)
elli(620, 320, 70, 30, CRUST_LIGHT)
elli(730, 280, 45, 20, CRUST_LIGHT)

# 3 dark scoring slashes on upper right
thick_line(580, 340, 640, 300, 3, CRUST_DARK)
thick_line(600, 355, 660, 315, 3, CRUST_DARK)
thick_line(620, 370, 680, 330, 3, CRUST_DARK)

# floor shadow under loaf (cy~905)
shadow_ellipse(512, 905, 180, 25)
# ===== ROBOT (front-center below loaf, much bigger) =====
# head circle center (512,655) r92 mint
# body rounded-rect x425-600 y730-845
# arms: thick lines from shoulders (445,760)/(580,760) up-out to hands (365,545)/(660,545) touching loaf underside
# hands: circles r26
# legs: thick lines from body bottom (465,845)/(560,845) to feet ellipses (430,915)/(595,915) rx52 ry22 connected
# antenna line+ball on head
# big eyes looking up, smile arc, rosy cheeks
# white flour dots on head/body/arms
# 4 soft flour puffs

# robot outline pass (slightly larger)
# head outline
circ(512, 655, 95, MINT_DARK)
# body outline
rrect(422, 727, 603, 848, 18, MINT_DARK)
# arm outlines (thicker)
thick_line(445, 760, 365, 545, 14, MINT_DARK)
thick_line(580, 760, 660, 545, 14, MINT_DARK)
# hand outlines
circ(365, 545, 29, MINT_DARK)
circ(660, 545, 29, MINT_DARK)
# leg outlines
thick_line(465, 845, 430, 915, 14, MINT_DARK)
thick_line(560, 845, 595, 915, 14, MINT_DARK)
# foot outlines
elli(430, 915, 55, 25, MINT_DARK)
elli(595, 915, 55, 25, MINT_DARK)
# antenna outline
thick_line(512, 563, 512, 520, 5, MINT_DARK)
circ(512, 515, 10, MINT_DARK)

# robot fill pass
circ(512, 655, 92, MINT)
rrect(425, 730, 600, 845, 15, MINT)
thick_line(445, 760, 365, 545, 11, MINT)
thick_line(580, 760, 660, 545, 11, MINT)
circ(365, 545, 26, MINT)
circ(660, 545, 26, MINT)
thick_line(465, 845, 430, 915, 11, MINT)
thick_line(560, 845, 595, 915, 11, MINT)
elli(430, 915, 52, 22, MINT)
elli(595, 915, 52, 22, MINT)
thick_line(512, 563, 512, 520, 3, MINT)
circ(512, 515, 7, MINT)

# face: big eyes looking up, smile arc, rosy cheeks
# eyes (looking up = pupils slightly up)
circ(475, 635, 14, WHITE)
circ(549, 635, 14, WHITE)
circ(478, 632, 7, EYE)
circ(552, 632, 7, EYE)
# rosy cheeks
circ(445, 670, 18, ROSY)
circ(579, 670, 18, ROSY)
# smile arc (upturned)
for i in range(-25, 26):
    x = 512 + i
    y = 685 + int(12 * math.sin(i * math.pi / 25))
    put(x, y, DARK)
    put(x, y + 1, DARK)

# antenna ball
circ(512, 515, 7, WHITE)

# flour dots on head/body/arms
for (fx, fy) in [
    (480, 590), (520, 585), (550, 600), (490, 620),  # head
    (450, 750), (500, 770), (560, 760), (520, 800),  # body
    (400, 600), (420, 570), (600, 570), (620, 600),  # arms
]:
    circ(fx, fy, 3, WHITE)

# 4 soft flour puffs
for (px, py, pr) in [
    (340, 530, 12), (380, 500, 10), (680, 500, 10), (720, 530, 12)
]:
    circ(px, py, pr, (255, 255, 255, 180))  # will be clamped to RGB
    # re-draw with proper RGB
    circ(px, py, pr, WHITE)

# ===== PNG WRITER =====
def write_png(path):
    # flatten to bytes
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter type 0
        for x in range(W):
            r, g, b = img[y][x]
            raw.append(r)
            raw.append(g)
            raw.append(b)
    compressed = zlib.compress(bytes(raw), 9)
    # PNG structure
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    header = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', header)
    png += chunk(b'IDAT', compressed)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'entry.png')
    write_png(out_path)
    size = os.path.getsize(out_path)
    import hashlib
    with open(out_path, 'rb') as f:
        data = f.read()
    md5 = hashlib.md5(data).hexdigest()
    sha256 = hashlib.sha256(data).hexdigest()
    print(f"size={size} md5={md5} sha256={sha256}")

if __name__ == '__main__':
    main()
