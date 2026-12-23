"""Draws the app icon and writes every size the app, the web build and the Play Store need.

Usage:  python3 tool/make_icon.py          (needs Pillow and numpy)

The artwork: a Brahma Kamal, Uttarakhand's state flower, opening around a
golden pen nib, with two leaves below that open like the pages of a book.
Everything is drawn here, so the icon can be changed and rebuilt.

Layers (for Android adaptive icons):
  background  deep teal with a soft glow (full bleed)
  foreground  flower, nib and leaves (kept inside the adaptive-icon safe zone)
  monochrome  one-colour silhouette for Android 13 themed icons
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
W = 1024  # design canvas
SS = 3  # supersampling for smooth edges


def hexc(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


# --------------------------------------------------------------------------
# Scene description (design coordinates, 0..1024, centred on 512, 512)
# --------------------------------------------------------------------------
SKY_STOPS = [  # (position 0..1 from top, colour)
    (0.00, "#0A2A4A"),
    (0.55, "#0E4A5E"),
    (1.00, "#06203A"),
]
GLOW = (512, 452, 470)  # x, y, radius
BASE = (512, 690)  # where the petals grow from
# Petals, back to front: angle from upright (degrees), length, half width, base colour, tip colour
PETALS = [
    (-78, 340, 92, "#8FD3B0", "#E4F7D8"),
    (78, 340, 92, "#8FD3B0", "#E4F7D8"),
    (-52, 420, 108, "#D9E9B4", "#FFF9E2"),
    (52, 420, 108, "#D9E9B4", "#FFF9E2"),
    (-26, 478, 112, "#EDE6B8", "#FFFDF2"),
    (26, 478, 112, "#EDE6B8", "#FFFDF2"),
    (0, 512, 128, "#F4E7AE", "#FFFFFF"),
]
LEAF_DARK = "#0E9F6E"
LEAF_LIGHT = "#34D399"
NIB_TOP = "#FFC247"
NIB_BOTTOM = "#F26B1D"
NIB_INK = "#5A2A06"
STAR = (770, 250, 46)  # x, y, radius


# --------------------------------------------------------------------------
# Drawing helpers
# --------------------------------------------------------------------------
class Canvas:
    """Draws in design coordinates onto a layer with an optional transform."""

    def __init__(self, size, transform=None):
        self.size = size  # output pixels
        self.px = size * SS / W  # design unit -> drawing pixel
        self.tf = transform or (lambda x, y: (x, y))
        self.n = size * SS

    def pt(self, x, y):
        x, y = self.tf(x, y)
        return (x * self.px, y * self.px)

    def pts(self, points):
        return [self.pt(x, y) for x, y in points]

    def layer(self):
        return Image.new("RGBA", (self.n, self.n), (0, 0, 0, 0))

    def mask(self):
        return Image.new("L", (self.n, self.n), 0)


def quad(p0, c, p1, steps=24):
    out = []
    for i in range(steps + 1):
        t = i / steps
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t**2 * p1[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t**2 * p1[1]
        out.append((x, y))
    return out


def vertical_gradient(n, stops):
    ys = np.linspace(0, 1, n)
    cols = np.array([hexc(c)[:3] for _, c in stops], dtype=float)
    pos = np.array([p for p, _ in stops])
    rgb = np.stack([np.interp(ys, pos, cols[:, k]) for k in range(3)], axis=1)
    arr = np.repeat(rgb[:, None, :], n, axis=1).astype(np.uint8)
    img = Image.fromarray(arr, "RGB").convert("RGBA")
    return img


def radial(n, cx, cy, radius, color, strength):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    a = np.clip(1 - d, 0, 1) ** 2 * strength
    arr = np.zeros((n, n, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color[0], color[1], color[2]
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def fill_mask(layer, mask, color):
    solid = Image.new("RGBA", layer.size, color)
    layer.paste(solid, (0, 0), mask)


# --------------------------------------------------------------------------
# Layers
# --------------------------------------------------------------------------
def cubic(p0, c1, c2, p1, steps=32):
    out = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        out.append(tuple(u**3 * p0[k] + 3 * u * u * t * c1[k] + 3 * u * t * t * c2[k] + t**3 * p1[k]
                         for k in (0, 1)))
    return out


def turned(points, angle, origin):
    """Points given upright around (0, 0), turned by `angle` degrees and moved to `origin`."""
    a = math.radians(angle)
    ox, oy = origin
    return [(ox + x * math.cos(a) - y * math.sin(a), oy + x * math.sin(a) + y * math.cos(a))
            for x, y in points]


def petal(angle, length, half, origin):
    """A pointed petal: narrow at the foot, full in the middle, sharp at the tip."""
    tip = (0, -length)
    right = cubic((0, 0), (half * 1.25, -length * 0.22), (half * 1.05, -length * 0.66), tip)
    left = cubic(tip, (-half * 1.05, -length * 0.66), (-half * 1.25, -length * 0.22), (0, 0))
    return turned(right + left[1:], angle, origin)


def leaf(sign):
    """One page-like leaf under the flower."""
    bx, by = BASE[0], BASE[1] - 14
    tip = (bx + sign * 338, by - 2)
    top = cubic((bx, by + 30), (bx + sign * 90, by - 44), (bx + sign * 236, by - 56), tip)
    under = cubic(tip, (bx + sign * 292, by + 120), (bx + sign * 130, by + 170), (bx, by + 122))
    return top + under[1:]


def nib():
    """A fountain-pen nib standing in the heart of the flower."""
    cx, by = BASE[0], BASE[1] + 22
    tip = (cx, by - 372)
    right = cubic(tip, (cx + 34, by - 290), (cx + 104, by - 226), (cx + 100, by - 148))
    right += [(cx + 62, by - 34), (cx + 62, by)]
    left = [(2 * cx - x, y) for x, y in reversed(right)]
    return right + left


def star(x, y, r):
    """A four-point sparkle: the moment of success."""
    pts = []
    for i in range(4):
        a = -math.pi / 2 + i * math.pi / 2
        b = a + math.pi / 4
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
        pts.append((x + r * 0.24 * math.cos(b), y + r * 0.24 * math.sin(b)))
    return pts


def poly_mask(c, points):
    m = c.mask()
    ImageDraw.Draw(m).polygon(c.pts(points), fill=255)
    return m


def shaded(c, points, start, end, a, b):
    """Fills a shape with a gradient running from design point `a` to design point `b`."""
    n = c.n
    (x0, y0), (x1, y1) = c.pt(*a), c.pt(*b)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / (dx * dx + dy * dy), 0, 1)
    s, e = np.array(hexc(start)[:3], np.float32), np.array(hexc(end)[:3], np.float32)
    rgb = (s + (e - s) * t[..., None]).astype(np.uint8)
    out = Image.fromarray(rgb, "RGB").convert("RGBA")
    out.putalpha(poly_mask(c, points))
    return out


def background(size):
    c = Canvas(size)
    img = vertical_gradient(c.n, SKY_STOPS)
    gx, gy, gr = GLOW
    glow = radial(c.n, *c.pt(gx, gy), gr * c.px, (96, 214, 196), 0.55)
    return Image.alpha_composite(img, glow)


def nib_cuts(c, mask, fill):
    """The slit and the breather hole of the nib, painted with `fill` on `mask`."""
    d = ImageDraw.Draw(mask)
    cx, by = BASE[0], BASE[1] + 22
    scale = c.pt(1, 0)[0] - c.pt(0, 0)[0]
    d.line(c.pts([(cx, by - 368), (cx, by - 168)]), fill=fill, width=int(13 * scale))
    x, y = c.pt(cx, by - 150)
    r = 27 * scale
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def foreground(size, transform=None):
    c = Canvas(size, transform)
    layer = c.layer()
    scale = c.pt(1, 0)[0] - c.pt(0, 0)[0]

    def over(image):
        return Image.alpha_composite(layer, image)

    def shadow(points, strength=90, spread=15, drop=9):
        m = poly_mask(c, [(x, y + drop) for x, y in points])
        m = m.filter(ImageFilter.GaussianBlur(spread * scale))
        soft = Image.new("RGBA", layer.size, hexc("#041322", 0))
        soft.putalpha(m.point(lambda v: v * strength // 255))
        return over(soft)

    for angle, length, half, start, end in PETALS:
        shape = petal(angle, length, half, BASE)
        tip = turned([(0, -length)], angle, BASE)[0]
        layer = shadow(shape)
        layer = over(shaded(c, shape, start, end, BASE, tip))
        # a fine midrib
        rib = turned([(0, -length * 0.16), (0, -length * 0.84)], angle, BASE)
        line = c.layer()
        ImageDraw.Draw(line).line(c.pts(rib), fill=hexc("#C9B766", 120), width=max(1, int(5 * scale)))
        layer = over(line)

    for sign in (-1, 1):
        shape = leaf(sign)
        layer = shadow(shape, 120, 18, 14)
        layer = over(shaded(c, shape, LEAF_DARK, LEAF_LIGHT, (BASE[0], BASE[1] + 110),
                            (BASE[0] + sign * 320, BASE[1] - 40)))
        line = c.layer()
        bx, by = BASE[0], BASE[1] - 14
        for dy, reach in ((58, 250), (88, 190)):
            curve = quad((bx + sign * 22, by + dy + 8), (bx + sign * reach * 0.5, by + dy - 40),
                         (bx + sign * reach, by + dy - 48), 20)
            ImageDraw.Draw(line).line(c.pts(curve), fill=hexc("#E9FFF4", 190), width=max(1, int(8 * scale)))
        layer = over(line)

    body = nib()
    layer = shadow(body, 130, 14, 10)
    layer = over(shaded(c, body, NIB_TOP, NIB_BOTTOM, (BASE[0], BASE[1] - 340), (BASE[0], BASE[1] + 20)))
    cuts = c.mask()
    nib_cuts(c, cuts, 255)
    ink = Image.new("RGBA", layer.size, hexc(NIB_INK, 0))
    ink.putalpha(cuts)
    layer = over(ink)

    sx, sy, sr = STAR
    halo = radial(c.n, *c.pt(sx, sy), sr * 2.6 * scale, (255, 214, 120), 0.7)
    layer = over(halo)
    layer = over(shaded(c, star(sx, sy, sr), "#FFF3C4", "#FFC247", (sx, sy - sr), (sx, sy + sr)))
    return layer.resize((size, size), Image.LANCZOS)


def monochrome(size, transform):
    """White silhouette, with a thin gap wherever one part lies over another."""
    c = Canvas(size, transform)
    scale = c.pt(1, 0)[0] - c.pt(0, 0)[0]
    gap = int(15 * scale)
    gap += 1 - gap % 2
    out = c.mask()
    shapes = [petal(a, length, half, BASE) for a, length, half, _, _ in PETALS]
    shapes += [leaf(-1), leaf(1), nib()]
    for points in shapes:
        m = poly_mask(c, points)
        out = ImageChops.subtract(out, m.filter(ImageFilter.MaxFilter(gap)))
        out = ImageChops.lighter(out, m)
    nib_cuts(c, out, 0)
    out = ImageChops.lighter(out, poly_mask(c, star(*STAR)))
    layer = Image.new("RGBA", (c.n, c.n), (255, 255, 255, 0))
    layer.putalpha(out)
    return layer.resize((size, size), Image.LANCZOS)


# --------------------------------------------------------------------------
# Composition and output
# --------------------------------------------------------------------------
def adaptive_transform(s=0.80):
    """Keeps the artwork inside the 66 dp safe zone of a 108 dp icon."""
    return lambda x, y: (512 + (x - 512) * s, 512 + (y - 505) * s)


def full_icon(size, fit=1.0):
    """Background + artwork, full bleed. `fit` < 1 leaves a margin (maskable icons)."""
    bg = background(size).resize((size, size), Image.LANCZOS)
    tf = adaptive_transform(1.12 if fit == 1.0 else fit)
    fg = foreground(size, tf)
    return Image.alpha_composite(bg, fg)


def rounded(img, radius_frac=0.22):
    n = img.size[0]
    m = Image.new("L", (n * 4, n * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, n * 4 - 1, n * 4 - 1],
                                        radius=int(n * 4 * radius_frac), fill=255)
    m = m.resize((n, n), Image.LANCZOS)
    out = img.copy()
    out.putalpha(m)
    return out


def save(img, path):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, optimize=True)
    return path


def main():
    res = "android/app/src/main/res"
    master = full_icon(1024)
    save(master, "assets/branding/icon_1024.png")
    # The logo on the home page banner: the artwork alone, without the tile behind it.
    art = foreground(1024)
    art = art.crop(art.getbbox())
    art.thumbnail((640, 640), Image.LANCZOS)
    save(art, "assets/branding/logo.png")

    # Google Play listing icon: 512x512, square (Play rounds the corners).
    save(master.resize((512, 512), Image.LANCZOS), "store_listing/play_store_icon_512.png")

    # Android 8+ adaptive icon: background, foreground, monochrome per density.
    tf = adaptive_transform()
    densities = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
    bg_big = background(432).resize((432, 432), Image.LANCZOS)
    fg_big = foreground(432, tf)
    mono_big = monochrome(432, tf)
    for name, px in densities.items():
        for layer, base in (("background", bg_big), ("foreground", fg_big), ("monochrome", mono_big)):
            save(base.resize((px, px), Image.LANCZOS),
                 f"{res}/drawable-{name}/ic_launcher_{layer}.png")

    # Older phones (before Android 8): a ready-made rounded square.
    legacy = rounded(full_icon(192))
    for name, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        save(legacy.resize((px, px), Image.LANCZOS), f"{res}/mipmap-{name}/ic_launcher.png")

    # Web: favicon, home-screen icons and maskable icons (full bleed + margin).
    save(rounded(full_icon(192)).resize((48, 48), Image.LANCZOS), "web/favicon.png")
    save(rounded(full_icon(192)), "web/icons/Icon-192.png")
    # Browsers also look for these two names on their own.
    rounded(full_icon(192)).save(ROOT / "web/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    save(full_icon(180), "web/apple-touch-icon.png")
    save(rounded(master.resize((512, 512), Image.LANCZOS)), "web/icons/Icon-512.png")
    mask512 = full_icon(512, fit=0.82)
    save(mask512, "web/icons/Icon-maskable-512.png")
    save(mask512.resize((192, 192), Image.LANCZOS), "web/icons/Icon-maskable-192.png")
    print("icon files written")


if __name__ == "__main__":
    main()
