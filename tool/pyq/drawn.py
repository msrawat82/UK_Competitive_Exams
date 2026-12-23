"""The figure questions, retyped from the printed papers with their figures redrawn.

QUESTIONS maps (paper, question number) to what the app shows:

    q        the question (English, Hindi)
    fig      a drawing (see drawing.py), shown under q
    tbl      a table, shown under q: table(rows, head=header rows, cap=title above)
    q2       text under the figure or table
    options  four strings, or (English, Hindi) pairs
    of       four drawings, when the options are figures
    t        languages ('en' / 'hi') the app translated because the paper's print is missing

The answer and where the question is printed stay in figures.json.
"""
from drawing import (ARROW, C, CURVE, DOT, HATCH, L, OVAL, P, R, RING, T, arc_points, fig, pie, polar)
from india_outline import OUTLINE

F12 = "ukpsc_fro_2012_6e6eeb_p1"
F21 = "ukpsc_fro_2021_5711a2"
F25 = "ukpsc_fro_2025_bb97b6"
L10 = "ukpsc_lower_pcs_2010_befd66"
L21 = "ukpsc_lower_pcs_2021_383370"
L24 = "ukpsc_lower_pcs_2024_1b886d_p1"
U10 = "ukpsc_upper_pcs_2010_da720c_p1"
U12G = "ukpsc_upper_pcs_2012_508c0c_p1"
U12A = "ukpsc_upper_pcs_2012_508c0c_p2"
U21G = "ukpsc_upper_pcs_2021_6aa03c"
U21 = "ukpsc_upper_pcs_2021_dbc29b"
U24 = "ukpsc_upper_pcs_2024_dba786"
U25A = "ukpsc_upper_pcs_2025_128d9c"
U25B = "ukpsc_upper_pcs_2025_e3b5bb"
G22 = "uksssc_graduate_2022_feef05"

NONE = ("None of these", "इनमें से कोई नहीं")


def table(rows, head=0, cap=None):
    def cell(c):
        return {"en": c[0], "hi": c[1]} if isinstance(c, tuple) else c

    out = {"r": [[cell(c) for c in row] for row in rows], "h": head}
    if cap:
        out["c"] = cell(cap)
    return out


# ---------------------------------------------------------------- shared shapes

def venn(a, b, c, r):
    return [C(*a, r), C(*b, r), C(*c, r)]


def star(labels, up, down):
    """Two crossed triangles with a number in each of the six points, clockwise from the top."""
    return fig(P(*up), P(*down), *[T(x, y, v, 16) for (x, y), v in labels])


def die(cx, top, a, b, c, name=None):
    """A die seen from a corner: top, left and right faces."""
    u, v = 37, 30
    shapes = [P(cx, top, cx + u, top + v, cx + u, top + 72, cx, top + 102, cx - u, top + 72, cx - u, top + v),
              L(cx - u, top + v, cx, top + 60, cx + u, top + v), L(cx, top + 60, cx, top + 102),
              T(cx, top + 31, a, 17), T(cx - 19, top + 68, b, 17), T(cx + 19, top + 68, c, 17)]
    if name:
        shapes.append(T(cx, top + 122, name, 17))
    return shapes


def box(x, y, front, top, right):
    """A cube with a letter on the three faces that show."""
    return [R(x, y, 48, 48), L(x, y, x + 23, y - 23, x + 71, y - 23, x + 48, y),
            L(x + 71, y - 23, x + 71, y + 25, x + 48, y + 48),
            T(x + 23, y + 26, front, 22), T(x + 35, y - 12, top, 20), T(x + 60, y + 13, right, 20)]


def framed(x, y, *shapes):
    return [R(x, y, 82, 66), *shapes]


def teachers_pie():
    cx, cy, r = 451, 608, 98
    labels = [(493, 566, ("Maths", "गणित"), "25%"), (486, 650, ("Hindi", "हिंदी"), "30%"),
              (406, 639, ("English", "अंग्रेज़ी"), "20%"), (381, 591, ("Science", "विज्ञान"), "10%"),
              (417, 549, ("Commerce", "वाणिज्य"), "15%")]
    shapes = pie(cx, cy, r, [90, 108, 72, 36, 54], -90)
    for x, y, name, share in labels:
        shapes += [T(x, y - 8, name, 14), T(x, y + 10, share, 14)]
    return fig(*shapes, scale=1.3)


def teachers(n_q_en, n_q_hi, options):
    return {
        "q": ("Percentage-wise distribution of 1200 teachers who teach five different subjects is shown in "
              "the following pie chart:",
              "पाँच अलग-अलग विषय पढ़ाने वाले 1200 शिक्षकों का प्रतिशत वितरण निम्नलिखित पाई-चार्ट में दिखाया गया है:"),
        "fig": teachers_pie(),
        "q2": ("Number of teachers who teach each subject: Maths = M, Hindi = H, English = E, Commerce = C, "
               "Science = S.\n\n" + n_q_en,
               "प्रत्येक विषय पढ़ाने वाले शिक्षकों की संख्या: गणित = M, हिंदी = H, अंग्रेज़ी = E, वाणिज्य = C, "
               "विज्ञान = S\n\n" + n_q_hi),
        "options": options,
        "t": ["hi"],
    }


FOOD = table([[("Food", "खाद्य"), ("% of protein", "प्रोटीन %"), ("% of carbo-hydrate", "कार्बो-हाइड्रेट %"),
               ("% of fats", "वसा %"), ("Cost per 100 g (₹)", "मूल्य प्रति 100 ग्रा. (₹)")],
              ["A", "10", "20", "30", "1.80"], ["B", "20", "15", "10", "3.00"], ["C", "20", "10", "40", "2.75"]],
             head=1)


def food(q_en, q_hi, options):
    return {"q": ("The food values and the unit price of some food items are given below:",
                  "कुछ खाद्य पदार्थों का खाद्य मान तथा इकाई मूल्य निम्नलिखित है:"),
            "tbl": FOOD, "q2": (q_en, q_hi), "options": options}


def side_triangle(x, left, right, bottom, inside, name=None):
    shapes = [P(x, 656, x + 47, 736, x - 47, 736), T(x - 39, 694, left, 17), T(x + 36, 694, right, 17),
              T(x, 708, inside, 17), T(x, 755, bottom, 17)]
    if name:
        shapes.append(T(x, 784, name, 16))
    return shapes


def plus(x, y, top, left, mid, right, bottom):
    w, h = 58, 48
    shapes = [R(x + w, y, w, h), R(x, y + h, w, h), R(x + w, y + h, w, h), R(x + 2 * w, y + h, w, h),
              R(x + w, y + 2 * h, w, h)]
    for cx, cy, v in ((1.5, .5, top), (.5, 1.5, left), (1.5, 1.5, mid), (2.5, 1.5, right), (1.5, 2.5, bottom)):
        shapes.append(T(x + cx * w, y + cy * h, v, 18))
    return shapes


def hexagon_points(x, y, r, flat_top=False):
    return [v for i in range(6) for v in polar(x, y, r, i * 60 + (30 if flat_top else 0))]


def mirrored_plate(chars):
    """A row of characters, each drawn the way the option prints it: (character, sx, sy)."""
    return fig(*[T(i * 19, 0, ch, 24, "c", sx, sy) for i, (ch, sx, sy) in enumerate(chars)], stroke=1.4)


def plate(l_flip, two_flip=(-1, 1)):
    chars = [("8", -1, 1), ("2", *two_flip), ("7", -1, 1), ("4", -1, 1), ("G", -1, 1), ("C", -1, 1),
             ("9", -1, 1), ("L", *l_flip), ("D", -1, 1)]
    return mirrored_plate(chars)


def s_curve(mirrored, start, middle, end):
    """A framed S-shaped path. start, middle and end are 'ring', 'dot' or 'arrow'."""
    def m(x):
        return 102 - x if mirrored else x

    pts = [(13, 21), (45, 17), (43, 36), (52, 45), (62, 55), (62, 73), (94, 68)]
    shapes = [R(0, 0, 102, 90), CURVE(*[v for x, y in pts for v in (m(x), y)])]
    for (x, y), kind, (dx, dy) in (((13, 21), start, (-1, .12)), ((52, 45), middle, (0, 0)),
                                    ((94, 68), end, (1, -.15))):
        x = m(x)
        if kind == "ring":
            shapes.append(RING(x, y, 6))
        elif kind == "dot":
            shapes.append(DOT(x, y, 6))
        else:
            d = -dx if mirrored else dx
            shapes += [L(x - d * 9, y - 7, x, y, x - d * 7, y + 8)]
    return fig(*shapes)


def mirror_line(x, y1, y2):
    return [L(x, y1, x, y2)] + [L(x, y, x + 9, y + 7) for y in range(int(y1), int(y2) - 4, 9)]


def rural_venn():
    return fig(*venn((319, 786), (381, 786), (349, 836), 46),
               T(303, 783, "1"), T(350, 775, "2"), T(396, 783, "3"), T(326, 812, "4"), T(349, 800, "5"),
               T(373, 812, "6"), T(350, 847, "7"),
               T(240, 776, ("Rural", "ग्रामीण"), 15, "r"), ARROW(244, 776, 271, 776),
               T(459, 778, ("Women", "महिलाएँ"), 15, "l"), ARROW(455, 778, 429, 778),
               T(348, 916, ("Educated", "शिक्षित"), 15), ARROW(348, 908, 348, 884))


