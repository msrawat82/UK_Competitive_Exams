"""Figure questions for the mock tests.

Every figure is drawn here as shapes the app paints (see tool/pyq/drawing.py), and every
answer is worked out from the same data the figure is drawn from, never typed in:

  reasoning  counting triangles / squares / rectangles, Venn diagrams, the missing number,
             dice and cube nets, mirror and water images, figure series
  maths      pie charts, bar graphs, tables, angles and shaded areas

add_reasoning(bank) and add_maths(bank) are called by tool/generate_questions.py.
"""
import itertools
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pyq"))
from drawing import (ARROW, C, DOT, HATCH, L, P, R, RING, T, fig, pie, polar)  # noqa: E402

from .common import T as BI, new_rng  # noqa: E402

LETTERS = "ABCD"


def _near(rng, answer, step=1, low=1, count=8):
    """Whole numbers close to the answer, as wrong options."""
    out = [answer + k * step for k in (1, -1, 2, -2, 3, -3, 4, -4, 5)]
    out = [v for v in out if v >= low and v != answer]
    rng.shuffle(out)
    return out[:count]


def _num(v):
    return str(int(v)) if abs(v - round(v)) < 1e-9 else f"{v:.2f}".rstrip("0").rstrip(".")


# =============================================================== counting figures

def _segments(shapes):
    out = []
    for s in shapes:
        if s[0] in ("l", "p"):
            pts = list(zip(s[1::2], s[2::2]))
            if s[0] == "p":
                pts.append(pts[0])
            out += [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    return out


def _foot(p, a, b):
    """(distance from the line a-b, position along it, its length)."""
    ax, ay = a
    bx, by = b
    length = math.hypot(bx - ax, by - ay)
    across = abs((bx - ax) * (ay - p[1]) - (ax - p[0]) * (by - ay)) / length
    along = ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / length
    return across, along, length


def _on(p, seg, tol=0.6):
    across, along, length = _foot(p, *seg)
    return across < tol and -tol <= along <= length + tol


def _merge(segs):
    """Joins pieces of one straight line into a single segment."""
    segs = list(segs)
    again = True
    while again:
        again = False
        for i, j in itertools.combinations(range(len(segs)), 2):
            a, b = sorted([segs[i], segs[j]], key=lambda s: -math.dist(*s))
            d0, t0, length = _foot(b[0], *a)
            d1, t1, _ = _foot(b[1], *a)
            if d0 < 0.6 and d1 < 0.6 and max(t0, t1) > -0.6 and min(t0, t1) < length + 0.6:
                ends = [(0, a[0]), (length, a[1]), (t0, b[0]), (t1, b[1])]
                segs = [s for k, s in enumerate(segs) if k not in (i, j)] + [(min(ends)[1], max(ends)[1])]
                again = True
                break
    return segs


def triangles_in(shapes):
    """All triangles whose three sides are drawn, as triples of corner points.

    Returns None when two different corners are so close that the figure cannot be read."""
    segs = _merge(_segments(shapes))
    points = [p for s in segs for p in s]
    for (a, b), (c, d) in itertools.combinations(segs, 2):
        den = (a[0] - b[0]) * (c[1] - d[1]) - (a[1] - b[1]) * (c[0] - d[0])
        if abs(den) < 1e-9:
            continue
        t = ((a[0] - c[0]) * (c[1] - d[1]) - (a[1] - c[1]) * (c[0] - d[0])) / den
        p = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        if _on(p, (a, b)) and _on(p, (c, d)):
            points.append(p)
    corners = []
    for p in points:
        if not any(math.dist(p, q) < 1.2 for q in corners):
            corners.append(p)
    if any(math.dist(p, q) < 7 for p, q in itertools.combinations(corners, 2)):
        return None
    lines = [{i for i, p in enumerate(corners) if _on(p, s)} for s in segs]
    joined = {}
    for k, members in enumerate(lines):
        for pair in itertools.combinations(sorted(members), 2):
            joined.setdefault(pair, set()).add(k)
    found = []
    for a, b, c in itertools.combinations(range(len(corners)), 3):
        if (a, b) in joined and (b, c) in joined and (a, c) in joined:
            if not joined[(a, b)] & joined[(b, c)] & joined[(a, c)]:
                found.append((corners[a], corners[b], corners[c]))
    return found


def _area(t):
    (ax, ay), (bx, by), (cx, cy) = t
    return abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) / 2


def _by_size(found):
    """'4 + 4 + 2': how many triangles there are of each size, smallest first."""
    groups = []
    for a in sorted(_area(t) for t in found):
        if groups and a - groups[-1][0] < max(2, a * .01):
            groups[-1][1] += 1
        else:
            groups.append([a, 1])
    return " + ".join(str(n) for _, n in groups), len(groups)


def _cevian_figures():
    """A triangle cut by lines from its top and lines parallel to its base."""
    for k, m in itertools.product(range(5), range(4)):
        if k + m < 2 and (k, m) != (1, 0):
            continue
        apex, left, right = (110, 0), (0, 170), (220, 170)
        shapes = [P(*apex, *right, *left)]
        for i in range(1, k + 1):
            shapes.append(L(*apex, 220 * i / (k + 1), 170))
        for j in range(1, m + 1):
            y = 170 * j / (m + 1)
            shapes.append(L(110 - 110 * y / 170, y, 110 + 110 * y / 170, y))
        yield f"cev{k}{m}", shapes


def _two_vertex_figures():
    """Lines from both base corners to the opposite sides."""
    apex, left, right = (115, 0), (0, 175), (230, 175)
    for k, m in ((1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3)):
        shapes = [P(*apex, *right, *left)]
        for i in range(1, k + 1):
            f = i / (k + 1)
            shapes.append(L(*left, apex[0] + (right[0] - apex[0]) * f, apex[1] + (right[1] - apex[1]) * f))
        for j in range(1, m + 1):
            f = j / (m + 1)
            shapes.append(L(*right, apex[0] + (left[0] - apex[0]) * f, apex[1] + (left[1] - apex[1]) * f))
        yield f"two{k}{m}", shapes


def _square_figures():
    """A square with some of its diagonals, middle lines and inner shapes."""
    s = 190
    parts = {
        "a": L(0, 0, s, s), "b": L(s, 0, 0, s), "h": L(0, s / 2, s, s / 2), "v": L(s / 2, 0, s / 2, s),
        "d": P(s / 2, 0, s, s / 2, s / 2, s, 0, s / 2),
    }
    for n in range(1, 6):
        for chosen in itertools.combinations("abhvd", n):
            yield "sq" + "".join(chosen), [R(0, 0, s, s)] + [parts[c] for c in chosen]


