"""Arithmetic questions from templates; every answer is computed."""
from .areas import MATHS_AREA
from .common import Bank, fmt, near, new_rng

PER_TEMPLATE = 16


def _num_q(bank, rng, q_en, q_hi, ans, exp_en, exp_hi, unit_en="", unit_hi="", step=None, prefix=""):
    def show(v, unit):
        return f"{prefix}{fmt(v)}{unit}"
    wrong = [(show(v, unit_en), show(v, unit_hi)) for v in near(ans, rng, step)]
    return bank.add(rng, q_en, q_hi, (show(ans, unit_en), show(ans, unit_hi)), wrong, exp_en, exp_hi)


def build():
    rng = new_rng("maths")
    bank = Bank("maths", "gmat")
    R = rng.randint
    C = rng.choice

    templates = []

    def t(fn):
        templates.append(fn)
        return fn

    @t
    def pct_of():
        p = C([5, 10, 12.5, 15, 20, 25, 30, 40, 50, 60, 75])
        n = C([80, 120, 160, 240, 320, 360, 400, 480, 560, 640, 720, 800, 960])
        a = n * p / 100
        _num_q(bank, rng, f"What is {fmt(p)}% of {n}?", f"{n} का {fmt(p)}% कितना है?", a,
               f"{n} × {fmt(p)}/100 = {fmt(a)}.", f"{n} × {fmt(p)}/100 = {fmt(a)}।")

    @t
    def pct_find():
        b = C([40, 50, 80, 120, 160, 200, 250, 400, 500])
        p = C([5, 10, 15, 20, 25, 30, 40, 60, 75])
        a = b * p / 100
        _num_q(bank, rng, f"{fmt(a)} is what percent of {b}?", f"{fmt(a)}, {b} का कितना प्रतिशत है?", p,
               f"{fmt(a)}/{b} × 100 = {p}%.", f"{fmt(a)}/{b} × 100 = {p}%।", "%", "%", step=5)

    @t
    def from_increase():
        n = C([200, 250, 300, 400, 500, 600, 800])
        p = C([10, 20, 25, 50])
        r = n * (100 + p) / 100
        _num_q(bank, rng, f"A number increased by {p}% becomes {fmt(r)}. What is the number?",
               f"कोई संख्या {p}% बढ़ने पर {fmt(r)} हो जाती है। संख्या क्या है?", n,
               f"{fmt(r)} × 100/{100 + p} = {n}.", f"{fmt(r)} × 100/{100 + p} = {n}।")

    @t
    def successive():
        a, b = C([10, 20, 25, 30]), C([10, 20, 25, 30])
        up = C([True, False])
        if up:
            net = a + b + a * b / 100
            q_en, q_hi = f"A price rises by {a}% and then by {b}%. What is the total increase?", f"एक मूल्य पहले {a}% और फिर {b}% बढ़ता है। कुल वृद्धि कितनी है?"
        else:
            net = a - b - a * b / 100
            q_en, q_hi = f"A price rises by {a}% and then falls by {b}%. What is the net change (in %)?", f"एक मूल्य {a}% बढ़कर फिर {b}% घटता है। शुद्ध परिवर्तन (% में) क्या है?"
        bank.add(rng, q_en, q_hi, f"{fmt(net)}%", [f"{fmt(net + d)}%" for d in (-2, 2, -4, 4, 1)],
                 f"Successive change = a + b + ab/100 = {fmt(net)}%.", f"क्रमागत परिवर्तन = a + b + ab/100 = {fmt(net)}%।")

    @t
    def profit_pct():
        cp = C([200, 250, 400, 500, 600, 800, 1000, 1200])
        p = C([10, 12.5, 15, 20, 25, 30, 40])
        sp = cp * (100 + p) / 100
        _num_q(bank, rng, f"An article bought for ₹{fmt(cp)} is sold for ₹{fmt(sp)}. What is the profit percentage?",
               f"₹{fmt(cp)} में खरीदी वस्तु ₹{fmt(sp)} में बेची गई। लाभ प्रतिशत क्या है?", p,
               f"Profit = {fmt(sp - cp)}; {fmt(sp - cp)}/{fmt(cp)} × 100 = {fmt(p)}%.",
               f"लाभ = {fmt(sp - cp)}; {fmt(sp - cp)}/{fmt(cp)} × 100 = {fmt(p)}%।", "%", "%", step=5)

    @t
    def cp_from_sp():
        cp = C([200, 300, 400, 500, 600, 800, 1000])
        p = C([10, 20, 25, 50])
        sp = cp * (100 + p) / 100
        _num_q(bank, rng, f"An article sold for ₹{fmt(sp)} gives a {p}% profit. What is its cost price?",
               f"एक वस्तु ₹{fmt(sp)} में बेचने पर {p}% लाभ होता है। क्रय मूल्य क्या है?", cp,
               f"CP = {fmt(sp)} × 100/{100 + p} = ₹{fmt(cp)}.", f"क्रय मूल्य = {fmt(sp)} × 100/{100 + p} = ₹{fmt(cp)}।", prefix="₹")

    @t
    def sp_loss():
        cp = C([300, 400, 500, 800, 1000, 1500, 2000])
        l = C([5, 10, 15, 20, 25])
        sp = cp * (100 - l) / 100
        _num_q(bank, rng, f"An article bought for ₹{fmt(cp)} is sold at a {l}% loss. What is the selling price?",
               f"₹{fmt(cp)} में खरीदी वस्तु {l}% हानि पर बेची गई। विक्रय मूल्य क्या है?", sp,
               f"{fmt(cp)} × {100 - l}/100 = ₹{fmt(sp)}.", f"{fmt(cp)} × {100 - l}/100 = ₹{fmt(sp)}।", prefix="₹")

    @t
    def discount():
        mp = C([400, 500, 800, 1000, 1200, 1500, 2000, 2400])
        d = C([5, 10, 15, 20, 25, 30])
        sp = mp * (100 - d) / 100
        _num_q(bank, rng, f"An article marked ₹{fmt(mp)} is sold for ₹{fmt(sp)}. What is the discount percentage?",
               f"₹{fmt(mp)} अंकित मूल्य की वस्तु ₹{fmt(sp)} में बेची गई। छूट प्रतिशत क्या है?", d,
               f"Discount = {fmt(mp - sp)}; {fmt(mp - sp)}/{fmt(mp)} × 100 = {d}%.",
               f"छूट = {fmt(mp - sp)}; {fmt(mp - sp)}/{fmt(mp)} × 100 = {d}%।", "%", "%", step=5)

    @t
    def si():
        p = C([2000, 4000, 5000, 6000, 8000, 10000, 12000, 15000])
        r = C([4, 5, 6, 8, 10, 12])
        n = C([2, 3, 4, 5])
        s = p * r * n / 100
        _num_q(bank, rng, f"Find the simple interest on ₹{fmt(p)} at {r}% per annum for {n} years.",
               f"₹{fmt(p)} पर {r}% वार्षिक दर से {n} वर्ष का साधारण ब्याज ज्ञात कीजिए।", s,
               f"SI = {fmt(p)} × {r} × {n}/100 = ₹{fmt(s)}.", f"साधारण ब्याज = {fmt(p)} × {r} × {n}/100 = ₹{fmt(s)}।", prefix="₹")

    @t
    def si_rate():
        p = C([1000, 2000, 2500, 4000, 5000, 8000])
        r = C([4, 5, 6, 8, 10, 12, 15])
        n = C([2, 3, 4, 5])
        s = p * r * n / 100
        _num_q(bank, rng, f"₹{fmt(p)} earns ₹{fmt(s)} simple interest in {n} years. What is the rate per annum?",
               f"₹{fmt(p)} पर {n} वर्ष में ₹{fmt(s)} साधारण ब्याज मिलता है। वार्षिक दर क्या है?", r,
               f"R = SI × 100/(P × T) = {fmt(s)} × 100/({fmt(p)} × {n}) = {r}%.",
               f"R = ब्याज × 100/(P × T) = {fmt(s)} × 100/({fmt(p)} × {n}) = {r}%।", "%", "%", step=2)

    @t
    def ci():
        p = C([1000, 2000, 4000, 5000, 8000, 10000])
        r = C([5, 10, 20])
        a = p * (1 + r / 100) ** 2
        c = round(a - p, 2)
        _num_q(bank, rng, f"Find the compound interest on ₹{fmt(p)} at {r}% per annum for 2 years.",
               f"₹{fmt(p)} पर {r}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए।", c,
               f"Amount = {fmt(p)} × (1 + {r}/100)² = {fmt(a)}; CI = ₹{fmt(c)}.",
               f"मिश्रधन = {fmt(p)} × (1 + {r}/100)² = {fmt(a)}; चक्रवृद्धि ब्याज = ₹{fmt(c)}।", prefix="₹")

    @t
    def ci_si():
        p = C([2000, 4000, 5000, 8000, 10000, 20000])
        r = C([5, 10, 20])
        d = round(p * (r / 100) ** 2, 2)
        _num_q(bank, rng, f"What is the difference between compound and simple interest on ₹{fmt(p)} at {r}% for 2 years?",
               f"₹{fmt(p)} पर {r}% दर से 2 वर्ष के चक्रवृद्धि एवं साधारण ब्याज का अंतर क्या है?", d,
               f"P × (R/100)² = {fmt(p)} × ({r}/100)² = ₹{fmt(d)}.", f"P × (R/100)² = {fmt(p)} × ({r}/100)² = ₹{fmt(d)}।", prefix="₹")

    @t
    def ratio():
        a, b = C([(2, 3), (3, 5), (4, 5), (1, 3), (5, 7), (3, 4), (2, 5)])
        k = R(10, 60)
        total = (a + b) * k
        _num_q(bank, rng, f"Divide ₹{fmt(total)} in the ratio {a} : {b}. What is the larger share?",
               f"₹{fmt(total)} को {a} : {b} के अनुपात में बाँटिए। बड़ा भाग क्या है?", b * k,
               f"{fmt(total)} × {b}/{a + b} = ₹{fmt(b * k)}.", f"{fmt(total)} × {b}/{a + b} = ₹{fmt(b * k)}।", prefix="₹")

    @t
    def average():
        nums = sorted(rng.sample(range(10, 99), 5))
        avg = sum(nums) / 5
        _num_q(bank, rng, f"What is the average of {', '.join(map(str, nums))}?",
               f"{', '.join(map(str, nums))} का औसत क्या है?", avg,
               f"Sum {sum(nums)} ÷ 5 = {fmt(avg)}.", f"योग {sum(nums)} ÷ 5 = {fmt(avg)}।", step=2)

    @t
    def avg_sum():
        n = R(4, 12)
        avg = R(12, 60)
        _num_q(bank, rng, f"The average of {n} numbers is {avg}. What is their sum?",
               f"{n} संख्याओं का औसत {avg} है। उनका योग क्या है?", n * avg,
               f"Sum = {avg} × {n} = {n * avg}.", f"योग = {avg} × {n} = {n * avg}।")

    @t
    def ages():
        son = R(8, 20)
        k = C([2, 3, 4])
        total = son * (k + 1)
        _num_q(bank, rng, f"A father is {k} times as old as his son. Their ages add up to {total}. How old is the son?",
               f"पिता की आयु पुत्र की {k} गुनी है। दोनों की आयु का योग {total} है। पुत्र की आयु क्या है?", son,
               f"x + {k}x = {total} → x = {son}.", f"x + {k}x = {total} → x = {son}।", step=2)

    @t
    def work_two():
        a, b, ans = C([(10, 15, 6), (12, 24, 8), (20, 30, 12), (6, 12, 4), (15, 30, 10), (12, 36, 9),
                       (18, 36, 12), (24, 40, 15), (20, 60, 15), (30, 60, 20), (4, 12, 3), (8, 24, 6)])
        _num_q(bank, rng, f"A can finish a work in {a} days and B in {b} days. Working together, how many days will they take?",
               f"A एक काम {a} दिन में और B {b} दिन में करता है। दोनों साथ मिलकर कितने दिन में करेंगे?", ans,
               f"ab/(a + b) = {a * b}/{a + b} = {ans} days.", f"ab/(a + b) = {a * b}/{a + b} = {ans} दिन।", " days", " दिन", step=2)

    @t
    def men_days():
        m1, d1 = C([(10, 12), (12, 15), (15, 20), (20, 18), (8, 30), (24, 10), (16, 15)])
        total = m1 * d1
        m2 = C([m for m in (5, 6, 8, 10, 12, 15, 20, 24, 30, 40) if total % m == 0 and m != m1])
        _num_q(bank, rng, f"{m1} men can finish a work in {d1} days. How many days will {m2} men take?",
               f"{m1} व्यक्ति एक काम {d1} दिन में पूरा करते हैं। {m2} व्यक्ति कितने दिन लेंगे?", total // m2,
               f"{m1} × {d1} = {total} man-days; {total} ÷ {m2} = {total // m2} days.",
               f"{m1} × {d1} = {total} मानव-दिवस; {total} ÷ {m2} = {total // m2} दिन।", " days", " दिन", step=2)

    @t
    def pipes():
        a, b, ans = C([(6, 12, 12), (4, 12, 6), (10, 15, 30), (12, 20, 30), (8, 24, 12), (3, 6, 6), (20, 30, 60), (9, 18, 18)])
        _num_q(bank, rng, f"A pipe fills a tank in {a} hours and a leak empties it in {b} hours. With both working, how long to fill it?",
               f"एक नल टंकी को {a} घंटे में भरता है और रिसाव {b} घंटे में खाली करता है। दोनों साथ हों तो टंकी कितने समय में भरेगी?", ans,
               f"1/{a} − 1/{b} = 1/{ans} → {ans} hours.", f"1/{a} − 1/{b} = 1/{ans} → {ans} घंटे।", " hours", " घंटे", step=2)

    @t
    def speed_conv():
        kmh = C([18, 36, 54, 72, 90, 108, 126, 144])
        _num_q(bank, rng, f"{kmh} km/h equals how many metres per second?", f"{kmh} किमी/घं. कितने मीटर/सेकंड के बराबर है?", kmh * 5 // 18,
               f"{kmh} × 5/18 = {kmh * 5 // 18} m/s.", f"{kmh} × 5/18 = {kmh * 5 // 18} मी./से.।", " m/s", " मी./से.")

    @t
    def distance():
        s = C([30, 40, 45, 50, 60, 72, 80])
        h = C([1.5, 2, 2.5, 3, 4])
        _num_q(bank, rng, f"A car travels at {s} km/h for {fmt(h)} hours. How far does it go?",
               f"एक कार {s} किमी/घं. की चाल से {fmt(h)} घंटे चलती है। वह कितनी दूरी तय करती है?", s * h,
               f"Distance = {s} × {fmt(h)} = {fmt(s * h)} km.", f"दूरी = {s} × {fmt(h)} = {fmt(s * h)} किमी।", " km", " किमी")

    @t
    def train_pole():
        kmh = C([36, 54, 72, 90, 108])
        v = kmh * 5 // 18
        sec = R(6, 20)
        L = v * sec
        _num_q(bank, rng, f"A {L} m long train runs at {kmh} km/h. How long does it take to cross a pole?",
               f"{L} मी. लंबी ट्रेन {kmh} किमी/घं. की चाल से चल रही है। एक खंभे को पार करने में कितना समय लेगी?", sec,
               f"{kmh} km/h = {v} m/s; {L} ÷ {v} = {sec} s.", f"{kmh} किमी/घं. = {v} मी./से.; {L} ÷ {v} = {sec} से.।", " s", " से.", step=2)

    @t
    def train_platform():
        kmh = C([36, 54, 72, 90])
        v = kmh * 5 // 18
        sec = R(15, 40)
        total = v * sec
        L = C([x for x in range(100, total, 20)] or [total // 2])
        P = total - L
        _num_q(bank, rng, f"A {L} m long train running at {kmh} km/h crosses a platform in {sec} seconds. How long is the platform?",
               f"{kmh} किमी/घं. से चलती {L} मी. लंबी ट्रेन एक प्लेटफ़ॉर्म को {sec} सेकंड में पार करती है। प्लेटफ़ॉर्म की लंबाई क्या है?", P,
               f"{v} × {sec} = {total} m = train + platform → {total} − {L} = {P} m.",
               f"{v} × {sec} = {total} मी. = ट्रेन + प्लेटफ़ॉर्म → {total} − {L} = {P} मी.।", " m", " मी.", step=20)

    @t
    def avg_speed():
        x, y, ans = C([(40, 60, 48), (30, 60, 40), (20, 30, 24), (60, 90, 72), (30, 70, 42), (10, 15, 12), (36, 45, 40), (45, 90, 60)])
        _num_q(bank, rng, f"A person goes to a place at {x} km/h and returns at {y} km/h. What is the average speed?",
               f"एक व्यक्ति किसी स्थान पर {x} किमी/घं. से जाता है और {y} किमी/घं. से लौटता है। औसत चाल क्या है?", ans,
               f"2xy/(x + y) = 2 × {x} × {y}/{x + y} = {ans} km/h.", f"2xy/(x + y) = 2 × {x} × {y}/{x + y} = {ans} किमी/घं.।", " km/h", " किमी/घं.", step=3)

    @t
    def boats():
        b, s = R(8, 20), R(2, 6)
        d, u = b + s, b - s
        _num_q(bank, rng, f"A boat goes {d} km/h downstream and {u} km/h upstream. What is its speed in still water?",
               f"एक नाव धारा के अनुकूल {d} किमी/घं. और प्रतिकूल {u} किमी/घं. चलती है। शांत जल में उसकी चाल क्या है?", b,
               f"({d} + {u})/2 = {b} km/h.", f"({d} + {u})/2 = {b} किमी/घं.।", " km/h", " किमी/घं.", step=2)

    def _gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    @t
    def lcm():
        a, b = rng.sample([4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 30, 36], 2)
        ans = a * b // _gcd(a, b)
        _num_q(bank, rng, f"What is the LCM of {a} and {b}?", f"{a} और {b} का लघुत्तम समापवर्त्य (LCM) क्या है?", ans,
               f"LCM({a}, {b}) = {ans}.", f"LCM({a}, {b}) = {ans}।", step=max(2, ans // 6))

    @t
    def hcf():
        g = C([4, 6, 8, 9, 12, 14, 15, 16, 18])
        m, n = rng.sample([2, 3, 5, 7], 2)
        _num_q(bank, rng, f"What is the HCF of {g * m} and {g * n}?", f"{g * m} और {g * n} का महत्तम समापवर्तक (HCF) क्या है?", g,
               f"{g * m} = {g} × {m}, {g * n} = {g} × {n}; HCF = {g}.", f"{g * m} = {g} × {m}, {g * n} = {g} × {n}; HCF = {g}।", step=2)

    @t
    def sqrt():
        n = R(11, 45)
        _num_q(bank, rng, f"What is the square root of {n * n}?", f"{n * n} का वर्गमूल क्या है?", n,
               f"{n} × {n} = {n * n}.", f"{n} × {n} = {n * n}।", step=2)

    @t
    def cbrt():
        n = R(3, 20)
        _num_q(bank, rng, f"What is the cube root of {n ** 3}?", f"{n ** 3} का घनमूल क्या है?", n,
               f"{n} × {n} × {n} = {n ** 3}.", f"{n} × {n} × {n} = {n ** 3}।", step=1)

    @t
    def unit_digit():
        a = C([2, 3, 4, 7, 8, 9])
        n = R(10, 60)
        ans = pow(a, n, 10)
        cycle = {2: "2, 4, 8, 6", 3: "3, 9, 7, 1", 4: "4, 6", 7: "7, 9, 3, 1", 8: "8, 4, 2, 6", 9: "9, 1"}[a]
        wrong = [str(d) for d in range(10) if d != ans]
        bank.add(rng, f"What is the unit digit of {a}^{n}?", f"{a}^{n} का इकाई अंक क्या है?", str(ans), wrong,
                 f"Unit digits of powers of {a} repeat {cycle}; for power {n} it is {ans}.",
                 f"{a} की घातों के इकाई अंक {cycle} दोहराते हैं; घात {n} पर {ans}।")

    @t
    def sum_n():
        n = R(10, 100)
        _num_q(bank, rng, f"What is the sum of the first {n} natural numbers?", f"प्रथम {n} प्राकृत संख्याओं का योग क्या है?", n * (n + 1) // 2,
               f"n(n + 1)/2 = {n} × {n + 1}/2 = {n * (n + 1) // 2}.", f"n(n + 1)/2 = {n} × {n + 1}/2 = {n * (n + 1) // 2}।")

    @t
    def rect():
        l, b = R(6, 30), R(4, 20)
        if C([True, False]):
            _num_q(bank, rng, f"What is the area of a rectangle {l} m long and {b} m wide?", f"{l} मी. लंबे और {b} मी. चौड़े आयत का क्षेत्रफल क्या है?",
                   l * b, f"{l} × {b} = {l * b} m².", f"{l} × {b} = {l * b} मी.²।", " m²", " मी.²")
        else:
            _num_q(bank, rng, f"What is the perimeter of a rectangle {l} m long and {b} m wide?", f"{l} मी. लंबे और {b} मी. चौड़े आयत का परिमाप क्या है?",
                   2 * (l + b), f"2({l} + {b}) = {2 * (l + b)} m.", f"2({l} + {b}) = {2 * (l + b)} मी.।", " m", " मी.", step=4)

    @t
    def circle():
        r = C([7, 14, 21, 28, 35])
        if C([True, False]):
            a = 22 * r * r // 7
            _num_q(bank, rng, f"What is the area of a circle of radius {r} cm? (π = 22/7)", f"{r} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल क्या है? (π = 22/7)",
                   a, f"πr² = 22/7 × {r * r} = {a} cm².", f"πr² = 22/7 × {r * r} = {a} सेमी²।", " cm²", " सेमी²")
        else:
            c = 44 * r // 7
            _num_q(bank, rng, f"What is the circumference of a circle of radius {r} cm? (π = 22/7)", f"{r} सेमी त्रिज्या वाले वृत्त की परिधि क्या है? (π = 22/7)",
                   c, f"2πr = 2 × 22/7 × {r} = {c} cm.", f"2πr = 2 × 22/7 × {r} = {c} सेमी।", " cm", " सेमी")

    @t
    def triangle():
        b, h = R(4, 30), C([4, 6, 8, 10, 12, 14])
        _num_q(bank, rng, f"What is the area of a triangle with base {b} cm and height {h} cm?", f"{b} सेमी आधार एवं {h} सेमी ऊँचाई वाले त्रिभुज का क्षेत्रफल क्या है?",
               b * h // 2, f"½ × {b} × {h} = {b * h // 2} cm².", f"½ × {b} × {h} = {b * h // 2} सेमी²।", " cm²", " सेमी²")

    @t
    def volume():
        if C([True, False]):
            a = R(3, 15)
            _num_q(bank, rng, f"What is the volume of a cube of side {a} cm?", f"{a} सेमी भुजा वाले घन का आयतन क्या है?", a ** 3,
                   f"a³ = {a ** 3} cm³.", f"a³ = {a ** 3} सेमी³।", " cm³", " सेमी³")
        else:
            l, b, h = R(4, 15), R(3, 10), R(2, 9)
            _num_q(bank, rng, f"What is the volume of a cuboid {l} cm × {b} cm × {h} cm?", f"{l} सेमी × {b} सेमी × {h} सेमी घनाभ का आयतन क्या है?",
                   l * b * h, f"l × b × h = {l * b * h} cm³.", f"l × b × h = {l * b * h} सेमी³।", " cm³", " सेमी³")

    @t
    def bodmas():
        a, b, c, e = R(5, 40), R(2, 12), R(2, 9), C([2, 3, 4, 5])
        d = e * R(2, 10)
        ans = a + b * c - d // e
        _num_q(bank, rng, f"Simplify: {a} + {b} × {c} − {d} ÷ {e}", f"सरल कीजिए: {a} + {b} × {c} − {d} ÷ {e}", ans,
               f"BODMAS: {b} × {c} = {b * c}, {d} ÷ {e} = {d // e}; {a} + {b * c} − {d // e} = {ans}.",
               f"BODMAS: {b} × {c} = {b * c}, {d} ÷ {e} = {d // e}; {a} + {b * c} − {d // e} = {ans}।", step=3)

    @t
    def hcf_lcm_product():
        g, l = C([(4, 48), (6, 36), (5, 60), (8, 96), (12, 72), (3, 45), (7, 84), (9, 108)])
        _num_q(bank, rng, f"The HCF of two numbers is {g} and their LCM is {l}. What is the product of the numbers?",
               f"दो संख्याओं का HCF {g} और LCM {l} है। संख्याओं का गुणनफल क्या है?", g * l,
               f"Product = HCF × LCM = {g} × {l} = {g * l}.", f"गुणनफल = HCF × LCM = {g} × {l} = {g * l}।")

    from .maths_more import add_templates  # noqa: PLC0415
    add_templates(bank, rng, t, _num_q)

    for fn in templates:
        made, tries = 0, 0
        bank.area = MATHS_AREA.get(fn.__name__)
        while made < PER_TEMPLATE and tries < PER_TEMPLATE * 8:
            tries += 1
            before = len(bank.items)
            fn()
            made += len(bank.items) - before
    return bank