def small_venn(cx, cy, r=25):
    return venn((cx - 14, cy - 9), (cx + 14, cy - 9), (cx, cy + 15), r)


def grid_lines(x, y, cols, rows, w, h):
    return ([L(x + i * w, y, x + i * w, y + rows * h) for i in range(cols + 1)]
            + [L(x, y + j * h, x + cols * w, y + j * h) for j in range(rows + 1)])


def wheel(cx, cy, r, values):
    shapes = pie(cx, cy, r, [45] * 8, -90)
    for i, v in enumerate(values):
        shapes.append(T(*polar(cx, cy, r * .66, -67.5 + 45 * i), v, 17))
    return shapes


def bars(x, base, width, items):
    """Open bars: (left edge offset, height, label above, label below)."""
    shapes = []
    for dx, height, above, below in items:
        shapes.append(R(x + dx, base - height, width, height))
        if above:
            shapes.append(T(x + dx + width / 2, base - height - 11, above, 13))
        if below:
            shapes.append(T(x + dx + width / 2, base + 14, below, 13))
    return shapes


def engineers_pie():
    cx, cy, r = 337, 177, 86
    admin, engineers = (247.5, 292.5), (292.5, 427.5)
    shapes = pie(cx, cy, r, [45, 135, 180], 247.5)
    shapes.append(HATCH(0, 7, P(cx, cy, *arc_points(cx, cy, r, *admin))))
    for i in range(-8, 9):
        for j in range(-8, 9):
            x, y = cx + i * 11 + 4, cy + j * 11
            dist = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
            from math import atan2, degrees
            a = degrees(atan2(y - cy, x - cx)) % 360
            inside = engineers[0] + 4 < a or a < engineers[1] - 360 - 4
            if inside and 8 < dist < r - 5:
                shapes.append(DOT(x, y, 2.4))
    shapes += [T(345, 78, "12.5%", 14), T(449, 172, "37.5%", 14), T(239, 228, "50%", 14),
               R(480, 108, 32, 32), HATCH(0, 7, R(480, 108, 32, 32)),
               T(520, 124, ("Administrators", "प्रशासक"), 14, "l"),
               R(480, 153, 32, 32), *[DOT(486 + 10 * i, 159 + 10 * j, 2.4) for i in range(3) for j in range(3)],
               T(520, 169, ("Engineers", "इंजीनियर"), 14, "l"),
               R(480, 200, 32, 32), T(520, 216, ("Labourers", "मज़दूर"), 14, "l")]
    return fig(*shapes)


def and_gate(x, y):
    """AND with a bubble (NAND), 54 high, its output at x + 50."""
    return [L(x + 20, y + 54, x, y + 54, x, y, x + 20, y),
            CURVE(x + 20, y, x + 50, y, x + 50, y + 54, x + 20, y + 54), RING(x + 46.5, y + 27, 4)]


def or_gate(x, y, w, h):
    mid = y + h / 2
    return [CURVE(x, y, x + w * .45, y, x + w * .8, y + h * .2, x + w, mid),
            CURVE(x, y + h, x + w * .45, y + h, x + w * .8, y + h * .8, x + w, mid),
            CURVE(x, y, x + w * .26, y + h * .3, x + w * .26, y + h * .7, x, y + h)]


def circles_row(*items):
    return fig(R(0, 0, 122, 52), *[C(x, 26, r) for x, r in items], stroke=1.4)


def box_row(x, *shapes):
    return [R(x, 64, 82, 66), *shapes]


def tri_in_circle(cx, cy, turn, bar=False):
    pts = [polar(cx, cy, 27, turn + 120 * i) for i in range(3)]
    shapes = [C(cx, cy, 27), P(*[v for p in pts for v in p])]
    if bar:
        (ax, ay), (bx, by), (cx2, cy2) = pts
        shapes.append(L((ax + bx) / 2, (ay + by) / 2, (ax + cx2) / 2, (ay + cy2) / 2))
    return shapes


def hatched_boxes():
    """Five frames of crossed lines with dots, labelled (A) to (E)."""
    shapes = [R(249, 586, 405, 82)] + [L(249 + 81 * i, 586, 249 + 81 * i, 668) for i in range(1, 5)]
    dots = lambda x, pts: [DOT(x + a, 586 + b, 4) for a, b in pts]
    # (A), (B), (D): a grid of two upright and two level lines, one side of it closed.
    for i, closed, marks in ((0, "bottom", [(18, 20), (63, 20), (18, 63), (40, 63), (63, 63)]),
                             (1, "left", [(18, 19), (61, 19), (18, 41), (18, 64), (61, 64)]),
                             (3, "top", [(18, 19), (40, 19), (63, 19), (18, 63), (63, 63)])):
        x = 249 + 81 * i
        shapes += [L(x + 30, 596, x + 30, 658), L(x + 51, 596, x + 51, 658),
                   L(x + 9, 617, x + 73, 617), L(x + 9, 637, x + 73, 637)]
        if closed == "bottom":
            shapes.append(L(x + 30, 658, x + 51, 658))
        elif closed == "top":
            shapes.append(L(x + 30, 596, x + 51, 596))
        else:
            shapes.append(L(x + 9, 617, x + 9, 637))
        shapes += dots(x, marks)
    # (C), (E): the same grid turned by 45 degrees.
    for i, closed, marks in ((2, "top", [(41, 10), (10, 41), (72, 41), (56, 56), (40, 72)]),
                             (4, "right", [(41, 10), (56, 25), (10, 41), (72, 41), (41, 72)])):
        x = 249 + 81 * i
        shapes += [L(x + 11, 612, x + 57, 658),
                   L(x + 26, 597, x + 72, 643), L(x + 57, 597, x + 11, 643), L(x + 72, 612, x + 26, 658)]
        shapes.append(L(x + 26, 597, x + 11, 612) if closed == "top" else L(x + 57, 597, x + 72, 612))
        shapes += dots(x, marks)
    for i, name in enumerate(["(A)", "(B)", "(C)", "(D)", "(E)"]):
        shapes.append(T(289 + 81 * i, 684, name, 17))
    return fig(*shapes, scale=.9)


# ---------------------------------------------------------------- the questions

QUESTIONS = {}


def add(paper, n, **entry):
    assert (paper, n) not in QUESTIONS, (paper, n)
    QUESTIONS[paper, n] = entry


# Forest Range Officer 2012 -------------------------------------------------

add(F12, 112,
    q=("A survey was conducted on a sample of 1000 persons with reference to their knowledge of English, French "
       "and German. The result is represented in the Venn diagram.",
       "1000 व्यक्तियों के एक प्रतिदर्श पर अंग्रेज़ी, फ्रांसीसी तथा जर्मन भाषा के ज्ञान के संदर्भ में सर्वेक्षण किया गया। "
       "परिणाम वेन आरेख द्वारा दिखाया गया है।"),
    fig=fig(*venn((234, 152), (308, 152), (272, 209), 57),
            T(218, 127, "170"), T(324, 124, "180"), T(271, 139, "105"), T(271, 167, "175"), T(240, 190, "85"),
            T(306, 190, "78"), T(273, 236, "200"), scale=1.25),
    q2=("The ratio of the number of persons who do not know any language to those who know all the three "
        "languages is:",
        "किसी भी भाषा को न जानने वाले व्यक्तियों का तीनों भाषाओं को जानने वाले व्यक्तियों से अनुपात होगा:"),
    options=["1/27", "7/550", "1/25", "175/1000"])

add(F12, 124,
    q=("Three magazines are represented by three circles. The numbers given inside and outside are the number "
       "of people who read those magazines.",
       "तीन पत्रिकाएँ हैं जिन्हें तीन वृत्तों द्वारा दर्शाया गया है। बाहर और अन्दर दिये गये नंबर, पत्रिकाओं को पढ़ने वाले "
       "व्यक्तियों की संख्या को बताते हैं।"),
    fig=fig(R(247, 99, 316, 199), *venn((370, 170), (439, 170), (405, 223), 53),
            T(277, 120, "250"), T(277, 143, "(M₃)"), T(528, 117, "400"), T(528, 140, "(M₁)"),
            T(285, 254, "20"), T(286, 276, ("(None)", "(कोई नहीं)")), T(529, 251, "200"), T(529, 274, "(M₂)"),
            T(356, 147, "125"), T(453, 145, "315"), T(405, 155, "15"), T(405, 187, "40"), T(376, 207, "70"),
            T(436, 206, "30"), T(406, 249, "60")),
    q2=("What is the number of people who read at least two magazines?",
        "ऐसे लोगों की संख्या कितनी है जो कम से कम दो पत्रिकाएँ पढ़ते हैं?"),
    options=["145", "115", "100", "155"])

