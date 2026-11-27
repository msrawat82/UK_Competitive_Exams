"""More reasoning templates. Every answer is computed or proven by checking all cases.

Run after the original reasoning templates so existing question ids do not change."""
import itertools
import string
from fractions import Fraction

from .areas import REASONING_AREA

ABC = string.ascii_uppercase

CATEGORIES = [
    (("Fruits", "फल"), [("Apple", "सेब"), ("Mango", "आम"), ("Banana", "केला"), ("Grapes", "अंगूर"), ("Orange", "संतरा"), ("Guava", "अमरूद"), ("Papaya", "पपीता")]),
    (("Animals", "पशु"), [("Tiger", "बाघ"), ("Horse", "घोड़ा"), ("Elephant", "हाथी"), ("Camel", "ऊँट"), ("Goat", "बकरी"), ("Lion", "शेर"), ("Deer", "हिरण")]),
    (("Birds", "पक्षी"), [("Peacock", "मोर"), ("Parrot", "तोता"), ("Crow", "कौआ"), ("Eagle", "चील"), ("Sparrow", "गौरैया"), ("Owl", "उल्लू"), ("Pigeon", "कबूतर")]),
    (("Vegetables", "सब्ज़ियाँ"), [("Potato", "आलू"), ("Tomato", "टमाटर"), ("Spinach", "पालक"), ("Cabbage", "पत्तागोभी"), ("Brinjal", "बैंगन"), ("Carrot", "गाजर"), ("Peas", "मटर")]),
    (("Rivers", "नदियाँ"), [("Ganga", "गंगा"), ("Yamuna", "यमुना"), ("Kaveri", "कावेरी"), ("Godavari", "गोदावरी"), ("Narmada", "नर्मदा"), ("Sutlej", "सतलुज"), ("Alaknanda", "अलकनंदा")]),
    (("Colours", "रंग"), [("Red", "लाल"), ("Blue", "नीला"), ("Green", "हरा"), ("Yellow", "पीला"), ("Violet", "बैंगनी"), ("Orange", "नारंगी"), ("Pink", "गुलाबी")]),
    (("Furniture", "फ़र्नीचर"), [("Table", "मेज़"), ("Chair", "कुर्सी"), ("Sofa", "सोफ़ा"), ("Bed", "पलंग"), ("Almirah", "अलमारी"), ("Stool", "स्टूल"), ("Bench", "बेंच")]),
    (("Vehicles", "वाहन"), [("Bus", "बस"), ("Train", "रेलगाड़ी"), ("Truck", "ट्रक"), ("Scooter", "स्कूटर"), ("Tractor", "ट्रैक्टर"), ("Cycle", "साइकिल"), ("Jeep", "जीप")]),
    (("Cities", "नगर"), [("Dehradun", "देहरादून"), ("Nainital", "नैनीताल"), ("Haridwar", "हरिद्वार"), ("Almora", "अल्मोड़ा"), ("Rishikesh", "ऋषिकेश"), ("Mussoorie", "मसूरी"), ("Pauri", "पौड़ी")]),
    (("Metals", "धातुएँ"), [("Iron", "लोहा"), ("Copper", "ताँबा"), ("Gold", "सोना"), ("Silver", "चाँदी"), ("Zinc", "जस्ता"), ("Aluminium", "एल्युमिनियम"), ("Tin", "टिन")]),
    (("Body parts", "शरीर के अंग"), [("Heart", "हृदय"), ("Liver", "यकृत"), ("Kidney", "गुर्दा"), ("Lung", "फेफड़ा"), ("Brain", "मस्तिष्क"), ("Stomach", "आमाशय"), ("Skin", "त्वचा")]),
    (("Planets", "ग्रह"), [("Mars", "मंगल"), ("Venus", "शुक्र"), ("Jupiter", "बृहस्पति"), ("Saturn", "शनि"), ("Mercury", "बुध"), ("Earth", "पृथ्वी"), ("Neptune", "वरुण")]),
]

