"""The shapes the retyped figure questions are drawn with.

A drawing is {"w", "h", "d": [shape, ...]}; the app paints it (lib/widgets/question_figure.dart)
in the theme's colours.  Coordinates may start anywhere: fig() moves them to the top left
and works out the size.  A shape is a list whose first item says what it is:

    ["l", x1, y1, x2, y2, ...]        line through the points
    ["p", x1, y1, x2, y2, ...]        closed shape
    ["c", x, y, r]                    circle
    ["d", x, y, r]                    filled dot
    ["o", x, y, r]                    hollow dot (hides what is under it)
    ["e", x, y, rx, ry, angle]        filled oval
    ["a", x1, y1, x2, y2]             arrow, head at (x2, y2)
    ["b", x0, y0, c1x, c1y, c2x, c2y, x, y, ...]   smooth curve
    ["t", x, y, text, size, anchor, sx, sy]        text; anchor l, c or r; sx/sy -1 mirrors it
    ["h", angle, gap, [shape, ...]]   hatching inside every one of the shapes ("c" or "p")
"""
from math import cos, radians, sin


def L(*p):
    return ["l", *p]


def P(*p):
    return ["p", *p]


def R(x, y, w, h):
    return ["p", x, y, x + w, y, x + w, y + h, x, y + h]


def C(x, y, r):
    return ["c", x, y, r]


def DOT(x, y, r=3):
    return ["d", x, y, r]


def RING(x, y, r=5):
    return ["o", x, y, r]


def OVAL(x, y, rx, ry, angle=0):
    return ["e", x, y, rx, ry, angle]


def ARROW(x1, y1, x2, y2):
    return ["a", x1, y1, x2, y2]


def CURVE(*p):
    return ["b", *p]


def T(x, y, text, size=16, anchor="c", sx=1, sy=1):
    """Text centred on y. A pair is (English, Hindi)."""
    if isinstance(text, tuple):
        text = {"en": text[0], "hi": text[1]}
    return ["t", x, y, text, size, anchor, sx, sy]


def HATCH(angle, gap, *shapes):
    return ["h", angle, gap, list(shapes)]


def polar(cx, cy, r, deg):
    """A point on a circle; 0 degrees is to the right and angles run clockwise on screen."""
    return cx + r * cos(radians(deg)), cy + r * sin(radians(deg))


def arc_points(cx, cy, r, start, end, step=6):
    n = max(2, int(abs(end - start) / step) + 1)
    out = []
    for i in range(n):
        out += polar(cx, cy, r, start + (end - start) * i / (n - 1))
    return out


def pie(cx, cy, r, degrees, start):
    """Circle cut into the given sectors, clockwise from start."""
    shapes, a = [C(cx, cy, r)], start
    for d in degrees:
        shapes.append(L(cx, cy, *polar(cx, cy, r, a)))
        a += d
    return shapes


def _points(s):
    kind = s[0]
    if kind in ("l", "p", "b"):
        return [(s[i], s[i + 1]) for i in range(1, len(s), 2)]
    if kind in ("c", "d", "o"):
        x, y, r = s[1:4]
        return [(x - r, y - r), (x + r, y + r)]
    if kind == "e":
        x, y, rx, ry = s[1:5]
        return [(x - rx, y - ry), (x + rx, y + ry)]
    if kind == "a":
        return [(s[1], s[2]), (s[3], s[4])]
    if kind == "t":
        x, y, text, size, anchor = s[1:6]
        longest = max(len(v) for v in text.values()) if isinstance(text, dict) else len(text)
        w = longest * size * .6
        left = {"l": x, "c": x - w / 2, "r": x - w}[anchor]
        return [(left, y - size * .7), (left + w, y + size * .7)]
    return []


def _moved(s, dx, dy):
    kind = s[0]
    s = list(s)
    if kind in ("l", "p", "b"):
        for i in range(1, len(s)):
            s[i] += dx if i % 2 else dy
    elif kind in ("c", "d", "o", "e", "t"):
        s[1] += dx
        s[2] += dy
    elif kind == "a":
        for i in range(1, 5):
            s[i] += dx if i % 2 else dy
    elif kind == "h":
        s[3] = [_moved(c, dx, dy) for c in s[3]]
    return s


def _round(v):
    if isinstance(v, float):
        return round(v, 1)
    if isinstance(v, list):
        return [_round(x) for x in v]
    return v


def fig(*shapes, scale=1.0, stroke=1.6):
    """scale shrinks or grows every coordinate (not the text size)."""
    flat = []
    for s in shapes:
        flat += s if isinstance(s[0], list) else [s]
    if scale != 1:
        flat = [_scaled(s, scale) for s in flat]
    points = [p for s in flat for p in _points(s)]
    left, top = min(p[0] for p in points) - 3, min(p[1] for p in points) - 3
    w, h = max(p[0] for p in points) + 3 - left, max(p[1] for p in points) + 3 - top
    return _round({"w": w, "h": h, "s": stroke, "d": [_moved(s, -left, -top) for s in flat]})


def _scaled(s, k):
    kind = s[0]
    s = list(s)
    if kind in ("l", "p", "b", "a", "c", "d", "o"):
        s[1:] = [v * k for v in s[1:]]
    elif kind == "e":
        s[1:5] = [v * k for v in s[1:5]]
    elif kind == "t":
        s[1], s[2] = s[1] * k, s[2] * k
    elif kind == "h":
        s[2] *= k
        s[3] = [_scaled(c, k) for c in s[3]]
    return s