add(F12, 133,
    q=("What is the number of triangles in the figure?", "आकृति में कितने त्रिभुज हैं?"),
    fig=fig(P(190, 138, 260, 84, 418, 83, 420, 196, 349, 249, 191, 252),
            R(225, 111, 157, 113),
            L(190, 138, 349, 249), L(225, 111, 382, 224), L(260, 84, 420, 196),
            L(191, 252, 225, 224), L(225, 224, 382, 111), L(382, 111, 418, 83),
            L(190, 138, 225, 111), L(382, 224, 420, 196), scale=1.2),
    options=["18", "20", "24", "27"])

add(F12, 140,
    q=("The following pie chart shows the annual agricultural yield of a certain place. If the production is "
       "8100 tons, then rice is:",
       "निम्न पाई (Pie) चार्ट में किसी निश्चित स्थान का वार्षिक कृषि उत्पादन दिखाया गया है। यदि कुल उत्पादन 8100 टन हो तो "
       "चावल का भाग है:"),
    fig=fig(*pie(431, 186, 95, [100, 140, 40, 80], 250),
            T(458, 126, ("Wheat", "गेहूँ")), T(458, 148, "100°"), T(461, 224, ("Others", "अन्य")), T(461, 248, "140°"),
            T(379, 214, ("Rice", "चावल")), T(378, 237, "40°"), T(382, 150, ("Sugar", "चीनी")), T(381, 172, "80°"),
            scale=1.2),
    options=[("3240 tons", "3240 टन"), ("900 tons", "900 टन"), ("4860 tons", "4860 टन"), ("None", "कोई नहीं")])

# Forest Range Officer 2021 -------------------------------------------------

add(F21, 101,
    q=("The number of triangles in the following figure is:", "निम्नलिखित चित्र में कुल त्रिभुजों की संख्या है:"),
    fig=fig(P(522, 867, 621, 1008, 423, 1008), L(470, 942, 556, 916), L(470, 942, 583, 955),
            L(470, 942, 514, 977), L(423, 1008, 583, 955), L(532, 1008, 583, 955), scale=1.3),
    options=["8", "10", "12", "11"])

add(F21, 102,
    q=("The diagram below shows the number of students who got distinction in three different subjects out of "
       "500 students. The percentage of students who got distinction in exactly two subjects is:",
       "नीचे दिया गया चित्र 500 छात्रों में से उन छात्रों की संख्या दर्शाता है जिन्होंने तीन विभिन्न विषयों में विशिष्टता प्राप्त की "
       "है। ठीक दो विषयों में विशिष्टता प्राप्त करने वाले छात्रों का प्रतिशत है:"),
    fig=fig(*venn((466, 189), (431, 241), (501, 241), 52),
            L(518, 165, 540, 165), T(546, 165, ("Physics", "भौतिक विज्ञान"), 15, "l"),
            L(358, 242, 379, 242), T(352, 242, ("Chemistry", "रसायन विज्ञान"), 15, "r"),
            L(553, 243, 575, 243), T(580, 244, ("Maths", "गणित"), 15, "l"),
            T(466, 169, "42"), T(438, 209, "12"), T(495, 209, "15"), T(466, 228, "11"), T(466, 258, "13"),
            T(417, 267, "47"), T(519, 268, "50")),
    options=["8%", "9%", "10%", "12%"])

_OCT = [(399, 750), (501, 750), (544, 794), (544, 856), (499, 899), (400, 899), (356, 856), (356, 794)]
_OCT_NAMES = [(394, 741), (515, 746), (558, 796), (558, 858), (499, 916), (398, 916), (342, 856), (342, 794)]
add(F21, 113,
    q=("How many extra lines are needed to join all the distinct pairs of letters of the given figure?",
       "दिये गये चित्र में विभिन्न अक्षर युग्मों को आपस में जोड़ने के लिए कितनी अतिरिक्त रेखाओं की आवश्यकता है?"),
    fig=fig(P(*[v for p in _OCT for v in p]), *[T(x, y, c, 18) for (x, y), c in zip(_OCT_NAMES, "ABCDEFGH")],
            scale=1.15),
    options=["40", "25", "24", "20"])

add(F21, 136,
    q=("In the adjoining figure the area of the circle C is 9π. Then the area of the square PQRS is given by:",
       "संलग्न चित्र में यदि वृत्त C का क्षेत्रफल 9π है तो वर्ग PQRS का क्षेत्रफल क्या होगा?"),
    fig=fig(R(376, 99, 147, 146), C(449.5, 172, 73), T(364, 101, "S", 18), T(534, 101, "P", 18),
            T(363, 243, "R", 18), T(535, 243, "Q", 18), T(449, 227, "C", 18), scale=1.2),
    options=["24", "30", "81", "36"])


def _cross(x, top, left, mid, right, bottom):
    return [R(x, 683, 51, 51), R(x - 51, 734, 51, 51), R(x, 734, 51, 51), R(x + 51, 734, 51, 51),
            R(x, 785, 51, 50), T(x + 25, 709, top, 18), T(x - 26, 759, left, 18), T(x + 25, 759, mid, 18),
            T(x + 76, 759, right, 18), T(x + 25, 810, bottom, 18)]


add(F21, 146,
    q=("The missing number (?) is:", "लुप्त संख्या ‘?’ है:"),
    fig=fig(*_cross(404, "5", "16", "109", "2", "6"), *_cross(590, "51", "17", "?", "48", "13")),
    options=["7", "25", "49", "129"])

# Forest Range Officer 2025 -------------------------------------------------

add(F25, 112,
    q=("The missing character in the figure below is:", "नीचे दिए गए चित्र में लुप्त अक्षर है:"),
    tbl=table([["B", "G", "N"], ["D", "J", "R"], ["G", "N", "?"]]),
    options=["U", "V", "W", "X"])

add(F25, 116,
    q=("The missing number in the following figure is:", "नीचे दी गई आकृति में लुप्त संख्या है:"),
    tbl=table([["5", "4", "9"], ["6", "3", "?"], ["7", "2", "4"], ["65", "20", "45"]]),
    options=["1", "2", "3", "4"])

add(F25, 125,
    q=("How many triangles are there in the figure given below?", "नीचे दी गई आकृति में कितने त्रिभुज हैं?"),
    fig=fig(P(474, 61, 538, 184, 411, 184), L(474, 61, 445, 184), L(474, 61, 504, 184),
            L(444.5, 118, 503.7, 118), L(425.7, 155.6, 523.2, 155.6), scale=1.5),
    options=["9", "12", "15", NONE])

add(F25, 126,
    q=("The total number of squares in the following figure is:", "नीचे दिए गए चित्र में वर्गों की कुल संख्या है:"),
    fig=fig(*grid_lines(0, 0, 4, 4, 52, 52), stroke=1.3),
    options=["64", "80", "100", NONE])

add(F25, 141,
    q=("What is the missing number in the following figure?", "नीचे दिए गये चित्र में लुप्त संख्या क्या है?"),
    fig=fig(P(523, 66, 623, 196, 424, 196), P(424, 103, 623, 103, 523, 235),
            T(523, 89, "7"), T(588, 122, "15"), T(586, 180, "31"), T(523, 210, "63"), T(459, 183, "127"),
            T(456, 122, "?"), scale=1.35),
    options=["190", "221", "255", "275"])

# Lower PCS 2010 ------------------------------------------------------------


def _thirds(cx, a, b, c):
    shapes = [C(cx, 638, 54)] + [L(cx, 638, *polar(cx, 638, 54, d)) for d in (90, 210, 330)]
    return shapes + [T(cx, 610, a, 18), T(cx - 26, 655, b, 18), T(cx + 26, 655, c, 18)]


add(L10, 125,
    q=("Which one will replace the question mark?", "प्रश्न चिह्न को कौन प्रतिस्थापित करेगा?"),
    fig=fig(*_thirds(124, "30", "48", "24"), *_thirds(259, "36", "45", "72"), *_thirds(395, "?", "48", "60")),
    options=["40", "46", "96", "75"])


def _option_frame(*shapes):
    return fig(R(0, 0, 86, 70), *shapes)


add(L10, 138,
    q=("Which figure should come in place of the question mark (?)",
       "प्रश्नवाचक चिह्न (?) के स्थान पर कौन सा चित्र आना चाहिये:"),
    fig=fig(*box_row(0, L(0, 64, 41, 130, 82, 64)), *box_row(102, L(102, 130, 143, 64, 184, 130)),
            *box_row(204, *tri_in_circle(245, 97, 90)), *box_row(306, T(347, 97, "?", 24))),
    of=[_option_frame(*tri_in_circle(43, 35, -90)), _option_frame(*tri_in_circle(43, 35, 0)),
        _option_frame(*tri_in_circle(43, 35, -90, bar=True)), None],
    options=[("Figure (a)", "आकृति (a)"), ("Figure (b)", "आकृति (b)"), ("Figure (c)", "आकृति (c)"),
             ("None of the above", "उपरोक्त में से कोई नहीं")])

add(L10, 141,
    q=("Choose the diagram that illustrates the relationship of Females, Mothers and Post-graduates.",
       "उस आरेख को चयनित कीजिये जो स्त्रियाँ, माताएँ और स्नातकोत्तरों के सम्बन्धों को इंगित करता है:"),
    fig=fig(C(91, 112, 34), C(78, 112, 10), C(104, 112, 10),
            C(180, 112, 34), C(173, 112, 12), C(188, 112, 12),
            C(262, 112, 34), C(276, 112, 12), C(296, 112, 20),
            *venn((366, 96), (403, 96), (383, 126), 31),
            T(95, 184, "(1)"), T(180, 184, "(2)"), T(273, 184, "(3)"), T(383, 184, "(4)")),
    options=["1", "2", "3", "4"])