# Relation analogies: (A, B) pairs where B is the answer; the second group has the same relation.
ANALOGY_GROUPS = [
    ("tool and its use", "औज़ार और उसका उपयोग", [("Pen", "लेखनी", "Write", "लिखना"), ("Knife", "चाकू", "Cut", "काटना"), ("Broom", "झाड़ू", "Sweep", "झाड़ना"), ("Needle", "सुई", "Sew", "सिलना"),
                                       ("Spade", "फावड़ा", "Dig", "खोदना"), ("Brush", "ब्रश", "Paint", "रँगना"), ("Hammer", "हथौड़ा", "Hit", "ठोकना"), ("Key", "चाबी", "Unlock", "खोलना")]),
    ("young one and animal", "शावक और पशु", [("Puppy", "पिल्ला", "Dog", "कुत्ता"), ("Kitten", "बिल्ली का बच्चा", "Cat", "बिल्ली"), ("Calf", "बछड़ा", "Cow", "गाय"), ("Lamb", "मेमना", "Sheep", "भेड़"),
                                           ("Cub", "शावक", "Lion", "शेर"), ("Foal", "बछेड़ा", "Horse", "घोड़ा"), ("Kid", "मेमना", "Goat", "बकरी"), ("Duckling", "बत्तख़ का बच्चा", "Duck", "बत्तख़")]),
    ("place and person who works there", "स्थान और वहाँ काम करने वाला", [("Hospital", "अस्पताल", "Doctor", "चिकित्सक"), ("School", "विद्यालय", "Teacher", "शिक्षक"), ("Court", "न्यायालय", "Judge", "न्यायाधीश"),
                                                         ("Farm", "खेत", "Farmer", "किसान"), ("Kitchen", "रसोई", "Cook", "रसोइया"), ("Police station", "थाना", "Constable", "सिपाही"), ("Library", "पुस्तकालय", "Librarian", "पुस्तकालयाध्यक्ष"), ("Bank", "बैंक", "Cashier", "रोकड़िया")]),
    ("country and capital", "देश और राजधानी", [("India", "भारत", "New Delhi", "नई दिल्ली"), ("Nepal", "नेपाल", "Kathmandu", "काठमांडू"), ("Japan", "जापान", "Tokyo", "टोक्यो"), ("France", "फ़्रांस", "Paris", "पेरिस"),
                                       ("Bhutan", "भूटान", "Thimphu", "थिम्पू"), ("Egypt", "मिस्र", "Cairo", "काहिरा"), ("Italy", "इटली", "Rome", "रोम"), ("Sri Lanka", "श्रीलंका", "Colombo", "कोलंबो")]),
    ("animal and its home", "पशु और उसका घर", [("Bird", "पक्षी", "Nest", "घोंसला"), ("Bee", "मधुमक्खी", "Hive", "छत्ता"), ("Lion", "शेर", "Den", "माँद"), ("Horse", "घोड़ा", "Stable", "अस्तबल"),
                                          ("Cow", "गाय", "Shed", "गौशाला"), ("Spider", "मकड़ी", "Web", "जाला"), ("Fox", "लोमड़ी", "Burrow", "बिल"), ("Dog", "कुत्ता", "Kennel", "कुत्ताघर")]),
    ("instrument and what it measures", "यंत्र और वह जो मापता है", [("Thermometer", "थर्मामीटर", "Temperature", "तापमान"), ("Barometer", "बैरोमीटर", "Pressure", "दाब"), ("Speedometer", "स्पीडोमीटर", "Speed", "चाल"),
                                                              ("Ammeter", "अमीटर", "Current", "धारा"), ("Clock", "घड़ी", "Time", "समय"), ("Scale", "पैमाना", "Length", "लंबाई"), ("Seismograph", "भूकंपमापी", "Earthquake", "भूकंप"), ("Lactometer", "लैक्टोमीटर", "Milk purity", "दूध की शुद्धता")]),
]

TRIPLES = [(("pens", "पेन"), ("books", "पुस्तकें"), ("bags", "बैग")), (("chairs", "कुर्सियाँ"), ("tables", "मेज़ें"), ("rooms", "कमरे")),
           (("birds", "पक्षी"), ("trees", "पेड़"), ("nests", "घोंसले")), (("cats", "बिल्लियाँ"), ("dogs", "कुत्ते"), ("animals", "पशु")),
           (("roads", "सड़कें"), ("cars", "कारें"), ("buses", "बसें")), (("flowers", "फूल"), ("fruits", "फल"), ("plants", "पौधे")),
           (("doctors", "चिकित्सक"), ("teachers", "शिक्षक"), ("men", "पुरुष")), (("stones", "पत्थर"), ("rivers", "नदियाँ"), ("hills", "पहाड़ियाँ")),
           (("pencils", "पेंसिलें"), ("erasers", "रबर"), ("boxes", "डिब्बे")), (("clouds", "बादल"), ("birds", "पक्षी"), ("kites", "पतंगें"))]

NAMES = ["P", "Q", "R", "S", "T", "U", "V", "W"]


