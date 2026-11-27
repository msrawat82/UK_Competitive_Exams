"""Draws the app icon and writes every size the app, the web build and the Play Store need.

Usage:  python3 tool/make_icon.py          (needs Pillow and numpy)

The artwork: a sunrise over snow-capped Himalayan peaks that rise out of an
open book. Everything is drawn here, so the icon can be changed and rebuilt.

Layers (for Android adaptive icons):
  background  sky and ground (full bleed)
  foreground  sun, peaks and book (kept inside the adaptive-icon safe zone)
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
# Scene description (design coordinates, 0..1024)
# --------------------------------------------------------------------------
SKY_STOPS = [  # (position 0..1 from top, colour)
    (0.00, "#0E1A58"),
    (0.30, "#2440C4"),
    (0.52, "#7A5BC8"),
    (0.64, "#FF8F5A"),
    (0.72, "#FFC070"),
    (0.76, "#27337F"),
    (1.00, "#0C1650"),
]
SUN = (772, 410, 92)  # x, y, radius
# Peaks: apex, left foot x, right foot x, base y, ridge offset, snow line y,
#        left rock, right rock, left snow, right snow
PEAKS = [
    dict(a=(196, 512), l=-40, r=420, by=800, ridge=30, snow=585,
         rock_l="#3B4DA8", rock_r="#5C66C4", snow_l="#C9D5FF", snow_r="#FFE8CC"),
    dict(a=(748, 540), l=520, r=1100, by=800, ridge=40, snow=610,
         rock_l="#3A4BA6", rock_r="#6A67C0", snow_l="#C9D5FF", snow_r="#FFE3C2"),
    dict(a=(444, 262), l=60, r=830, by=800, ridge=44, snow=470,
         rock_l="#2D3F98", rock_r="#5560BE", snow_l="#D4DEFF", snow_r="#FFF2DE"),
]
GROUND_Y = 752
GROUND = "#16256F"
BOOK_CX = 512
COVER = "#FF8A00"
COVER_DARK = "#D96400"
PAGE_L = "#EEF2FF"
PAGE_R = "#FFFFFF"
PAGE_LINE = "#C3CEF5"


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
def background(size):
    c = Canvas(size)
    return vertical_gradient(c.n, SKY_STOPS)


def peak_masks(c):
    """Per-peak face masks and the union mask of all peaks."""
    union = c.mask()
    shapes = []
    for p in PEAKS:
        ax, ay = p["a"]
        base = [(p["l"], p["by"]), (ax, ay), (p["r"], p["by"])]
        ridge_x = ax + p["ridge"]
        left = c.mask()
        ImageDraw.Draw(left).polygon(
            c.pts([(p["l"], p["by"]), (ax, ay), (ridge_x, p["by"])]), fill=255)
        right = c.mask()
        ImageDraw.Draw(right).polygon(
            c.pts([(ax, ay), (p["r"], p["by"]), (ridge_x, p["by"])]), fill=255)
        whole = c.mask()
        ImageDraw.Draw(whole).polygon(c.pts(base), fill=255)
        union = ImageChops.lighter(union, whole)
        shapes.append((p, left, right, whole))
    return shapes, union


def snow_mask(c, p):
    """Everything above a zig-zag snow line."""
    ax, ay = p["a"]
    y0 = p["snow"]
    pts = [(p["l"] - 80, -300), (p["r"] + 80, -300)]
    x = p["r"] + 80
    i = 0
    while x > p["l"] - 80:
        pts.append((x, y0 + (20 if i % 2 else -20) + (x - ax) * 0.0))
        x -= 34
        i += 1
    m = c.mask()
    ImageDraw.Draw(m).polygon(c.pts(pts), fill=255)
    return m


def book_shapes(c):
    cx = BOOK_CX
    top, bot = 736, 858

    def page(sign):
        o = (cx, top + 14)
        t_out = (cx + sign * 252, top - 20)
        edge = quad(o, (cx + sign * 96, top - 62), t_out)
        b_out = (cx + sign * 252, top + 92)
        b_in = (cx, bot)
        under = quad(b_out, (cx + sign * 96, bot - 36), b_in)
        return edge + [b_out] + under[1:] + [(cx, top + 14)]

    def cover(sign):
        grow = 22
        o = (cx, top + 28)
        t_out = (cx + sign * (252 + grow), top - 2)
        edge = quad(o, (cx + sign * 100, top - 40), t_out)
        b_out = (cx + sign * (252 + grow), top + 118)
        b_in = (cx, bot + 26)
        under = quad(b_out, (cx + sign * 100, bot - 8), b_in)
        return edge + [b_out] + under[1:] + [(cx, top + 28)]

    return page(-1), page(1), cover(-1), cover(1)


def foreground(size, transform=None, with_sun=True):
    c = Canvas(size, transform)
    layer = c.layer()
    scale = (transform(1, 0)[0] - transform(0, 0)[0]) if transform else 1

    # sun glow and disc
    sx, sy, sr = SUN
    if with_sun:
        gx, gy = c.pt(sx, sy)
        glow = radial(c.n, gx, gy, 330 * c.px * scale, (255, 206, 120), 0.65)
        layer = Image.alpha_composite(layer, glow)
        sun = c.mask()
        ex, ey = c.pt(sx, sy)
        rr = sr * c.px * scale
        ImageDraw.Draw(sun).ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=255)
        disc = vertical_gradient(c.n, [(0, "#FFF6CF"), (1, "#FFC94D")])
        layer.paste(disc, (0, 0), sun)

    # peaks, far to near
    shapes, _ = peak_masks(c)
    for p, left, right, whole in shapes:
        fill_mask(layer, left, hexc(p["rock_l"]))
        fill_mask(layer, right, hexc(p["rock_r"]))
        snow = snow_mask(c, p)
        fill_mask(layer, ImageChops.multiply(left, snow), hexc(p["snow_l"]))
        fill_mask(layer, ImageChops.multiply(right, snow), hexc(p["snow_r"]))

    # ground with a gently wavy edge
    ground = []
    x = -2000
    while x <= W + 2000:
        ground.append((x, GROUND_Y + 9 * math.sin(x / 62.0)))
        x += 30
    ground += [(W + 2000, 1500), (-2000, 1500)]
    gm = c.mask()
    ImageDraw.Draw(gm).polygon(c.pts(ground), fill=255)
    fill_mask(layer, gm, hexc(GROUND))

    # book: soft shadow, cover rim, pages, spine, page lines
    pl, pr, cl, cr = book_shapes(c)
    sh = c.mask()
    ex0, ey0 = c.pt(BOOK_CX - 300, 850)
    ex1, ey1 = c.pt(BOOK_CX + 300, 930)
    ImageDraw.Draw(sh).ellipse([ex0, ey0, ex1, ey1], fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(14 * c.px))
    fill_mask(layer, sh, hexc("#050B33"))
    for shape in (cl, cr):
        m = c.mask()
        ImageDraw.Draw(m).polygon(c.pts(shape), fill=255)
        fill_mask(layer, m, hexc(COVER_DARK))
    # lighter strip along the top of the cover
    for shape, sign in ((cl, -1), (cr, 1)):
        m = c.mask()
        ImageDraw.Draw(m).polygon(c.pts(shape), fill=255)
        shifted = ImageChops.offset(m, 0, int(-11 * c.px))
        rim = ImageChops.subtract(m, shifted)
        fill_mask(layer, rim, hexc(COVER))
    for shape, col in ((pl, PAGE_L), (pr, PAGE_R)):
        m = c.mask()
        ImageDraw.Draw(m).polygon(c.pts(shape), fill=255)
        fill_mask(layer, m, hexc(col))
    d = ImageDraw.Draw(layer)
    d.line(c.pts([(BOOK_CX, 750), (BOOK_CX, 858)]), fill=hexc("#AEBBEA"), width=int(5 * c.px))
    for sign in (-1, 1):
        for k, dy in enumerate((26, 52, 78)):
            line = quad((BOOK_CX + sign * 24, 742 + dy), (BOOK_CX + sign * 110, 706 + dy),
                        (BOOK_CX + sign * 214, 722 + dy), 16)
            d.line(c.pts(line), fill=hexc(PAGE_LINE), width=int(4 * c.px))

    return layer.resize((size, size), Image.LANCZOS)


def monochrome(size, transform):
    """White silhouette: sun, peaks and book, with thin gaps between them."""
    c = Canvas(size, transform)
    scale = (transform(1, 0)[0] - transform(0, 0)[0])
    shapes, union = peak_masks(c)
    pl, pr, cl, cr = book_shapes(c)
    book = c.mask()
    bd = ImageDraw.Draw(book)
    for s in (cl, cr):
        bd.polygon(c.pts(s), fill=255)
    gap = int(16 * c.px * scale)
    gap += 1 - gap % 2
    book_big = book.filter(ImageFilter.MaxFilter(gap))
    peaks = ImageChops.subtract(union, book_big)
    # keep the peaks above the (wavy) ground line only
    ground = []
    x = -2000
    while x <= W + 2000:
        ground.append((x, GROUND_Y + 9 * math.sin(x / 62.0)))
        x += 30
    ground += [(W + 2000, 1500), (-2000, 1500)]
    gm = c.mask()
    ImageDraw.Draw(gm).polygon(c.pts(ground), fill=255)
    peaks = ImageChops.multiply(peaks, ImageChops.invert(gm))
    sun = c.mask()
    sx, sy, sr = SUN
    ex, ey = c.pt(sx, sy)
    rr = sr * c.px * scale
    ImageDraw.Draw(sun).ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=255)
    peaks_big = peaks.filter(ImageFilter.MaxFilter(gap))
    sun = ImageChops.subtract(sun, peaks_big)
    out = c.mask()
    for m in (peaks, book, sun):
        out = ImageChops.lighter(out, m)
    layer = Image.new("RGBA", (c.n, c.n), (255, 255, 255, 0))
    layer.putalpha(out)
    return layer.resize((size, size), Image.LANCZOS)


# --------------------------------------------------------------------------
# Composition and output
# --------------------------------------------------------------------------
def adaptive_transform(s=0.86):
    """Keeps the artwork inside the 66 dp safe zone of a 108 dp icon."""
    return lambda x, y: (512 + (x - 512) * s, 512 + (y - 571) * s)


def full_icon(size, fit=1.0):
    """Sky + artwork, full bleed. `fit` < 1 leaves a margin (maskable icons)."""
    bg = background(size).resize((size, size), Image.LANCZOS)
    tf = (lambda x, y: (512 + (x - 512) * 1.07, 520 + (y - 571) * 1.07)) if fit == 1.0 else \
        adaptive_transform(fit)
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
    save(rounded(master.resize((512, 512), Image.LANCZOS)), "web/icons/Icon-512.png")
    mask512 = full_icon(512, fit=0.80)
    save(mask512, "web/icons/Icon-maskable-512.png")
    save(mask512.resize((192, 192), Image.LANCZOS), "web/icons/Icon-maskable-192.png")
    print("icon files written")


if __name__ == "__main__":
    main()