add(L10, 143,
    q=("How many triangles are there in the following figure?", "निम्नलिखित चित्र में कितने त्रिभुज हैं?"),
    fig=fig(P(140, 861, 410, 861, 410, 961, 70, 961), L(140, 861, 176, 961), L(226, 861, 176, 961),
            L(140, 861, 410, 961), L(410, 861, 320, 961)),
    options=["8", "9", "12", "15"])

# Lower PCS 2021 ------------------------------------------------------------

add(L21, 116,
    q=("In the given table find the missing value (?)", "दी गयी तालिका में लुप्त मान (?) ज्ञात कीजिये।"),
    tbl=table([["25", "144", "60"], ["81", "225", "135"], ["49", "289", "?"]]),
    options=["119", "120", "170", "190"])

add(L21, 143,
    q=("How many rectangles are in the given figure?", "दी गयी आकृति में कुल कितने आयत हैं?"),
    fig=fig(R(418, 544, 212, 100), L(524, 544, 524, 644), L(336, 594, 712, 594),
            L(418, 544, 336, 594, 418, 644), L(630, 544, 712, 594, 630, 644)),
    options=["8", "9", "7", "10"])

add(L21, 149,
    q=("Find the missing term (?) in the given figure:", "दी गयी आकृति में लुप्त पद (?) ज्ञात कीजिये:"),
    fig=fig(R(128, 66, 312, 196), L(298, 66, 298, 262), L(128, 164, 440, 164),
            L(128, 66, 440, 262), L(128, 262, 440, 66),
            T(246, 87, "20160", 18), T(336, 87, "4", 18), T(401, 153, "4", 18), T(406, 186, "8", 18),
            T(320, 217, "24", 18), T(250, 246, "96", 18), T(158, 214, "480", 18), T(159, 117, "?", 18)),
    options=["860", "1140", "2880", "3240"])

# Lower PCS 2024 ------------------------------------------------------------

_STAR_AT = [(320, 754), (376, 785), (376, 849), (318, 877), (264, 849), (265, 779)]
add(L24, 101,
    q=("The missing number (?) in the given figure is:", "दिये गये चित्र में विलुप्त संख्या (?) है:"),
    fig=fig(P(321, 726, 404, 861, 233, 861), P(235, 766, 405, 767, 318, 902),
            *[T(x, y, v) for (x, y), v in zip(_STAR_AT, ["7", "16", "34", "?", "142", "286"])], scale=1.4),
    options=["65", "70", "75", "60"])

add(L24, 102,
    q=("A die is thrown four times and its four different positions are given below:",
       "एक पासा चार बार फेंका गया और इसकी चार अलग-अलग स्थितियाँ नीचे दी गई हैं:"),
    fig=fig(*die(185, 63, "6", "3", "2", "(i)"), *die(296, 63, "6", "2", "4", "(ii)"),
            *die(407, 63, "5", "6", "4", "(iii)"), *die(518, 63, "1", "4", "2", "(iv)")),
    q2=("Which number is on the face opposite to 6?", "6 के विपरीत सतह पर कौन सी संख्या है?"),
    options=["1", "3", "2", "4"])

add(L24, 116,
    q=("How many triangles are there in the given figure?", "दी गयी आकृति में कुल कितने त्रिभुज हैं?"),
    fig=fig(R(473, 594, 198, 142), L(473, 594, 374, 665, 473, 736), L(374, 665, 671, 665),
            L(473, 594, 671, 736), L(473, 736, 671, 594)),
    options=["15", "16", "17", "18"])

add(L24, 119,
    q=("Find the missing number (?) in the given figure:", "दी गई आकृति में लुप्त संख्या (?) ज्ञात कीजिये:"),
    tbl=table([["13", "12", "5"], ["17", "15", "8"], ["25", "24", "?"], ["29", "21", "20"]]),
    options=["7", "9", "11", "15"])

add(L24, 129,
    q=("Which one of the following Venn diagrams represents the correct relationship among the given elements?\n"
       "Human beings, Males, Fathers, Brothers, Mothers, Sisters",
       "निम्न वेन आरेखों में से कौन सा आरेख दिये गये अवयवों के सही संबंध को दर्शाता है?\n"
       "मानव, पुरुष, पिता, भाई, माता, बहन"),
    of=[circles_row((30, 14), (83, 22), (76, 11), (90, 11)),
        circles_row((31, 22), (24, 11), (38, 11), (75, 14), (93, 14)),
        circles_row((25, 13), (43, 13), (61, 13), (79, 13), (97, 13)),
        circles_row((18, 9), (44, 9), (86, 23), (86, 15), (86, 7))])

add(L24, 133,
    q=("In the given diagram, circles A, B and C represent players who can play Cricket, Hockey and Volleyball "
       "respectively.",
       "दिये गये आरेख में, वृत्त A, B और C क्रमशः क्रिकेट, हॉकी और वॉलीबॉल खेलने वाले खिलाड़ियों को दर्शाते हैं।"),
    fig=fig(*venn((486, 479), (424, 479), (455, 530), 50),
            T(542, 447, "A", 18), T(371, 447, "B", 18), T(497, 578, "C", 18),
            T(403, 466, "4"), T(455, 468, "8"), T(507, 468, "2"), T(425, 511, "3"), T(455, 500, "5"),
            T(485, 511, "7"), T(454, 556, "9"), scale=1.25),
    q2=("Then the number of players who can play Cricket and Volleyball but not Hockey is:",
        "तब उन खिलाड़ियों की संख्या जो क्रिकेट और वॉलीबॉल खेल सकते हैं, परन्तु हॉकी नहीं खेल सकते हैं, है:"),
    options=["5", "7", "8", "9"])

add(L24, 141,
    q=("In the following diagram the rectangle represents males, the square represents education, the triangle "
       "represents urban and the circle represents civil servants.",
       "दिये गये चित्र का अवलोकन करें। जहाँ पर आयत पुरुषों को दर्शाता है, वर्ग शिक्षित को दर्शाता है, त्रिभुज शहरी को "
       "दर्शाता है तथा वृत्त सिविल सेवक को दर्शाता है।"),
    fig=fig(R(346, 178, 176, 95), R(421, 113, 131, 129), P(370, 130, 497, 130, 433, 229), C(413, 254, 67),
            T(405, 150, "3"), T(447, 150, "8"), T(531, 142, "13"), T(358, 196, "7"), T(498, 203, "9"),
            T(433, 208, "5"), T(456, 231, "4"), T(432, 258, "10"), T(412, 294, "6"), scale=1.25),
    q2=("Then the number of civil servant males who are neither educated nor urban is:",
        "तब वो संख्या जो न ही शिक्षित है न ही शहरी, लेकिन सिविल सेवक पुरुष है, है:"),
    options=["4", "10", "16", "9"])

add(L24, 145,
    q=("How many rectangles are there in the given figure?", "दी गयी आकृति में कुल कितने आयत हैं?"),
    fig=fig(P(303, 734, 429, 860, 387, 902, 261, 776), P(387, 734, 429, 776, 303, 902, 261, 860),
            R(303, 776, 84, 84), L(345, 776, 345, 860), L(303, 818, 387, 818), scale=1.2),
    options=["15", "20", "16", "23"])

add(L24, 146,
    q=("How many triangles are there in the given figure?", "दी गयी आकृति में कुल कितने त्रिभुज हैं?"),
    fig=fig(R(290, 186, 122, 123), L(290, 247, 412, 247), L(351, 65, 351, 309),
            L(290, 186, 351, 65, 412, 186), L(290, 247, 351, 125, 412, 247), L(290, 309, 351, 186, 412, 309),
            scale=1.1),
    options=["21", "17", "23", "25"])

# Upper PCS 2010 and 2012 (General Studies) ---------------------------------

add(U10, 149,
    q=("In the following diagram, which part represents the educated rurals?",
       "नीचे दिए चित्र में कौन सा भाग शिक्षित ग्रामीणों को दर्शाता है?"),
    fig=rural_venn(),
    options=["5, 6", "4, 5, 2", "4, 5", "4, 5, 7"])


def _india():
    shapes = [P(*OUTLINE)]
    for (lx, ly, name), (bx, by, turn) in zip(
            [(347, 337, "(a)"), (381, 309, "(b)"), (415, 345, "(c)"),
             (364, 391, "(d)")],
            [(370, 334, -20), (402, 315, -15), (440, 341, -20), (389, 387, -28)]):
        shapes += [OVAL(bx, by, 11, 5.5, turn), T(lx, ly, name, 14)]
    return fig(*shapes, scale=.75, stroke=1.3)


