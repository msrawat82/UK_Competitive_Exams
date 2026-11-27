"""Reasoning questions from templates; every answer is computed."""
import datetime
import string

from .areas import REASONING_AREA
from .common import Bank, new_rng

PER_TEMPLATE = 22
ABC = string.ascii_uppercase
WORDS = ["CAT", "DOG", "PEN", "BOOK", "LAMP", "TREE", "RIVER", "HILL", "SCHOOL", "MANGO", "TIGER", "WATER",
         "PAPER", "TRAIN", "HOUSE", "GREEN", "LIGHT", "CLOUD", "STONE", "BRAVE", "FIELD", "SNOW", "ROAD", "BIRD"]
DAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAYS_HI = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]
DIRS_EN = ["North", "East", "South", "West"]
DIRS_HI = ["उत्तर", "पूर्व", "दक्षिण", "पश्चिम"]


def nth(n):
    """1st, 2nd, 3rd, 4th … 11th, 21st."""
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"""


def shift(word, k):
    return "".join(ABC[(ABC.index(c) + k) % 26] for c in word)


def opposite(word):
    return "".join(ABC[25 - ABC.index(c)] for c in word)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def build():
    rng = new_rng("reasoning")
    bank = Bank("reasoning", "grea")
    R, C = rng.randint, rng.choice
    templates = []

    def t(fn):
        templates.append(fn)
        return fn

    def series(terms, ans, rule_en, rule_hi, wrong):
        s = ", ".join(map(str, terms))
        bank.add(rng, f"Find the next number: {s}, ?", f"अगली संख्या ज्ञात कीजिए: {s}, ?", str(ans),
                 [str(w) for w in wrong], rule_en, rule_hi)

    @t
    def ap():
        a, d = R(2, 40), R(3, 15)
        terms = [a + i * d for i in range(5)]
        ans = a + 5 * d
        series(terms, ans, f"Add {d} each time: {terms[-1]} + {d} = {ans}.", f"हर बार {d} जोड़ें: {terms[-1]} + {d} = {ans}।",
               [ans + 1, ans - 1, ans + d, ans - d + 2, ans + 2])

    @t
    def gp():
        a, r = R(1, 6), C([2, 3])
        terms = [a * r ** i for i in range(5)]
        ans = a * r ** 5
        series(terms, ans, f"Multiply by {r}: {terms[-1]} × {r} = {ans}.", f"{r} से गुणा: {terms[-1]} × {r} = {ans}।",
               [ans + r, ans - r, terms[-1] + r, ans * 2, ans // 2 + 1])

    @t
    def squares():
        s = R(1, 12)
        terms = [(s + i) ** 2 for i in range(5)]
        ans = (s + 5) ** 2
        series(terms, ans, f"Squares of {s} to {s + 4}; next is {s + 5}² = {ans}.", f"{s} से {s + 4} के वर्ग; अगला {s + 5}² = {ans}।",
               [ans + 1, ans - 1, ans + 2 * s, (s + 6) ** 2, ans - 3])

    @t
    def cubes():
        s = R(1, 6)
        terms = [(s + i) ** 3 for i in range(4)]
        ans = (s + 4) ** 3
        series(terms, ans, f"Cubes; next is {s + 4}³ = {ans}.", f"घन संख्याएँ; अगला {s + 4}³ = {ans}।",
               [ans + 1, ans - 1, (s + 4) ** 2, ans + 10, ans - 8])

    @t
    def growing_diff():
        a, d, k = R(1, 20), R(1, 5), R(1, 4)
        terms, x, step = [a], a, d
        for _ in range(4):
            x += step
            terms.append(x)
            step += k
        ans = x + step
        series(terms, ans, f"Differences grow by {k}: next difference {step}, so {x} + {step} = {ans}.",
               f"अंतर {k}-{k} बढ़ते हैं: अगला अंतर {step}, अतः {x} + {step} = {ans}।", [ans + 1, ans - k, ans + k, ans - 1, ans + 2])

    @t
    def mul_add():
        x, m, c = R(1, 6), C([2, 3]), C([1, 2, -1])
        terms = [x]
        for _ in range(3):
            terms.append(terms[-1] * m + c)
        ans = terms[-1] * m + c
        sign = f"+ {c}" if c > 0 else f"− {-c}"
        series(terms, ans, f"Each term × {m} {sign}: {terms[-1]} × {m} {sign} = {ans}.", f"प्रत्येक पद × {m} {sign}: {terms[-1]} × {m} {sign} = {ans}।",
               [ans + 1, ans - 2, ans + m, terms[-1] * m, ans + 3])

    @t
    def primes():
        ps = [p for p in range(2, 120) if is_prime(p)]
        i = R(0, len(ps) - 7)
        terms, ans = ps[i:i + 5], ps[i + 5]
        series(terms, ans, f"Prime numbers; the next prime after {terms[-1]} is {ans}.", f"अभाज्य संख्याएँ; {terms[-1]} के बाद अगली अभाज्य {ans}।",
               [ans + 1, ans - 1, ans + 2, ans + 3, ans - 2])

    @t
    def letters():
        k = R(1, 5)
        start = R(0, 26 - 5 * k - 1)
        terms = [ABC[start + i * k] for i in range(4)]
        ans = ABC[start + 4 * k]
        wrong = [ABC[(start + 4 * k + d) % 26] for d in (1, -1, 2, k + 1)]
        bank.add(rng, f"Find the next letter: {', '.join(terms)}, ?", f"अगला अक्षर ज्ञात कीजिए: {', '.join(terms)}, ?", ans, wrong,
                 f"Each letter moves {k} place(s) forward: {terms[-1]} → {ans}.", f"हर अक्षर {k} स्थान आगे: {terms[-1]} → {ans}।")

    @t
    def code_shift():
        w1, w2 = rng.sample(WORDS, 2)
        k = C([1, 2, 3, -1, -2])
        ans = shift(w2, k)
        wrong = [shift(w2, k + 1), shift(w2, k - 1), shift(w2, -k), w2[::-1], shift(w2[::-1], k)]
        move_en = f"{abs(k)} place(s) {'forward' if k > 0 else 'back'}"
        move_hi = f"{abs(k)} स्थान {'आगे' if k > 0 else 'पीछे'}"
        bank.add(rng, f"If {w1} is coded as {shift(w1, k)}, how is {w2} coded?", f"यदि {w1} को {shift(w1, k)} लिखा जाता है, तो {w2} को कैसे लिखेंगे?",
                 ans, wrong, f"Each letter moves {move_en}: {w2} → {ans}.", f"हर अक्षर {move_hi}: {w2} → {ans}।")

    @t
    def code_reverse():
        w1, w2 = rng.sample(WORDS, 2)
        ans = w2[::-1]
        wrong = [shift(w2, 1), shift(ans, 1), w2[1:] + w2[0], ans[1:] + ans[0]]
        bank.add(rng, f"If {w1} is written as {w1[::-1]}, how is {w2} written?", f"यदि {w1} को {w1[::-1]} लिखा जाता है, तो {w2} को कैसे लिखेंगे?",
                 ans, wrong, "The word is written in reverse order.", "शब्द को उल्टे क्रम में लिखा गया है।")

    @t
    def code_opposite():
        w1, w2 = rng.sample(WORDS, 2)
        ans = opposite(w2)
        wrong = [shift(ans, 1), shift(ans, -1), opposite(w2[::-1]), shift(w2, 1)]
        bank.add(rng, f"If {w1} is coded as {opposite(w1)}, how is {w2} coded?", f"यदि {w1} को {opposite(w1)} लिखा जाता है, तो {w2} को कैसे लिखेंगे?",
                 ans, wrong, "Each letter is replaced by its opposite (A↔Z, B↔Y …); positions add to 27.",
                 "प्रत्येक अक्षर का विपरीत अक्षर (A↔Z, B↔Y …); स्थानों का योग 27।")

    @t
    def word_value():
        w1, w2 = rng.sample(WORDS, 2)
        v1 = sum(ABC.index(c) + 1 for c in w1)
        v2 = sum(ABC.index(c) + 1 for c in w2)
        parts = " + ".join(str(ABC.index(c) + 1) for c in w2)
        bank.add(rng, f"If {w1} = {v1} (A = 1, B = 2 …), then {w2} = ?", f"यदि {w1} = {v1} (A = 1, B = 2 …), तो {w2} = ?", str(v2),
                 [str(v2 + d) for d in (1, -1, 2, -2, 3)], f"{parts} = {v2}.", f"{parts} = {v2}।")

    @t
    def odd_prime():
        ps = rng.sample([p for p in range(11, 100) if is_prime(p)], 3)
        odd = C([n for n in range(15, 100, 2) if not is_prime(n) and n % 5])
        bank.add(rng, f"Find the odd one out: {', '.join(map(str, sorted(ps + [odd])))}",
                 f"विषम संख्या चुनिए: {', '.join(map(str, sorted(ps + [odd])))}", str(odd), [str(p) for p in ps],
                 f"{odd} is not a prime number; the others are prime.", f"{odd} अभाज्य नहीं है; बाकी अभाज्य हैं।")

    @t
    def odd_square():
        sq = [n * n for n in rng.sample(range(6, 25), 3)]
        odd = C([n for n in range(40, 600) if int(n ** 0.5) ** 2 != n and n % 10])
        nums = sorted(sq + [odd])
        bank.add(rng, f"Find the odd one out: {', '.join(map(str, nums))}", f"विषम संख्या चुनिए: {', '.join(map(str, nums))}", str(odd),
                 [str(s) for s in sq], f"{odd} is not a perfect square.", f"{odd} पूर्ण वर्ग नहीं है।")

    @t
    def odd_multiple():
        k = C([6, 7, 8, 9, 11, 12, 13])
        mult = [k * m for m in rng.sample(range(3, 15), 3)]
        odd = C([n for n in range(20, 170) if n % k and n not in mult])
        nums = sorted(mult + [odd])
        bank.add(rng, f"Find the odd one out: {', '.join(map(str, nums))}", f"विषम संख्या चुनिए: {', '.join(map(str, nums))}", str(odd),
                 [str(m) for m in mult], f"All others are multiples of {k}; {odd} is not.", f"बाकी सभी {k} के गुणज हैं; {odd} नहीं।")

    @t
    def analogy_num():
        a, b = rng.sample(range(2, 15), 2)
        if C([True, False]):
            ans, rel_en, rel_hi = b * b, "square", "वर्ग"
            pa = a * a
        else:
            a, b = a % 9 + 2, b % 9 + 2
            if a == b:
                b = a + 1
            ans, rel_en, rel_hi = b ** 3, "cube", "घन"
            pa = a ** 3
        bank.add(rng, f"{a} : {pa} :: {b} : ?", f"{a} : {pa} :: {b} : ?", str(ans), [str(ans + d) for d in (1, -1, b, -b, 2)],
                 f"The second number is the {rel_en} of the first: {b} → {ans}.", f"दूसरी संख्या पहली का {rel_hi} है: {b} → {ans}।")

    @t
    def pythagoras():
        x, y, z = C([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)])
        if C([True, False]):
            x, y = y, x
        bank.add(rng, f"A man walks {x} km east and then {y} km north. How far is he from the start?",
                 f"एक व्यक्ति {x} किमी पूर्व और फिर {y} किमी उत्तर चलता है। वह आरंभ से कितनी दूर है?", (f"{z} km", f"{z} किमी"),
                 [(f"{v} km", f"{v} किमी") for v in (x + y, z + 1, z - 1, abs(x - y), z + 2)],
                 f"Distance² = {x}² + {y}² = {z * z} → {z} km.", f"दूरी² = {x}² + {y}² = {z * z} → {z} किमी।")

    @t
    def facing():
        start = R(0, 3)
        moves = [C([("right", "दाएँ", 1), ("left", "बाएँ", -1), ("about", "पीछे", 2)]) for _ in range(R(2, 3))]
        d = start
        for _, _, s in moves:
            d = (d + s) % 4
        steps_en = ", then ".join("turns back" if m[0] == "about" else f"turns {m[0]}" for m in moves)
        steps_hi = ", फिर ".join("पीछे मुड़ता है" if m[0] == "about" else f"{m[1]} मुड़ता है" for m in moves)
        bank.add(rng, f"A man facing {DIRS_EN[start]} {steps_en}. Which direction is he facing now?",
                 f"{DIRS_HI[start]} की ओर मुख किए व्यक्ति {steps_hi}। अब उसका मुख किस दिशा में है?", (DIRS_EN[d], DIRS_HI[d]),
                 [(DIRS_EN[i], DIRS_HI[i]) for i in range(4) if i != d],
                 f"Right = 90° clockwise, left = 90° anticlockwise, back = 180°: final direction {DIRS_EN[d]}.",
                 f"दाएँ = 90° दक्षिणावर्त, बाएँ = 90° वामावर्त, पीछे = 180°: अंतिम दिशा {DIRS_HI[d]}।")

    @t
    def rank_other_end():
        n = R(20, 60)
        p = R(3, n - 3)
        ans = n - p + 1
        bank.add(rng, f"In a row of {n} students, Ravi is {nth(p)} from the left. What is his position from the right?",
                 f"{n} विद्यार्थियों की पंक्ति में रवि बाएँ से {p}वाँ है। दाएँ से उसका स्थान क्या है?", str(ans),
                 [str(ans + d) for d in (1, -1, 2, -2)], f"{n} − {p} + 1 = {ans}.", f"{n} − {p} + 1 = {ans}।")

    @t
    def rank_total():
        a, b = R(5, 30), R(5, 30)
        ans = a + b - 1
        bank.add(rng, f"Seema is {nth(a)} from the top and {nth(b)} from the bottom in her class. How many students are there?",
                 f"कक्षा में सीमा ऊपर से {a}वीं और नीचे से {b}वीं है। कक्षा में कितने विद्यार्थी हैं?", str(ans),
                 [str(ans + d) for d in (1, 2, -1, 3)], f"{a} + {b} − 1 = {ans}.", f"{a} + {b} − 1 = {ans}।")

    @t
    def clock():
        h, m = R(1, 12), C([0, 10, 15, 20, 30, 40, 45, 50])
        ang = abs(30 * h - 5.5 * m)
        ang = 360 - ang if ang > 180 else ang
        show = lambda v: f"{v:g}°"
        bank.add(rng, f"What is the angle between the hands of a clock at {h}:{m:02d}?", f"{h}:{m:02d} बजे घड़ी की सुइयों के बीच कितना कोण होता है?",
                 show(ang), [show(v) for v in (ang + 5, ang + 10, abs(ang - 10), ang + 15, 180 - ang if ang != 90 else 45) if v != ang],
                 f"|30 × {h} − 5.5 × {m}| = {ang:g}° (smaller angle).", f"|30 × {h} − 5.5 × {m}| = {ang:g}° (छोटा कोण)।")

    @t
    def day_after():
        d, n = R(0, 6), R(8, 100)
        ans = (d + n) % 7
        bank.add(rng, f"If today is {DAYS_EN[d]}, what day will it be after {n} days?", f"यदि आज {DAYS_HI[d]} है, तो {n} दिन बाद कौन-सा दिन होगा?",
                 (DAYS_EN[ans], DAYS_HI[ans]), [(DAYS_EN[i], DAYS_HI[i]) for i in range(7) if i != ans],
                 f"{n} ÷ 7 leaves {n % 7}; move {n % 7} day(s) ahead → {DAYS_EN[ans]}.", f"{n} ÷ 7 का शेष {n % 7}; {n % 7} दिन आगे → {DAYS_HI[ans]}।")

    @t
    def new_year():
        y = R(2001, 2035)
        d0 = datetime.date(y, 1, 1).weekday()
        d1 = datetime.date(y + 1, 1, 1).weekday()
        leap = (y % 4 == 0 and y % 100) or y % 400 == 0
        bank.add(rng, f"1 January {y} was a {DAYS_EN[d0]}. What day was 1 January {y + 1}?",
                 f"1 जनवरी {y} को {DAYS_HI[d0]} था। 1 जनवरी {y + 1} को कौन-सा दिन था?", (DAYS_EN[d1], DAYS_HI[d1]),
                 [(DAYS_EN[i], DAYS_HI[i]) for i in range(7) if i != d1],
                 f"{y} {'is a leap year (2 odd days)' if leap else 'is not a leap year (1 odd day)'} → {DAYS_EN[d1]}.",
                 f"{y} {'लीप वर्ष है (2 विषम दिन)' if leap else 'लीप वर्ष नहीं है (1 विषम दिन)'} → {DAYS_HI[d1]}।")

    @t
    def leap():
        leap_years = [y for y in range(1600, 2400, 4) if (y % 100 or y % 400 == 0)]
        non = [y for y in range(1600, 2400) if not ((y % 4 == 0 and y % 100) or y % 400 == 0)]
        ans = C(leap_years)
        wrong = rng.sample([y for y in non if y % 2 == 0], 3) + [C([1700, 1800, 1900, 2100, 2200, 2300])]
        bank.add(rng, "Which of these is a leap year?", "इनमें से कौन-सा लीप वर्ष है?", str(ans), [str(w) for w in wrong],
                 "Divisible by 4; century years only if divisible by 400.", "4 से विभाज्य; शताब्दी वर्ष केवल 400 से विभाज्य होने पर।")

    @t
    def kth_letter():
        m = R(3, 18)
        k = R(2, 26 - m)
        ans = ABC[m + k - 1]
        bank.add(rng, f"Which letter is {nth(k)} to the right of the {nth(m)} letter from the left in the English alphabet?",
                 f"अंग्रेज़ी वर्णमाला में बाएँ से {m}वें अक्षर के दाएँ {k}वाँ अक्षर कौन-सा है?", ans,
                 [ABC[(m + k - 1 + d) % 26] for d in (1, -1, 2, -2)],
                 f"{m} + {k} = {m + k}th letter = {ans}.", f"{m} + {k} = {m + k}वाँ अक्षर = {ans}।")

    @t
    def mirror():
        h, m = R(1, 10), C([5, 10, 15, 20, 25, 35, 40, 45, 50])
        total = (11 * 60 + 60) - (h * 60 + m)
        mh, mm = divmod(total, 60)
        ans = f"{mh}:{mm:02d}"
        wrong = [f"{(mh + d) % 12 or 12}:{mm:02d}" for d in (1, -1)] + [f"{mh}:{(60 - mm) % 60:02d}", f"{12 - h}:{m:02d}"]
        bank.add(rng, f"A clock shows {h}:{m:02d}. What time does its mirror image show?", f"घड़ी में {h}:{m:02d} बजे हैं। दर्पण प्रतिबिंब कितना समय दिखाएगा?",
                 ans, wrong, f"11:60 − {h}:{m:02d} = {ans}.", f"11:60 − {h}:{m:02d} = {ans}।")

    @t
    def dictionary():
        groups = [["Manage", "Mandate", "Mango", "Manner"], ["Place", "Plain", "Plane", "Plant"], ["Stone", "Store", "Storm", "Story"],
                  ["Bright", "Bring", "Brief", "Bridge"], ["Cattle", "Catch", "Cater", "Castle"], ["Grand", "Grant", "Grape", "Graph"],
                  ["Light", "Lime", "Limit", "Linen"], ["Water", "Watch", "Waste", "Wave"]]
        g = C(groups)
        order = sorted(g)
        pos = R(0, 3)
        ords_en = ["first", "second", "third", "last"]
        ords_hi = ["पहला", "दूसरा", "तीसरा", "अंतिम"]
        shown = g[:]
        rng.shuffle(shown)
        bank.add(rng, f"In dictionary order, which word comes {ords_en[pos]}: {', '.join(shown)}?",
                 f"शब्दकोश क्रम में {ords_hi[pos]} शब्द कौन-सा होगा: {', '.join(shown)}?", order[pos], [w for w in g if w != order[pos]],
                 f"Order: {', '.join(order)}.", f"क्रम: {', '.join(order)}।")

    for fn in templates:
        made, tries = 0, 0
        bank.area = REASONING_AREA.get(fn.__name__)
        while made < PER_TEMPLATE and tries < PER_TEMPLATE * 10:
            tries += 1
            before = len(bank.items)
            fn()
            made += len(bank.items) - before

    # Blood relations (fixed, worked out by hand).
    rel = [
        ("Pointing to a man, Rita says, 'He is the son of my mother's only son.' How is the man related to Rita?",
         "एक व्यक्ति की ओर इशारा कर रीता कहती है, 'वह मेरी माँ के इकलौते पुत्र का पुत्र है।' वह रीता का क्या है?", ("Nephew", "भतीजा"),
         [("Brother", "भाई"), ("Son", "पुत्र"), ("Cousin", "चचेरा भाई"), ("Uncle", "चाचा")], "Mother's only son is Rita's brother; his son is her nephew.", "माँ का इकलौता पुत्र रीता का भाई; उसका पुत्र भतीजा।"),
        ("A is B's brother. C is A's father. D is C's mother. How is D related to B?", "A, B का भाई है। C, A का पिता है। D, C की माँ है। D, B की क्या है?",
         ("Grandmother", "दादी"), [("Mother", "माँ"), ("Aunt", "चाची"), ("Sister", "बहन"), ("Daughter", "पुत्री")], "D is the mother of B's father – grandmother.", "D, B के पिता की माँ – दादी।"),
        ("Mohan's father is the only son of Ram's father. How is Ram related to Mohan?", "मोहन के पिता, राम के पिता के इकलौते पुत्र हैं। राम, मोहन का क्या है?",
         ("Father", "पिता"), [("Brother", "भाई"), ("Uncle", "चाचा"), ("Grandfather", "दादा"), ("Son", "पुत्र")], "Ram's father's only son is Ram himself, so Ram is Mohan's father.", "राम के पिता का इकलौता पुत्र स्वयं राम, अतः राम मोहन के पिता।"),
        ("P is the sister of Q. Q is the son of R. How is R related to P?", "P, Q की बहन है। Q, R का पुत्र है। R, P का क्या है?",
         ("Father or mother", "पिता या माता"), [("Brother", "भाई"), ("Uncle", "चाचा"), ("Grandfather", "दादा"), ("Sister", "बहन")], "P and Q are siblings, so R is their parent; R's gender is not given.", "P एवं Q भाई-बहन हैं, अतः R उनके माता-पिता; R का लिंग नहीं दिया।"),
        ("Introducing a woman, Amit says, 'Her mother is the only daughter of my mother.' How is Amit related to the woman?", "एक महिला का परिचय देते हुए अमित कहता है, 'इसकी माँ मेरी माँ की इकलौती पुत्री है।' अमित उस महिला का क्या है?",
         ("Maternal uncle", "मामा"), [("Brother", "भाई"), ("Father", "पिता"), ("Cousin", "चचेरा भाई"), ("Grandfather", "नाना")], "The woman's mother is Amit's sister, so Amit is her maternal uncle.", "महिला की माँ, अमित की बहन है; अतः अमित उसका मामा है।"),
        ("X is the husband of Y. Z is X's sister. How is Z related to Y?", "X, Y का पति है। Z, X की बहन है। Z, Y की क्या है?",
         ("Sister-in-law", "ननद"), [("Sister", "बहन"), ("Mother-in-law", "सास"), ("Daughter", "पुत्री"), ("Aunt", "चाची")], "The husband's sister is the sister-in-law (nanad).", "पति की बहन = ननद।"),
        ("A's mother is B's daughter. How is B related to A?", "A की माँ, B की पुत्री है। B, A का/की क्या है?",
         ("Grandparent (mother's side)", "नाना या नानी"), [("Parent", "माता-पिता"), ("Uncle", "मामा"), ("Sibling", "भाई-बहन"), ("Cousin", "चचेरा भाई")], "B is the parent of A's mother.", "B, A की माँ के माता/पिता हैं।"),
        ("Rahul's sister's father's only son is Rahul's …?", "राहुल की बहन के पिता का इकलौता पुत्र राहुल का क्या है?",
         ("Rahul himself", "राहुल स्वयं"), [("Brother", "भाई"), ("Cousin", "चचेरा भाई"), ("Father", "पिता"), ("Uncle", "चाचा")], "The only son of Rahul's father is Rahul.", "राहुल के पिता का इकलौता पुत्र स्वयं राहुल है।"),
    ]
    bank.area = "r_blood"
    for q_en, q_hi, ans, wrong, e_en, e_hi in rel:
        bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi)

    from .reasoning_more import add_templates  # noqa: PLC0415
    bank.area = None
    add_templates(bank, rng, PER_TEMPLATE)
    return bank
