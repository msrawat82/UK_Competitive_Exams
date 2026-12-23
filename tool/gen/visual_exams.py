"""Figure questions reserved for one exam paper each.

A mock test only uses the figure questions reserved for its own paper, so no two
exams' mock tests ask the same one. PAPERS says, for every paper, how many are
needed, how hard they are, which kinds the exam leans on and what its charts and
diagrams are about.

The questions made by visual.py are shared out first (they also stay in practice);
the rest are made here and are asked only in that paper's mocks.

add(bank) is called by tool/generate_questions.py after visual.py.
"""
import itertools
import json
import math

from . import visual as V  # puts tool/pyq on the path
from .common import new_rng
from drawing import ARROW, C, DOT, HATCH, L, P, R, RING, T, fig, pie


# =============================================================== what each exam gets

def _paper(level, theme, reasoning, maths, r=0, m=0):
    return {"level": level, "theme": theme, "reasoning": (r, reasoning), "maths": (m, maths)}


# Weights of the kinds of reasoning question.
_R_KINDS = ("triangles", "squares", "rectangles", "venn", "shapes", "missing", "dice", "net",
            "letters", "picture", "series")
_R_GENERAL = (14, 7, 5, 12, 6, 14, 6, 6, 10, 8, 12)
_R_EASY = (16, 9, 4, 6, 4, 16, 3, 3, 14, 12, 13)
_R_OFFICER = (12, 6, 6, 22, 10, 8, 14, 10, 3, 2, 7)
_R_SSC = (14, 6, 5, 12, 6, 12, 9, 9, 10, 7, 10)
_R_RAIL = (10, 7, 4, 18, 8, 18, 8, 4, 9, 5, 9)

# Weights of the kinds of maths question.
_M_KINDS = ("pie", "bar", "table", "angle", "area")
_M_OFFICER = (28, 24, 28, 10, 10)
_M_GENERAL = (20, 20, 20, 20, 20)
_M_BASIC = (16, 20, 18, 18, 28)
_M_PRIMARY = (8, 26, 26, 12, 28)
_M_UPPER = (16, 16, 16, 27, 25)
_M_SCIENCE = (10, 14, 12, 32, 32)

# How many are needed (r, m) is what gives every offered set of a paper its share.
PAPERS = {
    "uksssc_graduate/written": _paper(2, "hills", _R_GENERAL, _M_GENERAL, r=61),
    "ukpsc_upper_pcs/paper2": _paper(3, "hills", _R_OFFICER, _M_OFFICER, r=171, m=89),
    "ukpsc_lower_pcs/prelims": _paper(2, "hills", _R_GENERAL, _M_OFFICER, r=85, m=45),
    "ukpsc_fro/prelims": _paper(3, "forest", _R_OFFICER, _M_OFFICER, r=101, m=59),
    "uksssc_forest_guard/written": _paper(1, "forest", _R_GENERAL, _M_BASIC, r=61),
    "uksssc_lt_teacher/written": _paper(2, "school", _R_GENERAL, _M_UPPER, m=23),
    "utet/paper1": _paper(1, "school", _R_EASY, _M_PRIMARY, m=67),
    "utet/paper2": _paper(2, "school", _R_GENERAL, _M_UPPER, m=95),
    "uk_police_si/paper1": _paper(2, "police", _R_GENERAL, _M_GENERAL, r=149, m=78),
    "uk_police_si/paper2": _paper(2, "police", _R_GENERAL, _M_SCIENCE, m=33),
    "agniveer_gd/cee": _paper(1, "army", _R_EASY, _M_BASIC, r=21, m=33),
    "itbp_constable/written": _paper(1, "army", _R_EASY, _M_BASIC, r=64, m=22),
    "ssb_constable/written": _paper(1, "army", _R_EASY, _M_BASIC, r=64, m=22),
    "bsf_constable/written": _paper(1, "army", _R_EASY, _M_BASIC, r=107, m=56),
    "crpf_constable/written": _paper(2, "police", _R_EASY, _M_GENERAL, r=107, m=56),
    "ssc_cpo/paper1": _paper(3, "police", _R_SSC, _M_GENERAL, r=213, m=111),
    "upsc_capf_ac/paper1": _paper(3, "army", _R_OFFICER, _M_OFFICER, r=52, m=28),
    "ssc_gd/cbe": _paper(1, "army", _R_EASY, _M_BASIC, r=85, m=45),
    "ssc_cgl/tier1": _paper(3, "office", _R_SSC, _M_GENERAL, r=107, m=56),
    "ssc_chsl/tier1": _paper(2, "office", _R_SSC, _M_GENERAL, r=107, m=56),
    "rrb_ntpc/cbt1": _paper(2, "rail", _R_RAIL, _M_GENERAL, r=128, m=67),
    "rrb_group_d/cbt": _paper(1, "rail", _R_RAIL, _M_BASIC, r=128, m=56),
}


def _targets(total, kinds, weights):
    """Whole numbers in the given proportions that add up to total."""
    exact = [total * w / sum(weights) for w in weights]
    out = [int(v) for v in exact]
    for i in sorted(range(len(out)), key=lambda i: out[i] - exact[i])[:total - sum(out)]:
        out[i] += 1
    return dict(zip(kinds, out))


def _kind(q):
    """The kind of a figure question made by visual.py."""
    area, text = q["area"], q["q"]["en"]
    if area == "r_figures":
        return "triangles" if "triangle" in text else "rectangles" if "rectangle" in text else "squares"
    if area == "r_venn":
        return "shapes" if text.startswith("In the diagram") else "venn"
    if area == "r_missing":
        return "missing"
    if area == "r_cube":
        return "dice" if "same die" in text else "net"
    if area == "r_mirror":
        return "series" if "series" in text else "picture" if "the figure" in text else "letters"
    if area == "m_di":
        return "pie" if "pie chart" in text else "bar" if "bar graph" in text else "table"
    return {"m_geometry": "angle", "m_mensuration": "area"}[area]


def is_figure(q):
    return any(k in q for k in ("fig", "tbl", "of"))


# =============================================================== no drawing twice

def _line_key(shapes):
    """One key for a line drawing and its mirror images: they are the same puzzle."""
    segs = V._merge(V._segments(shapes))
    w = max(x for s in segs for x, _ in s)
    h = max(y for s in segs for _, y in s)
    return min(json.dumps(sorted(sorted([round(w - x if fx else x), round(h - y if fy else y)] for x, y in s)
                                 for s in segs))
               for fx in (0, 1) for fy in (0, 1))


def _drawing_key(q):
    if q.get("area") == "r_figures":
        return _line_key(q["fig"]["d"])
    return json.dumps([q.get("fig"), q.get("tbl"), sorted(json.dumps(f) for f in q.get("of", []))], sort_keys=True)


# =============================================================== counting figures

def _grid_figure(rng, level):
    """A block of squares, each with no, one or both diagonals, sometimes with more lines."""
    cols, rows = rng.choice({1: [(2, 1), (3, 1), (2, 2), (1, 2)], 2: [(2, 2), (3, 1), (3, 2), (2, 3), (4, 1)],
                             3: [(3, 2), (2, 3), (3, 3), (4, 2), (2, 2)]}[level])
    size = 190 // max(cols, rows, 2)
    w, h = cols * size, rows * size
    shapes = [R(0, 0, w, h)]
    shapes += [L(i * size, 0, i * size, h) for i in range(1, cols)]
    shapes += [L(0, j * size, w, j * size) for j in range(1, rows)]
    for i, j in itertools.product(range(cols), range(rows)):
        x, y = i * size, j * size
        style = rng.choice(["", "/", "\\", "x", "x"] if level < 3 else ["", "/", "\\", "x"])
        if style in ("\\", "x"):
            shapes.append(L(x, y, x + size, y + size))
        if style in ("/", "x"):
            shapes.append(L(x, y + size, x + size, y))
    return shapes


def _fan_figure(rng, level):
    """A triangle with lines from its corners and lines across it."""
    apex, left, right = (115, 0), (0, 175), (230, 175)
    shapes = [P(*apex, *right, *left)]
    most = {1: 2, 2: 3, 3: 4}[level]
    for f in sorted(rng.sample([.2, .33, .5, .67, .8], rng.randint(1, most))):
        shapes.append(L(*apex, 230 * f, 175))
    for y in sorted(rng.sample([44, 70, 105, 132], rng.randint(0, 2 if level > 1 else 1))):
        shapes.append(L(115 - 115 * y / 175, y, 115 + 115 * y / 175, y))
    if level > 1 and rng.random() < .5:
        f = rng.choice([.35, .5, .65])
        end = (apex[0] + (right[0] - apex[0]) * f, apex[1] + (right[1] - apex[1]) * f)
        shapes.append(L(*left, *end))
    return shapes


def _fan_working(shapes, n):
    """How to count a triangle crossed by lines from its top, lines across and perhaps one from a corner."""
    ends = [s for s in shapes[1:] if s[2] == 0]  # lines from the top
    across = [s for s in shapes[1:] if s[2] == s[4]]
    slant = len(shapes) - 1 - len(ends) - len(across)
    lines, times = len(ends) + 2, len(across) + 1
    base = lines * (lines - 1) // 2
    plain = base * times
    en = f"Any two of the {lines} lines from the top make a triangle with the base, {base} in all."
    hi = f"शीर्ष से निकली {lines} रेखाओं में से कोई भी दो, आधार के साथ एक त्रिभुज बनाती हैं: कुल {base}।"
    if across:
        said = f"{len(across)} parallel lines repeat" if len(across) > 1 else "parallel line repeats"
        en += f" The {said} them: {base} × {times} = {plain}."
        hi += f" {len(across)} समांतर रेखाओं पर यही दोहराता है: {base} × {times} = {plain}।"
    if slant:
        en += f" The slanting line from the corner adds {n - plain} more: {plain} + {n - plain} = {n}."
        hi += f" कोने से खींची तिरछी रेखा से {n - plain} और बनते हैं: {plain} + {n - plain} = {n}।"
    return en, hi


def _count_stem(kind, turn):
    return {
        "triangles": [("How many triangles are there in the figure?", "आकृति में कुल कितने त्रिभुज हैं?"),
                      ("Count the triangles in the given figure.", "दी गई आकृति में त्रिभुजों की संख्या ज्ञात कीजिए।")],
        "squares": [("How many squares of all sizes are there in the figure?",
                     "आकृति में सभी आकार के कुल कितने वर्ग हैं?")],
        "rectangles": [("How many rectangles (squares included) are there in the figure?",
                        "आकृति में कुल कितने आयत (वर्ग सहित) हैं?")],
    }[kind][turn % (2 if kind == "triangles" else 1)]