add(U12G, 138,
    q=("On the outline map of India, (a), (b), (c) and (d) show the location of four coal fields. Which one is "
       "not correctly shown on the map?",
       "भारत के रेखा मानचित्र पर (a), (b), (c) और (d) चार कोयला क्षेत्रों को प्रदर्शित किया गया है। इनमें से किस एक को "
       "मानचित्र पर सही नहीं दिखाया गया है?"),
    fig=_india(),
    options=[("Satpura", "सतपुड़ा"), ("Son valley", "सोन घाटी"), ("Korba", "कोरबा"), ("Karanpura", "कर्णपुरा")])

# Upper PCS 2012 (Aptitude) -------------------------------------------------

add(U12A, 2,
    q=("The following chart shows the percentage of Engineers, Labourers and Administrators working in a "
       "company. If the total number of Engineers is 75, then the number of Labourers is:",
       "निम्नलिखित रेखाचित्र एक कम्पनी में कार्यरत इंजीनियरों, मज़दूरों व प्रशासकों का प्रतिशत दर्शाता है। यदि इंजीनियरों की "
       "कुल संख्या 75 है, तो मज़दूरों की संख्या होगी:"),
    fig=engineers_pie(),
    options=["100", "150", "175", NONE])

add(U12A, 15, **food(
    "Which of the following diets would supply maximum protein?",
    "निम्नलिखित में से कौन सा आहार अधिकतम प्रोटीन देगा?",
    [("150 g of A and 200 g of B", "A का 150 ग्रा. व B का 200 ग्रा."),
     ("100 g of B and 200 g of C", "B का 100 ग्रा. व C का 200 ग्रा."),
     ("500 g of A", "A का 500 ग्रा."), ("350 g of C", "C का 350 ग्रा.")]))

add(U12A, 16, **food(
    "All the following diets would supply at least 75 g of fats. Which of these diets would cost the least?",
    "निम्नलिखित सभी आहार कम से कम 75 ग्रा. वसा देते हैं। इनमें से कौन सा आहार सबसे सस्ता होगा?",
    [("200 g of A and 150 g of B", "A के 200 ग्रा. व B के 150 ग्रा."),
     ("500 g of B and 100 g of A", "B के 500 ग्रा. व A के 100 ग्रा."),
     ("300 g of A", "A के 300 ग्रा."), ("200 g of C", "C के 200 ग्रा.")]))

add(U12A, 17, **food(
    "If one's diet has 100 g each of A, B and C, what is the amount of fat in the diet?",
    "यदि किसी के आहार में A, B व C प्रत्येक 100-100 ग्राम हों तो आहार में वसा की मात्रा कितनी है?",
    [("45 g", "45 ग्रा."), ("50 g", "50 ग्रा."), ("65 g", "65 ग्रा."), ("None of the above", "इनमें से कोई नहीं")]))

add(U12A, 32,
    q=("The minimum number of colours required to fill the spaces in the diagram without any two adjacent "
       "spaces having the same colour is:",
       "नीचे दिये गये चित्र के भागों में भरे जाने वाले विभिन्न रंगों की न्यूनतम संख्या, जहाँ पर दो पास-पास के भागों में एक सा रंग "
       "नहीं है, होगी:"),
    fig=fig(P(525, 135, 962, 765, 85, 765), P(525, 305, 778, 681, 265, 681),
            L(306, 460, 378, 518), L(742, 460, 672, 518), L(523, 681, 523, 765),
            P(524, 450, 630, 606, 418, 606),
            L(524, 305, 524, 450), L(265, 681, 418, 606), L(778, 681, 630, 606),
            L(524, 548, 480, 518), L(524, 548, 568, 518), L(524, 548, 524, 606), scale=.3),
    options=["6", "5", "4", "3"])

add(U12A, 57,
    q=("Find the missing number (marked as ?) in the following figure:",
       "निम्नांकित रेखाचित्र में छूटी हुई संख्या (? से चिह्नित) ज्ञात कीजिए:"),
    fig=fig(R(409, 529, 66, 80), L(475, 529, 541, 529), R(541, 529, 66, 80),
            L(475, 529, 508, 498, 541, 529), P(475, 609, 508, 586, 541, 609, 508, 634),
            T(508, 517, "3", 18), T(441, 570, "4", 18), T(508, 570, "?", 18), T(574, 570, "4", 18),
            T(508, 610, "4", 18), scale=1.3),
    options=["4", "5", "7", "8"])

add(U12A, 58,
    q=("The result of a survey of 1000 students about their knowledge of History (H), Geography (G) and Civics "
       "(C) is given below:",
       "1000 छात्रों के इतिहास (H), भूगोल (G) तथा नागरिक शास्त्र (C) के ज्ञान के सर्वेक्षण का परिणाम नीचे चित्र में दिया है:"),
    fig=fig(*venn((406, 146), (470, 146), (438, 199), 50),
            T(344, 147, "G", 18), T(531, 147, "H", 18), T(495, 230, "C", 18),
            T(386, 128, "200"), T(497, 133, "220"), T(438, 138, "120"), T(438, 163, "100"), T(413, 180, "80"),
            T(465, 182, "110"), T(442, 230, "170"), scale=1.3),
    q2=("What is the ratio of those who know all three subjects to those who know only Civics?",
        "जो छात्र तीनों विषय जानते हैं तथा जो छात्र केवल नागरिक शास्त्र जानते हैं, उनका अनुपात क्या है?"),
    options=["1/9", "1/10", "5/27", NONE])

# Upper PCS 2021 ------------------------------------------------------------

add(U21G, 95,
    q=("The output C of the given logic circuit is:", "दिए गए लॉजिक सर्किट का आउटपुट C है:"),
    fig=fig(T(145, 747, "A", 18), T(145, 778, "1", 18), L(159, 747, 217, 747), L(159, 778, 217, 778),
            *and_gate(217, 735), L(267, 764, 314, 764, 314, 800, 413, 800),
            T(143, 875, "B", 18), T(143, 907, "1", 18), L(159, 875, 222, 875), L(159, 907, 222, 907),
            *or_gate(216, 863, 49, 56), L(265, 891, 314, 891, 314, 853, 413, 853),
            *or_gate(402, 783, 79, 86), L(481, 826, 530, 826), T(545, 826, "C", 18)),
    options=["0", "1", "A", "B"])

add(U21, 31,
    q=("The following table shows the average monthly household expenditure on different items:",
       "निम्नलिखित तालिका, किसी महीने में विभिन्न मदों में होने वाले औसत मासिक घरेलू खर्च को दर्शाती है:"),
    tbl=table([[("Items", "मद"), ("Expenditure (in ₹)", "खर्च (₹ में)")], [("Food", "भोजन"), "4500"],
               [("Rent", "किराया"), "1800"], [("Education", "शिक्षा"), "650"], [("Others", "अन्य"), "2400"]], head=1),
    q2=("To represent the data by a percentage bar diagram, the portion for rent in the bar would be:",
        "यदि आँकड़ों को प्रतिशत दण्ड चित्र द्वारा दर्शाया जाए, तो दण्ड में किराये का भाग होगा:"),
    options=["48.13%", "6.95%", "19.25%", "25.67%"])

add(U21, 33,
    q=("On the basis of the following information, tell how many girls are tall?",
       "निम्नलिखित जानकारी के आधार पर बतायें कि कितनी लड़कियाँ लम्बी हैं?"),
    tbl=table([[("Children", "बच्चे"), ("Medium", "औसत"), ("Short", "छोटा"), ("Tall", "लम्बा"), ("Total", "कुल")],
               [("Boys", "लड़के"), "–", "–", "20", "–"], [("Girls", "लड़कियाँ"), "–", "–", "–", "64"],
               [("Total", "कुल"), "–", "60", "–", "–"]], head=1, cap=("Height", "कद")),
    q2=("• Half the children are either tall or short.\n• Forty percent of the children are girls.\n"
        "• One third of the boys are of medium height.",
        "• आधे बच्चे या तो लम्बे हैं या छोटे हैं।\n• चालीस प्रतिशत बच्चे लड़कियाँ हैं।\n• एक तिहाई लड़के औसत कद के हैं।"),
    options=["0", "10", "20", ("Cannot be determined", "ज्ञात नहीं किया जा सकता")])

add(U21, 34,
    q=("On the basis of the following bar diagram, what is the percentage increase in the number of movie "
       "theatres from 1960 to 1990?",
       "नीचे दिए गए दण्ड आलेख के आधार पर बताइये कि 1960 से 1990 तक चित्रपट थिएटरों की संख्या में कितने प्रतिशत की वृद्धि हुई?"),
    fig=fig(L(336, 96, 336, 265, 634, 265),
            *[L(332, 265 - 27.2 * i, 340, 265 - 27.2 * i) for i in range(1, 7)],
            *[T(328, 265 - 27.2 * i, v, 13, "r")
              for i, v in enumerate(["0", "5,000", "10,000", "15,000", "20,000", "25,000", "30,000"])],
            T(286, 76, ("Number of theatres", "थिएटरों की संख्या"), 13, "l"),
            *bars(374, 265, 21, [(0, 13.6, "2,500", "1960"), (52, 33, "6,000", "1970"), (104, 82, "15,000", "1980"),
                                 (157, 141.4, "26,000", "1990"), (210, 163, "30,000", "2000")]),
            T(493, 296, ("Years", "वर्ष"), 14), stroke=1.4),
    options=["12%", "120%", "940%", "1300%"])