def nth(n):
    """1st, 2nd, 3rd, 4th … 11th, 21st."""
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def add_templates(bank, rng, per_template):
    R, C = rng.randint, rng.choice
    templates = []

    def t(fn):
        templates.append(fn)
        return fn

    def numeric(q_en, q_hi, ans, exp_en, exp_hi, deltas=(1, -1, 2, -2, 3)):
        wrong = [str(ans + d) for d in deltas if ans + d != ans and ans + d > 0]
        return bank.add(rng, q_en, q_hi, str(ans), wrong, exp_en, exp_hi)

    # ---- Series ----------------------------------------------------------------
    @t
    def fibonacci_like():
        a, b = R(1, 6), R(2, 9)
        s = [a, b]
        for _ in range(4):
            s.append(s[-1] + s[-2])
        ans = s[-1] + s[-2]
        numeric(f"Find the next number: {', '.join(map(str, s))}, ?", f"अगली संख्या ज्ञात कीजिए: {', '.join(map(str, s))}, ?", ans,
                f"Each term is the sum of the previous two: {s[-2]} + {s[-1]} = {ans}.", f"हर पद पिछले दो पदों का योग है: {s[-2]} + {s[-1]} = {ans}।", (1, -1, 2, s[-1]))

    @t
    def halving():
        k = C([2, 3, 4])
        ans = R(2, 9)
        s = [ans * k ** i for i in range(5, 0, -1)]
        numeric(f"Find the next number: {', '.join(map(str, s))}, ?", f"अगली संख्या ज्ञात कीजिए: {', '.join(map(str, s))}, ?", ans,
                f"Divide by {k} each time: {s[-1]} ÷ {k} = {ans}.", f"हर बार {k} से भाग: {s[-1]} ÷ {k} = {ans}।", (1, -1, 2, k))

    @t
    def alternate_series():
        a, b, d1, d2 = R(2, 20), R(30, 60), R(2, 7), R(3, 9)
        s = [a, b, a + d1, b + d2, a + 2 * d1, b + 2 * d2]
        ans = a + 3 * d1
        numeric(f"Find the next number: {', '.join(map(str, s))}, ?", f"अगली संख्या ज्ञात कीजिए: {', '.join(map(str, s))}, ?", ans,
                f"Two series are mixed. Odd places add {d1}: {s[4]} + {d1} = {ans}.", f"दो श्रेणियाँ मिली हैं। विषम स्थानों पर {d1} जुड़ता है: {s[4]} + {d1} = {ans}।", (1, -1, d2, -d1))

    @t
    def missing_middle():
        a, d = R(3, 30), R(3, 12)
        s = [a + i * d for i in range(6)]
        k = R(1, 4)
        ans = s[k]
        shown = [("?" if i == k else str(v)) for i, v in enumerate(s)]
        numeric(f"Find the missing number: {', '.join(shown)}", f"लुप्त संख्या ज्ञात कीजिए: {', '.join(shown)}", ans,
                f"The common difference is {d}, so the missing number is {ans}.", f"सार्व अंतर {d} है, अतः लुप्त संख्या {ans} है।", (d, -d, 1, -1))

    @t
    def square_plus():
        k = R(1, 6)
        n0 = R(2, 8)
        sign = C([1, -1])
        s = [(n0 + i) ** 2 + sign * k for i in range(5)]
        ans = (n0 + 5) ** 2 + sign * k
        word = "plus" if sign > 0 else "minus"
        word_hi = "जोड़" if sign > 0 else "घटा"
        numeric(f"Find the next number: {', '.join(map(str, s))}, ?", f"अगली संख्या ज्ञात कीजिए: {', '.join(map(str, s))}, ?", ans,
                f"Terms are squares {word} {k}: {n0 + 5}² {'+' if sign > 0 else '−'} {k} = {ans}.", f"पद वर्ग {word_hi}कर {k}: {n0 + 5}² {'+' if sign > 0 else '−'} {k} = {ans}।", (2, -2, k, 10))

    @t
    def letter_growing():
        start = R(0, 5)
        gaps = [1, 2, 3, 4]
        idx = [start]
        for g in gaps:
            idx.append(idx[-1] + g)
        if idx[-1] + 5 > 25:
            return
        shown = [ABC[i] for i in idx]
        ans = ABC[idx[-1] + 5]
        wrong = [ABC[idx[-1] + d] for d in (4, 6, 3, 7)]
        bank.add(rng, f"Find the next letter: {', '.join(shown)}, ?", f"अगला अक्षर ज्ञात कीजिए: {', '.join(shown)}, ?", ans, wrong,
                 "The gaps grow by one each time: 1, 2, 3, 4, then 5.", "अंतर हर बार एक बढ़ता है: 1, 2, 3, 4, फिर 5।")

    # ---- Odd one out and analogy -----------------------------------------------------
    @t
    def odd_category():
        (c1, items1), (c2, items2) = rng.sample(CATEGORIES, 2)
        main = rng.sample(items1, 3)
        odd = C(items2)
        opts = main + [odd]
        rng.shuffle(opts)
        bank.add(rng, f"Find the odd one out: {', '.join(o[0] for o in opts)}", f"विषम चुनिए: {', '.join(o[1] for o in opts)}", odd, [m for m in main],
                 f"The other three are {c1[0].lower()}; {odd[0]} is not.", f"अन्य तीन {c1[1]} हैं; {odd[1]} नहीं है।")

    @t
    def analogy_relation():
        name_en, name_hi, rows = C(ANALOGY_GROUPS)
        (a1, a1h, b1, b1h), (a2, a2h, b2, b2h) = rng.sample(rows, 2)
        wrong = [(r[2], r[3]) for r in rows if r[2] not in (b1, b2)]
        bank.add(rng, f"{a1} : {b1} :: {a2} : ?", f"{a1h} : {b1h} :: {a2h} : ?", (b2, b2h), wrong,
                 f"Relation – {name_en}: {a2} goes with {b2}.", f"संबंध – {name_hi}: {a2h} का संबंध {b2h} से।")

    @t
    def analogy_number():
        op = C(["square", "cube", "double_plus", "triple_minus"])
        a, b = rng.sample(range(2, 10), 2)
        rules = {"square": lambda x: x * x, "cube": lambda x: x ** 3, "double_plus": lambda x: 2 * x + 1, "triple_minus": lambda x: 3 * x - 2}
        f = rules[op]
        # The example must fit one rule only, otherwise the answer is ambiguous.
        if sum(1 for g in rules.values() if g(a) == f(a)) > 1:
            return
        rule_en = {"square": "the square", "cube": "the cube", "double_plus": "twice the number plus 1", "triple_minus": "three times the number minus 2"}[op]
        rule_hi = {"square": "वर्ग", "cube": "घन", "double_plus": "संख्या का दोगुना जमा 1", "triple_minus": "संख्या का तिगुना घटा 2"}[op]
        numeric(f"{a} : {f(a)} :: {b} : ?", f"{a} : {f(a)} :: {b} : ?", f(b), f"The second number is {rule_en} of the first, so {b} → {f(b)}.", f"दूसरी संख्या पहली का {rule_hi} है, अतः {b} → {f(b)}।",
                (1, -1, b, 2))

    # ---- Direction, ranking, counting ----------------------------------------------------
    @t
    def walk_distance():
        a, b = R(2, 15), R(2, 15)
        first, second = (C([("North", "उत्तर"), ("South", "दक्षिण")]), C([("East", "पूर्व"), ("West", "पश्चिम")]))
        back = {"North": ("South", "दक्षिण"), "South": ("North", "उत्तर")}[first[0]]
        bank.add(rng, f"A man walks {a} km {first[0]}, then {b} km {second[0]}, then {a} km {back[0]}. How far is he from the starting point?",
                 f"एक व्यक्ति {a} किमी {first[1]}, फिर {b} किमी {second[1]}, फिर {a} किमी {back[1]} चलता है। वह प्रारंभिक बिंदु से कितनी दूर है?",
                 f"{b} km", [f"{b + d} km" for d in (1, -1, a, 2) if b + d > 0 and b + d != b], f"The {a} km walks cancel out, so he is {b} km {second[0]} of the start.",
                 f"{a} किमी की दोनों यात्राएँ कट जाती हैं, अतः वह प्रारंभ से {b} किमी {second[1]} में है।")

    @t
    def between_persons():
        n = R(25, 60)
        p, q = R(3, 15), R(20, 24)
        q = p + R(5, 15)
        numeric(f"In a row, A is {nth(p)} from the left and B is {nth(q)} from the left. How many persons are between them?",
                f"एक पंक्ति में A बाएँ से {p}वाँ और B बाएँ से {q}वाँ है। उनके बीच कितने व्यक्ति हैं?", q - p - 1, f"{q} − {p} − 1 = {q - p - 1}.", f"{q} − {p} − 1 = {q - p - 1}।")

    @t
    def swap_positions():
        n = R(30, 55)
        p, q = R(8, 14), R(8, 14)
        new_pos = n - q + 1
        if new_pos <= p:
            return
        numeric(f"In a row, Ram is {nth(p)} from the left and Shyam is {nth(q)} from the right. After they exchange places, Ram is {nth(new_pos)} from the left. How many persons are in the row?",
                f"एक पंक्ति में राम बाएँ से {p}वाँ और श्याम दाएँ से {q}वाँ है। स्थान बदलने पर राम बाएँ से {new_pos}वाँ हो जाता है। पंक्ति में कितने व्यक्ति हैं?", n,
                f"Ram takes Shyam's old place, which is {nth(q)} from the right = {nth(new_pos)} from the left. Total = {new_pos} + {q} − 1 = {n}.",
                f"राम श्याम के पुराने स्थान पर आता है, जो दाएँ से {q}वाँ = बाएँ से {new_pos}वाँ है। कुल = {new_pos} + {q} − 1 = {n}।", (1, -1, 2, 3))

    @t
    def alphabet_positions():
        words = ["MOTHER", "BRIGHT", "PLANET", "SILVER", "GARDEN", "WINTER", "CHAIR", "DREAM", "FOREST", "ORANGE", "BASKET", "CANDLE", "HUNTER", "MARKET"]
        w = C(words)
        cnt = sum(1 for i, ch in enumerate(w) if ABC.index(ch) == i)
        if cnt > 3:
            return
        numeric(f"How many letters in the word {w} are at the same position from the beginning as in the English alphabet?",
                f"शब्द {w} में कितने अक्षर शब्द के आरंभ से उसी स्थान पर हैं जिस स्थान पर वे अंग्रेज़ी वर्णमाला में हैं?", cnt,
                f"Checking each letter's place in {w}: {cnt} match.", f"{w} में प्रत्येक अक्षर का स्थान जाँचने पर {cnt} अक्षर मेल खाते हैं।", (1, 2, 3, -1))

    @t
    def sundays():
        first = R(0, 6)
        days = C([28, 29, 30, 31])
        names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        names_hi = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]
        cnt = sum(1 for d in range(days) if (first + d) % 7 == 6)
        numeric(f"A month of {days} days starts on a {names[first]}. How many Sundays does it have?", f"{days} दिन का एक महीना {names_hi[first]} से शुरू होता है। उसमें कितने रविवार हैं?", cnt,
                f"{days} days = 4 weeks + {days - 28} extra day(s); counting from {names[first]} gives {cnt} Sundays.", f"{days} दिन = 4 सप्ताह + {days - 28} अतिरिक्त दिन; {names_hi[first]} से गिनने पर {cnt} रविवार।", (1, -1, 2))

    # ---- Number puzzles ----------------------------------------------------------------------
    @t
    def age_sum():
        k = R(2, 5)
        son = R(5, 18)
        s_ = son * (k + 1)
        numeric(f"The sum of the ages of a father and his son is {s_} years. The father is {k} times as old as the son. What is the son's age?",
                f"पिता और पुत्र की आयु का योग {s_} वर्ष है। पिता की आयु पुत्र की आयु की {k} गुनी है। पुत्र की आयु क्या है?", son,
                f"Son + father = (1 + {k}) × son = {s_}, so son = {s_} ÷ {k + 1} = {son}.", f"पुत्र + पिता = (1 + {k}) × पुत्र = {s_}, अतः पुत्र = {s_} ÷ {k + 1} = {son}।", (1, -1, 2, k))

    @t
    def venn_count():
        n = R(40, 120)
        x, y = R(10, n // 2), R(10, n // 2)
        z = R(2, min(x, y) - 1)
        neither = n - (x + y - z)
        if neither < 0:
            return
        numeric(f"In a class of {n} students, {x} like tea, {y} like coffee and {z} like both. How many like neither?",
                f"{n} विद्यार्थियों की कक्षा में {x} चाय, {y} कॉफ़ी और {z} दोनों पसंद करते हैं। कितने विद्यार्थी दोनों में से कोई नहीं पसंद करते?", neither,
                f"Like at least one = {x} + {y} − {z} = {x + y - z}; neither = {n} − {x + y - z} = {neither}.",
                f"कम से कम एक पसंद करने वाले = {x} + {y} − {z} = {x + y - z}; कोई नहीं = {n} − {x + y - z} = {neither}।", (1, -1, 2, z))

    @t
    def heads_legs():
        hens, cows = R(5, 30), R(3, 25)
        heads, legs = hens + cows, 2 * hens + 4 * cows
        numeric(f"A farm has hens and cows. There are {heads} heads and {legs} legs in all. How many cows are there?",
                f"एक खेत में मुर्गियाँ और गायें हैं। कुल {heads} सिर और {legs} पैर हैं। गायें कितनी हैं?", cows,
                f"Cows = (legs − 2 × heads) ÷ 2 = ({legs} − {2 * heads}) ÷ 2 = {cows}.", f"गायें = (पैर − 2 × सिर) ÷ 2 = ({legs} − {2 * heads}) ÷ 2 = {cows}।", (1, -1, 2, 3))

    @t
    def cube_faces():
        n = R(3, 6)
        k = C([3, 2, 1, 0])
        counts = {3: 8, 2: 12 * (n - 2), 1: 6 * (n - 2) ** 2, 0: (n - 2) ** 3}
        face_en = {3: "exactly three painted faces", 2: "exactly two painted faces", 1: "exactly one painted face", 0: "no painted face"}[k]
        face_hi = {3: "तीन", 2: "दो", 1: "एक", 0: "कोई भी"}[k]
        numeric(f"A cube of side {n} cm is painted on all faces and cut into {n ** 3} small cubes of side 1 cm. How many small cubes have {face_en}?",
                f"{n} सेमी भुजा वाले एक घन के सभी फलकों पर रंग किया गया और उसे 1 सेमी भुजा के {n ** 3} छोटे घनों में काटा गया। कितने छोटे घनों के {face_hi} फलक रंगे हैं?" if k else
                f"{n} सेमी भुजा वाले एक घन के सभी फलकों पर रंग किया गया और उसे 1 सेमी भुजा के {n ** 3} छोटे घनों में काटा गया। कितने छोटे घनों का कोई भी फलक रंगा नहीं है?",
                counts[k], {3: "Corner cubes: 8.", 2: f"Edge cubes: 12 × ({n} − 2) = {counts[2]}.", 1: f"Face cubes: 6 × ({n} − 2)² = {counts[1]}.", 0: f"Inner cubes: ({n} − 2)³ = {counts[0]}."}[k],
                {3: "कोने के घन: 8।", 2: f"किनारे के घन: 12 × ({n} − 2) = {counts[2]}।", 1: f"फलक के घन: 6 × ({n} − 2)² = {counts[1]}।", 0: f"भीतरी घन: ({n} − 2)³ = {counts[0]}।"}[k],
                (1, -1, 2, 8, 4))

    @t
    def matrix_missing():
        rule = C(["sum", "product", "diff_sq"])
        rows = []
        for _ in range(3):
            a, b = R(2, 9), R(2, 9)
            rows.append((a, b, {"sum": a + b, "product": a * b, "diff_sq": a * a - b}[rule]))
        (a, b, c), (d, e, f), (g, h, ans) = rows
        rule_en = {"sum": "third = first + second", "product": "third = first × second", "diff_sq": "third = first² − second"}[rule]
        rule_hi = {"sum": "तीसरा = पहला + दूसरा", "product": "तीसरा = पहला × दूसरा", "diff_sq": "तीसरा = पहला² − दूसरा"}[rule]
        if ans <= 0:
            return
        numeric(f"Find the missing number: ({a}, {b}, {c}), ({d}, {e}, {f}), ({g}, {h}, ?)", f"लुप्त संख्या ज्ञात कीजिए: ({a}, {b}, {c}), ({d}, {e}, {f}), ({g}, {h}, ?)", ans,
                f"In each row, {rule_en}; so the answer is {ans}.", f"हर पंक्ति में {rule_hi}; अतः उत्तर {ans}।", (1, -1, 2, 3))

    # ---- Mathematical operators ---------------------------------------------------------------------
    @t
    def swapped_symbols():
        sym = {"+": "plus", "−": "minus", "×": "times", "÷": "divide"}
        a, b = rng.sample(list(sym), 2)
        mapping = {s_: s_ for s_ in sym}
        mapping[a], mapping[b] = b, a
        real = {"+": "+", "−": "-", "×": "*", "÷": "/"}
        for _ in range(60):
            nums = [R(2, 20) for _ in range(4)]
            ops = [C(list(sym)) for _ in range(3)]
            if a not in ops and b not in ops:
                continue
            shown = f"{nums[0]} {ops[0]} {nums[1]} {ops[1]} {nums[2]} {ops[2]} {nums[3]}"
            expr = (f"F({nums[0]}) {real[mapping[ops[0]]]} F({nums[1]}) {real[mapping[ops[1]]]} "
                    f"F({nums[2]}) {real[mapping[ops[2]]]} F({nums[3]})")
            try:
                v = eval(expr, {"F": Fraction})  # noqa: S307 - built only from small integers and + - * /
            except ZeroDivisionError:
                continue
            if v.denominator == 1 and 0 < v < 300:
                break
        else:
            return
        ans = int(v)
        change_en = f"'{a}' means '{b}' and '{b}' means '{a}'"
        change_hi = f"'{a}' का अर्थ '{b}' और '{b}' का अर्थ '{a}'"
        numeric(f"If {change_en}, what is the value of {shown}?", f"यदि {change_hi} हो, तो {shown} का मान क्या होगा?", ans,
                f"Replace the signs as told and solve by BODMAS: the value is {ans}.", f"चिह्न बदलकर BODMAS से हल करने पर मान {ans} आता है।", (1, -1, 2, 3, 5))

    @t
    def custom_operator():
        forms = [("a ★ b = 2a + b", lambda a, b: 2 * a + b), ("a ★ b = a² − b", lambda a, b: a * a - b), ("a ★ b = a × b + a", lambda a, b: a * b + a),
                 ("a ★ b = 3a − 2b", lambda a, b: 3 * a - 2 * b), ("a ★ b = (a + b)²", lambda a, b: (a + b) ** 2), ("a ★ b = a × b − b", lambda a, b: a * b - b),
                 ("a ★ b = a² + b²", lambda a, b: a * a + b * b), ("a ★ b = 2ab + 1", lambda a, b: 2 * a * b + 1)]
        text, f = C(forms)
        a, b = R(2, 9), R(2, 9)
        ans = f(a, b)
        numeric(f"If {text}, find the value of {a} ★ {b}.", f"यदि {text} हो, तो {a} ★ {b} का मान ज्ञात कीजिए।", ans,
                f"Put a = {a} and b = {b} in the rule: the value is {ans}.", f"नियम में a = {a} और b = {b} रखने पर मान {ans} आता है।", (1, -1, 2, a, b))

    # ---- Seating arrangement (answers proved by checking all 120 orders) -------------------------------------
    @t
    def seating():
        people = rng.sample(NAMES, 5)
        truth = people[:]
        rng.shuffle(truth)
        pos = {p: i for i, p in enumerate(truth)}
        pool = []
        for a, b in itertools.permutations(people, 2):
            if pos[a] < pos[b]:
                pool.append(("left_of", a, b))
            if pos[b] - pos[a] == 1:
                pool.append(("imm_left", a, b))
        for a in people:
            if pos[a] == 0:
                pool.append(("left_end", a, None))
            if pos[a] == 4:
                pool.append(("right_end", a, None))
            if pos[a] == 2:
                pool.append(("middle", a, None))

        def holds(order, clue):
            kind, a, b = clue
            i = {p: k for k, p in enumerate(order)}
            return {"left_of": lambda: i[a] < i[b], "imm_left": lambda: i[b] - i[a] == 1, "left_end": lambda: i[a] == 0,
                    "right_end": lambda: i[a] == 4, "middle": lambda: i[a] == 2}[kind]()

        rng.shuffle(pool)
        chosen, consistent = [], list(itertools.permutations(people))
        query = None
        for clue in pool:
            nxt = [o for o in consistent if holds(o, clue)]
            if len(nxt) == len(consistent):
                continue
            chosen.append(clue)
            consistent = nxt
            ok = [q for q in (0, 2, 4) if len({o[q] for o in consistent}) == 1]
            # Ask about a place that the clues do not give away directly.
            hidden = [q for q in ok if not any(c[0] in ("left_end", "right_end", "middle") and truth[q] == c[1] for c in chosen)]
            if hidden and len(chosen) >= 3:
                query = C(hidden)
                break
            if len(chosen) >= 6:
                return
        if query is None:
            return
        txt_en = {"left_of": "{a} sits somewhere to the left of {b}.", "imm_left": "{a} sits immediately to the left of {b}.", "left_end": "{a} sits at the left end.",
                  "right_end": "{a} sits at the right end.", "middle": "{a} sits in the middle."}
        txt_hi = {"left_of": "{a}, {b} के बाईं ओर कहीं बैठा है।", "imm_left": "{a}, {b} के ठीक बाईं ओर बैठा है।", "left_end": "{a} सबसे बाएँ सिरे पर बैठा है।",
                  "right_end": "{a} सबसे दाएँ सिरे पर बैठा है।", "middle": "{a} बीच में बैठा है।"}
        clues_en = " ".join(txt_en[k].format(a=a, b=b) for k, a, b in chosen)
        clues_hi = " ".join(txt_hi[k].format(a=a, b=b) for k, a, b in chosen)
        where_en = {0: "at the left end", 2: "in the middle", 4: "at the right end"}[query]
        where_hi = {0: "सबसे बाएँ सिरे पर", 2: "बीच में", 4: "सबसे दाएँ सिरे पर"}[query]
        ans = truth[query]
        wrong = [p for p in people if p != ans]
        bank.add(rng, f"Five friends {', '.join(sorted(people))} sit in a row facing the same way. {clues_en} Who sits {where_en}?",
                 f"पाँच मित्र {', '.join(sorted(people))} एक पंक्ति में एक ही दिशा में मुख करके बैठे हैं। {clues_hi} {where_hi} कौन बैठा है?", ans, wrong,
                 f"Using all the clues, the only possible order is {' – '.join(truth)} (left to right).", f"सभी संकेतों से एकमात्र संभव क्रम (बाएँ से दाएँ) {' – '.join(truth)} है।")

    # ---- Syllogism (proved by checking every possible Venn picture) ---------------------------------------------
    @t
    def syllogism():
        (a, ah), (b, bh), (c, ch) = C(TRIPLES)
        names = [(a, ah), (b, bh), (c, ch)]
        # A region is a bit mask saying which of the three sets it lies in (0 = outside all).

        def member(region, s):
            return bool(region & (1 << s))

        def stmt_holds(models, kind, x, y):
            occ = models
            if kind == "all":
                return all(not member(r, x) or member(r, y) for r in occ)
            if kind == "some":
                return any(member(r, x) and member(r, y) for r in occ)
            return all(not (member(r, x) and member(r, y)) for r in occ)

        def text(kind, x, y):
            if kind == "all":
                return f"All {names[x][0]} are {names[y][0]}.", f"सभी {names[x][1]}, {names[y][1]} हैं।"
            if kind == "some":
                return f"Some {names[x][0]} are {names[y][0]}.", f"कुछ {names[x][1]}, {names[y][1]} हैं।"
            return f"No {names[x][0]} are {names[y][0]}.", f"कोई {names[x][1]}, {names[y][1]} नहीं है।"

        for _ in range(40):
            s_pairs = rng.sample([(0, 1), (1, 2), (0, 2), (1, 0), (2, 1), (2, 0)], 2)
            kinds = [C(["all", "some", "no"]) for _ in range(2)]
            stmts = [(kinds[i], *s_pairs[i]) for i in range(2)]
            # Models: any combination of occupied regions in which each of the three sets has a member.
            models = []
            for mask in range(1, 256):
                occ = [r for r in range(8) if mask & (1 << r)]
                if all(any(member(r, s) for r in occ) for s in range(3)) and all(stmt_holds(occ, *st) for st in stmts):
                    models.append(occ)
            if not models:
                continue
            conclusions = []
            for _ in range(2):
                x, y = rng.sample(range(3), 2)
                conclusions.append((C(["all", "some", "no"]), x, y))
            if conclusions[0] == conclusions[1]:
                continue
            follows = [all(stmt_holds(occ, *cc) for occ in models) for cc in conclusions]
            s1, s2 = text(*stmts[0]), text(*stmts[1])
            c1, c2 = text(*conclusions[0]), text(*conclusions[1])
            opts = [("Only conclusion I follows", "केवल निष्कर्ष I अनुसरण करता है"), ("Only conclusion II follows", "केवल निष्कर्ष II अनुसरण करता है"),
                    ("Both conclusions I and II follow", "निष्कर्ष I और II दोनों अनुसरण करते हैं"), ("Neither conclusion I nor II follows", "न तो निष्कर्ष I और न II अनुसरण करता है")]
            idx = 2 if all(follows) else 0 if follows[0] else 1 if follows[1] else 3
            bank.add(rng, f"Statements: I. {s1[0]} II. {s2[0]}\nConclusions: I. {c1[0]} II. {c2[0]}", f"कथन: I. {s1[1]} II. {s2[1]}\nनिष्कर्ष: I. {c1[1]} II. {c2[1]}",
                     opts[idx], [o for i, o in enumerate(opts) if i != idx],
                     f"Checked with every possible Venn diagram: conclusion I {'follows' if follows[0] else 'does not follow'}; conclusion II {'follows' if follows[1] else 'does not follow'}.",
                     f"सभी संभव वेन आरेखों से जाँचने पर: निष्कर्ष I {'अनुसरण करता है' if follows[0] else 'अनुसरण नहीं करता'}; निष्कर्ष II {'अनुसरण करता है' if follows[1] else 'अनुसरण नहीं करता'}।")
            return

    for fn in templates:
        made, tries = 0, 0
        bank.area = REASONING_AREA.get(fn.__name__)
        while made < per_template and tries < per_template * 12:
            tries += 1
            before = len(bank.items)
            fn()
            made += len(bank.items) - before