def _row_figures():
    """Boxes side by side, each with diagonals, with or without a middle line."""
    for n, style in itertools.product(range(1, 5), ("x", "xh", "one", "zig", "xv")):
        w, h = min(95, 250 // n), 85
        if style == "xv" and n > 2:
            continue
        shapes = [R(0, 0, n * w, h)] + [L(i * w, 0, i * w, h) for i in range(1, n)]
        for i in range(n):
            x = i * w
            if style in ("x", "xh", "xv"):
                shapes += [L(x, 0, x + w, h), L(x + w, 0, x, h)]
            elif style == "one":
                shapes.append(L(x, h, x + w, 0))
            else:
                shapes.append(L(x, h, x + w, 0) if i % 2 == 0 else L(x, 0, x + w, h))
            if style == "xv":
                shapes.append(L(x + w / 2, 0, x + w / 2, h))
        if style == "xh":
            shapes.append(L(0, h / 2, n * w, h / 2))
        yield f"row{n}{style}", shapes


def _house_figures():
    """A triangle on top of a square."""
    base = [P(0, 90, 90, 0, 180, 90), R(0, 90, 180, 140)]
    extras = {
        "a": L(0, 90, 180, 230), "b": L(180, 90, 0, 230), "v": L(90, 0, 90, 230), "h": L(0, 160, 180, 160),
    }
    for n in range(1, 5):
        for chosen in itertools.combinations("abvh", n):
            yield "house" + "".join(chosen), base + [extras[c] for c in chosen]


def _median_figures():
    apex, left, right = (110, 0), (0, 180), (220, 180)

    def mid(p, q):
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    medians = {"p": L(*apex, *mid(left, right)), "q": L(*left, *mid(apex, right)), "r": L(*right, *mid(apex, left))}
    inner = [mid(apex, left), mid(apex, right), mid(left, right)]
    middle = P(*[v for p in inner for v in p])
    for n in range(0, 4):
        for chosen in itertools.combinations("pqr", n):
            outer = [P(*apex, *right, *left), middle]
            yield "mid" + "".join(chosen), outer + [medians[c] for c in chosen]


def _triangle_questions(bank, rng, wanted):
    bank.area = "r_figures"
    seen = set()
    candidates = []
    for name, shapes in itertools.chain(_cevian_figures(), _two_vertex_figures(), _square_figures(),
                                        _row_figures(), _house_figures(), _median_figures()):
        found = triangles_in(shapes)
        if not found or not 4 <= len(found) <= 60:
            continue
        # A mirrored or turned copy of a figure is the same puzzle.
        key = (len(found), tuple(sorted(round(_area(t) / 40) for t in found)))
        if key in seen:
            continue
        seen.add(key)
        candidates.append((name, shapes, found))
    rng.shuffle(candidates)
    stems = [("How many triangles are there in the figure?", "आकृति में कुल कितने त्रिभुज हैं?"),
             ("Count the triangles in the given figure.", "दी गई आकृति में त्रिभुजों की संख्या ज्ञात कीजिए।")]
    added = 0
    for name, shapes, found in candidates:
        if added >= wanted:
            break
        n = len(found)
        parts, sizes = _by_size(found)
        if name.startswith("cev"):
            k, m = int(name[3]), int(name[4])
            base = (k + 2) * (k + 1) // 2
            assert n == base * (m + 1), (name, n)
            if k == 0:
                en = f"The base closes one triangle and each of the {m} lines parallel to it closes one more: {n}."
                hi = f"आधार से एक त्रिभुज बनता है और उसके समांतर {m} रेखाओं में से हर एक से एक और: {n}।"
            else:
                en = f"Any two of the {k + 2} lines from the top make a triangle with the base, {base} in all."
                hi = f"शीर्ष से निकली {k + 2} रेखाओं में से कोई भी दो, आधार के साथ एक त्रिभुज बनाती हैं: कुल {base}।"
                if m:
                    said = f"{m} parallel lines repeat" if m > 1 else "parallel line repeats"
                    en += f" The {said} them: {base} × {m + 1} = {n}."
                    hi += f" {m} समांतर रेखाओं पर यही दोहराता है: {base} × {m + 1} = {n}।"
        elif sizes > 1:
            en = f"Count them size by size, smallest first: {parts} = {n}."
            hi = f"इन्हें आकार के अनुसार, सबसे छोटे से गिनें: {parts} = {n}।"
        else:
            en = f"All the triangles are of one size and there are {n} of them."
            hi = f"सभी त्रिभुज एक ही आकार के हैं और इनकी संख्या {n} है।"
        stem = stems[added % len(stems)]
        added += bank.add(rng, stem[0], stem[1], str(n), [str(v) for v in _near(rng, n, 2 if n > 12 else 1, 2)],
                          en, hi, difficulty=1 if n < 10 else 2 if n < 24 else 3,
                          visual={"fig": fig(*shapes)})


def _connected(cells):
    seen, todo = set(), [next(iter(cells))]
    while todo:
        x, y = todo.pop()
        if (x, y) in cells and (x, y) not in seen:
            seen.add((x, y))
            todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return len(seen) == len(cells)


def _cell_shapes(cells, size):
    edges = set()
    for x, y in cells:
        edges |= {((x, y), (x + 1, y)), ((x, y + 1), (x + 1, y + 1)),
                  ((x, y), (x, y + 1)), ((x + 1, y), (x + 1, y + 1))}
    return [L(a * size, b * size, c * size, d * size) for (a, b), (c, d) in sorted(edges)], edges


def _blocks(cells, edges, cols, rows):
    """{(width, height): how many} rectangles made wholly of cells.

    Returns None if the drawn lines also outline a rectangle with a gap inside it."""
    out = {}
    for x, y, w, h in itertools.product(range(cols), range(rows), range(1, cols + 1), range(1, rows + 1)):
        if x + w > cols or y + h > rows:
            continue
        full = all((i, j) in cells for i in range(x, x + w) for j in range(y, y + h))
        outlined = (all(((i, y), (i + 1, y)) in edges and ((i, y + h), (i + 1, y + h)) in edges
                        for i in range(x, x + w))
                    and all(((x, j), (x, j + 1)) in edges and ((x + w, j), (x + w, j + 1)) in edges
                            for j in range(y, y + h)))
        if full != outlined:
            return None
        if full:
            out[(w, h)] = out.get((w, h), 0) + 1
    return out


def _polyominoes(rng, cols, rows, number):
    """Random connected shapes of cells that fill their cols × rows frame."""
    everything = [(x, y) for x in range(cols) for y in range(rows)]
    seen = set()
    for _ in range(number * 40):
        cells = set(rng.sample(everything, rng.randint(max(4, cols * rows // 2), cols * rows)))
        if not _connected(cells) or {x for x, _ in cells} != set(range(cols)) or {y for _, y in cells} != set(range(rows)):
            continue
        key = min(repr(sorted((cols - 1 - x if fx else x, rows - 1 - y if fy else y) for x, y in cells))
                  for fx in (0, 1) for fy in (0, 1))
        if key in seen:
            continue
        seen.add(key)
        yield cells
        if len(seen) >= number:
            return


def _square_and_rectangle_questions(bank, rng, squares, rectangles):
    bank.area = "r_figures"
    for kind, wanted in (("sq", squares), ("rect", rectangles)):
        added = 0
        frames = [(3, 3), (4, 3), (3, 4), (4, 4), (5, 3), (2, 3), (3, 2), (5, 4)]
        shapes_by_frame = {f: list(_polyominoes(rng, *f, 60)) for f in frames}
        used = set()
        turn = 0
        while added < wanted:
            cols, rows = frames[turn % len(frames)]
            turn += 1
            pool = shapes_by_frame[(cols, rows)]
            if not pool:
                if not any(shapes_by_frame.values()):
                    break
                continue
            cells = pool.pop()
            size = 46 if max(cols, rows) <= 4 else 40
            shapes, edges = _cell_shapes(cells, size)
            blocks = _blocks(cells, edges, cols, rows)
            if blocks is None:
                continue
            if kind == "sq":
                sizes = {w: n for (w, h), n in blocks.items() if w == h}
                n = sum(sizes.values())
                if len(sizes) < 2 or (n, cols, rows) in used:
                    continue
                parts = " + ".join(f"{sizes[k]} ({k}×{k})" for k in sorted(sizes))
                q = ("How many squares of all sizes are there in the figure?",
                     "आकृति में सभी आकार के कुल कितने वर्ग हैं?")
                e = (f"Count by size: {parts} = {n}.", f"आकार के अनुसार गिनें: {parts} = {n}।")
            else:
                n = sum(blocks.values())
                if (n, cols, rows) in used or not 8 <= n <= 90:
                    continue
                square = sum(v for (w, h), v in blocks.items() if w == h)
                q = ("How many rectangles (squares included) are there in the figure?",
                     "आकृति में कुल कितने आयत (वर्ग सहित) हैं?")
                e = (f"{square} of them are squares and {n - square} are not: {square} + {n - square} = {n}.",
                     f"इनमें {square} वर्ग हैं और {n - square} वर्ग नहीं हैं: {square} + {n - square} = {n}।")
            used.add((n, cols, rows))
            added += bank.add(rng, q[0], q[1], str(n), [str(v) for v in _near(rng, n, 1 if n < 15 else 2, 2)],
                              e[0], e[1], difficulty=2, visual={"fig": fig(*shapes)})


# =============================================================== Venn diagrams

def _inside(shape, p):
    if shape[0] == "c":
        return math.dist(p, shape[1:3]) < shape[3]
    pts = list(zip(shape[1::2], shape[2::2]))
    hit = False
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def _to_edge(shape, p):
    if shape[0] == "c":
        return abs(math.dist(p, shape[1:3]) - shape[3])
    pts = list(zip(shape[1::2], shape[2::2]))
    best = 1e9
    for a, b in zip(pts, pts[1:] + pts[:1]):
        across, along, length = _foot(p, a, b)
        best = min(best, across if 0 <= along <= length else min(math.dist(p, a), math.dist(p, b)))
    return best


def _label_points(shapes):
    """For each of the seven regions of three shapes, the roomiest point to write in."""
    best = {}
    for x, y in itertools.product(range(-10, 270, 3), range(-10, 260, 3)):
        member = tuple(_inside(s, (x, y)) for s in shapes)
        if any(member):
            room = min(_to_edge(s, (x, y)) for s in shapes)
            if room > best.get(member, (0, None))[0]:
                best[member] = (room, (x, y))
    assert len(best) == 7 and min(r for r, _ in best.values()) >= 9, best
    return {m: p for m, (_, p) in best.items()}


# Region order: A only, B only, C only, AB, AC, BC, ABC.
REGIONS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]

_THEMES = [
    ("people who play", "लोग जो खेलते हैं", [("Cricket", "क्रिकेट"), ("Hockey", "हॉकी"), ("Football", "फ़ुटबॉल")]),
    ("people who read", "लोग जो पढ़ते हैं", [("Hindi", "हिंदी"), ("English", "अंग्रेज़ी"), ("Urdu", "उर्दू")]),
    ("students who passed in", "छात्र जो उत्तीर्ण हुए", [("Maths", "गणित"), ("Science", "विज्ञान"), ("History", "इतिहास")]),
    ("people who drink", "लोग जो पीते हैं", [("Tea", "चाय"), ("Coffee", "कॉफ़ी"), ("Milk", "दूध")]),
    ("farmers who grow", "किसान जो उगाते हैं", [("Wheat", "गेहूँ"), ("Rice", "धान"), ("Maize", "मक्का")]),
    ("youths who like", "युवा जो पसंद करते हैं", [("Music", "संगीत"), ("Dance", "नृत्य"), ("Painting", "चित्रकला")]),
    ("villagers who own", "ग्रामीण जिनके पास हैं", [("Cows", "गाय"), ("Goats", "बकरी"), ("Sheep", "भेड़")]),
]


def _venn_asks(names):
    """(English, Hindi, regions to add up)."""
    (a, ah), (b, bh), (c, ch) = names
    return [
        (f"only {a}", f"केवल {ah}", [0]), (f"only {b}", f"केवल {bh}", [1]), (f"only {c}", f"केवल {ch}", [2]),
        ("exactly two of the three", "तीनों में से ठीक दो", [3, 4, 5]),
        ("at least two of the three", "तीनों में से कम से कम दो", [3, 4, 5, 6]),
        ("exactly one of the three", "तीनों में से ठीक एक", [0, 1, 2]),
        (f"{a} and {b} but not {c}", f"{ah} और {bh}, पर {ch} नहीं", [3]),
        (f"{a} and {c} but not {b}", f"{ah} और {ch}, पर {bh} नहीं", [4]),
        (f"{b} and {c} but not {a}", f"{bh} और {ch}, पर {ah} नहीं", [5]),
        (f"{a} but not {b}", f"{ah}, पर {bh} नहीं", [0, 4]),
        (f"{a} or {b} but not {c}", f"{ah} या {bh}, पर {ch} नहीं", [0, 1, 3]),
        ("at least one of the three", "तीनों में से कम से कम एक", list(range(7))),
        (f"{a} (with or without the others)", f"{ah} (अन्य के साथ या बिना)", [0, 3, 4, 6]),
    ]


def _venn_questions(bank, rng, wanted):
    bank.area = "r_venn"
    circles = [C(75, 75, 68), C(167, 75, 68), C(121, 150, 68)]
    spots = _label_points(circles)
    added = turn = 0
    while added < wanted and turn < wanted * 3:
        lead_en, lead_hi, names = _THEMES[turn % len(_THEMES)]
        asks = _venn_asks(names)
        en, hi, take = asks[(turn * 5 + turn // len(_THEMES)) % len(asks)]
        turn += 1
        values = rng.sample(range(3, 46), 7)
        ans = sum(values[i] for i in take)
        shapes = list(circles)
        shapes += [T(*spots[r], str(v), 17) for r, v in zip(REGIONS, values)]
        shapes += [T(38, -4, names[0], 16, "c"), T(204, -4, names[1], 16, "c"), T(121, 232, names[2], 16, "c")]
        if len(take) == 1:
            wrong = rng.sample([v for v in values if v != ans], 4)
            e = (f"Only the matching region counts, and it holds {ans}.",
                 f"केवल संबंधित भाग गिना जाता है, जिसमें {ans} है।")
        else:
            wrong = {sum(values[i] for i in other) for _, _, other in asks} - {ans}
            wrong = rng.sample(sorted(wrong), 4) + _near(rng, ans, 2)
            work = " + ".join(str(values[i]) for i in take)
            e = (f"Add the matching regions: {work} = {ans}.", f"संबंधित भागों को जोड़ें: {work} = {ans}।")
        added += bank.add(
            rng, f"The diagram shows the number of {lead_en} three things. How many are in: {en}?",
            f"आरेख में {lead_hi}, उनकी संख्या दिखाई गई है। इनकी संख्या कितनी है: {hi}?",
            str(ans), [str(v) for v in wrong], e[0], e[1], difficulty=1 if len(take) == 1 else 2,
            visual={"fig": fig(*shapes)})


_SHAPE_LAYOUTS = [
    [P(10, 70, 190, 70, 190, 165, 10, 165), C(150, 110, 72), P(105, 0, 210, 208, 0, 208)],
    [C(95, 105, 80), P(80, 40, 235, 40, 235, 165, 80, 165), P(150, 10, 250, 215, 45, 215)],
]
_SHAPE_THEMES = [
    (("rectangle", "आयत"), ("circle", "वृत्त"), ("triangle", "त्रिभुज"),
     ("men", "पुरुष"), ("educated", "शिक्षित"), ("urban", "शहरी")),
    (("rectangle", "आयत"), ("circle", "वृत्त"), ("triangle", "त्रिभुज"),
     ("teachers", "शिक्षक"), ("singers", "गायक"), ("women", "महिलाएँ")),
    (("rectangle", "आयत"), ("circle", "वृत्त"), ("triangle", "त्रिभुज"),
     ("doctors", "डॉक्टर"), ("players", "खिलाड़ी"), ("married persons", "विवाहित व्यक्ति")),
    (("rectangle", "आयत"), ("circle", "वृत्त"), ("triangle", "त्रिभुज"),
     ("farmers", "किसान"), ("graduates", "स्नातक"), ("young persons", "युवा")),
]


def _shape_venn_questions(bank, rng, wanted):
    bank.area = "r_venn"
    layouts = [(shapes, _label_points(shapes)) for shapes in _SHAPE_LAYOUTS]
    added = turn = 0
    while added < wanted and turn < wanted * 3:
        shapes, spots = layouts[turn % 2]
        kinds = _SHAPE_THEMES[(turn // 2) % len(_SHAPE_THEMES)]
        names = kinds[3:]
        take_index = (turn * 3 + turn // 8) % 7
        turn += 1
        member = REGIONS[take_index]
        values = rng.sample(range(2, 30), 7)
        ans = values[take_index]
        yes = [n for n, m in zip(names, member) if m]
        no = [n for n, m in zip(names, member) if not m]
        en = " and ".join(n[0] for n in yes) + (" but not " + " or ".join(n[0] for n in no) if no else "")
        hi = " और ".join(n[1] for n in yes) + (", पर " + " या ".join(n[1] for n in no) + " नहीं" if no else "")
        if not no:
            en, hi = "all three: " + en, "तीनों: " + hi
        key_en = ", ".join(f"the {s[0]} stands for {n[0]}" for s, n in zip(kinds[:3], names))
        key_hi = ", ".join(f"{s[1]} {n[1]} को" for s, n in zip(kinds[:3], names))
        drawing = list(shapes) + [T(*spots[r], str(v), 16) for r, v in zip(REGIONS, values)]
        added += bank.add(
            rng, f"In the diagram {key_en}. Which number shows those who are {en}?",
            f"आरेख में {key_hi} दर्शाता है। कौन सी संख्या उन्हें दिखाती है जो हैं: {hi}?",
            str(ans), [str(v) for v in values if v != ans],
            f"The region matching this description holds {ans}.",
            f"इस विवरण से मेल खाते भाग में {ans} है।", difficulty=2, visual={"fig": fig(*drawing)})


# How three groups can be related, each drawn in a 150 × 110 frame.
RELATIONS = {
    "chain": [C(75, 55, 50), C(75, 62, 34), C(75, 70, 17)],
    "two_in_one": [C(75, 55, 52), C(51, 55, 20), C(99, 55, 20)],
    "apart": [C(28, 40, 24), C(122, 40, 24), C(75, 80, 24)],
    "in_and_apart": [C(52, 55, 46), C(52, 60, 22), C(128, 55, 22)],
    "overlap": [C(58, 42, 34), C(92, 42, 34), C(75, 70, 34)],
    "overlap_in_one": [C(75, 55, 53), C(60, 55, 26), C(90, 55, 26)],
    "inside_and_cross": [C(58, 55, 48), C(62, 55, 22), C(102, 55, 36)],
    "cross_and_apart": [C(38, 55, 33), C(74, 55, 33), C(131, 55, 17)],
}

_TRIPLES = {
    "chain": ["India|भारत, Uttarakhand|उत्तराखंड, Dehradun|देहरादून", "Asia|एशिया, India|भारत, Kerala|केरल",
              "Animals|जानवर, Mammals|स्तनधारी, Cows|गाय", "Polygons|बहुभुज, Quadrilaterals|चतुर्भुज, Squares|वर्ग",
              "Plants|पौधे, Trees|पेड़, Mango trees|आम के पेड़", "Fruits|फल, Citrus fruits|खट्टे फल, Lemons|नींबू",
              "Numbers|संख्याएँ, Even numbers|सम संख्याएँ, Multiples of 4|4 के गुणज"],
    "two_in_one": ["Animals|जानवर, Dogs|कुत्ते, Cats|बिल्लियाँ", "Flowers|फूल, Roses|गुलाब, Lotuses|कमल",
                   "Furniture|फ़र्नीचर, Tables|मेज़, Chairs|कुर्सी", "Birds|पक्षी, Parrots|तोते, Crows|कौवे",
                   "Metals|धातुएँ, Iron|लोहा, Copper|ताँबा", "Vehicles|वाहन, Buses|बसें, Trucks|ट्रक",
                   "Planets|ग्रह, Mars|मंगल, Venus|शुक्र"],
    "apart": ["Dogs|कुत्ते, Cats|बिल्लियाँ, Cows|गाय", "Tables|मेज़, Rivers|नदियाँ, Clouds|बादल",
              "Triangles|त्रिभुज, Circles|वृत्त, Squares|वर्ग", "Roses|गुलाब, Stones|पत्थर, Chairs|कुर्सी",
              "Lions|शेर, Elephants|हाथी, Deer|हिरण"],
    "in_and_apart": ["Birds|पक्षी, Sparrows|गौरैया, Dogs|कुत्ते", "Fruits|फल, Mangoes|आम, Potatoes|आलू",
                     "Vehicles|वाहन, Cars|कार, Books|पुस्तकें", "Metals|धातुएँ, Gold|सोना, Plastic|प्लास्टिक",
                     "Insects|कीट, Ants|चींटियाँ, Frogs|मेंढक", "Trees|पेड़, Deodar|देवदार, Snakes|साँप"],
    "overlap": ["Teachers|शिक्षक, Women|महिलाएँ, Singers|गायक", "Doctors|डॉक्टर, Men|पुरुष, Athletes|खिलाड़ी",
                "Students|छात्र, Girls|लड़कियाँ, Dancers|नर्तक", "Farmers|किसान, Graduates|स्नातक, Women|महिलाएँ",
                "Lawyers|वकील, Writers|लेखक, Men|पुरुष", "Poets|कवि, Painters|चित्रकार, Teachers|शिक्षक"],
    "overlap_in_one": ["Human beings|मनुष्य, Teachers|शिक्षक, Singers|गायक",
                       "Human beings|मनुष्य, Women|महिलाएँ, Doctors|डॉक्टर",
                       "Animals|जानवर, Pets|पालतू पशु, Mammals|स्तनधारी",
                       "Numbers|संख्याएँ, Even numbers|सम संख्याएँ, Prime numbers|अभाज्य संख्याएँ",
                       "Vehicles|वाहन, Cars|कार, Red vehicles|लाल वाहन"],
    "inside_and_cross": ["Women|महिलाएँ, Mothers|माताएँ, Doctors|डॉक्टर", "Men|पुरुष, Fathers|पिता, Engineers|इंजीनियर",
                         "Women|महिलाएँ, Sisters|बहनें, Teachers|शिक्षक", "Men|पुरुष, Brothers|भाई, Players|खिलाड़ी",
                         "Women|महिलाएँ, Wives|पत्नियाँ, Officers|अधिकारी"],
    "cross_and_apart": ["Students|छात्र, Players|खिलाड़ी, Chairs|कुर्सी", "Teachers|शिक्षक, Writers|लेखक, Tables|मेज़",
                        "Men|पुरुष, Singers|गायक, Rivers|नदियाँ", "Women|महिलाएँ, Lawyers|वकील, Mountains|पर्वत",
                        "Doctors|डॉक्टर, Authors|रचनाकार, Trees|पेड़"],
}

_WHY = {
    "chain": ("each group lies wholly inside the one before it", "हर समूह अपने से पहले वाले के पूरी तरह भीतर है"),
    "two_in_one": ("the last two are separate and both lie inside the first", "अंतिम दो अलग-अलग हैं और दोनों पहले के भीतर हैं"),
    "apart": ("no member of one group belongs to another", "किसी भी समूह का कोई सदस्य दूसरे में नहीं है"),
    "in_and_apart": ("the second lies inside the first and the third is separate",
                     "दूसरा पहले के भीतर है और तीसरा अलग है"),
    "overlap": ("any two of them, and all three, can have members in common",
                "इनमें से किन्हीं दो या तीनों के सदस्य साझा हो सकते हैं"),
    "overlap_in_one": ("the last two lie inside the first and share some members",
                       "अंतिम दो पहले के भीतर हैं और कुछ सदस्य साझा करते हैं"),
    "inside_and_cross": ("the second lies inside the first, and the third shares members with both",
                         "दूसरा पहले के भीतर है, और तीसरा दोनों के साथ सदस्य साझा करता है"),
    "cross_and_apart": ("the first two share some members and the third is separate",
                        "पहले दो कुछ सदस्य साझा करते हैं और तीसरा अलग है"),
}


def _relation_questions(bank, rng):
    bank.area = "r_venn"
    kinds = list(RELATIONS)
    rows = [(kind, [w.strip().split("|") for w in line.split(",")]) for kind, lines in _TRIPLES.items() for line in lines]
    rng.shuffle(rows)
    for i, (kind, words) in enumerate(rows):
        en = ", ".join(w[0] for w in words)
        hi = ", ".join(w[1] for w in words)
        why_en, why_hi = _WHY[kind]
        others = [k for k in kinds if k != kind]
        if i % 2 == 0:  # pick the diagram for the words
            drawings = [fig(*RELATIONS[k], scale=1.0) for k in [kind] + rng.sample(others, 3)]
            bank.add_drawn(rng, f"Which diagram best shows the relation between: {en}?",
                           f"कौन सा आरेख इनके बीच का संबंध सबसे अच्छी तरह दर्शाता है: {hi}?", drawings,
                           f"<ans> is right: {why_en}.", f"<ans> सही है: {why_hi}।", difficulty=2)
        else:  # pick the words for the diagram
            wrong = []
            for other in rng.sample(others, 3):
                line = rng.choice([w for k, w in rows if k == other])
                wrong.append((", ".join(w[0] for w in line), ", ".join(w[1] for w in line)))
            bank.add(rng, "Which group of three is best shown by this diagram?",
                     "यह आरेख तीन के किस समूह को सबसे अच्छी तरह दर्शाता है?", (en, hi), wrong,
                     f"In {en}, {why_en}.", f"{hi} में {why_hi}।", difficulty=2,
                     visual={"fig": fig(*RELATIONS[kind], scale=1.2)})


# =============================================================== missing numbers

def _unique_answer(rules, examples, question):
    """The set of answers given by every rule that fits all the worked examples."""
    out = set()
    for rule in rules:
        try:
            if all(rule(*inputs) == result for inputs, result in examples):
                out.add(rule(*question))
        except ZeroDivisionError:
            pass
    return out


def _half(v):
    return v // 2 if v % 2 == 0 else None


_PAIR_RULES = {
    "a + b": lambda a, b: a + b, "a × b": lambda a, b: a * b, "a − b": lambda a, b: a - b,
    "a × b + a": lambda a, b: a * b + a, "a × b + b": lambda a, b: a * b + b, "(a + b) × 2": lambda a, b: (a + b) * 2,
    "a² + b": lambda a, b: a * a + b, "a × b − (a + b)": lambda a, b: a * b - (a + b),
    "a² + b²": lambda a, b: a * a + b * b, "a² − b²": lambda a, b: a * a - b * b,
    "(a × b) ÷ 2": lambda a, b: _half(a * b), "2 × a + b": lambda a, b: 2 * a + b, "a + 2 × b": lambda a, b: a + 2 * b,
    "a × b + 1": lambda a, b: a * b + 1, "a × b − 1": lambda a, b: a * b - 1, "(a − b)²": lambda a, b: (a - b) ** 2,
}
_TRIPLE_RULES = {
    "a + b + c": lambda a, b, c: a + b + c, "a × b + c": lambda a, b, c: a * b + c,
    "a × b − c": lambda a, b, c: a * b - c, "(a + b) × c": lambda a, b, c: (a + b) * c,
    "a + b × c": lambda a, b, c: a + b * c, "a × c + b": lambda a, b, c: a * c + b,
    "(a + b + c) × 2": lambda a, b, c: (a + b + c) * 2, "a × b × c": lambda a, b, c: a * b * c,
    "a² + b² + c²": lambda a, b, c: a * a + b * b + c * c, "(a × b) + (b × c)": lambda a, b, c: a * b + b * c,
}
_CROSS_RULES = {
    "top + left + right + bottom": lambda t, l, r, b: t + l + r + b,
    "top × bottom + left × right": lambda t, l, r, b: t * b + l * r,
    "top × bottom − left × right": lambda t, l, r, b: t * b - l * r,
    "left × right − top × bottom": lambda t, l, r, b: l * r - t * b,
    "left × right + top + bottom": lambda t, l, r, b: l * r + t + b,
    "top × bottom + left + right": lambda t, l, r, b: t * b + l + r,
    "(top + bottom) × (left + right)": lambda t, l, r, b: (t + b) * (l + r),
    "(top + left + right + bottom) ÷ 2": lambda t, l, r, b: _half(t + l + r + b),
    "(left + right) − (top + bottom)": lambda t, l, r, b: l + r - t - b,
    "(top + bottom) × 2 + left + right": lambda t, l, r, b: (t + b) * 2 + l + r,
}


def _puzzle(rng, rules, name, width, high, sets):
    """Numbers for worked examples plus one question that only one answer fits."""
    for _ in range(400):
        rows = [tuple(rng.randint(2, high) for _ in range(width)) for _ in range(sets + 1)]
        results = [rules[name](*r) for r in rows]
        if any(v is None or v <= 0 or v > 500 for v in results) or len(set(results)) < len(results):
            continue
        examples = list(zip(rows[:-1], results[:-1]))
        if _unique_answer(rules.values(), examples, rows[-1]) == {results[-1]}:
            return rows, results
    return None


def _crosses(rows, results):
    shapes = []
    for i, ((t, l, r, b), c) in enumerate(zip(rows, results)):
        x, w, h = i * 118, 34, 34
        shapes += [R(x + w, 0, w, h), R(x, h, w, h), R(x + w, h, w, h), R(x + 2 * w, h, w, h), R(x + w, 2 * h, w, h)]
        for cx, cy, v in ((1.5, .5, t), (.5, 1.5, l), (1.5, 1.5, c if i < 2 else "?"), (2.5, 1.5, r), (1.5, 2.5, b)):
            shapes.append(T(x + cx * w, cy * h, str(v), 15))
    return shapes


def _triangles(rows, results):
    shapes = []
    for i, ((a, b, c), inner) in enumerate(zip(rows, results)):
        x = i * 112
        shapes += [P(x + 45, 0, x + 90, 78, x, 78), T(x + 12, 34, str(a), 15), T(x + 78, 34, str(b), 15),
                   T(x + 45, 93, str(c), 15), T(x + 45, 54, str(inner) if i < 2 else "?", 16)]
    return shapes


def _circles(rows, results):
    shapes = []
    for i, ((a, b), top) in enumerate(zip(rows, results)):
        cx, cy, r = 50 + i * 112, 50, 48
        shapes += pie(cx, cy, r, [120, 120, 120], -150)
        shapes += [T(cx, cy - 24, str(top) if i < 2 else "?", 16), T(cx - 21, cy + 16, str(a), 15),
                   T(cx + 21, cy + 16, str(b), 15)]
    return shapes


def _rule_hi(rule):
    return rule.replace("top", "ऊपर").replace("bottom", "नीचे").replace("left", "बायाँ").replace("right", "दायाँ")


def _missing_questions(bank, rng, per_kind):
    bank.area = "r_missing"
    stems = ("Which number replaces the question mark?", "प्रश्नवाचक चिह्न (?) के स्थान पर कौन सी संख्या आएगी?")

    def post(shapes, rule_en, rule_hi, work, ans, wrong, visual=None):
        step = max(1, ans // 20)
        return bank.add(rng, stems[0], stems[1], str(ans),
                        [str(v) for v in wrong if v > 0 and v != ans] + [str(v) for v in _near(rng, ans, step)],
                        f"Rule: {rule_en}. So {work} = {ans}.", f"नियम: {rule_hi}। अतः {work} = {ans}।",
                        difficulty=2, visual=visual or {"fig": fig(*shapes)})

    for draw, rules, width, high, sets, label_en, label_hi in (
            (_crosses, _CROSS_RULES, 4, 12, 2, "middle number = {}", "बीच की संख्या = {}"),
            (_triangles, _TRIPLE_RULES, 3, 9, 2, "with a and b on the sides and c below, inside = {}",
             "भुजाओं पर a, b और नीचे c हो तो भीतर = {}"),
            (_circles, _PAIR_RULES, 2, 12, 2, "with a and b below, the top number = {}",
             "नीचे a, b हों तो ऊपर की संख्या = {}")):
        names = list(rules)
        added = turn = 0
        while added < per_kind and turn < per_kind * 4:
            name = names[turn % len(names)]
            turn += 1
            made = _puzzle(rng, rules, name, width, high, sets)
            if not made:
                continue
            rows, results = made
            ans = results[-1]
            keys = ("top", "left", "right", "bottom") if draw is _crosses else ("a", "b", "c")[:width]
            expression = name
            for key, value in zip(keys, rows[-1]):
                expression = _replace_word(expression, key, str(value))
            work = expression
            wrong = [f(*rows[-1]) for f in rules.values()]
            wrong = [v for v in wrong if v is not None]
            added += post(draw(rows, results), label_en.format(name),
                          label_hi.format(_rule_hi(name) if draw is _crosses else name), work, ans,
                          rng.sample(wrong, min(4, len(wrong))))

    # A table in which each row follows the same rule.
    names = list(_PAIR_RULES)
    added = turn = 0
    while added < per_kind and turn < per_kind * 4:
        name = names[(turn * 7 + 3) % len(names)]
        turn += 1
        made = _puzzle(rng, _PAIR_RULES, name, 2, 12, 2)
        if not made:
            continue
        rows, results = made
        ans = results[-1]
        cells = [[str(a), str(b), str(r)] for (a, b), r in zip(rows, results)]
        cells[-1][2] = "?"
        work = _replace_word(_replace_word(name, "a", str(rows[-1][0])), "b", str(rows[-1][1]))
        wrong = [f(*rows[-1]) for f in _PAIR_RULES.values()]
        added += post(None, f"in each row, third = {name} (a, b are the first two numbers)",
                      f"हर पंक्ति में तीसरी संख्या = {name} (a, b पहली दो संख्याएँ हैं)", work, ans,
                      rng.sample([v for v in wrong if v is not None], 4),
                      visual={"tbl": {"r": cells, "h": 0}})

    # Numbers going round a wheel.
    added = turn = 0
    while added < per_kind and turn < per_kind * 4:
        turn += 1
        k, c, start = rng.choice([2, 2, 2, 3]), rng.choice([-2, -1, 1, 2, 3, 4, 5]), rng.randint(2, 7)
        values = [start]
        while len(values) < 6:
            values.append(values[-1] * k + c)
        if min(values) <= 0 or values[-1] > 700 or len(set(values)) < 6:
            continue
        shapes = pie(90, 90, 88, [60] * 6, -90)
        for i, v in enumerate(values):
            shapes.append(T(*polar(90, 90, 58, -60 + 60 * i), str(v) if i < 5 else "?", 15))
        ans = values[-1]
        sign = f"+ {c}" if c > 0 else f"− {-c}"
        added += post(shapes, f"going clockwise, each number = the one before × {k} {sign}",
                      f"घड़ी की दिशा में हर संख्या = पिछली संख्या × {k} {sign}", f"{values[-2]} × {k} {sign}", ans,
                      [values[-2] * k, values[-2] * k - c, values[-2] + (values[-2] - values[-3])])


def _replace_word(text, word, value):
    return re.sub(rf"(?<![A-Za-z]){word}(?![A-Za-z])", value, text)


# =============================================================== dice and cube nets

_AXES = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


# The 24 ways a corner can face us: (top, left, right) face directions.
_CORNERS = [(t, l, r) for t, l, r in itertools.permutations(range(6), 3) if _cross(_AXES[l], _AXES[r]) == _AXES[t]]


def _all_dice():
    """Every different die: direction index -> number, with the views it can show."""
    seen, out = set(), []
    for faces in itertools.permutations(range(1, 7)):
        views = frozenset((faces[t], faces[l], faces[r]) for t, l, r in _CORNERS)
        if views in seen:
            continue
        seen.add(views)
        opposite = {faces[i]: faces[i ^ 1] for i in range(6)}
        out.append((views, opposite))
    assert len(out) == 30
    return out


def _die(x, view, name):
    top, left, right = view
    u, v = 34, 27
    return [P(x, 0, x + u, v, x + u, v + 40, x, 2 * v + 40, x - u, v + 40, x - u, v),
            L(x - u, v, x, 2 * v, x + u, v), L(x, 2 * v, x, 2 * v + 40),
            T(x, 29, str(top), 17), T(x - 17, 62, str(left), 17), T(x + 17, 62, str(right), 17),
            T(x, 112, name, 15)]


def _dice_questions(bank, rng, wanted):
    bank.area = "r_cube"
    dice = _all_dice()
    added = turn = 0
    used = set()
    while added < wanted and turn < wanted * 40:
        turn += 1
        views_of_die, opposite = rng.choice(dice)
        count = 2 if turn % 3 else 3
        views = rng.sample(sorted(views_of_die), count)
        if len({frozenset(v) for v in views}) < count:
            continue
        target = rng.randint(1, 6)
        fits = [opp for all_views, opp in dice if all(v in all_views for v in views)]
        answers = {opp[target] for opp in fits}
        if len(answers) != 1 or frozenset(views) in used:
            continue
        used.add(frozenset(views))
        ans = answers.pop()
        neighbours = sorted({n for v in views if target in v for n in v} - {target})
        shapes = []
        for i, view in enumerate(views):
            shapes += _die(34 + i * 98, view, ["(i)", "(ii)", "(iii)"][i])
        if len(neighbours) == 4:
            en = (f"{target} touches {', '.join(map(str, neighbours))}, so none of these is opposite to it. "
                  f"The only number left is {ans}.")
            hi = (f"{target} की आसन्न संख्याएँ {', '.join(map(str, neighbours))} हैं, अतः इनमें से कोई उसके विपरीत "
                  f"नहीं है। बची संख्या {ans} है।")
        else:
            en = (f"Turn the dice so that a face they share lines up and follow the other faces round it: "
                  f"the face opposite to {target} is {ans}.")
            hi = (f"दोनों पासों के साझा फलक को मिलाकर शेष फलकों को क्रम से देखें: {target} के विपरीत {ans} है।")
        added += bank.add(rng, f"These are different views of the same die. Which number is opposite to {target}?",
                          f"ये एक ही पासे की अलग-अलग स्थितियाँ हैं। {target} के विपरीत फलक पर कौन सी संख्या है?",
                          str(ans), [str(n) for n in range(1, 7) if n not in (ans, target)], en, hi, difficulty=2,
                          visual={"fig": fig(*shapes)})


def _fold(cells):
    """Face directions of a net folded into a cube, or None if it does not make one."""
    start = min(cells)
    frames = {start: ((0, 0, 1), (1, 0, 0), (0, 1, 0))}  # outward normal, east, south
    todo = [start]
    while todo:
        x, y = todo.pop()
        n, e, s = frames[(x, y)]
        neg = lambda v: (-v[0], -v[1], -v[2])
        for cell, frame in (((x + 1, y), (e, neg(n), s)), ((x - 1, y), (neg(e), n, s)),
                            ((x, y + 1), (s, e, neg(n))), ((x, y - 1), (neg(s), e, n))):
            if cell in cells and cell not in frames:
                frames[cell] = frame
                todo.append(cell)
    normals = {c: f[0] for c, f in frames.items()}
    return normals if len(set(normals.values())) == 6 else None


def _nets():
    """Every way six squares fold into a cube (all turns and flips)."""
    shapes = {frozenset([(0, 0)])}
    for _ in range(5):
        grown = set()
        for shape in shapes:
            for x, y in shape:
                for cell in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if cell not in shape:
                        new = shape | {cell}
                        mx, my = min(a for a, _ in new), min(b for _, b in new)
                        grown.add(frozenset((a - mx, b - my) for a, b in new))
        shapes = grown
    return sorted((s for s in shapes if _fold(s)), key=sorted)


def _net_questions(bank, rng, wanted):
    bank.area = "r_cube"
    nets = _nets()
    labels = ["ABCDEF", "PQRSTU", "123456", "KLMNOP"]
    added = turn = 0
    used = set()
    while added < wanted and turn < wanted * 10:
        cells = sorted(nets[(turn * 13) % len(nets)])
        set_ = labels[turn % len(labels)]
        turn += 1
        names = dict(zip(cells, rng.sample(set_, 6)))
        normals = _fold(set(cells))
        opposite = {names[a]: names[b] for a in cells for b in cells
                    if all(p == -q for p, q in zip(normals[a], normals[b]))}
        target = rng.choice(sorted(opposite))
        ans = opposite[target]
        if (tuple(cells), target) in used:
            continue
        used.add((tuple(cells), target))
        shapes = []
        for (x, y) in cells:
            shapes += [R(x * 40, y * 40, 40, 40), T(x * 40 + 20, y * 40 + 20, names[(x, y)], 18)]
        pairs = sorted({tuple(sorted((a, b))) for a, b in opposite.items()})
        listed = ", ".join(f"{a}–{b}" for a, b in pairs)
        added += bank.add(rng, f"The sheet is folded into a cube. Which face will be opposite to {target}?",
                          f"इस पत्रक को मोड़कर घन बनाया जाता है। {target} के विपरीत कौन सा फलक होगा?",
                          ans, [v for v in set_ if v not in (ans, target)],
                          f"After folding the opposite pairs are {listed}. So {ans} is opposite to {target}.",
                          f"मोड़ने पर विपरीत युग्म हैं: {listed}। अतः {target} के विपरीत {ans} है।", difficulty=2,
                          visual={"fig": fig(*shapes)})


# =============================================================== mirror and water images

_SIDE_SAME = set("AHIMOTUVWXY08")     # look the same in a mirror at the side
_BELOW_SAME = set("BCDEHIKOX038")     # look the same in water


def _row_of(chars):
    return fig(*[T(i * 19, 0, ch, 24, "c", sx, sy) for i, (ch, sx, sy) in enumerate(chars)], stroke=1.4)


def _looks(chars, same, axis):
    """How a row looks: flips that change nothing are ignored."""
    return tuple((ch, 1 if ch in same and axis == "side" else sx, 1 if ch in same and axis == "below" else sy)
                 for ch, sx, sy in chars)


def _letter_image_questions(bank, rng, wanted):
    bank.area = "r_mirror"
    pool = "FGJLNPQRSZKBCDE" + "2345679" + "AMTVY"
    added = turn = 0
    used = set()
    while added < wanted and turn < wanted * 20:
        axis = "side" if turn % 2 == 0 else "below"
        same = _SIDE_SAME if axis == "side" else _BELOW_SAME
        turn += 1
        word = "".join(rng.sample(pool, 5 if turn % 3 else 6))
        odd = [i for i, ch in enumerate(word) if ch not in same]
        if len(odd) < 4 or word in used:
            continue
        used.add(word)
        if axis == "side":
            right = [(ch, -1, 1) for ch in reversed(word)]
            i, j = rng.sample([k for k, (ch, _, _) in enumerate(right) if ch not in same], 2)
            wrong_glyph = list(right)
            wrong_glyph[i] = (right[i][0], 1, 1)
            upside = list(right)
            upside[j] = (right[j][0], -1, -1)
            order = [(ch, -1, 1) for ch in word]
        else:
            right = [(ch, 1, -1) for ch in word]
            i, j = rng.sample(odd, 2)
            wrong_glyph = list(right)
            wrong_glyph[i] = (word[i], 1, 1)
            upside = list(right)
            upside[j] = (word[j], -1, -1)
            order = [(ch, 1, -1) for ch in reversed(word)]
        rows = [right, wrong_glyph, upside, order]
        if len({_looks(r, same, axis) for r in rows}) != 4:
            continue
        if axis == "side":
            q = (f"Which is the mirror image of {word}, with the mirror standing to its right?",
                 f"दर्पण {word} के दाईं ओर रखा हो तो इसका दर्पण प्रतिबिम्ब कौन सा होगा?")
            e = ("<ans> is right: the order of the characters is reversed and each one is turned left to right.",
                 "<ans> सही है: अक्षरों का क्रम उलट जाता है और हर अक्षर दाएँ से बाएँ पलट जाता है।")
        else:
            q = (f"Which is the water image of {word}?", f"{word} का जल प्रतिबिम्ब कौन सा होगा?")
            e = ("<ans> is right: the order stays the same and each character is turned upside down.",
                 "<ans> सही है: क्रम वही रहता है और हर अक्षर ऊपर से नीचे पलट जाता है।")
        added += bank.add_drawn(rng, q[0], q[1], [_row_of(r) for r in rows], e[0], e[1], difficulty=2)


def _scene(items, flip_x=False, flip_y=False, turn=False):
    """A framed picture of dots, rings, lines and an arrow on a 3 × 3 grid, optionally reflected."""
    def place(p):
        x, y = p
        if turn:
            x, y = 2 - x, 2 - y
        if flip_x:
            x = 2 - x
        if flip_y:
            y = 2 - y
        return 16 + x * 29, 16 + y * 29

    shapes = [R(0, 0, 90, 90)]
    for kind, *at in items:
        pts = [place(p) for p in at]
        if kind == "line":  # the same stroke whichever end comes first
            pts.sort()
        if kind == "dot":
            shapes.append(DOT(*pts[0], 7))
        elif kind == "ring":
            shapes.append(RING(*pts[0], 8))
        elif kind == "line":
            shapes.append(L(*pts[0], *pts[1]))
        else:
            shapes.append(ARROW(*pts[0], *pts[1]))
    return fig(*shapes)


def _figure_image_questions(bank, rng, wanted):
    bank.area = "r_mirror"
    cells = [(x, y) for x in range(3) for y in range(3)]
    added = turn = 0
    while added < wanted and turn < wanted * 20:
        water = turn % 2 == 1
        turn += 1
        while True:
            spots = rng.sample(cells, 6)
            if all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) == 1 for p, q in (spots[2:4], spots[4:6])):
                break
        items = [("dot", spots[0]), ("ring", spots[1]), ("line", spots[2], spots[3]), ("arrow", spots[4], spots[5])]
        right = _scene(items, flip_y=True) if water else _scene(items, flip_x=True)
        other = _scene(items, flip_x=True) if water else _scene(items, flip_y=True)
        drawings = [right, other, _scene(items, turn=True), _scene(items)]
        if water:
            q = ("Which is the water image of the figure shown?", "दी गई आकृति का जल प्रतिबिम्ब कौन सा है?")
            e = ("<ans> is right: in water the top and bottom change places while left and right stay.",
                 "<ans> सही है: जल में ऊपर और नीचे बदल जाते हैं जबकि बायाँ-दायाँ वही रहता है।")
        else:
            q = ("Which is the mirror image of the figure, with the mirror standing to its right?",
                 "दर्पण आकृति के दाईं ओर रखा हो तो इसका दर्पण प्रतिबिम्ब कौन सा है?")
            e = ("<ans> is right: left and right change places while top and bottom stay.",
                 "<ans> सही है: बायाँ और दायाँ बदल जाते हैं जबकि ऊपर-नीचे वही रहता है।")
        added += bank.add_drawn(rng, q[0], q[1], drawings, e[0], e[1], difficulty=2, visual={"fig": _scene(items)})


# =============================================================== figure series

# Eight places round the inside of a frame, clockwise from the top left.
_ROUND = [(12, 12), (32, 10), (52, 12), (54, 32), (52, 52), (32, 54), (12, 52), (10, 32)]


def _frame(x, arrow, dot, ring=None):
    start = polar(x + 32, 32, -13, arrow)
    end = polar(x + 32, 32, 14, arrow)
    shapes = [R(x, 0, 64, 64), ARROW(*start, *end), DOT(x + _ROUND[dot % 8][0], _ROUND[dot % 8][1], 5)]
    if ring is not None:
        shapes.append(RING(x + _ROUND[ring % 8][0], _ROUND[ring % 8][1], 5))
    return shapes


def _series_questions(bank, rng, wanted):
    bank.area = "r_mirror"
    added = turn = 0
    used = set()
    while added < wanted and turn < wanted * 20:
        turn += 1
        a0, d0 = rng.choice(range(0, 360, 45)), rng.randrange(8)
        da = rng.choice([45, 90, 135, -45, -90, -135])
        dd = rng.choice([1, 2, 3, -1, -2])
        with_ring = turn % 2 == 0
        r0, dr = rng.randrange(8), rng.choice([1, 2, -1, -2])

        def state(i):
            return (a0 + da * i) % 360, (d0 + dd * i) % 8, (r0 + dr * i) % 8 if with_ring else None

        states = [state(i) for i in range(5)]
        if with_ring and any(s[1] == s[2] for s in states):
            continue
        key = (a0, d0, da, dd, with_ring and (r0, dr))
        if key in used:
            continue
        used.add(key)
        a, d, r = states[4]
        options = [(a, d, r), ((a + da) % 360, d, r), (a, (d - 2 * dd) % 8, r), ((a - 2 * da) % 360, (d + 1) % 8, r)]
        if len(set(options)) != 4 or with_ring and any(d_ == r_ for _, d_, r_ in options):
            continue
        row = []
        for i, s in enumerate(states[:4]):
            row += _frame(i * 72, *s)
        row += [R(4 * 72, 0, 64, 64), T(4 * 72 + 32, 32, "?", 24)]

        def turning(v, unit_en, unit_hi):
            return (f"{abs(v)}{unit_en} {'clockwise' if v > 0 else 'anticlockwise'}",
                    f"{'दक्षिणावर्त' if v > 0 else 'वामावर्त'} {abs(v)}{unit_hi}")

        arrow_en, arrow_hi = turning(da, "°", "°")
        dot_en, dot_hi = turning(dd, " place(s)", " स्थान")
        en = f"In each step the arrow turns {arrow_en} and the dot moves {dot_en} round the frame"
        hi = f"हर चरण में तीर {arrow_hi} घूमता है और बिंदु घेरे में {dot_hi} खिसकता है"
        if with_ring:
            ring_en, ring_hi = turning(dr, " place(s)", " स्थान")
            en += f", while the ring moves {ring_en}"
            hi += f", जबकि वलय {ring_hi} खिसकता है"
        added += bank.add_drawn(rng, "Which figure comes next in the series?", "श्रृंखला में अगली आकृति कौन सी होगी?",
                                [fig(*_frame(0, *o)) for o in options], en + ". So the answer is <ans>.",
                                hi + "। अतः उत्तर <ans> है।", difficulty=3 if with_ring else 2,
                                visual={"fig": fig(*row)})


def add_reasoning(bank):
    rng = new_rng("visual:reasoning")
    start = len(bank.items)
    _triangle_questions(bank, rng, 55)
    _square_and_rectangle_questions(bank, rng, 26, 20)
    _venn_questions(bank, rng, 34)
    _shape_venn_questions(bank, rng, 20)
    _relation_questions(bank, rng)
    _missing_questions(bank, rng, 10)
    _dice_questions(bank, rng, 22)
    _net_questions(bank, rng, 20)
    _letter_image_questions(bank, rng, 22)
    _figure_image_questions(bank, rng, 18)
    _series_questions(bank, rng, 26)
    bank.area = None
    return len(bank.items) - start


# =============================================================== charts

def _pie_figure(names, values, unit):
    """A pie chart with each sector's name and value written in it."""
    r = 112
    degrees = [v * 3.6 if unit == "%" else v for v in values]
    shapes = pie(r, r, r, degrees, -90)
    at = -90
    for name, value, d in zip(names, values, degrees):
        x, y = polar(r, r, r * .64, at + d / 2)
        shapes += [T(x, y - 8, name, 12), T(x, y + 9, f"{value}{unit}", 13)]
        at += d
    return fig(*shapes)


_PIE_THEMES = [
    ("A family's monthly budget", "एक परिवार का मासिक बजट", "₹", ["Food|भोजन", "Rent|किराया", "Study|शिक्षा", "Travel|यात्रा", "Saving|बचत"]),
    ("Students of a college by stream", "एक महाविद्यालय के विद्यार्थी, संकायवार", "", ["Arts|कला", "Science|विज्ञान", "Commerce|वाणिज्य", "Law|विधि", "Others|अन्य"]),
    ("A farm's yearly produce (in quintals)", "एक खेत की वार्षिक उपज (क्विंटल में)", "", ["Wheat|गेहूँ", "Paddy|धान", "Maize|मक्का", "Millet|मंडुवा", "Pulses|दालें"]),
    ("Books in a library by subject", "पुस्तकालय की पुस्तकें, विषयवार", "", ["History|इतिहास", "Science|विज्ञान", "Hindi|हिंदी", "Maths|गणित", "Others|अन्य"]),
    ("Spending on a house under construction", "निर्माणाधीन मकान का व्यय", "₹", ["Bricks|ईंट", "Cement|सीमेंट", "Steel|सरिया", "Labour|मज़दूरी", "Wood|लकड़ी"]),
    ("Tourists visiting a district by season", "एक ज़िले में आए पर्यटक, ऋतुवार", "", ["Summer|ग्रीष्म", "Monsoon|वर्षा", "Autumn|शरद", "Winter|शीत", "Spring|वसंत"]),
]


def _split(rng, total, parts, step, least):
    while True:
        cuts = sorted(rng.sample(range(1, total // step), parts - 1))
        values = [(b - a) * step for a, b in zip([0] + cuts, cuts + [total // step])]
        if min(values) >= least and len(set(values)) == parts:
            return values


def _pie_questions(bank, rng, wanted):
    bank.area = "m_di"
    added = turn = 0
    while added < wanted and turn < wanted * 4:
        title_en, title_hi, money, raw = _PIE_THEMES[turn % len(_PIE_THEMES)]
        names = [tuple(n.split("|")) for n in raw]
        kind = turn % 6
        turn += 1
        unit = "°" if kind == 4 else "%"
        values = (_split(rng, 360, 5, 18, 36) if unit == "°" else _split(rng, 100, 5, 5, 10))
        total = rng.choice([1200, 1800, 2400, 3600, 4800, 6000, 7200]) * (10 if money else 1)
        whole = 360 if unit == "°" else 100
        amount = [total * v // whole for v in values]
        i, j = rng.sample(range(5), 2)
        if values[i] < values[j]:
            i, j = j, i
        (a, ah), (b, bh) = names[i], names[j]
        shows = f"The pie chart shows {title_en[0].lower()}{title_en[1:]}."
        lead_en = f"{shows} The total is {money}{total:,}."
        lead_hi = f"पाई चार्ट देखिए: {title_hi}। कुल {money}{total:,} है।"
        if kind in (0, 4):
            ans = amount[i]
            q = (f"How much is for {a}?", f"{ah} का भाग कितना है?")
            work = f"{values[i]}/{whole} × {total:,} = {ans:,}"
        elif kind == 1:
            ans = amount[i] - amount[j]
            q = (f"By how much is {a} more than {b}?", f"{ah}, {bh} से कितना अधिक है?")
            work = f"({values[i]} − {values[j]})% of {total:,} = {ans:,}"
        elif kind == 2:
            ans = amount[i] + amount[j]
            q = (f"What do {a} and {b} make together?", f"{ah} और {bh} मिलाकर कितने हैं?")
            work = f"({values[i]} + {values[j]})% of {total:,} = {ans:,}"
        elif kind == 3:
            ans = values[i] * 360 // 100
            money = ""
            q = (f"What is the angle of the {a} sector at the centre?", f"{ah} के खंड का केंद्रीय कोण कितना है?")
            work = f"{values[i]}% of 360 = {ans}"
        else:
            lead_en = f"{shows} The share of {a} is {money}{amount[i]:,}."
            lead_hi = f"पाई चार्ट देखिए: {title_hi}। {ah} का भाग {money}{amount[i]:,} है।"
            ans = total
            q = ("What is the total?", "कुल कितना है?")
            work = f"{amount[i]:,} × 100 / {values[i]} = {ans:,}"
        tail = "°" if kind == 3 else ""
        step = max(1, ans // 12) if kind != 3 else 18
        wrong = [amount[k] for k in range(5)] if kind != 3 else [values[k] * 360 // 100 for k in range(5)] + [values[i]]
        wrong += [ans + step, ans - step, ans + 2 * step]
        added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", f"{money}{ans:,}{tail}",
                          [f"{money}{v:,}{tail}" for v in wrong if v > 0 and v != ans], f"{work}{tail}.",
                          f"{work}{tail}।", difficulty=2, visual={"fig": _pie_figure(names, values, unit)})


def _bar_figure(labels, values, caption, step):
    top = (max(values) // step + 1) * step
    height, gap = 160, 56
    k = height / top
    width = 30 + gap * len(values)
    shapes = [L(30, -8, 30, height, width + 6, height), T(0, -24, caption, 13, "l")]
    for t in range(step, top + 1, step):
        shapes += [L(27, height - t * k, 30, height - t * k), T(24, height - t * k, f"{t:,}", 11, "r")]
    for n, (label, v) in enumerate(zip(labels, values)):
        x = 46 + n * gap
        shapes += [R(x, height - v * k, 28, v * k), T(x + 14, height - v * k - 10, f"{v:,}", 12),
                   T(x + 14, height + 12, label, 12)]
    return fig(*shapes)


_BAR_THEMES = [
    ("wheat output of a village", "एक गाँव का गेहूँ उत्पादन", "Quintals", "क्विंटल"),
    ("number of students in a school", "एक विद्यालय में विद्यार्थियों की संख्या", "Students", "विद्यार्थी"),
    ("number of pilgrims at a shrine (in hundreds)", "एक धाम पर आए यात्रियों की संख्या (सैकड़ों में)", "Pilgrims", "यात्री"),
    ("sale of bicycles by a shop", "एक दुकान की साइकिल बिक्री", "Bicycles", "साइकिलें"),
    ("trees planted by a forest division (in hundreds)", "एक वन प्रभाग द्वारा लगाए गए पेड़ (सैकड़ों में)", "Trees", "पेड़"),
    ("apple output of an orchard", "एक बाग़ का सेब उत्पादन", "Boxes", "पेटियाँ"),
]


def _bar_questions(bank, rng, wanted):
    bank.area = "m_di"
    added = turn = 0
    while added < wanted and turn < wanted * 30:
        title_en, title_hi, cap_en, cap_hi = _BAR_THEMES[turn % len(_BAR_THEMES)]
        kind = (turn // len(_BAR_THEMES) + turn) % 6
        turn += 1
        years = [str(y) for y in range(2019 + turn % 2, 2024 + turn % 2)]
        values = [v * 10 for v in rng.sample(range(4, 31), 5)]
        i, j = sorted(rng.sample(range(5), 2))
        lead_en = f"The bar graph shows the {title_en}."
        lead_hi = f"दंड आरेख {title_hi} दर्शाता है।"
        show = str
        if kind == 0:
            rise = (values[j] - values[i]) * 100
            if values[j] <= values[i] or rise % values[i]:
                continue
            ans = rise // values[i]
            q = (f"By what percentage did it rise from {years[i]} to {years[j]}?",
                 f"{years[i]} से {years[j]} तक कितने प्रतिशत की वृद्धि हुई?")
            work = f"({values[j]} − {values[i]}) / {values[i]} × 100 = {ans}%"
            show = lambda v: f"{v}%"
        elif kind == 1:
            if sum(values) % 5:
                continue
            ans = sum(values) // 5
            q = ("What is the average for the five years?", "पाँच वर्षों का औसत कितना है?")
            work = f"({' + '.join(map(str, values))}) / 5 = {ans}"
        elif kind == 2:
            ans = max(values) - min(values)
            q = ("What is the difference between the highest and the lowest year?",
                 "सबसे अधिक और सबसे कम वाले वर्षों का अंतर कितना है?")
            work = f"{max(values)} − {min(values)} = {ans}"
        elif kind == 3:
            g = math.gcd(values[i], values[j])
            a, b = values[i] // g, values[j] // g
            if a > 20 or b > 20:
                continue
            q = (f"What is the ratio of {years[i]} to {years[j]}?", f"{years[i]} और {years[j]} का अनुपात क्या है?")
            ratios = [f"{b}:{a}", f"{a + 1}:{b}", f"{a}:{b + 1}", f"{a + 1}:{b + 1}", f"{a + 2}:{b + 1}"]
            ratios = [r for r in ratios if math.gcd(*map(int, r.split(":"))) == 1]
            added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", f"{a}:{b}", ratios,
                              f"{values[i]} : {values[j]} = {a}:{b}.", f"{values[i]} : {values[j]} = {a}:{b}।",
                              difficulty=2, visual={"fig": _bar_figure(years, values, (cap_en, cap_hi), 100)})
            continue
        elif kind == 4:
            average = sum(values) / 5
            ans = sum(1 for v in values if v > average)
            q = ("In how many years was it above the five-year average?",
                 "कितने वर्षों में यह पाँच वर्षों के औसत से अधिक रहा?")
            work = f"the average is {_num(average)}, and the years above it number {ans}"
            added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", str(ans),
                              [str(v) for v in range(0, 6) if v != ans],
                              f"The average is {_num(average)}; {ans} of the years are above it.",
                              f"औसत {_num(average)} है; {ans} वर्ष इससे अधिक हैं।",
                              difficulty=2, visual={"fig": _bar_figure(years, values, (cap_en, cap_hi), 100)})
            continue
        else:
            gains = [values[k + 1] - values[k] for k in range(4)]
            if max(gains) <= 0 or gains.count(max(gains)) > 1:
                continue
            best = gains.index(max(gains))
            q = ("In which year was the rise over the previous year the greatest?",
                 "किस वर्ष में पिछले वर्ष की तुलना में सबसे अधिक वृद्धि हुई?")
            added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", years[best + 1],
                              [y for y in years if y != years[best + 1]],
                              f"The rise in {years[best + 1]} was {values[best + 1]} − {values[best]} = {max(gains)}, "
                              f"the largest.",
                              f"{years[best + 1]} में वृद्धि {values[best + 1]} − {values[best]} = {max(gains)} रही, "
                              f"जो सर्वाधिक है।", difficulty=2,
                              visual={"fig": _bar_figure(years, values, (cap_en, cap_hi), 100)})
            continue
        step = 5 if kind == 0 else 10
        wrong = [show(v) for v in _near(rng, ans, step, 1)]
        added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", show(ans), wrong, f"{work}.",
                          f"{work}।", difficulty=2,
                          visual={"fig": _bar_figure(years, values, (cap_en, cap_hi), 100)})


_PEOPLE = [("Asha", "आशा"), ("Bipin", "बिपिन"), ("Chanda", "चंदा"), ("Deepak", "दीपक"), ("Girish", "गिरीश"),
           ("Hema", "हेमा"), ("Mohan", "मोहन"), ("Neema", "नीमा"), ("Prakash", "प्रकाश"), ("Rekha", "रेखा")]
_COLUMNS = [
    ("The table shows marks (out of 100) of four students.", "तालिका में चार विद्यार्थियों के अंक (100 में से) दिए गए हैं।",
     ("Student", "विद्यार्थी"), [("Hindi", "हिंदी"), ("Maths", "गणित"), ("Science", "विज्ञान")], (35, 98)),
    ("The table shows the sale (in ₹ thousand) of four shops.", "तालिका में चार दुकानों की बिक्री (₹ हज़ार में) दी गई है।",
     ("Owner", "दुकानदार"), [("April", "अप्रैल"), ("May", "मई"), ("June", "जून")], (20, 90)),
    ("The table shows the runs scored by four players.", "तालिका में चार खिलाड़ियों के रन दिए गए हैं।",
     ("Player", "खिलाड़ी"), [("Match 1", "मैच 1"), ("Match 2", "मैच 2"), ("Match 3", "मैच 3")], (5, 95)),
]


def _table_questions(bank, rng, wanted):
    bank.area = "m_di"
    added = turn = 0
    while added < wanted and turn < wanted * 20:
        lead_en, lead_hi, who, columns, (low, high) = _COLUMNS[turn % len(_COLUMNS)]
        kind = (turn + turn // len(_COLUMNS)) % 5
        turn += 1
        people = rng.sample(_PEOPLE, 4)
        data = [[rng.randint(low, high) for _ in range(3)] for _ in range(4)]
        head = [{"en": who[0], "hi": who[1]}] + [{"en": e, "hi": h} for e, h in columns]
        rows = [head] + [[{"en": p[0], "hi": p[1]}] + [str(v) for v in row] for p, row in zip(people, data)]
        visual = {"tbl": {"r": rows, "h": 1}}
        totals = [sum(r) for r in data]
        i, c = rng.randrange(4), rng.randrange(3)
        (name, name_hi), (col, col_hi) = people[i], columns[c]
        if kind == 0:
            if totals.count(max(totals)) > 1:
                continue
            best = totals.index(max(totals))
            added += bank.add(rng, f"{lead_en} Who has the highest total?", f"{lead_hi} किसका कुल योग सबसे अधिक है?",
                              people[best], [p for k, p in enumerate(people) if k != best],
                              f"Totals: {', '.join(f'{p[0]} {t}' for p, t in zip(people, totals))}.",
                              f"कुल योग: {', '.join(f'{p[1]} {t}' for p, t in zip(people, totals))}।",
                              difficulty=2, visual=visual)
            continue
        if kind == 1:
            if totals[i] % 3:
                continue
            ans = totals[i] // 3
            q = (f"What is the average of {name}?", f"{name_hi} का औसत कितना है?")
            work = f"({' + '.join(map(str, data[i]))}) / 3 = {ans}"
        elif kind == 2:
            ans = sum(r[c] for r in data)
            q = (f"What is the total of all four under {col}?", f"{col_hi} में चारों का कुल योग कितना है?")
            work = f"{' + '.join(str(r[c]) for r in data)} = {ans}"
        elif kind == 3:
            k = (i + 1 + rng.randrange(3)) % 4
            if totals[i] < totals[k]:
                i, k = k, i
            (name, name_hi), (other, other_hi) = people[i], people[k]
            ans = totals[i] - totals[k]
            if not ans:
                continue
            q = (f"By how much is {name}'s total more than {other}'s?",
                 f"{name_hi} का कुल योग {other_hi} से कितना अधिक है?")
            work = f"{totals[i]} − {totals[k]} = {ans}"
        else:
            column = [r[c] for r in data]
            if sum(column) % 4:
                continue
            ans = sum(column) // 4
            q = (f"What is the average of the four under {col}?", f"{col_hi} में चारों का औसत कितना है?")
            work = f"({' + '.join(map(str, column))}) / 4 = {ans}"
        added += bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", str(ans),
                          [str(v) for v in _near(rng, ans, 1 if ans < 40 else 3)], f"{work}.", f"{work}।",
                          difficulty=2, visual=visual)


# =============================================================== angles

def _ray(x, y, length, degrees):
    """Degrees anticlockwise from the right, as in geometry."""
    return x + length * math.cos(math.radians(degrees)), y - length * math.sin(math.radians(degrees))


def _mark(x, y, a0, a1, radius=22):
    pts = []
    for i in range(13):
        pts += _ray(x, y, radius, a0 + (a1 - a0) * i / 12)
    return L(*pts)


def _angle_label(x, y, a0, a1, text, radius=40):
    return T(*_ray(x, y, radius, (a0 + a1) / 2), text, 15)


def _angle_options(rng, ans, extra):
    wrong = [v for v in extra + [ans + 10, ans - 10, ans + 5, ans - 5, ans + 20, 180 - ans] if 0 < v < 360 and v != ans]
    rng.shuffle(wrong)
    return [f"{v}°" for v in wrong]


def _angle_questions(bank, rng, per_kind):
    bank.area = "m_geometry"

    def post(q_en, q_hi, ans, extra, e_en, e_hi, shapes):
        return bank.add(rng, q_en, q_hi, f"{ans}°", _angle_options(rng, ans, extra), e_en, e_hi, difficulty=2,
                        visual={"fig": fig(*shapes)})

    ask = ("Find the value of x in the figure.", "आकृति में x का मान ज्ञात कीजिए।")
    seen = set()

    def fresh(*key):
        if key in seen:
            return False
        seen.add(key)
        return True

    def run(make):
        added = turn = 0
        while added < per_kind and turn < per_kind * 20:
            turn += 1
            added += make()

    def on_a_line():
        a, b = rng.randrange(30, 80, 5), rng.randrange(30, 80, 5)
        x = 180 - a - b
        if not fresh("line", a, b):
            return 0
        o = (130, 120)
        shapes = [L(0, 120, 260, 120), L(*o, *_ray(*o, 115, a)), L(*o, *_ray(*o, 115, a + x))]
        for lo, hi, text in ((0, a, f"{a}°"), (a, a + x, "x"), (a + x, 180, f"{b}°")):
            shapes += [_mark(*o, lo, hi, 20), _angle_label(*o, lo, hi, text, 44)]
        return post(*ask, x, [a + b], f"Angles on a straight line add to 180°: x = 180 − {a} − {b} = {x}°.",
                    f"सरल रेखा पर बने कोणों का योग 180° होता है: x = 180 − {a} − {b} = {x}°।", shapes)

    def triangle_of(a, b):
        """Base angles a (left) and b (right) on a base 220 wide."""
        ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
        x = 220 * tb / (ta + tb)
        height = x * ta
        k = min(1.0, 170 / height)
        return (0, height * k), (220 * k, height * k), (x * k, 0)

    def third_angle():
        a, b = rng.randrange(35, 80, 5), rng.randrange(35, 80, 5)
        x = 180 - a - b
        if not 30 <= x <= 100 or not fresh("third", a, b):
            return 0
        left, right, apex = triangle_of(a, b)
        shapes = [P(*left, *right, *apex), T(left[0] + 34, left[1] - 13, f"{a}°", 15),
                  T(right[0] - 34, right[1] - 13, f"{b}°", 15), T(apex[0], apex[1] + 34, "x", 16)]
        return post(*ask, x, [a + b], f"The angles of a triangle add to 180°: x = 180 − {a} − {b} = {x}°.",
                    f"त्रिभुज के कोणों का योग 180° होता है: x = 180 − {a} − {b} = {x}°।", shapes)

    def exterior():
        a, b = rng.randrange(35, 80, 5), rng.randrange(40, 85, 5)
        ext = 180 - b
        x = ext - a
        if not 30 <= x <= 100 or not fresh("ext", a, b):
            return 0
        left, right, apex = triangle_of(a, b)
        shapes = [P(*left, *right, *apex), L(*right, right[0] + 70, right[1]),
                  T(left[0] + 34, left[1] - 13, f"{a}°", 15), T(right[0] + 30, right[1] - 16, f"{ext}°", 15),
                  T(apex[0], apex[1] + 34, "x", 16)]
        return post(*ask, x, [ext, 180 - ext], f"An exterior angle equals the sum of the two opposite interior "
                    f"angles: {ext} = {a} + x, so x = {x}°.",
                    f"बहिष्कोण दोनों सम्मुख अंतःकोणों के योग के बराबर होता है: {ext} = {a} + x, अतः x = {x}°।", shapes)

    def parallel():
        a = rng.randrange(40, 140, 5)
        kind = rng.randrange(3)
        if a == 90 or not fresh("par", a, kind):
            return 0
        top, bottom = (150, 40), (150 - 80 / math.tan(math.radians(a)), 120)
        shapes = [L(20, 40, 280, 40), L(20, 120, 280, 120),
                  L(*_ray(*top, 36, a), *_ray(*bottom, 36, a + 180)),
                  T(292, 40, "l", 14), T(292, 120, "m", 14)]
        # The given angle is at the top crossing, above the line, to the right of the transversal.
        shapes += [_mark(*top, 0, a, 16), _angle_label(*top, 0, a, f"{a}°", 34)]
        lo, hi, ans, rule = [(0, a, a, ("corresponding angles are equal", "संगत कोण बराबर होते हैं")),
                             (180, 180 + a, a, ("corresponding and vertically opposite angles are equal",
                                                "संगत तथा शीर्षाभिमुख कोण बराबर होते हैं")),
                             (a, 180, 180 - a, ("it makes a straight line with the corresponding angle",
                                                "यह संगत कोण के साथ सरल रेखा बनाता है"))][kind]
        shapes += [_mark(*bottom, lo, hi, 16), _angle_label(*bottom, lo, hi, "x", 32)]
        return post("Lines l and m are parallel. Find x.", "रेखाएँ l और m समांतर हैं। x ज्ञात कीजिए।", ans,
                    [180 - a, a], f"Here {rule[0]}, so x = {ans}°.", f"यहाँ {rule[1]}, अतः x = {ans}°।", shapes)

    def circle_angle():
        centre = rng.randrange(60, 150, 4)
        flip = rng.randrange(2)
        if not fresh("circ", centre, flip):
            return 0
        o, r = (100, 100), 96
        a, b = _ray(*o, r, 270 - centre / 2), _ray(*o, r, 270 + centre / 2)
        c = _ray(*o, r, 90 + rng.randrange(-30, 31, 10))
        x = centre // 2
        arms = [((p[0] - c[0]) / math.dist(p, c), (p[1] - c[1]) / math.dist(p, c)) for p in (a, b)]
        ux, uy = arms[0][0] + arms[1][0], arms[0][1] + arms[1][1]
        away = max(30, 15 / math.sin(math.radians(x / 2))) / math.hypot(ux, uy)
        at_c = (c[0] + ux * away, c[1] + uy * away)
        shapes = [C(*o, r), DOT(*o, 3), L(*a, *o, *b), L(*a, *c, *b), T(*_ray(*o, r + 13, 270 - centre / 2), "A", 14),
                  T(*_ray(*o, r + 13, 270 + centre / 2), "B", 14), T(c[0], c[1] - 11, "C", 14), T(o[0] + 13, o[1] - 4, "O", 14)]
        if flip:  # ask for the angle at the centre
            shapes += [T(*at_c, f"{x}°", 14), T(o[0], o[1] + 26, "x", 15)]
            return post("O is the centre of the circle. Find x.", "O वृत्त का केंद्र है। x ज्ञात कीजिए।", centre, [x, 180 - x],
                        f"The angle at the centre is twice the angle at the circle: x = 2 × {x} = {centre}°.",
                        f"केंद्र पर बना कोण परिधि पर बने कोण का दुगुना होता है: x = 2 × {x} = {centre}°।", shapes)
        shapes += [T(o[0], o[1] + 26, f"{centre}°", 14), T(*at_c, "x", 15)]
        return post("O is the centre of the circle. Find x.", "O वृत्त का केंद्र है। x ज्ञात कीजिए।", x, [centre, 180 - centre],
                    f"The angle at the circle is half the angle at the centre: x = {centre} / 2 = {x}°.",
                    f"परिधि पर बना कोण केंद्र पर बने कोण का आधा होता है: x = {centre} / 2 = {x}°।", shapes)

    for make in (on_a_line, third_angle, exterior, parallel, circle_angle):
        run(make)


# =============================================================== areas and lengths

def _area_questions(bank, rng, per_kind):
    bank.area = "m_mensuration"

    def post(q_en, q_hi, ans, unit, wrong, work, shapes):
        pool = [v for v in wrong + [ans + k * max(1, round(ans * .08)) for k in (1, -1, 2, -2)] if v > 0 and v != ans]
        return bank.add(rng, q_en, q_hi, f"{_num(ans)} {unit}", [f"{_num(v)} {unit}" for v in pool],
                        f"{work} {unit}.", f"{work} {unit}।", difficulty=2, visual={"fig": fig(*shapes)})

    def run(make):
        added = turn = 0
        while added < per_kind and turn < per_kind * 20:
            turn += 1
            added += make()

    seen = set()

    def fresh(*key):
        if key in seen:
            return False
        seen.add(key)
        return True

    def circle_in_square():
        side = 14 * rng.randint(1, 6)
        r = side // 2
        circle = 22 * r * r // 7
        if not fresh("cis", side):
            return 0
        shapes = [HATCH(45, 9, R(0, 0, 180, 180)), R(0, 0, 180, 180), RING(90, 90, 90),
                  T(90, 196, f"{side} cm", 15)]
        return post("A circle just fits inside the square. Find the area of the shaded part (π = 22/7).",
                    "वर्ग के भीतर एक वृत्त ठीक-ठीक बैठता है। छायांकित भाग का क्षेत्रफल ज्ञात कीजिए (π = 22/7)।",
                    side * side - circle, "cm²", [circle, side * side, side * side - 4 * circle // 3],
                    f"{side}² − (22/7) × {r}² = {side * side} − {circle} = {side * side - circle}", shapes)

    def quarter_circle():
        side = 7 * rng.randint(1, 6)
        if side % 14 or not fresh("quarter", side):
            return 0
        part = 22 * side * side // 28
        arc = []
        for i in range(19):
            arc += _ray(0, 180, 180, 90 - 5 * i)
        sector = P(0, 180, *arc)
        shapes = [HATCH(45, 9, sector), sector, R(0, 0, 180, 180), T(90, 196, f"{side} cm", 15)]
        return post("A quarter circle is drawn in the square with one corner as centre. Find the area of the "
                    "unshaded part (π = 22/7).",
                    "वर्ग के एक कोने को केंद्र लेकर चतुर्थांश वृत्त खींचा गया है। अछायांकित भाग का क्षेत्रफल ज्ञात कीजिए "
                    "(π = 22/7)।", side * side - part, "cm²", [part, side * side],
                    f"{side}² − (1/4)(22/7) × {side}² = {side * side} − {part} = {side * side - part}", shapes)

    def path_round():
        long, short, w = rng.randrange(20, 50, 2), rng.randrange(10, 30, 2), rng.randint(1, 4)
        if long <= short + 4 or not fresh("path", long, short, w):
            return 0
        area = (long + 2 * w) * (short + 2 * w) - long * short
        strips = [R(0, 0, 240, 22), R(0, 128, 240, 22), R(0, 22, 22, 106), R(218, 22, 22, 106)]
        shapes = [HATCH(45, 8, s) for s in strips] + [R(0, 0, 240, 150), R(22, 22, 196, 106),
                                                      T(120, 75, f"{long} m × {short} m", 15),
                                                      T(120, 166, (f"path {w} m wide", f"रास्ता {w} मीटर चौड़ा"), 14)]
        return post("A path runs all round the outside of a rectangular lawn. Find the area of the path.",
                    "एक आयताकार लॉन के बाहर चारों ओर रास्ता है। रास्ते का क्षेत्रफल ज्ञात कीजिए।", area, "m²",
                    [(long + w) * (short + w) - long * short, 2 * w * (long + short), long * short],
                    f"({long} + {2 * w})({short} + {2 * w}) − {long} × {short} = {area}", shapes)

    def l_shape():
        a, b = rng.randint(8, 20), rng.randint(8, 20)
        c, d = rng.randint(3, a - 3), rng.randint(3, b - 3)
        k = 190 / max(a, b)
        if min(c, d) * k < 62 or min(a - c, b - d) * k < 35 or not fresh("ell", a, b, c, d):
            return 0
        w, h, cw, ch = a * k, b * k, c * k, d * k
        shapes = [P(0, 0, w - cw, 0, w - cw, ch, w, ch, w, h, 0, h),
                  T(w / 2, h + 14, f"{a} cm", 14), T(-8, h / 2, f"{b} cm", 14, "r"),
                  T(w - cw / 2, ch - 12, f"{c} cm", 14), T(w - cw + 7, ch / 2 - 9, f"{d} cm", 14, "l")]
        if len(seen) % 2:
            area = a * b - c * d
            return post("All the corners of the figure are right angles. Find its area.",
                        "आकृति के सभी कोण समकोण हैं। इसका क्षेत्रफल ज्ञात कीजिए।", area, "cm²", [a * b, a * b + c * d, c * d],
                        f"{a} × {b} − {c} × {d} = {area}", shapes)
        around = 2 * (a + b)
        return post("All the corners of the figure are right angles. Find its perimeter.",
                    "आकृति के सभी कोण समकोण हैं। इसका परिमाप ज्ञात कीजिए।", around, "cm",
                    [around - c - d, around + c + d, a * b - c * d], f"2 × ({a} + {b}) = {around}", shapes)

    def triangle_in_rectangle():
        a, b = rng.randrange(8, 30, 2), rng.randint(5, 20)
        if not fresh("tri", a, b):
            return 0
        apex = rng.choice([60, 90, 150, 180])
        tri = P(0, 140, 240, 140, apex, 0)
        shapes = [HATCH(45, 9, tri), tri, R(0, 0, 240, 140), T(120, 157, f"{a} cm", 14), T(-8, 70, f"{b} cm", 14, "r")]
        return post("Find the area of the shaded triangle in the rectangle.",
                    "आयत में छायांकित त्रिभुज का क्षेत्रफल ज्ञात कीजिए।", a * b // 2, "cm²", [a * b, a * b // 4, a + b],
                    f"(1/2) × {a} × {b} = {a * b // 2}", shapes)

    def right_triangle():
        p, q, r = rng.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)])
        k = rng.randint(1, 4)
        p, q, r = p * k, q * k, r * k
        hide = rng.randrange(3)
        if not fresh("right", p, q, hide):
            return 0
        labels = [f"{p} m", f"{q} m", f"{r} m"]
        ans = (p, q, r)[hide]
        labels[hide] = "x"
        shapes = [P(0, 0, 0, 150, 200, 150), L(0, 136, 14, 136, 14, 150), T(-8, 75, labels[0], 15, "r"),
                  T(100, 167, labels[1], 15), T(110, 62, labels[2], 15, "l")]
        work = (f"√({r}² − {q}²) = {p}" if hide == 0 else f"√({r}² − {p}²) = {q}" if hide == 1
                else f"√({p}² + {q}²) = {r}")
        return post("Find the length x in the right-angled triangle.", "समकोण त्रिभुज में लंबाई x ज्ञात कीजिए।", ans, "m",
                    [p + q, abs(q - p), ans + k], work, shapes)

    for make in (circle_in_square, quarter_circle, path_round, l_shape, triangle_in_rectangle, right_triangle):
        run(make)


def add_maths(bank):
    rng = new_rng("visual:maths")
    start = len(bank.items)
    _pie_questions(bank, rng, 46)
    _bar_questions(bank, rng, 46)
    _table_questions(bank, rng, 34)
    _angle_questions(bank, rng, 8)
    _area_questions(bank, rng, 7)
    bank.area = None
    return len(bank.items) - start