add(U21, 35,
    q=("The following bar diagram shows the population of Mumbai and Delhi (in thousands) in a certain year. "
       "Numbers within brackets give the % of males in the population.",
       "निम्नलिखित दण्ड आलेख किसी वर्ष की मुम्बई और दिल्ली की जनसंख्या (हजार में) दर्शाता है। कोष्ठक के अंक जनसंख्या में "
       "पुरुषों का प्रतिशत दर्शाते हैं।"),
    fig=fig(L(344, 870, 558, 870), R(369, 791, 51, 79), R(482, 811, 51, 59),
            T(394, 759, "(55)"), T(394, 778, "12,500"), T(507, 777, "(54)"), T(507, 797, "8,400"),
            T(394, 887, ("Mumbai", "मुम्बई")), T(507, 887, ("Delhi", "दिल्ली")), scale=1.2),
    q2=("If 90% of the males in Mumbai are literate and 80% of the females in Delhi are literate, then the ratio "
        "of the number of illiterate males in Mumbai to the number of illiterate females in Delhi is close to:",
        "यदि मुम्बई में 90% पुरुष साक्षर हों और दिल्ली में 80% महिलायें साक्षर हों, तो मुम्बई में निरक्षर पुरुषों की संख्या और "
        "दिल्ली में निरक्षर महिलाओं की संख्या का निकटतम अनुपात होगा:"),
    options=["0.89", "0.32", "1.73", "0.61"])

add(U21, 39,
    q=("In a code language, the following numbers are coded with the symbols given below:",
       "एक कूट भाषा में, निम्नलिखित संख्याओं को नीचे दिये गये प्रतीकों के साथ कूटित किया गया है:"),
    tbl=table([[("No.", "संख्या"), "1", "2", "3", "4", "5", "6", "7", "8", "9"],
               [("Symbol", "प्रतीक"), "@", "#", "$", "%", "^", "&", "*", "~", "+"]]),
    q2=("Then the sum of ‘& % $’ and ‘+ ^ #’ in the code language is:", "कूट भाषा में ‘& % $’ और ‘+ ^ #’ का योग है:"),
    options=["^ + ^ @", "@ ^ + ^", "& @ * $", "~ ^ % #"])


def _sections_pie():
    shapes = pie(157, 515, 93, [72, 43.2, 28.8, 79.2, 90, 46.8], -90)
    for x, y, name, share in [(184, 452, "A", "20%"), (227, 508, "B", "12%"), (201, 548, "C", "8%"),
                              (156, 556, "D", "22%"), (102, 501, "E", "25%"), (131, 444, "F", "13%")]:
        shapes += [T(x, y - 1, name, 14), T(x + (6 if name == "C" else 0), y + 18, share, 14)]
    return fig(*shapes, scale=1.3)


add(U21, 42,
    q=("The pie chart shows how the students are divided among sections A to F.",
       "पाई चार्ट अनुभाग A से F तक में छात्रों का वितरण दर्शाता है।"),
    fig=_sections_pie(),
    q2=("If the total number of students is 3000, then the number of students in sections A and B together is:",
        "यदि छात्रों की कुल संख्या 3000 हो, तो भाग A तथा भाग B में मिलाकर छात्रों की संख्या है:"),
    options=["840", "960", "720", "880"])

add(U21, 44,
    q=("Find out the missing number:", "लुप्त संख्या ज्ञात कीजिए:"),
    fig=fig(*wheel(237, 158, 100, ["67", "16", "4", "3", "22", "5", "1", "?"]), scale=1.2),
    options=["8", "9", "10", "13"])

add(U21, 46,
    q=("The missing letter in the following is:", "निम्नलिखित में लुप्त अक्षर है:"),
    tbl=table([["B", "G", "L"], ["C", "H", "M"], ["G", "L", "?"]]),
    options=["R", "O", "P", "Q"])

add(U21, 49,
    q=("Study the different positions of a cube as given below. Which number will occur on the face opposite "
       "to 4?",
       "नीचे दिए गए एक घन की विभिन्न स्थितियों का अध्ययन कीजिए और बताइए कि 4 के विपरीत फलक पर कौन सी संख्या आयेगी?"),
    fig=fig(*die(299, 1062, "5", "1", "3", "(i)"), *die(392, 1062, "3", "4", "5", "(ii)"),
            *die(510, 1062, "4", "3", "2", "(iii)"), *die(603, 1062, "2", "3", "1", "(iv)")),
    options=["3", "5", "1", "6"])


def _nested_squares():
    shapes = [R(261, 63, 186, 187), P(354, 63, 447, 156.5, 354, 250, 261, 156.5),
              R(308, 110, 92, 93), P(354, 110, 400, 156.5, 354, 203, 308, 156.5),
              R(331, 133, 46, 47), L(354, 63, 354, 250), L(261, 156.5, 447, 156.5)]
    for x, y in [(354, 63), (447, 156.5), (354, 250), (261, 156.5), (308, 110), (400, 110), (400, 203),
                 (308, 203), (308, 156.5), (400, 156.5), (331, 133), (377, 133), (377, 180), (331, 180)]:
        shapes.append(DOT(x, y, 2.6))
    return fig(*shapes, scale=1.5, stroke=1.4)


add(U21, 51,
    q=("What is the number of squares in the following figure?", "नीचे दिये गये चित्र में वर्गों की संख्या कितनी है?"),
    fig=_nested_squares(),
    options=["12", "17", "13", NONE])

add(U21, 57,
    q=("Find the missing number (?).", "लुप्त संख्या (?) ज्ञात करें।"),
    fig=fig(*side_triangle(184, "5", "3", "4", "19"), *side_triangle(312, "7", "5", "6", "?"),
            *side_triangle(440, "6", "4", "5", "29")),
    options=["25", "37", "41", "47"])


def _budget_pie():
    return fig(*pie(282, 172, 115, [126, 64.8, 50.4, 118.8], -90),
               T(333, 150, "35%"), T(311, 241, "18%"), T(236, 240, "14%"), T(233, 141, "33%"),
               L(152, 128, 188, 138), T(150, 118, ("Income Tax", "आयकर"), 15, "r"),
               L(377, 137, 402, 125), T(402, 113, ("Sales Tax", "बिक्री कर"), 15, "l"),
               L(180, 266, 205, 244), T(168, 279, ("Excise and", "उत्पाद एवं"), 15),
               T(168, 300, ("Custom duty", "सीमा शुल्क"), 15),
               L(322, 269, 349, 288), T(376, 301, ("Miscellaneous", "विविध"), 15), scale=.9)


add(U21, 68,
    q=("If the budget of a country is presented as follows:", "यदि किसी देश के बजट को निम्न प्रकार से दर्शाया जाये:"),
    fig=_budget_pie(),
    q2=("Then the angle for income tax on a pie chart is:", "तो पाई-आलेख में आयकर का कोण होगा:"),
    options=["118.8°", "120°", "117.6°", "126°"])

add(U21, 70,
    q=("For the shaded region given below, which of the following is correct?",
       "नीचे दिए गये छायांकित क्षेत्र के लिए निम्नलिखित में से कौन सा सही है?"),
    fig=fig(L(170, 847, 170, 988, 391, 988), L(170, 988, 299, 860), L(170, 847, 311, 988),
            HATCH(0, 5.5, P(170, 847, 240.5, 917.5, 170, 988)),
            T(318, 874, "y = x", 15), ARROW(286, 961, 308, 961), T(352, 960, "x + y = 4", 15),
            T(146, 990, "(0, 0)", 15), scale=1.15),
    options=["x ≥ 0, y ≤ x", "x = 0, y ≥ x", "x ≥ 0, y ≥ x", "x > 0, y > x"])

add(U21, 78,
    q=("In the figure, the shaded region represents:", "चित्र में छायांकित क्षेत्र निरूपित करता है:"),
    fig=fig(*venn((125, 128), (206, 128), (165, 209), 51),
            HATCH(-55, 6, C(125, 128, 51), C(206, 128, 51)), HATCH(-55, 6, C(125, 128, 51), C(165, 209, 51)),
            T(121, 65, "A", 18), T(211, 65, "B", 18), T(229, 210, "C", 18), scale=1.2),
    options=["A ∪ B ∪ C", "A ∪ (B ∩ C)", "A ∩ (B ∩ C)", "A ∩ (B ∪ C)"])

# Upper PCS 2024 ------------------------------------------------------------

add(U24, 18,
    q=("For a class of 500 students, the following diagram shows the number of students who failed in different "
       "subjects. What is the percentage of students who failed in two subjects only?",
       "500 विद्यार्थियों की एक कक्षा के लिए, निम्नलिखित आरेख उन विद्यार्थियों की संख्या को प्रदर्शित करता है जो विभिन्न विषयों में "
       "अनुत्तीर्ण हैं। केवल दो विषयों में अनुत्तीर्ण विद्यार्थियों का प्रतिशत क्या है?"),
    fig=fig(*venn((417, 782), (483, 782), (450, 834), 53),
            T(352, 780, "A", 18), T(549, 780, "B", 18), T(498, 881, "C", 18),
            T(401, 762, "30"), T(450, 767, "10"), T(502, 770, "75"), T(421, 820, "12"), T(450, 803, "5"),
            T(481, 820, "12"), T(450, 856, "50"), scale=1.25),
    options=["6.8", "7.8", "31", NONE])