def _triangles(bank, rng, level, theme):
    make = _grid_figure if rng.random() < .75 else _fan_figure
    shapes = make(rng, level)
    found = V.triangles_in(shapes)
    low, high = {1: (4, 16), 2: (8, 30), 3: (14, 56)}[level]
    if not found or not low <= len(found) <= high:
        return False
    n = len(found)
    parts, sizes = V._by_size(found)
    if make is _fan_figure:
        en, hi = _fan_working(shapes, n)
    elif sizes > 1:
        en = f"Count them size by size, smallest first: {parts} = {n}."
        hi = f"इन्हें आकार के अनुसार, सबसे छोटे से गिनें: {parts} = {n}।"
    else:
        en = f"All the triangles are of one size and there are {n} of them."
        hi = f"सभी त्रिभुज एक ही आकार के हैं और इनकी संख्या {n} है।"
    stem = _count_stem("triangles", rng.randrange(2))
    return bank.add(rng, stem[0], stem[1], str(n), [str(v) for v in V._near(rng, n, 2 if n > 12 else 1, 2)],
                    en, hi, difficulty=level, visual={"fig": fig(*shapes)})


def _cells(rng, level):
    cols, rows = rng.choice({1: [(3, 3), (3, 2), (2, 3), (4, 2)], 2: [(3, 3), (4, 3), (3, 4), (4, 4)],
                             3: [(4, 4), (5, 3), (5, 4), (4, 5)]}[level])
    everything = [(x, y) for x in range(cols) for y in range(rows)]
    while True:
        cells = set(rng.sample(everything, rng.randint(max(4, cols * rows // 2), cols * rows)))
        if (V._connected(cells) and {x for x, _ in cells} == set(range(cols))
                and {y for _, y in cells} == set(range(rows))):
            break
    shapes, edges = V._cell_shapes(cells, 46 if max(cols, rows) <= 4 else 40)
    return shapes, V._blocks(cells, edges, cols, rows)


def _squares(bank, rng, level, theme):
    shapes, blocks = _cells(rng, level)
    if not blocks:
        return False
    sizes = {w: n for (w, h), n in blocks.items() if w == h}
    n = sum(sizes.values())
    if len(sizes) < 2:
        return False
    parts = " + ".join(f"{sizes[k]} ({k}×{k})" for k in sorted(sizes))
    stem = _count_stem("squares", 0)
    return bank.add(rng, stem[0], stem[1], str(n), [str(v) for v in V._near(rng, n, 1 if n < 15 else 2, 2)],
                    f"Count by size: {parts} = {n}.", f"आकार के अनुसार गिनें: {parts} = {n}।", difficulty=level,
                    visual={"fig": fig(*shapes)})


def _rectangles(bank, rng, level, theme):
    shapes, blocks = _cells(rng, level)
    if not blocks:
        return False
    n = sum(blocks.values())
    if not 8 <= n <= {1: 30, 2: 60, 3: 100}[level]:
        return False
    square = sum(v for (w, h), v in blocks.items() if w == h)
    stem = _count_stem("rectangles", 0)
    return bank.add(rng, stem[0], stem[1], str(n), [str(v) for v in V._near(rng, n, 1 if n < 15 else 2, 2)],
                    f"{square} of them are squares and {n - square} are not: {square} + {n - square} = {n}.",
                    f"इनमें {square} वर्ग हैं और {n - square} वर्ग नहीं हैं: {square} + {n - square} = {n}।",
                    difficulty=level, visual={"fig": fig(*shapes)})


# =============================================================== themes

def _words(text):
    return [tuple(w.split("|")) for w in text.split(",")]


# Three things counted in a Venn diagram: (English lead, Hindi lead, names).
_VENN = {
    "hills": [("farmers who grow", "किसान जो उगाते हैं", "Mandua|मंडुवा,Jhangora|झंगोरा,Rajma|राजमा"),
              ("families that keep", "परिवार जो पालते हैं", "Cows|गाय,Goats|बकरी,Bees|मधुमक्खी"),
              ("people who speak", "लोग जो बोलते हैं", "Hindi|हिंदी,Garhwali|गढ़वाली,Kumaoni|कुमाऊँनी"),
              ("villages that grow", "गाँव जहाँ उगते हैं", "Apple|सेब,Peach|आड़ू,Plum|आलूबुखारा")],
    "forest": [("villages whose forests have", "गाँव जिनके वनों में हैं", "Oak|बाँज,Pine|चीड़,Deodar|देवदार"),
               ("forest workers trained in", "वनकर्मी जिन्हें प्रशिक्षण मिला", "Fire|अग्निशमन,Rescue|बचाव,Survey|सर्वेक्षण"),
               ("parks where visitors saw", "उद्यान जहाँ पर्यटकों ने देखे", "Deer|हिरण,Elephant|हाथी,Tiger|बाघ"),
               ("families that collect", "परिवार जो एकत्र करते हैं", "Fodder|चारा,Fuelwood|जलौनी,Herbs|जड़ी-बूटी")],
    "school": [("students who play", "छात्र जो खेलते हैं", "Cricket|क्रिकेट,Kho-kho|खो-खो,Kabaddi|कबड्डी"),
               ("students who joined", "छात्र जो शामिल हुए", "Music|संगीत,Art|कला,Yoga|योग"),
               ("teachers who teach", "शिक्षक जो पढ़ाते हैं", "Hindi|हिंदी,Maths|गणित,Science|विज्ञान"),
               ("children who like", "बच्चे जो पसंद करते हैं", "Stories|कहानी,Poems|कविता,Puzzles|पहेली")],
    "police": [("constables trained in", "आरक्षी जिन्हें प्रशिक्षण मिला", "Driving|वाहन,Computer|कंप्यूटर,Karate|कराटे"),
               ("officers who speak", "अधिकारी जो बोलते हैं", "Hindi|हिंदी,English|अंग्रेज़ी,Punjabi|पंजाबी"),
               ("riders found without", "सवार जो बिना पाए गए", "Helmet|हेलमेट,Licence|लाइसेंस,Papers|काग़ज़"),
               ("recruits who passed in", "रंगरूट जो उत्तीर्ण हुए", "Running|दौड़,Law|क़ानून,Firing|निशानेबाज़ी")],
    "army": [("soldiers who know", "जवान जो जानते हैं", "Swimming|तैराकी,Driving|ड्राइविंग,Climbing|पर्वतारोहण"),
             ("cadets who play", "कैडेट जो खेलते हैं", "Hockey|हॉकी,Football|फ़ुटबॉल,Boxing|मुक्केबाज़ी"),
             ("recruits who passed in", "रंगरूट जो उत्तीर्ण हुए", "Running|दौड़,Jumping|कूद,Written|लिखित"),
             ("jawans who speak", "जवान जो बोलते हैं", "Hindi|हिंदी,Nepali|नेपाली,Bengali|बांग्ला")],
    "office": [("employees who know", "कर्मचारी जो जानते हैं", "Hindi|हिंदी,English|अंग्रेज़ी,French|फ़्रेंच"),
               ("people who read", "लोग जो पढ़ते हैं", "News|समाचार,Novels|उपन्यास,Comics|कॉमिक्स"),
               ("staff who travel by", "कर्मचारी जो यात्रा करते हैं", "Bus|बस,Metro|मेट्रो,Car|कार"),
               ("applicants who hold", "आवेदक जिनके पास है", "Degree|डिग्री,Diploma|डिप्लोमा,Licence|लाइसेंस")],
    "rail": [("passengers carrying", "यात्री जिनके पास है", "Bag|बैग,Box|बक्सा,Bedroll|बिस्तर"),
             ("staff trained in", "कर्मचारी जिन्हें प्रशिक्षण मिला", "Signals|सिग्नल,Safety|सुरक्षा,Tickets|टिकट"),
             ("travellers who bought", "यात्री जिन्होंने ख़रीदा", "Tea|चाय,Water|पानी,Food|भोजन"),
             ("stations that have", "स्टेशन जहाँ है", "Lift|लिफ़्ट,Wi-Fi|वाई-फ़ाई,Canteen|कैंटीन")],
}

# Three kinds of people for the rectangle, circle and triangle of a shaped diagram.
_SHAPES = {
    "hills": ["farmers|किसान,graduates|स्नातक,women|महिलाएँ", "shopkeepers|दुकानदार,singers|गायक,youths|युवा",
              "teachers|शिक्षक,trekkers|पर्वतारोही,women|महिलाएँ"],
    "forest": ["forest guards|वन आरक्षी,swimmers|तैराक,women|महिलाएँ", "villagers|ग्रामीण,herders|पशुपालक,graduates|स्नातक",
               "officers|अधिकारी,trekkers|पर्वतारोही,photographers|छायाकार"],
    "school": ["teachers|शिक्षक,singers|गायक,women|महिलाएँ", "students|विद्यार्थी,players|खिलाड़ी,girls|लड़कियाँ",
               "parents|अभिभावक,farmers|किसान,graduates|स्नातक"],
    "police": ["constables|आरक्षी,graduates|स्नातक,players|खिलाड़ी", "drivers|चालक,men|पुरुष,married persons|विवाहित व्यक्ति",
               "officers|अधिकारी,swimmers|तैराक,women|महिलाएँ"],
    "army": ["soldiers|सैनिक,swimmers|तैराक,drivers|चालक", "cadets|कैडेट,players|खिलाड़ी,graduates|स्नातक",
             "recruits|रंगरूट,singers|गायक,youths|युवा"],
    "office": ["clerks|लिपिक,graduates|स्नातक,married persons|विवाहित व्यक्ति", "managers|प्रबंधक,players|खिलाड़ी,women|महिलाएँ",
               "engineers|इंजीनियर,writers|लेखक,men|पुरुष"],
    "rail": ["passengers|यात्री,students|विद्यार्थी,women|महिलाएँ", "vendors|विक्रेता,graduates|स्नातक,men|पुरुष",
             "drivers|चालक,players|खिलाड़ी,married persons|विवाहित व्यक्ति"],
}

# Pie charts: (English title, Hindi title, money sign, five parts).
_PIES = {
    "hills": [("The yearly farm produce of a hill village (in quintals)", "एक पहाड़ी गाँव की वार्षिक उपज (क्विंटल में)", "",
               "Mandua|मंडुवा,Jhangora|झंगोरा,Paddy|धान,Wheat|गेहूँ,Pulses|दालें"),
              ("A gram panchayat's yearly spending", "एक ग्राम पंचायत का वार्षिक व्यय", "₹",
               "Roads|सड़क,Water|पेयजल,Schools|विद्यालय,Health|स्वास्थ्य,Lights|प्रकाश"),
              ("A homestay owner's monthly expense", "एक होम-स्टे संचालक का मासिक ख़र्च", "₹",
               "Food|भोजन,Staff|कर्मचारी,Power|बिजली,Repairs|मरम्मत,Others|अन्य")],
    "forest": [("The trees counted in a forest block", "एक वन खंड में गिने गए पेड़", "",
                "Oak|बाँज,Pine|चीड़,Deodar|देवदार,Sal|साल,Others|अन्य"),
               ("A forest division's yearly spending", "एक वन प्रभाग का वार्षिक व्यय", "₹",
                "Planting|पौधरोपण,Fire|अग्निशमन,Wages|मज़दूरी,Fencing|घेरबाड़,Others|अन्य"),
               ("The saplings raised in a nursery", "एक पौधशाला में तैयार पौधे", "",
                "Oak|बाँज,Amla|आँवला,Bamboo|बाँस,Walnut|अखरोट,Others|अन्य")],
    "school": [("The students of a school by their favourite subject", "एक विद्यालय के विद्यार्थी, प्रिय विषयवार", "",
                "Hindi|हिंदी,English|अंग्रेज़ी,Maths|गणित,Science|विज्ञान,Art|कला"),
               ("A school's yearly spending", "एक विद्यालय का वार्षिक व्यय", "₹",
                "Books|पुस्तकें,Sports|खेल,Meals|भोजन,Repairs|मरम्मत,Others|अन्य"),
               ("The books in a school library", "एक विद्यालय पुस्तकालय की पुस्तकें", "",
                "Stories|कहानी,Science|विज्ञान,History|इतिहास,Maths|गणित,Others|अन्य")],
    "police": [("The calls received by a control room", "एक नियंत्रण कक्ष को मिली कॉल", "",
                "Traffic|यातायात,Theft|चोरी,Fire|आग,Medical|चिकित्सा,Others|अन्य"),
               ("The staff of a district police, by duty", "एक ज़िला पुलिस के कर्मी, ड्यूटीवार", "",
                "Patrol|गश्त,Traffic|यातायात,Office|कार्यालय,Court|न्यायालय,Guard|गार्द"),
               ("A police station's yearly spending", "एक थाने का वार्षिक व्यय", "₹",
                "Fuel|ईंधन,Repairs|मरम्मत,Power|बिजली,Stationery|लेखन,Others|अन्य")],
    "army": [("The hours of a training course", "एक प्रशिक्षण पाठ्यक्रम के घंटे", "",
              "Drill|ड्रिल,Fitness|शारीरिक,Weapons|शस्त्र,Classes|कक्षा,Sports|खेल"),
             ("A unit canteen's monthly sale", "एक यूनिट कैंटीन की मासिक बिक्री", "₹",
              "Grocery|राशन,Clothes|वस्त्र,Toiletry|प्रसाधन,Sweets|मिठाई,Others|अन्य"),
             ("The stores carried to a border post (in kg)", "एक सीमा चौकी पर पहुँचाया गया सामान (किग्रा में)", "",
              "Rice|चावल,Flour|आटा,Pulses|दाल,Fuel|ईंधन,Others|अन्य")],
    "office": [("A company's yearly expense", "एक कंपनी का वार्षिक ख़र्च", "₹",
                "Salary|वेतन,Rent|किराया,Power|बिजली,Travel|यात्रा,Others|अन्य"),
               ("The employees of a company by department", "एक कंपनी के कर्मचारी, विभागवार", "",
                "Sales|विक्रय,Accounts|लेखा,HR|मानव संसाधन,Store|भंडार,IT|आईटी"),
               ("The vehicles sold by a dealer", "एक विक्रेता द्वारा बेचे गए वाहन", "",
                "Scooter|स्कूटर,Bike|बाइक,Car|कार,Auto|ऑटो,Truck|ट्रक")],
    "rail": [("The tickets sold at a station, by class", "एक स्टेशन पर बिके टिकट, श्रेणीवार", "",
              "General|सामान्य,Sleeper|शयनयान,AC 3|एसी 3,AC 2|एसी 2,Chair|कुर्सीयान"),
             ("The goods loaded at a yard (in tonnes)", "एक यार्ड में लादा गया माल (टन में)", "",
              "Coal|कोयला,Cement|सीमेंट,Grain|अनाज,Steel|इस्पात,Oil|तेल"),
             ("A station's yearly spending", "एक स्टेशन का वार्षिक व्यय", "₹",
              "Cleaning|सफ़ाई,Power|बिजली,Repairs|मरम्मत,Water|पानी,Others|अन्य")],
}

# Bar graphs: (English title, Hindi title, English unit, Hindi unit).
_BARS = {
    "hills": [("apple output of an orchard", "एक बाग़ का सेब उत्पादन", "Boxes", "पेटियाँ"),
              ("number of tourists at a hill town (in hundreds)", "एक पर्वतीय नगर में आए पर्यटक (सैकड़ों में)", "Tourists", "पर्यटक"),
              ("homes given tap water in a block", "एक विकासखंड में नल-जल पाने वाले घर", "Homes", "घर"),
              ("milk collected by a village dairy (in hundred litres)", "एक ग्राम डेरी का दूध संग्रह (सौ लीटर में)", "Milk", "दूध")],
    "forest": [("saplings planted by a forest range (in hundreds)", "एक वन रेंज में लगाए गए पौधे (सैकड़ों में)", "Saplings", "पौधे"),
               ("forest fire reports in a division", "एक वन प्रभाग में वनाग्नि की सूचनाएँ", "Reports", "सूचनाएँ"),
               ("visitors to a national park (in hundreds)", "एक राष्ट्रीय उद्यान में आए पर्यटक (सैकड़ों में)", "Visitors", "पर्यटक"),
               ("resin collected from a forest (in quintals)", "एक वन से एकत्र लीसा (क्विंटल में)", "Resin", "लीसा")],
    "school": [("number of students admitted to a school", "एक विद्यालय में प्रवेश लेने वाले विद्यार्थी", "Students", "विद्यार्थी"),
               ("books issued by a school library", "विद्यालय पुस्तकालय से दी गई पुस्तकें", "Books", "पुस्तकें"),
               ("saplings planted by the pupils of a school", "एक विद्यालय के बच्चों द्वारा लगाए गए पौधे", "Saplings", "पौधे"),
               ("meals served in a school in a week", "एक विद्यालय में सप्ताह में परोसे गए भोजन", "Meals", "भोजन")],
    "police": [("traffic challans issued in a town", "एक नगर में काटे गए यातायात चालान", "Challans", "चालान"),
               ("complaints settled by a police station", "एक थाने द्वारा निपटाई गई शिकायतें", "Complaints", "शिकायतें"),
               ("recruits trained at a police centre", "एक पुलिस केंद्र में प्रशिक्षित रंगरूट", "Recruits", "रंगरूट"),
               ("missing persons traced in a district", "एक ज़िले में खोजे गए गुमशुदा व्यक्ति", "Persons", "व्यक्ति")],
    "army": [("recruits who passed out of a training centre", "एक प्रशिक्षण केंद्र से उत्तीर्ण रंगरूट", "Recruits", "रंगरूट"),
             ("kilometres marched by a company", "एक कंपनी द्वारा तय किए गए मार्च के किलोमीटर", "Km", "किमी"),
             ("trees planted by a unit", "एक यूनिट द्वारा लगाए गए पेड़", "Trees", "पेड़"),
             ("blood units given at a unit's camps", "एक यूनिट के शिविरों में दिया गया रक्त", "Units", "यूनिट")],
    "office": [("cars made by a factory (in hundreds)", "एक कारख़ाने में बनी कारें (सैकड़ों में)", "Cars", "कारें"),
               ("applications received by an office (in hundreds)", "एक कार्यालय को मिले आवेदन (सैकड़ों में)", "Applications", "आवेदन"),
               ("computers sold by a shop", "एक दुकान द्वारा बेचे गए कंप्यूटर", "Computers", "कंप्यूटर"),
               ("letters handled by a post office (in hundreds)", "एक डाकघर में निपटाए गए पत्र (सैकड़ों में)", "Letters", "पत्र")],
    "rail": [("passengers at a station (in hundreds)", "एक स्टेशन के यात्री (सैकड़ों में)", "Passengers", "यात्री"),
             ("goods wagons loaded at a yard", "एक यार्ड में लादे गए मालडिब्बे", "Wagons", "डिब्बे"),
             ("sleepers replaced on a section", "एक रेलखंड पर बदले गए स्लीपर", "Sleepers", "स्लीपर"),
             ("special trains run from a junction", "एक जंक्शन से चलाई गई विशेष ट्रेनें", "Trains", "ट्रेनें")],
}

_OBLIQUE = {"बच्चा": "बच्चे", "थाना": "थाने"}

# Tables: (English lead, Hindi lead, row heading, row names, three columns, (low, high)).
_PEOPLE = None  # rows are named people
_TABLES = {
    "hills": [("The table shows the crop output (in quintals) of four villages.", "तालिका में चार गाँवों की उपज (क्विंटल में) दी गई है।",
               "Village|गाँव", "A|क,B|ख,C|ग,D|घ", "Wheat|गेहूँ,Paddy|धान,Mandua|मंडुवा", (20, 95)),
              ("The table shows the milk (in litres) given to a dairy by four families.",
               "तालिका में चार परिवारों द्वारा डेरी को दिया गया दूध (लीटर में) दिखाया गया है।",
               "Family|परिवार", "P|प,Q|फ,R|ब,S|भ", "Monday|सोमवार,Tuesday|मंगलवार,Friday|शुक्रवार", (5, 45))],
    "forest": [("The table shows the saplings planted in four beats.", "तालिका में चार बीट में लगाए गए पौधे दिखाए गए हैं।",
                "Beat|बीट", "A|क,B|ख,C|ग,D|घ", "Oak|बाँज,Deodar|देवदार,Amla|आँवला", (20, 95)),
               ("The table shows the animals sighted on three days by four guards.",
                "तालिका में चार वन आरक्षियों द्वारा तीन दिनों में देखे गए वन्य जीव दिए गए हैं।",
                "Guard|आरक्षी", _PEOPLE, "Day 1|दिन 1,Day 2|दिन 2,Day 3|दिन 3", (3, 40))],
    "school": [("The table shows marks (out of 100) of four pupils.", "तालिका में चार बच्चों के अंक (100 में से) दिए गए हैं।",
                "Pupil|बच्चा", _PEOPLE, "Hindi|हिंदी,Maths|गणित,EVS|पर्यावरण", (35, 98)),
               ("The table shows the attendance of four classes on three days.",
                "तालिका में तीन दिनों में चार कक्षाओं की उपस्थिति दी गई है।",
                "Class|कक्षा", "III|III,IV|IV,V|V,VI|VI", "Monday|सोमवार,Tuesday|मंगलवार,Friday|शुक्रवार", (18, 45))],
    "police": [("The table shows the cases solved by four police stations.", "तालिका में चार थानों द्वारा सुलझाए गए मामले दिए गए हैं।",
                "Station|थाना", "A|क,B|ख,C|ग,D|घ", "July|जुलाई,August|अगस्त,September|सितंबर", (12, 80)),
               ("The table shows the scores of four recruits.", "तालिका में चार रंगरूटों के प्राप्तांक दिए गए हैं।",
                "Recruit|रंगरूट", _PEOPLE, "Law|क़ानून,Drill|ड्रिल,Firing|निशाना", (35, 98))],
    "army": [("The table shows the physical test scores of four recruits.", "तालिका में चार रंगरूटों के शारीरिक परीक्षा अंक दिए गए हैं।",
              "Recruit|रंगरूट", _PEOPLE, "Run|दौड़,Jump|कूद,Climb|चढ़ाई", (20, 60)),
             ("The table shows the ration bags received by four posts.", "तालिका में चार चौकियों को मिले राशन के थैले दिए गए हैं।",
              "Post|चौकी", "A|क,B|ख,C|ग,D|घ", "Rice|चावल,Flour|आटा,Sugar|चीनी", (10, 75))],
    "office": [("The table shows the sales (in ₹ thousand) of four salespersons.", "तालिका में चार विक्रेताओं की बिक्री (₹ हज़ार में) दी गई है।",
                "Seller|विक्रेता", _PEOPLE, "April|अप्रैल,May|मई,June|जून", (20, 90)),
               ("The table shows the files cleared by four sections.", "तालिका में चार अनुभागों द्वारा निपटाई गई फ़ाइलें दी गई हैं।",
                "Section|अनुभाग", "A|क,B|ख,C|ग,D|घ", "Week 1|सप्ताह 1,Week 2|सप्ताह 2,Week 3|सप्ताह 3", (15, 85))],
    "rail": [("The table shows the tickets sold at four counters.", "तालिका में चार काउंटरों पर बिके टिकट दिए गए हैं।",
              "Counter|काउंटर", "1|1,2|2,3|3,4|4", "Morning|सुबह,Noon|दोपहर,Night|रात", (40, 99)),
             ("The table shows the wagons loaded at four yards.", "तालिका में चार यार्ड में लादे गए मालडिब्बे दिए गए हैं।",
              "Yard|यार्ड", "A|क,B|ख,C|ग,D|घ", "Coal|कोयला,Grain|अनाज,Steel|इस्पात", (15, 85))],
}


# =============================================================== Venn diagrams and numbers

_CIRCLES = [C(75, 75, 68), C(167, 75, 68), C(121, 150, 68)]
_cache = {}


def _spots(key, shapes):
    if key not in _cache:
        _cache[key] = V._label_points(shapes)
    return _cache[key]


def _venn(bank, rng, level, theme):
    lead_en, lead_hi, raw = rng.choice(_VENN[theme])
    names = _words(raw)
    asks = V._venn_asks(names)
    pool = {1: [0, 1, 2, 5, 11], 2: range(len(asks)), 3: [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]}[level]
    en, hi, take = asks[rng.choice(list(pool))]
    values = rng.sample(range(3, 30 if level == 1 else 60), 7)
    ans = sum(values[i] for i in take)
    spots = _spots("circles", _CIRCLES)
    shapes = list(_CIRCLES)
    shapes += [T(*spots[r], str(v), 17) for r, v in zip(V.REGIONS, values)]
    shapes += [T(38, -4, names[0], 16, "c"), T(204, -4, names[1], 16, "c"), T(121, 232, names[2], 16, "c")]
    if len(take) == 1:
        wrong = rng.sample([v for v in values if v != ans], 4)
        e = (f"Only the matching region counts, and it holds {ans}.", f"केवल संबंधित भाग गिना जाता है, जिसमें {ans} है।")
    else:
        others = {sum(values[i] for i in other) for _, _, other in asks} - {ans}
        wrong = rng.sample(sorted(others), 4) + V._near(rng, ans, 2)
        work = " + ".join(str(values[i]) for i in take)
        e = (f"Add the matching regions: {work} = {ans}.", f"संबंधित भागों को जोड़ें: {work} = {ans}।")
    return bank.add(
        rng, f"The diagram shows the number of {lead_en} three things. How many are in: {en}?",
        f"आरेख में {lead_hi}, उनकी संख्या दिखाई गई है। इनकी संख्या कितनी है: {hi}?",
        str(ans), [str(v) for v in wrong], e[0], e[1], difficulty=level, visual={"fig": fig(*shapes)})


def _shapes(bank, rng, level, theme):
    layout = rng.randrange(2)
    shapes, spots = V._SHAPE_LAYOUTS[layout], _spots(f"layout{layout}", V._SHAPE_LAYOUTS[layout])
    names = _words(rng.choice(_SHAPES[theme]))
    kinds = (("rectangle", "आयत"), ("circle", "वृत्त"), ("triangle", "त्रिभुज"))
    take = rng.choice({1: [0, 1, 2, 6], 2: range(7), 3: [3, 4, 5]}[level])
    member = V.REGIONS[take]
    values = rng.sample(range(2, 40), 7)
    ans = values[take]
    yes = [n for n, m in zip(names, member) if m]
    no = [n for n, m in zip(names, member) if not m]
    en = " and ".join(n[0] for n in yes) + (" but not " + " or ".join(n[0] for n in no) if no else "")
    hi = " और ".join(n[1] for n in yes) + (", पर " + " या ".join(n[1] for n in no) + " नहीं" if no else "")
    if not no:
        en, hi = "all three: " + en, "तीनों: " + hi
    key_en = ", ".join(f"the {s[0]} stands for {n[0]}" for s, n in zip(kinds, names))
    key_hi = ", ".join(f"{s[1]} {n[1]} को" for s, n in zip(kinds, names))
    drawing = list(shapes) + [T(*spots[r], str(v), 16) for r, v in zip(V.REGIONS, values)]
    return bank.add(
        rng, f"In the diagram {key_en}. Which number shows those who are {en}?",
        f"आरेख में {key_hi} दर्शाता है। कौन सी संख्या उन्हें दिखाती है जो हैं: {hi}?",
        str(ans), [str(v) for v in values if v != ans], f"The region matching this description holds {ans}.",
        f"इस विवरण से मेल खाते भाग में {ans} है।", difficulty=level, visual={"fig": fig(*drawing)})


_EASY_PAIRS = ["a + b", "a × b", "a − b", "2 × a + b", "a + 2 × b", "a × b + 1", "a × b − 1", "(a + b) × 2"]
_EASY_TRIPLES = ["a + b + c", "a × b + c", "a × b − c", "(a + b) × c", "(a + b + c) × 2"]
_EASY_CROSSES = ["top + left + right + bottom", "(top + left + right + bottom) ÷ 2",
                 "(left + right) − (top + bottom)", "(top + bottom) × 2 + left + right", "left × right + top + bottom"]


def _missing(bank, rng, level, theme):
    stem = ("Which number replaces the question mark?", "प्रश्नवाचक चिह्न (?) के स्थान पर कौन सी संख्या आएगी?")

    def post(rule_en, rule_hi, work, ans, wrong, visual):
        step = max(1, ans // 20)
        return bank.add(rng, stem[0], stem[1], str(ans),
                        [str(v) for v in wrong if v > 0 and v != ans] + [str(v) for v in V._near(rng, ans, step)],
                        f"Rule: {rule_en}. So {work} = {ans}.", f"नियम: {rule_hi}। अतः {work} = {ans}।",
                        difficulty=level, visual=visual)

    form = rng.choice(["cross", "triangle", "circle", "table", "wheel"])
    if form == "wheel":
        k = 2 if level == 1 else rng.choice([2, 2, 3])
        c = rng.choice([1, 2, 3] if level == 1 else [-3, -2, -1, 1, 2, 3, 4, 5, 6, 7])
        values = [rng.randint(2, 9 if level == 1 else 14)]
        while len(values) < 6:
            values.append(values[-1] * k + c)
        if min(values) <= 0 or values[-1] > 999 or len(set(values)) < 6:
            return False
        shapes = pie(90, 90, 88, [60] * 6, -90)
        for i, v in enumerate(values):
            shapes.append(T(*V.polar(90, 90, 58, -60 + 60 * i), str(v) if i < 5 else "?", 15))
        ans = values[-1]
        sign = f"+ {c}" if c > 0 else f"− {-c}"
        return post(f"going clockwise, each number = the one before × {k} {sign}",
                    f"घड़ी की दिशा में हर संख्या = पिछली संख्या × {k} {sign}", f"{values[-2]} × {k} {sign}", ans,
                    [values[-2] * k, values[-2] * k - c, values[-2] + (values[-2] - values[-3])],
                    {"fig": fig(*shapes)})

    draw, rules, easy, width, high, label_en, label_hi = {
        "cross": (V._crosses, V._CROSS_RULES, _EASY_CROSSES, 4, 12, "middle number = {}", "बीच की संख्या = {}"),
        "triangle": (V._triangles, V._TRIPLE_RULES, _EASY_TRIPLES, 3, 9,
                     "with a and b on the sides and c below, inside = {}", "भुजाओं पर a, b और नीचे c हो तो भीतर = {}"),
        "circle": (V._circles, V._PAIR_RULES, _EASY_PAIRS, 2, 12, "with a and b below, the top number = {}",
                   "नीचे a, b हों तो ऊपर की संख्या = {}"),
        "table": (None, V._PAIR_RULES, _EASY_PAIRS, 2, 12, "in each row, third = {} (a, b are the first two numbers)",
                  "हर पंक्ति में तीसरी संख्या = {} (a, b पहली दो संख्याएँ हैं)"),
    }[form]
    name = rng.choice(easy if level == 1 else list(rules))
    made = V._puzzle(rng, rules, name, width, high, 2)
    if not made:
        return False
    rows, results = made
    ans = results[-1]
    keys = ("top", "left", "right", "bottom") if form == "cross" else ("a", "b", "c")[:width]
    work = name
    for key, value in zip(keys, rows[-1]):
        work = V._replace_word(work, key, str(value))
    wrong = [f(*rows[-1]) for f in rules.values()]
    wrong = rng.sample([v for v in wrong if v is not None], 4)
    if form == "table":
        cells = [[str(a), str(b), str(r)] for (a, b), r in zip(rows, results)]
        cells[-1][2] = "?"
        visual = {"tbl": {"r": cells, "h": 0}}
    else:
        visual = {"fig": fig(*draw(rows, results))}
    shown = V._rule_hi(name) if form == "cross" else name
    return post(label_en.format(name), label_hi.format(shown), work, ans, wrong, visual)


# =============================================================== dice and cube nets

_DICE = V._all_dice()
_NETS = V._nets()
_FACE_SETS = ["ABCDEF", "PQRSTU", "123456", "KLMNOP", "GHJKMN", "UVWXYZ"]


def _dice(bank, rng, level, theme):
    views_of_die, _ = rng.choice(_DICE)
    count = 3 if level == 1 else 2 if level == 3 else rng.choice([2, 2, 3])
    views = rng.sample(sorted(views_of_die), count)
    if len({frozenset(v) for v in views}) < count:
        return False
    target = rng.randint(1, 6)
    fits = [opp for all_views, opp in _DICE if all(v in all_views for v in views)]
    answers = {opp[target] for opp in fits}
    if len(answers) != 1:
        return False
    ans = answers.pop()
    neighbours = sorted({n for v in views if target in v for n in v} - {target})
    shapes = []
    for i, view in enumerate(views):
        shapes += V._die(34 + i * 98, view, ["(i)", "(ii)", "(iii)"][i])
    if len(neighbours) == 4:
        listed = ", ".join(map(str, neighbours))
        en = f"{target} touches {listed}, so none of these is opposite to it. The only number left is {ans}."
        hi = f"{target} की आसन्न संख्याएँ {listed} हैं, अतः इनमें से कोई उसके विपरीत नहीं है। बची संख्या {ans} है।"
    else:
        en = (f"Turn the dice so that a face they share lines up and follow the other faces round it: "
              f"the face opposite to {target} is {ans}.")
        hi = f"दोनों पासों के साझा फलक को मिलाकर शेष फलकों को क्रम से देखें: {target} के विपरीत {ans} है।"
    return bank.add(rng, f"These are different views of the same die. Which number is opposite to {target}?",
                    f"ये एक ही पासे की अलग-अलग स्थितियाँ हैं। {target} के विपरीत फलक पर कौन सी संख्या है?",
                    str(ans), [str(n) for n in range(1, 7) if n not in (ans, target)], en, hi, difficulty=level,
                    visual={"fig": fig(*shapes)})


def _net(bank, rng, level, theme):
    cells = sorted(rng.choice(_NETS))
    faces = rng.choice(_FACE_SETS)
    names = dict(zip(cells, rng.sample(faces, 6)))
    normals = V._fold(set(cells))
    opposite = {names[a]: names[b] for a in cells for b in cells
                if all(p == -q for p, q in zip(normals[a], normals[b]))}
    target = rng.choice(sorted(opposite))
    ans = opposite[target]
    shapes = []
    for (x, y) in cells:
        shapes += [R(x * 40, y * 40, 40, 40), T(x * 40 + 20, y * 40 + 20, names[(x, y)], 18)]
    listed = ", ".join(f"{a}–{b}" for a, b in sorted({tuple(sorted(p)) for p in opposite.items()}))
    return bank.add(rng, f"The sheet is folded into a cube. Which face will be opposite to {target}?",
                    f"इस पत्रक को मोड़कर घन बनाया जाता है। {target} के विपरीत कौन सा फलक होगा?",
                    ans, [v for v in faces if v not in (ans, target)],
                    f"After folding the opposite pairs are {listed}. So {ans} is opposite to {target}.",
                    f"मोड़ने पर विपरीत युग्म हैं: {listed}। अतः {target} के विपरीत {ans} है।", difficulty=level,
                    visual={"fig": fig(*shapes)})


# =============================================================== mirror images and series

def _letters(bank, rng, level, theme):
    axis = rng.choice(["side", "below"])
    same = V._SIDE_SAME if axis == "side" else V._BELOW_SAME
    pool = "FGJLNPQRSZKBCDE" + "2345679" + "AMTVY"
    word = "".join(rng.sample(pool, rng.choice({1: [4, 5], 2: [5, 6], 3: [6, 7]}[level])))
    odd = [i for i, ch in enumerate(word) if ch not in same]
    if len(odd) < 3:
        return False
    if axis == "side":
        right = [(ch, -1, 1) for ch in reversed(word)]
        i, j = rng.sample([k for k, (ch, _, _) in enumerate(right) if ch not in same], 2)
        wrong_glyph = list(right)
        wrong_glyph[i] = (right[i][0], 1, 1)
        upside = list(right)
        upside[j] = (right[j][0], -1, -1)
        order = [(ch, -1, 1) for ch in word]
        q = (f"Which is the mirror image of {word}, with the mirror standing to its right?",
             f"दर्पण {word} के दाईं ओर रखा हो तो इसका दर्पण प्रतिबिम्ब कौन सा होगा?")
        e = ("<ans> is right: the order of the characters is reversed and each one is turned left to right.",
             "<ans> सही है: अक्षरों का क्रम उलट जाता है और हर अक्षर दाएँ से बाएँ पलट जाता है।")
    else:
        right = [(ch, 1, -1) for ch in word]
        i, j = rng.sample(odd, 2)
        wrong_glyph = list(right)
        wrong_glyph[i] = (word[i], 1, 1)
        upside = list(right)
        upside[j] = (word[j], -1, -1)
        order = [(ch, 1, -1) for ch in reversed(word)]
        q = (f"Which is the water image of {word}?", f"{word} का जल प्रतिबिम्ब कौन सा होगा?")
        e = ("<ans> is right: the order stays the same and each character is turned upside down.",
             "<ans> सही है: क्रम वही रहता है और हर अक्षर ऊपर से नीचे पलट जाता है।")
    rows = [right, wrong_glyph, upside, order]
    if len({V._looks(r, same, axis) for r in rows}) != 4:
        return False
    return bank.add_drawn(rng, q[0], q[1], [V._row_of(r) for r in rows], e[0], e[1], difficulty=level)


def _picture(bank, rng, level, theme):
    water = rng.random() < .5
    cells = [(x, y) for x in range(3) for y in range(3)]
    count = {1: 4, 2: 6, 3: 7}[level]
    while True:
        spots = rng.sample(cells, count)
        pairs = [spots[-2:]] + ([spots[-4:-2]] if count > 4 else [])
        if all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) == 1 for p, q in pairs):
            break
    items = [("dot", spots[0]), ("ring", spots[1])]
    if count > 4:
        items.append(("line", spots[-4], spots[-3]))
    if count == 7:
        items.append(("dot", spots[2]))
    items.append(("arrow", spots[-2], spots[-1]))
    right = V._scene(items, flip_y=True) if water else V._scene(items, flip_x=True)
    other = V._scene(items, flip_x=True) if water else V._scene(items, flip_y=True)
    drawings = [right, other, V._scene(items, turn=True), V._scene(items)]
    if water:
        q = ("Which is the water image of the figure shown?", "दी गई आकृति का जल प्रतिबिम्ब कौन सा है?")
        e = ("<ans> is right: in water the top and bottom change places while left and right stay.",
             "<ans> सही है: जल में ऊपर और नीचे बदल जाते हैं जबकि बायाँ-दायाँ वही रहता है।")
    else:
        q = ("Which is the mirror image of the figure, with the mirror standing to its right?",
             "दर्पण आकृति के दाईं ओर रखा हो तो इसका दर्पण प्रतिबिम्ब कौन सा है?")
        e = ("<ans> is right: left and right change places while top and bottom stay.",
             "<ans> सही है: बायाँ और दायाँ बदल जाते हैं जबकि ऊपर-नीचे वही रहता है।")
    return bank.add_drawn(rng, q[0], q[1], drawings, e[0], e[1], difficulty=level, visual={"fig": V._scene(items)})


def _series(bank, rng, level, theme):
    a0, d0 = rng.choice(range(0, 360, 45)), rng.randrange(8)
    da = rng.choice({1: [45, 90, -45, -90], 2: [45, 90, 135, -45, -90, -135], 3: [45, 135, -45, -135]}[level])
    dd = rng.choice({1: [1, 2, -1], 2: [1, 2, 3, -1, -2], 3: [1, 2, 3, -1, -2, -3]}[level])
    with_ring = level == 3 or level == 2 and rng.random() < .5
    r0, dr = rng.randrange(8), rng.choice([1, 2, -1, -2])
    states = [((a0 + da * i) % 360, (d0 + dd * i) % 8, (r0 + dr * i) % 8 if with_ring else None) for i in range(5)]
    if with_ring and any(s[1] == s[2] for s in states):
        return False
    a, d, r = states[4]
    options = [(a, d, r), ((a + da) % 360, d, r), (a, (d - 2 * dd) % 8, r), ((a - 2 * da) % 360, (d + 1) % 8, r)]
    if len(set(options)) != 4 or with_ring and any(d_ == r_ for _, d_, r_ in options):
        return False
    row = []
    for i, s in enumerate(states[:4]):
        row += V._frame(i * 72, *s)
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
    return bank.add_drawn(rng, "Which figure comes next in the series?", "श्रृंखला में अगली आकृति कौन सी होगी?",
                          [fig(*V._frame(0, *o)) for o in options], en + ". So the answer is <ans>.",
                          hi + "। अतः उत्तर <ans> है।", difficulty=level, visual={"fig": fig(*row)})


# =============================================================== charts

def _pie(bank, rng, level, theme):
    title_en, title_hi, money, raw = rng.choice(_PIES[theme])
    names = _words(raw)
    kind = rng.choice({1: ["amount", "sum", "diff"], 2: ["amount", "sum", "diff", "angle", "degrees", "total"],
                       3: ["sum", "diff", "angle", "degrees", "total", "percent"]}[level])
    unit = "°" if kind == "degrees" else "%"
    values = V._split(rng, 360, 5, 18, 36) if unit == "°" else V._split(rng, 100, 5, 5, 10)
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
    tail, sign = "", money
    others = amount
    if kind in ("amount", "degrees"):
        ans, q = amount[i], (f"How much is for {a}?", f"{ah} का भाग कितना है?")
        work = f"{values[i]}/{whole} × {total:,} = {ans:,}"
    elif kind == "diff":
        ans, q = amount[i] - amount[j], (f"By how much is {a} more than {b}?", f"{ah}, {bh} से कितना अधिक है?")
        work = f"({values[i]} − {values[j]})% of {total:,} = {ans:,}"
    elif kind == "sum":
        ans, q = amount[i] + amount[j], (f"What do {a} and {b} make together?", f"{ah} और {bh} मिलाकर कितने हैं?")
        work = f"({values[i]} + {values[j]})% of {total:,} = {ans:,}"
    elif kind == "angle":
        ans, sign, tail = values[i] * 360 // 100, "", "°"
        q = (f"What is the angle of the {a} sector at the centre?", f"{ah} के खंड का केंद्रीय कोण कितना है?")
        work = f"{values[i]}% of 360 = {ans}"
        others = [v * 360 // 100 for v in values]
    elif kind == "percent":
        rest = 100 - values[i]
        ans, sign, tail = round((values[j]) * 100 / rest, 1), "", "%"
        if abs(values[j] * 100 / rest - ans) > 1e-9:
            return False
        q = (f"Leaving {a} out, what percentage of the rest is {b}?",
             f"{ah} को छोड़कर शेष में {bh} का भाग कितने प्रतिशत है?")
        work = f"{values[j]} / (100 − {values[i]}) × 100 = {V._num(ans)}"
        others = [values[j], values[i], rest]
    else:
        lead_en = f"{shows} The share of {a} is {money}{amount[i]:,}."
        lead_hi = f"पाई चार्ट देखिए: {title_hi}। {ah} का भाग {money}{amount[i]:,} है।"
        ans, q = total, ("What is the total?", "कुल कितना है?")
        work = f"{amount[i]:,} × 100 / {values[i]} = {ans:,}"

    def show(v):
        return f"{sign}{v:,}{tail}" if float(v).is_integer() and tail != "%" else f"{sign}{V._num(v)}{tail}"

    step = 18 if kind == "angle" else 5 if kind == "percent" else max(1, ans // 12)
    wrong = list(others) + [ans + step, ans - step, ans + 2 * step]
    return bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", show(ans),
                    [show(v) for v in wrong if v > 0 and v != ans], f"{work}{tail}.", f"{work}{tail}।",
                    difficulty=level, visual={"fig": V._pie_figure(names, values, unit)})


def _bar(bank, rng, level, theme):
    title_en, title_hi, cap_en, cap_hi = rng.choice(_BARS[theme])
    kind = rng.choice({1: ["range", "above", "sum", "most"], 2: ["rise", "average", "range", "ratio", "above", "most"],
                       3: ["rise", "average", "ratio", "above", "share"]}[level])
    start = rng.choice([2018, 2019, 2020, 2021])
    years = [str(y) for y in range(start, start + 5)]
    values = [v * 10 for v in rng.sample(range(4, 31), 5)]
    i, j = sorted(rng.sample(range(5), 2))
    lead_en, lead_hi = f"The bar graph shows the {title_en}.", f"दंड आरेख {title_hi} दर्शाता है।"
    show, step = str, 10
    visual = {"fig": V._bar_figure(years, values, (cap_en, cap_hi), 100)}

    def post(q, correct, wrong, e_en, e_hi):
        return bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", correct, wrong, e_en, e_hi,
                        difficulty=level, visual=visual)

    if kind == "ratio":
        g = math.gcd(values[i], values[j])
        a, b = values[i] // g, values[j] // g
        if a > 20 or b > 20:
            return False
        ratios = [f"{b}:{a}", f"{a + 1}:{b}", f"{a}:{b + 1}", f"{a + 1}:{b + 1}", f"{a + 2}:{b + 1}"]
        ratios = [r for r in ratios if math.gcd(*map(int, r.split(":"))) == 1]
        work = f"{values[i]} : {values[j]} = {a}:{b}"
        return post((f"What is the ratio of {years[i]} to {years[j]}?", f"{years[i]} और {years[j]} का अनुपात क्या है?"),
                    f"{a}:{b}", ratios, work + ".", work + "।")
    if kind == "above":
        average = sum(values) / 5
        ans = sum(1 for v in values if v > average)
        return post(("In how many years was it above the five-year average?",
                     "कितने वर्षों में यह पाँच वर्षों के औसत से अधिक रहा?"), str(ans),
                    [str(v) for v in range(0, 6) if v != ans],
                    f"The average is {V._num(average)}; {ans} of the years are above it.",
                    f"औसत {V._num(average)} है; {ans} वर्ष इससे अधिक हैं।")
    if kind == "most":
        gains = [values[k + 1] - values[k] for k in range(4)]
        if max(gains) <= 0 or gains.count(max(gains)) > 1:
            return False
        best = gains.index(max(gains))
        work = f"{values[best + 1]} − {values[best]} = {max(gains)}"
        return post(("In which year was the rise over the previous year the greatest?",
                     "किस वर्ष में पिछले वर्ष की तुलना में सबसे अधिक वृद्धि हुई?"), years[best + 1],
                    [y for y in years if y != years[best + 1]],
                    f"The rise in {years[best + 1]} was {work}, the largest.",
                    f"{years[best + 1]} में वृद्धि {work} रही, जो सर्वाधिक है।")
    if kind == "rise":
        rise = (values[j] - values[i]) * 100
        if values[j] <= values[i] or rise % values[i]:
            return False
        ans, step, show = rise // values[i], 5, lambda v: f"{v}%"
        q = (f"By what percentage did it rise from {years[i]} to {years[j]}?",
             f"{years[i]} से {years[j]} तक कितने प्रतिशत की वृद्धि हुई?")
        work = f"({values[j]} − {values[i]}) / {values[i]} × 100 = {ans}%"
    elif kind == "average":
        if sum(values) % 5:
            return False
        ans = sum(values) // 5
        q = ("What is the average for the five years?", "पाँच वर्षों का औसत कितना है?")
        work = f"({' + '.join(map(str, values))}) / 5 = {ans}"
    elif kind == "sum":
        ans = values[i] + values[j]
        q = (f"What is the total for {years[i]} and {years[j]}?", f"{years[i]} और {years[j]} का कुल योग कितना है?")
        work = f"{values[i]} + {values[j]} = {ans}"
    elif kind == "share":
        total = sum(values)
        if values[i] * 100 % total:
            return False
        ans, step, show = values[i] * 100 // total, 4, lambda v: f"{v}%"
        q = (f"What percentage of the five-year total came in {years[i]}?",
             f"पाँच वर्षों के कुल योग का कितना प्रतिशत {years[i]} में रहा?")
        work = f"{values[i]} / {total} × 100 = {ans}%"
    else:
        ans = max(values) - min(values)
        q = ("What is the difference between the highest and the lowest year?",
             "सबसे अधिक और सबसे कम वाले वर्षों का अंतर कितना है?")
        work = f"{max(values)} − {min(values)} = {ans}"
    return post(q, show(ans), [show(v) for v in V._near(rng, ans, step, 1)], f"{work}.", f"{work}।")


def _table(bank, rng, level, theme):
    lead_en, lead_hi, who, row_names, columns, (low, high) = rng.choice(_TABLES[theme])
    (who_en, who_hi), columns = _words(who)[0], _words(columns)
    if row_names is None:
        rows_of = rng.sample(V._PEOPLE, 4)
        said = rows_of
    else:
        rows_of = _words(row_names)
        said = [(f"{who_en} {a}", f"{who_hi} {b}") for a, b in rows_of]
    data = [[rng.randint(low, high) for _ in range(3)] for _ in range(4)]
    head = [{"en": who_en, "hi": who_hi}] + [{"en": e, "hi": h} for e, h in columns]
    rows = [head] + [[{"en": p[0], "hi": p[1]}] + [str(v) for v in row] for p, row in zip(rows_of, data)]
    visual = {"tbl": {"r": rows, "h": 1}}
    totals = [sum(r) for r in data]
    i, c = rng.randrange(4), rng.randrange(3)
    (name, name_hi), (col, col_hi) = said[i], columns[c]
    kind = rng.choice({1: ["best", "column", "diff"], 2: ["best", "row", "column", "diff", "average"],
                       3: ["row", "average", "diff", "share"]}[level])

    def post(q, correct, wrong, e_en, e_hi):
        return bank.add(rng, f"{lead_en} {q[0]}", f"{lead_hi} {q[1]}", correct, wrong, e_en, e_hi,
                        difficulty=level, visual=visual)

    if kind == "best":
        if totals.count(max(totals)) > 1:
            return False
        best = totals.index(max(totals))
        return post((f"Which {who_en.lower()} has the highest total?", f"किस {_OBLIQUE.get(who_hi, who_hi)} का कुल योग सबसे अधिक है?"),
                    said[best], [p for k, p in enumerate(said) if k != best],
                    f"Totals: {', '.join(f'{p[0]} {t}' for p, t in zip(said, totals))}.",
                    f"कुल योग: {', '.join(f'{p[1]} {t}' for p, t in zip(said, totals))}।")
    show, step = str, None
    if kind == "row":
        if totals[i] % 3:
            return False
        ans = totals[i] // 3
        q = (f"What is the average of {name}?", f"{name_hi} का औसत कितना है?")
        work = f"({' + '.join(map(str, data[i]))}) / 3 = {ans}"
    elif kind == "column":
        ans = sum(r[c] for r in data)
        q = (f"What is the total of all four under {col}?", f"{col_hi} में चारों का कुल योग कितना है?")
        work = f"{' + '.join(str(r[c]) for r in data)} = {ans}"
    elif kind == "diff":
        k = (i + 1 + rng.randrange(3)) % 4
        if totals[i] < totals[k]:
            i, k = k, i
        (name, name_hi), (other, other_hi) = said[i], said[k]
        ans = totals[i] - totals[k]
        if not ans:
            return False
        q = (f"By how much is the total of {name} more than that of {other}?",
             f"{name_hi} का कुल योग {other_hi} से कितना अधिक है?")
        work = f"{totals[i]} − {totals[k]} = {ans}"
    elif kind == "share":
        column = sum(r[c] for r in data)
        if data[i][c] * 100 % column:
            return False
        ans, step, show = data[i][c] * 100 // column, 4, lambda v: f"{v}%"
        q = (f"What percentage of the {col} total belongs to {name}?",
             f"{col_hi} के कुल योग में {name_hi} का भाग कितने प्रतिशत है?")
        work = f"{data[i][c]} / {column} × 100 = {ans}%"
    else:
        column = [r[c] for r in data]
        if sum(column) % 4:
            return False
        ans = sum(column) // 4
        q = (f"What is the average of the four under {col}?", f"{col_hi} में चारों का औसत कितना है?")
        work = f"({' + '.join(map(str, column))}) / 4 = {ans}"
    step = step or (1 if ans < 40 else 3)
    return post(q, show(ans), [show(v) for v in V._near(rng, ans, step)], f"{work}.", f"{work}।")


# =============================================================== angles

def _angle(bank, rng, level, theme):
    step = 5 if level == 1 else 1
    kind = rng.choice({1: ["line", "third", "point"], 2: ["line", "third", "point", "exterior", "parallel", "isosceles"],
                       3: ["exterior", "parallel", "isosceles", "circle", "circle"]}[level])
    ask = ("Find the value of x in the figure.", "आकृति में x का मान ज्ञात कीजिए।")

    def post(q, ans, extra, e_en, e_hi, shapes):
        return bank.add(rng, q[0], q[1], f"{ans}°", V._angle_options(rng, ans, extra), e_en, e_hi, difficulty=level,
                        visual={"fig": fig(*shapes)})

    def triangle_of(a, b):
        ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
        x = 220 * tb / (ta + tb)
        k = min(1.0, 170 / (x * ta))
        return (0, x * ta * k), (220 * k, x * ta * k), (x * k, 0)

    if kind == "line":
        a, b = rng.randrange(30, 81, step), rng.randrange(30, 81, step)
        x = 180 - a - b
        o = (130, 120)
        shapes = [L(0, 120, 260, 120), L(*o, *V._ray(*o, 115, a)), L(*o, *V._ray(*o, 115, a + x))]
        for lo, hi, text in ((0, a, f"{a}°"), (a, a + x, "x"), (a + x, 180, f"{b}°")):
            shapes += [V._mark(*o, lo, hi, 20), V._angle_label(*o, lo, hi, text, 44)]
        return post(ask, x, [a + b], f"Angles on a straight line add to 180°: x = 180 − {a} − {b} = {x}°.",
                    f"सरल रेखा पर बने कोणों का योग 180° होता है: x = 180 − {a} − {b} = {x}°।", shapes)
    if kind == "point":
        a, b, c = (rng.randrange(60, 131, step) for _ in range(3))
        x = 360 - a - b - c
        if not 50 <= x <= 140:
            return False
        o, at, shapes = (110, 110), rng.randrange(0, 360, 5), []
        for size, text in ((a, f"{a}°"), (b, f"{b}°"), (c, f"{c}°"), (x, "x")):
            shapes += [L(*o, *V._ray(*o, 100, at)), V._mark(*o, at, at + size, 18),
                       V._angle_label(*o, at, at + size, text, 44)]
            at += size
        return post(ask, x, [a + b + c - 180], f"Angles round a point add to 360°: x = 360 − {a} − {b} − {c} = {x}°.",
                    f"एक बिंदु के चारों ओर के कोणों का योग 360° होता है: x = 360 − {a} − {b} − {c} = {x}°।", shapes)
    if kind == "third":
        a, b = rng.randrange(35, 80, step), rng.randrange(35, 80, step)
        x = 180 - a - b
        if not 30 <= x <= 100:
            return False
        left, right, apex = triangle_of(a, b)
        shapes = [P(*left, *right, *apex), T(left[0] + 34, left[1] - 13, f"{a}°", 15),
                  T(right[0] - 34, right[1] - 13, f"{b}°", 15), T(apex[0], apex[1] + 34, "x", 16)]
        return post(ask, x, [a + b], f"The angles of a triangle add to 180°: x = 180 − {a} − {b} = {x}°.",
                    f"त्रिभुज के कोणों का योग 180° होता है: x = 180 − {a} − {b} = {x}°।", shapes)
    if kind == "isosceles":
        top = rng.randrange(30, 101, 2)
        base = (180 - top) // 2
        left, right, apex = triangle_of(base, base)

        def tick(p, q):
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            length = math.dist(p, q)
            nx, ny = -(q[1] - p[1]) / length * 7, (q[0] - p[0]) / length * 7
            return L(mx - nx, my - ny, mx + nx, my + ny)

        shapes = [P(*left, *right, *apex), tick(left, apex), tick(apex, right)]
        if rng.random() < .5:
            shapes += [T(apex[0], apex[1] + 34, f"{top}°", 15), T(left[0] + 34, left[1] - 13, "x", 16)]
            return post(ask, base, [180 - top, top], f"The two base angles are equal: x = (180 − {top}) / 2 = {base}°.",
                        f"आधार के दोनों कोण बराबर होते हैं: x = (180 − {top}) / 2 = {base}°।", shapes)
        shapes += [T(left[0] + 34, left[1] - 13, f"{base}°", 15), T(apex[0], apex[1] + 34, "x", 16)]
        return post(ask, top, [base, 180 - base], f"The two base angles are equal: x = 180 − 2 × {base} = {top}°.",
                    f"आधार के दोनों कोण बराबर होते हैं: x = 180 − 2 × {base} = {top}°।", shapes)
    if kind == "exterior":
        a, b = rng.randrange(35, 80, step), rng.randrange(40, 85, step)
        ext = 180 - b
        x = ext - a
        if not 30 <= x <= 100:
            return False
        left, right, apex = triangle_of(a, b)
        shapes = [P(*left, *right, *apex), L(*right, right[0] + 70, right[1]),
                  T(left[0] + 34, left[1] - 13, f"{a}°", 15), T(right[0] + 30, right[1] - 16, f"{ext}°", 15),
                  T(apex[0], apex[1] + 34, "x", 16)]
        return post(ask, x, [ext, 180 - ext], f"An exterior angle equals the sum of the two opposite interior angles: "
                    f"{ext} = {a} + x, so x = {x}°.",
                    f"बहिष्कोण दोनों सम्मुख अंतःकोणों के योग के बराबर होता है: {ext} = {a} + x, अतः x = {x}°।", shapes)
    if kind == "parallel":
        a = rng.randrange(40, 141)
        place = rng.randrange(3)
        if a == 90:
            return False
        top, bottom = (150, 40), (150 - 80 / math.tan(math.radians(a)), 120)
        shapes = [L(20, 40, 280, 40), L(20, 120, 280, 120), L(*V._ray(*top, 36, a), *V._ray(*bottom, 36, a + 180)),
                  T(292, 40, "l", 14), T(292, 120, "m", 14)]
        shapes += [V._mark(*top, 0, a, 16), V._angle_label(*top, 0, a, f"{a}°", 34)]
        lo, hi, ans, rule = [(0, a, a, ("corresponding angles are equal", "संगत कोण बराबर होते हैं")),
                             (180, 180 + a, a, ("corresponding and vertically opposite angles are equal",
                                                "संगत तथा शीर्षाभिमुख कोण बराबर होते हैं")),
                             (a, 180, 180 - a, ("it makes a straight line with the corresponding angle",
                                                "यह संगत कोण के साथ सरल रेखा बनाता है"))][place]
        shapes += [V._mark(*bottom, lo, hi, 16), V._angle_label(*bottom, lo, hi, "x", 32)]
        return post(("Lines l and m are parallel. Find x.", "रेखाएँ l और m समांतर हैं। x ज्ञात कीजिए।"), ans,
                    [180 - a, a], f"Here {rule[0]}, so x = {ans}°.", f"यहाँ {rule[1]}, अतः x = {ans}°।", shapes)
    centre = rng.randrange(60, 150, 2)
    o, r = (100, 100), 96
    a, b = V._ray(*o, r, 270 - centre / 2), V._ray(*o, r, 270 + centre / 2)
    c = V._ray(*o, r, 90 + rng.randrange(-30, 31, 5))
    x = centre // 2
    arms = [((p[0] - c[0]) / math.dist(p, c), (p[1] - c[1]) / math.dist(p, c)) for p in (a, b)]
    ux, uy = arms[0][0] + arms[1][0], arms[0][1] + arms[1][1]
    away = max(30, 15 / math.sin(math.radians(x / 2))) / math.hypot(ux, uy)
    at_c = (c[0] + ux * away, c[1] + uy * away)
    shapes = [C(*o, r), DOT(*o, 3), L(*a, *o, *b), L(*a, *c, *b), T(*V._ray(*o, r + 13, 270 - centre / 2), "A", 14),
              T(*V._ray(*o, r + 13, 270 + centre / 2), "B", 14), T(c[0], c[1] - 11, "C", 14),
              T(o[0] + 13, o[1] - 4, "O", 14)]
    q = ("O is the centre of the circle. Find x.", "O वृत्त का केंद्र है। x ज्ञात कीजिए।")
    if rng.random() < .5:
        shapes += [T(*at_c, f"{x}°", 14), T(o[0], o[1] + 26, "x", 15)]
        return post(q, centre, [x, 180 - x], f"The angle at the centre is twice the angle at the circle: "
                    f"x = 2 × {x} = {centre}°.", f"केंद्र पर बना कोण परिधि पर बने कोण का दुगुना होता है: "
                    f"x = 2 × {x} = {centre}°।", shapes)
    shapes += [T(o[0], o[1] + 26, f"{centre}°", 14), T(*at_c, "x", 15)]
    return post(q, x, [centre, 180 - centre], f"The angle at the circle is half the angle at the centre: "
                f"x = {centre} / 2 = {x}°.", f"परिधि पर बना कोण केंद्र पर बने कोण का आधा होता है: x = {centre} / 2 = {x}°।",
                shapes)


# =============================================================== areas and lengths

def _area(bank, rng, level, theme):
    kind = rng.choice({1: ["triangle", "ell", "path", "parallelogram", "trapezium"],
                       2: ["triangle", "ell", "path", "trapezium", "right", "roads", "square_circle", "quarter"],
                       3: ["ell", "trapezium", "right", "roads", "ring", "square_circle", "quarter"]}[level])

    def post(q_en, q_hi, ans, unit, wrong, work, shapes):
        pool = [v for v in wrong + [ans + k * max(1, round(ans * .08)) for k in (1, -1, 2, -2)] if v > 0 and v != ans]
        return bank.add(rng, q_en, q_hi, f"{V._num(ans)} {unit}", [f"{V._num(v)} {unit}" for v in pool],
                        f"{work} {unit}.", f"{work} {unit}।", difficulty=level, visual={"fig": fig(*shapes)})

    if kind == "square_circle":
        r = 7 * rng.randint(1, 8)
        side, circle = 2 * r, 22 * r * r // 7
        shapes = [HATCH(45, 9, R(0, 0, 180, 180)), R(0, 0, 180, 180), RING(90, 90, 90), T(90, 196, f"{side} cm", 15)]
        return post("A circle just fits inside the square. Find the area of the shaded part (π = 22/7).",
                    "वर्ग के भीतर एक वृत्त ठीक-ठीक बैठता है। छायांकित भाग का क्षेत्रफल ज्ञात कीजिए (π = 22/7)।",
                    side * side - circle, "cm²", [circle, side * side, side * side - 4 * circle // 3],
                    f"{side}² − (22/7) × {r}² = {side * side} − {circle} = {side * side - circle}", shapes)
    if kind == "quarter":
        side = 14 * rng.randint(1, 8)
        part = 22 * side * side // 28
        arc = []
        for i in range(19):
            arc += V._ray(0, 180, 180, 90 - 5 * i)
        sector = P(0, 180, *arc)
        shapes = [HATCH(45, 9, sector), sector, R(0, 0, 180, 180), T(90, 196, f"{side} cm", 15)]
        return post("A quarter circle is drawn in the square with one corner as centre. Find the area of the "
                    "unshaded part (π = 22/7).",
                    "वर्ग के एक कोने को केंद्र लेकर चतुर्थांश वृत्त खींचा गया है। अछायांकित भाग का क्षेत्रफल ज्ञात कीजिए "
                    "(π = 22/7)।", side * side - part, "cm²", [part, side * side],
                    f"{side}² − (1/4)(22/7) × {side}² = {side * side} − {part} = {side * side - part}", shapes)
    if kind == "ring":
        inner = 7 * rng.randint(1, 5)
        outer = inner + 7 * rng.randint(1, 3)
        area = 22 * (outer * outer - inner * inner) // 7
        k = 95 / outer
        # The inner disc (a ring hides what is under it) stays unshaded.
        shapes = [HATCH(45, 8, C(100, 100, 95)), C(100, 100, 95), RING(100, 100, inner * k), DOT(100, 100, 2.5),
                  L(100, 100, *V._ray(100, 100, 95, 30)), L(100, 100, *V._ray(100, 100, inner * k, 250)),
                  T(100, 212, (f"radii {outer} cm and {inner} cm", f"त्रिज्याएँ {outer} सेमी व {inner} सेमी"), 14)]
        return post("Two circles have the same centre. Find the area between them (π = 22/7).",
                    "दो वृत्तों का केंद्र एक ही है। इनके बीच के भाग का क्षेत्रफल ज्ञात कीजिए (π = 22/7)।", area, "cm²",
                    [22 * outer * outer // 7, 22 * inner * inner // 7, 22 * (outer - inner) ** 2 // 7],
                    f"(22/7) × ({outer}² − {inner}²) = {area}", shapes)
    if kind == "path":
        long, short, w = rng.randrange(20, 60), rng.randrange(10, 36), rng.randint(1, 5)
        if long <= short + 4:
            return False
        area = (long + 2 * w) * (short + 2 * w) - long * short
        strips = [R(0, 0, 240, 22), R(0, 128, 240, 22), R(0, 22, 22, 106), R(218, 22, 22, 106)]
        shapes = [HATCH(45, 8, s) for s in strips] + [R(0, 0, 240, 150), R(22, 22, 196, 106),
                                                      T(120, 75, f"{long} m × {short} m", 15),
                                                      T(120, 166, (f"path {w} m wide", f"रास्ता {w} मीटर चौड़ा"), 14)]
        place = {"hills": ("field", "खेत"), "forest": ("nursery", "पौधशाला"), "school": ("playground", "खेल मैदान"),
                 "police": ("parade ground", "परेड मैदान"), "army": ("parade ground", "परेड मैदान"),
                 "office": ("lawn", "लॉन"), "rail": ("station garden", "स्टेशन उद्यान")}[theme]
        return post(f"A path runs all round the outside of a rectangular {place[0]}. Find the area of the path.",
                    f"एक आयताकार {place[1]} के बाहर चारों ओर रास्ता है। रास्ते का क्षेत्रफल ज्ञात कीजिए।", area, "m²",
                    [(long + w) * (short + w) - long * short, 2 * w * (long + short), long * short],
                    f"({long} + {2 * w})({short} + {2 * w}) − {long} × {short} = {area}", shapes)
    if kind == "roads":
        long, short, w = rng.randrange(30, 90, 2), rng.randrange(20, 60, 2), rng.randint(2, 5)
        if long <= short + 6:
            return False
        area = w * (long + short) - w * w
        across, down = R(0, 64, 240, 22), R(109, 0, 22, 150)
        shapes = [HATCH(45, 8, across), HATCH(45, 8, down), R(0, 0, 240, 150), across, down,
                  T(120, 166, f"{long} m × {short} m", 15),
                  T(120, 186, (f"each road {w} m wide", f"हर सड़क {w} मीटर चौड़ी"), 14)]
        return post("Two roads cross in the middle of a rectangular park, parallel to its sides. "
                    "Find the area of the roads.",
                    "एक आयताकार पार्क के बीच से, भुजाओं के समांतर, दो सड़कें एक-दूसरे को काटती हैं। सड़कों का क्षेत्रफल ज्ञात कीजिए।",
                    area, "m²", [w * (long + short), w * (long + short) - 2 * w * w, long * short - area],
                    f"{w} × {long} + {w} × {short} − {w}² = {area}", shapes)
    if kind == "trapezium":
        a, b, h = rng.randrange(6, 24), rng.randrange(14, 40), rng.randrange(4, 20, 2)
        if b < a + 6 or (a + b) % 2:
            return False
        area = (a + b) * h // 2
        shapes = [P(60, 0, 180, 0, 240, 130, 0, 130), L(60, 0, 60, 130), L(60, 118, 72, 118, 72, 130),
                  T(120, -12, f"{a} cm", 14), T(120, 147, f"{b} cm", 14), T(68, 65, f"{h} cm", 14, "l")]
        return post("Find the area of the trapezium.", "समलंब चतुर्भुज का क्षेत्रफल ज्ञात कीजिए।", area, "cm²",
                    [(a + b) * h, a * h, b * h], f"(1/2) × ({a} + {b}) × {h} = {area}", shapes)
    if kind == "parallelogram":
        base, h = rng.randrange(8, 32), rng.randrange(4, 22)
        shapes = [P(55, 0, 240, 0, 185, 120, 0, 120), L(55, 0, 55, 120), L(55, 108, 67, 108, 67, 120),
                  T(92, 137, f"{base} cm", 14), T(63, 60, f"{h} cm", 14, "l")]
        return post("Find the area of the parallelogram.", "समांतर चतुर्भुज का क्षेत्रफल ज्ञात कीजिए।", base * h, "cm²",
                    [base * h // 2, 2 * (base + h), base + h], f"{base} × {h} = {base * h}", shapes)
    if kind == "triangle":
        a, b = rng.randrange(8, 40, 2), rng.randint(5, 24)
        apex = rng.choice([40, 60, 90, 120, 150, 180, 200])
        tri = P(0, 140, 240, 140, apex, 0)
        shapes = [HATCH(45, 9, tri), tri, R(0, 0, 240, 140), T(120, 157, f"{a} cm", 14), T(-8, 70, f"{b} cm", 14, "r")]
        return post("Find the area of the shaded triangle in the rectangle.",
                    "आयत में छायांकित त्रिभुज का क्षेत्रफल ज्ञात कीजिए।", a * b // 2, "cm²", [a * b, a * b // 4, a + b],
                    f"(1/2) × {a} × {b} = {a * b // 2}", shapes)
    if kind == "ell":
        a, b = rng.randint(8, 24), rng.randint(8, 24)
        c, d = rng.randint(3, a - 3), rng.randint(3, b - 3)
        k = 190 / max(a, b)
        if min(c, d) * k < 62 or min(a - c, b - d) * k < 35:
            return False
        w, h, cw, ch = a * k, b * k, c * k, d * k
        shapes = [P(0, 0, w - cw, 0, w - cw, ch, w, ch, w, h, 0, h),
                  T(w / 2, h + 14, f"{a} cm", 14), T(-8, h / 2, f"{b} cm", 14, "r"),
                  T(w - cw / 2, ch - 12, f"{c} cm", 14), T(w - cw + 7, ch / 2 - 9, f"{d} cm", 14, "l")]
        if rng.random() < .5:
            area = a * b - c * d
            return post("All the corners of the figure are right angles. Find its area.",
                        "आकृति के सभी कोण समकोण हैं। इसका क्षेत्रफल ज्ञात कीजिए।", area, "cm²",
                        [a * b, a * b + c * d, c * d], f"{a} × {b} − {c} × {d} = {area}", shapes)
        around = 2 * (a + b)
        return post("All the corners of the figure are right angles. Find its perimeter.",
                    "आकृति के सभी कोण समकोण हैं। इसका परिमाप ज्ञात कीजिए।", around, "cm",
                    [around - c - d, around + c + d, a * b - c * d], f"2 × ({a} + {b}) = {around}", shapes)
    p, q, r = rng.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37)])
    k = rng.randint(1, 6)
    p, q, r = p * k, q * k, r * k
    hide = rng.randrange(3)
    labels = [f"{p} m", f"{q} m", f"{r} m"]
    ans = (p, q, r)[hide]
    labels[hide] = "x"
    shapes = [P(0, 0, 0, 150, 200, 150), L(0, 136, 14, 136, 14, 150), T(-8, 75, labels[0], 15, "r"),
              T(100, 167, labels[1], 15), T(110, 62, labels[2], 15, "l")]
    work = (f"√({r}² − {q}²) = {p}" if hide == 0 else f"√({r}² − {p}²) = {q}" if hide == 1
            else f"√({p}² + {q}²) = {r}")
    return post("Find the length x in the right-angled triangle.", "समकोण त्रिभुज में लंबाई x ज्ञात कीजिए।", ans, "m",
                [p + q, abs(q - p), ans + k], work, shapes)


_MAKERS = {
    "triangles": ("r_figures", _triangles), "squares": ("r_figures", _squares),
    "rectangles": ("r_figures", _rectangles), "venn": ("r_venn", _venn), "shapes": ("r_venn", _shapes),
    "missing": ("r_missing", _missing), "dice": ("r_cube", _dice), "net": ("r_cube", _net),
    "letters": ("r_mirror", _letters), "picture": ("r_mirror", _picture), "series": ("r_mirror", _series),
    "pie": ("m_di", _pie), "bar": ("m_di", _bar), "table": ("m_di", _table), "angle": ("m_geometry", _angle),
    "area": ("m_mensuration", _area),
}


# =============================================================== sharing out

def add(bank):
    """Reserves every figure question of the bank for one paper and makes the rest needed.

    Returns (shared out from visual.py, newly made)."""
    subject = bank.subject
    kinds = _R_KINDS if subject == "reasoning" else _M_KINDS
    need = {key: _targets(p[subject][0], kinds, p[subject][1]) for key, p in PAPERS.items() if p[subject][0]}
    total = {key: sum(t.values()) for key, t in need.items()}
    rng = new_rng(f"visual-exams:{subject}")

    existing = [q for q in bank.items if is_figure(q)]
    seen = {_drawing_key(q) for q in existing}
    # Questions that show the same drawing with the same words stay together, in one paper.
    groups = {}
    for q in existing:
        groups.setdefault((q["q"]["en"], json.dumps(q.get("fig"), sort_keys=True) if "fig" in q else q["id"]), []).append(q)
    order = sorted(groups.values(), key=len)
    big = [g for g in order if len(g) > 1]
    single = order[:len(order) - len(big)]
    rng.shuffle(single)
    for group in big[::-1] + single:
        kind, difficulty = _kind(group[0]), group[0]["difficulty"]
        # A paper of the question's level that still wants this kind, the emptiest first.
        best = max(need, key=lambda k: (need[k][kind] >= len(group), abs(PAPERS[k]["level"] - difficulty) <= 1,
                                        -abs(PAPERS[k]["level"] - difficulty), need[k][kind] / total[k]))
        if need[best][kind] < len(group):
            best = max(need, key=lambda k: sum(need[k].values()) / total[k])
            kind = max(need[best], key=need[best].get)
            assert need[best][kind] >= len(group), "no paper has room for these questions"
        need[best][kind] -= len(group)
        for q in group:
            q["mock"] = best

    made = 0
    for key, wanted in need.items():
        paper = PAPERS[key]
        paper_rng = new_rng(f"visual-exams:{subject}:{key}")
        for kind, count in wanted.items():
            area, make = _MAKERS[kind]
            bank.area = area
            added = tries = 0
            while added < count:
                tries += 1
                assert tries < count * 400 + 4000, f"{key}: cannot make {count} different {kind} questions"
                if not make(bank, paper_rng, paper["level"], paper["theme"]):
                    continue
                q = bank.items[-1]
                drawing = _drawing_key(q)
                if drawing in seen:
                    bank.items.pop()
                    continue
                seen.add(drawing)
                q["mock"] = key
                q["mockOnly"] = True
                added += 1
                made += 1
    bank.area = None
    return len(existing), made