add(U24, 27,
    q=("Select the missing letter from the given alternatives:", "दिए गए विकल्पों से विलुप्त वर्ण चुनिए:"),
    tbl=table([["D", "D", "D"], ["D", "I", "F"], ["I", "?", "L"]]),
    options=["M", "N", "P", "R"])

add(U24, 28,
    q=("Five books A, B, C, D and E are placed one on top of the other, starting with A, as follows:",
       "पाँच पुस्तकें A, B, C, D और E, A से प्रारम्भ करते हुए एक के ऊपर एक निम्न प्रकार से रखी जाती हैं:"),
    tbl=table([["E"], ["D"], ["C"], ["B"], ["A"]]),
    q2=("Book A at the bottom is removed and placed on the top. This procedure is repeated two more times. Which "
        "book will be in the middle?",
        "सबसे नीचे रखी पुस्तक A को हटाया जाता है और उसे सबसे ऊपर रख दिया जाता है। यह प्रक्रिया दो बार और दोहरायी जाती "
        "है। कौन सी पुस्तक बीच में होगी?"),
    options=["B", "A", "C", "D"])

add(U24, 32,
    q=("Select the number from the given options that can replace the question mark (?) in the following:",
       "दिए गए विकल्पों में से उस संख्या का चयन कीजिए जो निम्नलिखित में प्रश्न चिह्न (?) को प्रतिस्थापित कर सके:"),
    fig=fig(*plus(64, 1029, "2", "98", "28", "8", "14"), *plus(266, 1029, "11", "68", "20", "55", "17"),
            *plus(466, 1029, "8", "27", "?", "56", "9"), stroke=1.4),
    options=["30", "21", "35", "42"])


def _marks_chart():
    base = 244
    shapes = [L(251, 55, 251, base, 682, base)]
    for v in (20, 40, 60, 80):
        y = base - v * 1.89
        shapes += [L(247, y, 256, y), T(243, y, str(v), 14, "r")]
    for left, name, marks in [(281, "Test I", (60, 40, 70)), (382, "Test II", (50, 60, 70)),
                              (482, "Test III", (60, 80, 50)), (583, "Test IV", (80, 60, 40))]:
        for i, (who, m) in enumerate(zip("VRN", marks)):
            h = m * 1.89
            shapes += [R(left + 22.5 * i, base - h, 22.5, h), T(left + 22.5 * i + 11, base - h - 11, str(m), 13),
                       T(left + 22.5 * i + 11, 204, who, 14)]
        shapes.append(T(left + 34, 258, name, 14))
    return fig(*shapes, stroke=1.3)


add(U24, 60,
    q=("The marks obtained by R, N and V in a test series are shown in the bar graph given below:",
       "एक टेस्ट सीरीज़ में R, N और V द्वारा प्राप्त अंक नीचे दिए गए दण्ड आरेख में दिखाए गए हैं:"),
    fig=_marks_chart(),
    q2=("Which of the following statements is correct?", "निम्नलिखित में से कौन सा कथन सही है?"),
    options=[("N scored more marks than R and V in the overall test series.",
              "पूरी टेस्ट सीरीज़ में N ने R और V से अधिक अंक प्राप्त किए।"),
             ("V scored less marks than N and R in the overall test series.",
              "पूरी टेस्ट सीरीज़ में V ने N और R से कम अंक प्राप्त किए।"),
             ("N and R scored more marks than V in the overall test series.",
              "पूरी टेस्ट सीरीज़ में N और R ने V से अधिक अंक प्राप्त किए।"),
             ("N and R both scored less marks than V in the overall test series.",
              "पूरी टेस्ट सीरीज़ में N और R दोनों ने V से कम अंक प्राप्त किए।")],
    t=["hi"])

add(U24, 61, **teachers(
    "By what percentage should E be decreased so that the new E and C become equal?",
    "E को कितने प्रतिशत घटाया जाए कि नया E और C बराबर हो जाएँ?",
    ["10%", "20%", "25%", "35%"]))

add(U24, 62, **teachers(
    "By what percent is the sum of H and S less than the sum of E, M and C?",
    "H और S का योग, E, M और C के योग से कितने प्रतिशत कम है?",
    ["32⅓%", "33⅓%", "35⅔%", "40%"]))

add(U24, 63, **teachers(
    "Consider the following statements:\nI. M = C + S\nII. S = H – E\nWhich of the above statements is/are "
    "correct?",
    "निम्नलिखित कथनों पर विचार कीजिए:\nI. M = C + S\nII. S = H – E\nउपर्युक्त कथनों में से कौन सा/से सही है/हैं?",
    [("Only I", "केवल I"), ("Only II", "केवल II"), ("Neither I nor II", "न तो I और न ही II"),
     ("Both I and II", "I और II दोनों")]))

add(U24, 64, **teachers(
    "Consider the following statements:\nI. H = 2(E – S)\nII. M = S + C\nIII. H + E = M + C + S\nWhich of the above "
    "statements is/are correct?",
    "निम्नलिखित कथनों पर विचार कीजिए:\nI. H = 2(E – S)\nII. M = S + C\nIII. H + E = M + C + S\nउपर्युक्त कथनों में से "
    "कौन सा/से सही है/हैं?",
    [("I and II", "I और II"), ("II and III", "II और III"), ("III and I", "III और I"), ("None", "कोई नहीं")]))

add(U24, 65, **teachers(
    "If M is increased by 8% and S is decreased by 25%, then the total number of teachers who teach Maths and "
    "Science is:",
    "यदि M में 8% की वृद्धि और S में 25% की कमी की जाए, तो गणित और विज्ञान पढ़ाने वाले शिक्षकों की कुल संख्या होगी:",
    ["410", "414", "526", "540"]))

add(U24, 67,
    q=("How many triangles are there in the following figure?", "नीचे दी गई आकृति में कितने त्रिभुज हैं?"),
    fig=fig(R(418, 593, 114, 114), L(418, 707, 532, 593), L(418, 593, 490, 775),
            L(476, 707, 476, 775, 532, 775, 532, 707), L(418, 707, 532, 775), scale=1.25),
    options=["16", "14", "13", NONE])

add(U24, 68,
    q=("The number of parallelograms in the following figure is:", "नीचे दी गई आकृति में समांतर चतुर्भुजों की संख्या है:"),
    fig=fig(*[L(403 + 38.8 * i, 59, 391 + 38.8 * i, 206) for i in range(5)],
            L(368, 85, 590, 85), L(365, 116, 587, 116), L(363, 148, 585, 148), L(360, 179, 582, 179)),
    options=["24", "30", "36", NONE])

add(U24, 69,
    q=("Four figures out of the following five are alike in a certain way. Which figure is different from the "
       "others?",
       "नीचे दी गई पाँच आकृतियों में से चार आकृतियाँ किसी निश्चित प्रकार से अनुरूप हैं। कौन सी आकृति अन्य से भिन्न है?"),
    fig=hatched_boxes(),
    options=["(B)", "(C)", "(A)", "(E)"])

# Upper PCS 2025 ------------------------------------------------------------

add(U25A, 2,
    q=("The numbers in the Venn diagram are the numbers of persons reading the newspaper.",
       "वेन आरेख में दी गयी संख्या, समाचार-पत्र पढ़ने वाले व्यक्तियों की संख्या है।"),
    fig=fig(*venn((426, 127), (502, 127), (464, 194), 64),
            T(352, 126, ("Paper-1", "पेपर-1"), 15, "r"), T(575, 126, ("Paper-2", "पेपर-2"), 15, "l"),
            T(560, 244, ("Paper-3", "पेपर-3"), 15),
            T(401, 106, "30"), T(463, 112, "15"), T(523, 106, "40"), T(426, 172, "20"), T(464, 151, "4"),
            T(499, 172, "10"), T(463, 217, "25"), scale=1.1),
    q2=("Then the number of persons reading only two newspapers is:",
        "तब, केवल दो समाचार-पत्र पढ़ने वाले व्यक्तियों की संख्या है:"),
    options=["25", "35", "24", "45"])

add(U25A, 12,
    q=("Which of the following groups is best represented by the given Venn diagram?",
       "दिया गया वेन आरेख निम्नलिखित में से किस समूह का सबसे अच्छा प्रतिनिधित्व करता है?"),
    fig=fig(C(493, 764, 34), C(493, 764, 17), C(555, 764, 18), scale=1.4),
    options=[("Animals, Insects, Males", "पशु, कीड़े, नर"), ("Country, State, Districts", "देश, राज्य, ज़िले"),
             ("State, Districts, Union territories", "राज्य, ज़िले, केन्द्रशासित प्रदेश"),
             ("Animal, Male, Female", "पशु, नर, मादा")])

add(U25A, 37,
    q=("The missing letter in the figure is:", "आकृति में विलुप्त अक्षर है:"),
    tbl=table([["M", "Q", "U"], ["O", "S", "?"]]),
    options=["U", "W", "X", "Y"])

add(U25A, 64,
    q=("The mirror image of the figure in the mirror shown is:", "दिए गए दर्पण में आकृति का दर्पण प्रतिबिंब है:"),
    fig=fig(R(380, 33, 102, 90), CURVE(393, 54, 425, 50, 423, 69, 432, 78, 442, 88, 442, 106, 474, 101),
            RING(393, 54, 6), DOT(432, 78, 6), L(465, 94, 474, 101, 467, 109), *mirror_line(495, 30, 128),
            T(528, 78, ("mirror", "दर्पण"), 14, "l"), scale=1.2),
    of=[s_curve(False, "arrow", "dot", "ring"), s_curve(True, "arrow", "dot", "ring"),
        s_curve(True, "dot", "ring", "arrow"), s_curve(True, "ring", "dot", "arrow")])

add(U25A, 70,
    q=("The mirror image of DL9CG4728 in a mirror placed to its right is:",
       "DL9CG4728 का, उसके दाईं ओर रखे दर्पण में, दर्पण प्रतिबिम्ब है:"),
    of=[plate((-1, 1)), plate((1, -1)), plate((-1, -1)), plate((-1, -1), (-1, -1))])

add(U25A, 79,
    q=("The number of triangles in the given figure is:", "दी गई आकृति में त्रिभुजों की संख्या है:"),
    fig=fig(P(525, 832, 645, 1019, 406, 1019), L(474, 911, 576, 911), L(441.6, 962, 608.4, 962),
            L(525, 1019, 474, 911), L(525, 1019, 576, 911), L(525, 1019, 441.6, 962), L(525, 1019, 608.4, 962)),
    options=["14", "15", "18", "22"])

add(U25B, 7,
    q=("Which of the following Venn diagrams best represents these groups?\nPigeons, Birds, Dogs",
       "निम्नलिखित में से कौन सा वेन आरेख निम्नलिखित समूहों को सबसे अच्छे से प्रदर्शित करता है?\nकबूतरों, चिड़ियों, कुत्तों"),
    of=[fig(C(34, 34, 34), C(34, 34, 17), C(104, 34, 18)),
        fig(*small_venn(40, 40, 31)),
        fig(C(20, 14, 17), C(88, 14, 17), C(54, 62, 17)),
        fig(C(38, 38, 37), C(38, 38, 26), C(38, 38, 15))])


def _stationery(pencil, pen, scale_name):
    return fig(R(442, 487, 157, 79), P(616, 453, 683, 591, 549, 591), C(561, 587, 69),
               T(474, 516, "16"), T(539, 542, "4"), T(586, 548, "4"), T(578, 580, "9"), T(651, 575, "12"),
               T(554, 623, "8"),
               T(382, 544, pencil, 15, "r"), ARROW(390, 543, 467, 543),
               T(689, 499, pen, 15, "l"), ARROW(686, 496, 627, 529),
               T(622, 669, scale_name, 15, "l"), ARROW(616, 667, 585, 624))


add(U25B, 12,
    q=("Study the Venn diagram given below and answer the question that follows:",
       "नीचे दिए गये वेन आरेख का अध्ययन करें और उसके बाद आने वाले प्रश्न का उत्तर दें:"),
    fig=_stationery(("Pencil", "पेंसिल"), ("Pen", "कलम"), ("Scale", "पैमाना")),
    q2=("How many pens are there?", "यहाँ पर कितनी कलमें हैं?"),
    options=["21", "12", "20", "25"])

add(U25B, 15,
    q=("Study the diagram below and identify the region representing youth who are employed but not educated:",
       "निम्न आरेख का अध्ययन करें और उन युवाओं के क्षेत्र को ज्ञात कीजिए जिनके पास रोज़गार है, लेकिन शिक्षित नहीं हैं:"),
    fig=fig(*venn((406, 128), (460, 128), (433, 174), 47),
            T(332, 132, ("Youth", "युवा"), 15, "r"), ARROW(336, 132, 374, 132),
            T(539, 131, ("Educated", "शिक्षित"), 15, "l"), ARROW(534, 131, 491, 131),
            T(490, 221, ("Employed", "रोज़गार"), 15, "l"), ARROW(485, 218, 454, 201),
            T(384, 105, "1"), T(432, 112, "2"), T(483, 112, "3"), T(403, 159, "4"), T(433, 146, "5"),
            T(462, 161, "6"), T(434, 196, "7"), scale=1.15),
    options=[("4 only", "केवल 4"), "1, 4, 7", "4, 7", "4, 5, 6"])

add(U25B, 33,
    q=("Select the box which cannot be made by folding the given unfolded box:",
       "उस बॉक्स का चयन करें जो दिए गये अनफोल्डेड (बिना मोड़े) बॉक्स को फोल्ड (मोड़) करके नहीं बनाया जा सकता है:"),
    fig=fig(R(387, 591, 50, 49), R(437, 591, 49, 49), R(486, 591, 49, 49), R(486, 640, 49, 49),
            R(535, 640, 49, 49), R(584, 640, 50, 49),
            T(411, 616, "a", 22), T(461, 616, "b", 22), T(510, 616, "c", 22), T(510, 666, "d", 22),
            T(560, 663, "e", 22), T(607, 666, "f", 22)),
    of=[fig(*box(0, 23, "b", "c", "d")), fig(*box(0, 23, "e", "b", "c")), fig(*box(0, 23, "d", "e", "a")),
        fig(*box(0, 23, "f", "e", "c"))])

add(U25B, 35,
    q=("How many triangles are there in the given figure?", "दी गई आकृति में कितने त्रिभुज हैं?"),
    fig=fig(R(415, 108, 221, 89), P(525, 72, 607, 234, 444, 234), L(415, 108, 636, 197)),
    options=["8", "10", "12", "14"])

add(U25B, 36,
    q=("Insert the missing number in the following figure:", "निम्नलिखित आकृति में विलुप्त संख्या भरें:"),
    fig=fig(*side_triangle(357, "5", "3", "4", "19", "(i)"), *side_triangle(525, "7", "5", "6", "?", "(ii)"),
            *side_triangle(693, "6", "4", "5", "29", "(iii)"), scale=.85),
    options=["25", "37", "41", "47"])


def _arrow_wheel():
    cx, cy = 521, 187
    shapes = wheel(cx, cy, 101, ["1", "3", "9", "31", "129", "651", "?", "27399"])
    outer = [(560, 78, "1"), (629, 138, "2"), (626, 240, "3"), (564, 296, "4"), (473, 294, "5"),
             (412, 234, "6"), (412, 145, "7"), (473, 82, "8")]
    shapes += [T(x, y, v, 16) for x, y, v in outer]
    shapes += [CURVE(608, 80, 640, 105, 656, 140, 660, 178), L(653, 170, 660, 180, 665, 168),
               CURVE(456, 309, 428, 292, 402, 265, 389, 230), L(386, 242, 388, 229, 398, 237)]
    return fig(*shapes, scale=1.1)


add(U25B, 37,
    q=("The missing number in the following figure is:", "निम्नलिखित आकृति में विलुप्त संख्या है:"),
    fig=_arrow_wheel(),
    options=["1813", "3906", "3913", "4913"])

add(U25B, 57,
    q=("Study the table given below, which shows the total export of six countries during 2020–2024 (in crore "
       "of rupees):",
       "नीचे दी गयी सारणी का अध्ययन कीजिए जो 2020–2024 के लिए छः राष्ट्रों के कुल निर्यात (करोड़ ₹ में) को दर्शाती है:"),
    tbl=table([[("Country", "राष्ट्र"), "2020", "2021", "2022", "2023", "2024"],
               ["A", "20", "40", "60", "45", "90"], ["B", "30", "25", "15", "50", "100"],
               ["C", "50", "55", "70", "90", "65"], ["D", "45", "60", "20", "15", "25"],
               ["E", "60", "50", "55", "100", "110"], ["F", "24", "40", "60", "75", "120"]], head=1),
    q2=("What was the profit of all the countries together in the year 2024 if the total imports of all the "
        "countries (in the same year) was ₹ 385 crores? (Assume Profit = Export – Import)",
        "यदि सभी राष्ट्रों का कुल आयात 2024 में ₹ 385 करोड़ था तो उसी वर्ष में सभी राष्ट्रों का कुल लाभ क्या था? "
        "(माना कि, लाभ = निर्यात – आयात)"),
    options=[("₹ 510 crores", "₹ 510 करोड़"), ("₹ 280 crores", "₹ 280 करोड़"), ("₹ 160 crores", "₹ 160 करोड़"),
             ("₹ 125 crores", "₹ 125 करोड़")])

# UKSSSC Graduate Level 2022 ------------------------------------------------

add(G22, 46,
    q=("How many triangles are there in the figure given below?", "नीचे दी गई आकृति में कितने त्रिभुज हैं?"),
    fig=fig(*[s for i in range(3) for x in [110 + 68.5 * i]
              for s in (R(x, 1032, 68.5, 55), L(x, 1032, x + 68.5, 1087), L(x, 1087, x + 68.5, 1032))],
            scale=1.4, stroke=1.3),
    options=["12", "16", "24", NONE])
