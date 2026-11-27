"""More maths templates. Every answer is computed, never typed in by hand.

Added after the original templates so existing question ids do not change."""
from fractions import Fraction
from math import gcd

from .common import fmt, near


def add_templates(bank, rng, t, _original_num_q):
    R = rng.randint
    C = rng.choice

    def num_q(bank, rng, q_en, q_hi, ans, exp_en, exp_hi, unit_en="", unit_hi="", step=None, prefix=""):
        """Like the original helper, but wrong options are whole numbers when the answer is."""
        def show(v, unit):
            return f"{prefix}{fmt(v)}{unit}"
        whole = float(ans).is_integer()
        vals = [v for v in near(ans, rng, step, count=12) if float(v).is_integer() == whole and v > 0]
        wrong = [(show(v, unit_en), show(v, unit_hi)) for v in vals]
        return bank.add(rng, q_en, q_hi, (show(ans, unit_en), show(ans, unit_hi)), wrong, exp_en, exp_hi)

    def text_q(q_en, q_hi, ans, wrong, exp_en, exp_hi):
        """Answer given as text ((en, hi) pair or one string); wrong = list of the same."""
        return bank.add(rng, q_en, q_hi, ans, wrong, exp_en, exp_hi)

    def frac_text(f):
        return f"{f.numerator}/{f.denominator}" if f.denominator != 1 else f"{f.numerator}"

    # ---- Mixtures, ratio and partnership -----------------------------------
    @t
    def mixture_price():
        for _ in range(60):
            a, b, p1, p2 = R(2, 12), R(2, 12), R(20, 90), R(20, 90)
            if p1 != p2 and (a * p1 + b * p2) % (a + b) == 0:
                break
        else:
            return
        ans = (a * p1 + b * p2) // (a + b)
        num_q(bank, rng, f"{a} kg of rice at ₹{p1} per kg is mixed with {b} kg of rice at ₹{p2} per kg. What is the cost of the mixture per kg?",
              f"₹{p1} प्रति किग्रा वाले {a} किग्रा चावल को ₹{p2} प्रति किग्रा वाले {b} किग्रा चावल में मिलाया गया। मिश्रण का मूल्य प्रति किग्रा क्या है?",
              ans, f"({a} × {p1} + {b} × {p2}) ÷ {a + b} = {ans}.", f"({a} × {p1} + {b} × {p2}) ÷ {a + b} = {ans}।", prefix="₹")

    @t
    def divide_ratio():
        for _ in range(60):
            a, b = R(1, 7), R(2, 9)
            if a != b and gcd(a, b) == 1:
                break
        T = (a + b) * R(20, 120)
        ans = T * a // (a + b)
        num_q(bank, rng, f"₹{fmt(T)} is divided between two persons in the ratio {a}:{b}. What is the first person's share?",
              f"₹{fmt(T)} को दो व्यक्तियों में {a}:{b} के अनुपात में बाँटा गया। पहले व्यक्ति का हिस्सा क्या है?", ans,
              f"{fmt(T)} × {a}/{a + b} = {fmt(ans)}.", f"{fmt(T)} × {a}/{a + b} = {fmt(ans)}।", prefix="₹")

    @t
    def unitary():
        x = C([4, 6, 8, 12, 15])
        c = x * R(3, 25)
        y = x * R(2, 12) + C([0, 0, x // 2 if x % 2 == 0 else 0])
        if (c * y) % x:
            return
        ans = c * y // x
        num_q(bank, rng, f"If {x} pens cost ₹{c}, what will {y} pens cost?", f"यदि {x} पेनों का मूल्य ₹{c} है तो {y} पेनों का मूल्य क्या होगा?", ans,
              f"One pen = ₹{fmt(Fraction(c, x))}; {y} pens = ₹{ans}.", f"एक पेन = ₹{fmt(Fraction(c, x))}; {y} पेन = ₹{ans}।", prefix="₹")

    @t
    def partnership():
        a, b = R(2, 9) * 1000, R(2, 9) * 1000
        if a == b:
            return
        k = R(2, 9) * 100
        P = (a + b) // 1000 * k
        ans = k * a // 1000
        num_q(bank, rng, f"A and B invest ₹{fmt(a)} and ₹{fmt(b)} in a business for the same time. The profit is ₹{fmt(P)}. What is A's share?",
              f"A और B एक व्यवसाय में बराबर समय के लिए ₹{fmt(a)} और ₹{fmt(b)} लगाते हैं। लाभ ₹{fmt(P)} है। A का हिस्सा क्या है?", ans,
              f"A : B = {a // 1000}:{b // 1000}. A's share = {fmt(P)} × {a // 1000}/{(a + b) // 1000} = {fmt(ans)}.",
              f"A : B = {a // 1000}:{b // 1000}। A का हिस्सा = {fmt(P)} × {a // 1000}/{(a + b) // 1000} = {fmt(ans)}।", prefix="₹")

    @t
    def wages():
        a, b = R(2, 12), R(2, 12)
        if a == b:
            return
        W = (a + b) * R(30, 150)
        ans = W * a // (a + b)
        num_q(bank, rng, f"A works for {a} days and B for {b} days on the same job at the same daily rate. They are paid ₹{fmt(W)} in all. How much does A get?",
              f"A {a} दिन और B {b} दिन उसी काम को समान दैनिक दर से करते हैं। कुल ₹{fmt(W)} मिलते हैं। A को कितना मिलेगा?", ans,
              f"Share in ratio {a}:{b}; A = {fmt(W)} × {a}/{a + b} = {fmt(ans)}.", f"हिस्सा {a}:{b} के अनुपात में; A = {fmt(W)} × {a}/{a + b} = {fmt(ans)}।", prefix="₹")

    @t
    def spend_save():
        sp = C([60, 70, 75, 80, 85])
        S = R(2, 20) * 1000 * (100 - sp) // 100
        sal = S * 100 // (100 - sp)
        if S * 100 % (100 - sp):
            return
        num_q(bank, rng, f"A man spends {sp}% of his salary and saves ₹{fmt(S)}. What is his salary?", f"एक व्यक्ति अपने वेतन का {sp}% खर्च करता है और ₹{fmt(S)} बचाता है। उसका वेतन क्या है?", sal,
              f"Savings = {100 - sp}% of salary, so salary = {fmt(S)} × 100/{100 - sp} = {fmt(sal)}.",
              f"बचत = वेतन का {100 - sp}%, अतः वेतन = {fmt(S)} × 100/{100 - sp} = {fmt(sal)}।", prefix="₹")

    # ---- Percentage and averages -------------------------------------------
    @t
    def population():
        P = C([10000, 20000, 40000, 50000, 80000])
        r = C([5, 10, 20])
        v = Fraction(P) * (100 + r) ** 2 / 10000
        if v.denominator != 1:
            return
        ans = int(v)
        num_q(bank, rng, f"The population of a town is {fmt(P)}. It grows by {r}% every year. What will it be after 2 years?",
              f"एक कस्बे की जनसंख्या {fmt(P)} है। यह हर वर्ष {r}% बढ़ती है। 2 वर्ष बाद कितनी होगी?", ans,
              f"{fmt(P)} × {100 + r}/100 × {100 + r}/100 = {fmt(ans)}.", f"{fmt(P)} × {100 + r}/100 × {100 + r}/100 = {fmt(ans)}।")

    @t
    def pass_marks():
        T = C([200, 300, 400, 500, 600, 800, 1000])
        p = C([30, 35, 40, 45])
        pm = T * p // 100
        if T * p % 100:
            return
        f = R(5, 30)
        m = pm - f
        num_q(bank, rng, f"A candidate scores {m} marks and fails by {f} marks. The pass mark is {p}%. What are the maximum marks?",
              f"एक परीक्षार्थी {m} अंक पाकर {f} अंक से अनुत्तीर्ण हो जाता है। उत्तीर्णांक {p}% है। पूर्णांक कितना है?", T,
              f"Pass marks = {m} + {f} = {pm}, which is {p}% of the total. Total = {pm} × 100/{p} = {T}.",
              f"उत्तीर्णांक = {m} + {f} = {pm}, जो कुल का {p}% है। कुल = {pm} × 100/{p} = {T}।")

    @t
    def election():
        V = C([2000, 4000, 5000, 8000, 10000])
        p = C([55, 60, 65, 70])
        d = V * (2 * p - 100) // 100
        num_q(bank, rng, f"In an election between two candidates the winner gets {p}% of the valid votes and wins by {fmt(d)} votes. How many valid votes were polled?",
              f"दो प्रत्याशियों के चुनाव में विजेता को वैध मतों का {p}% मिला और वह {fmt(d)} मतों से जीता। कुल वैध मत कितने थे?", V,
              f"Winner − loser = {p}% − {100 - p}% = {2 * p - 100}% of votes = {fmt(d)}. Votes = {fmt(d)} × 100/{2 * p - 100} = {fmt(V)}.",
              f"विजेता − हारा = {p}% − {100 - p}% = {2 * p - 100}% = {fmt(d)}। कुल मत = {fmt(d)} × 100/{2 * p - 100} = {fmt(V)}।")

    @t
    def pct_of_pct():
        a, b = C([10, 20, 25, 40, 50]), C([10, 20, 25, 40, 50])
        n = C([200, 400, 800, 1000, 2000, 4000])
        v = Fraction(n * a * b, 10000)
        if v.denominator != 1:
            return
        num_q(bank, rng, f"What is {a}% of {b}% of {fmt(n)}?", f"{fmt(n)} के {b}% का {a}% कितना है?", int(v),
              f"{fmt(n)} × {b}/100 × {a}/100 = {int(v)}.", f"{fmt(n)} × {b}/100 × {a}/100 = {int(v)}।")

    @t
    def replace_avg():
        n = C([4, 5, 6, 8, 10])
        avg = R(15, 60)
        x = R(10, 60)
        delta = n * R(1, 8) * C([1, -1])
        y = x + delta
        if y <= 0:
            return
        ans = avg + delta // n
        num_q(bank, rng, f"The average of {n} numbers is {avg}. If the number {x} is replaced by {y}, what is the new average?",
              f"{n} संख्याओं का औसत {avg} है। यदि संख्या {x} को {y} से बदल दिया जाए तो नया औसत क्या होगा?", ans,
              f"Change in total = {y} − {x} = {delta}; change in average = {delta}/{n} = {delta // n}; new average = {ans}.",
              f"कुल में परिवर्तन = {y} − {x} = {delta}; औसत में परिवर्तन = {delta}/{n} = {delta // n}; नया औसत = {ans}।")

    @t
    def teacher_age():
        n, a, r = R(20, 40), R(10, 16), C([1, 2])
        ans = a + (n + 1) * r
        num_q(bank, rng, f"The average age of {n} students is {a} years. When the teacher's age is included, the average rises by {r} year(s). What is the teacher's age?",
              f"{n} विद्यार्थियों की औसत आयु {a} वर्ष है। शिक्षक की आयु जोड़ने पर औसत {r} वर्ष बढ़ जाता है। शिक्षक की आयु क्या है?", ans,
              f"Teacher = {a} + {n + 1} × {r} = {ans} years.", f"शिक्षक = {a} + {n + 1} × {r} = {ans} वर्ष।", " years", " वर्ष")

    @t
    def consecutive_sum():
        m = R(5, 60)
        S = 3 * m
        num_q(bank, rng, f"The sum of three consecutive numbers is {S}. What is the largest of them?", f"तीन क्रमागत संख्याओं का योग {S} है। उनमें सबसे बड़ी संख्या क्या है?", m + 1,
              f"Middle number = {S}/3 = {m}; largest = {m + 1}.", f"मध्य संख्या = {S}/3 = {m}; सबसे बड़ी = {m + 1}।")

    # ---- Profit, loss and interest --------------------------------------------
    @t
    def markup_discount():
        m, d = C([20, 25, 30, 40, 50]), C([10, 20, 25])
        net = Fraction((100 + m) * (100 - d), 100) - 100
        if net == 0:
            return
        word = "profit" if net > 0 else "loss"
        word_hi = "लाभ" if net > 0 else "हानि"
        v = abs(net)
        if v.denominator not in (1, 2, 4):
            return
        num_q(bank, rng, f"A shopkeeper marks an article {m}% above its cost price and allows a discount of {d}%. What is his {word} percent?",
              f"एक दुकानदार वस्तु का मूल्य क्रय मूल्य से {m}% अधिक अंकित करता है और {d}% की छूट देता है। उसका {word_hi} प्रतिशत क्या है?", float(v),
              f"Take CP = 100: MP = {100 + m}, SP = {100 + m} × {100 - d}/100 = {fmt(float((100 + m) * (100 - d) / 100))}; {word} = {fmt(float(v))}%.",
              f"CP = 100 लें: अंकित = {100 + m}, विक्रय = {100 + m} × {100 - d}/100 = {fmt(float((100 + m) * (100 - d) / 100))}; {word_hi} = {fmt(float(v))}%।", "%", "%", step=2)

    @t
    def equal_sp_loss():
        p = C([5, 10, 20, 30, 40])
        v = Fraction(p * p, 100)
        num_q(bank, rng, f"Two articles are sold at the same price; one at a profit of {p}% and the other at a loss of {p}%. What is the overall loss percent?",
              f"दो वस्तुएँ एक ही मूल्य पर बेची गईं; एक पर {p}% लाभ और दूसरी पर {p}% हानि हुई। कुल हानि प्रतिशत क्या है?", float(v),
              f"Loss % = p²/100 = {p}²/100 = {fmt(float(v))}%.", f"हानि % = p²/100 = {p}²/100 = {fmt(float(v))}%।", "%", "%", step=1)

    @t
    def si_double():
        n = C([4, 5, 8, 10, 20, 25])
        r = Fraction(100, n)
        num_q(bank, rng, f"A sum of money becomes double in {n} years at simple interest. What is the rate of interest per annum?",
              f"साधारण ब्याज पर कोई धनराशि {n} वर्ष में दोगुनी हो जाती है। वार्षिक ब्याज दर क्या है?", float(r),
              f"Interest = principal in {n} years, so rate = 100/{n} = {fmt(float(r))}%.", f"{n} वर्ष में ब्याज = मूलधन, अतः दर = 100/{n} = {fmt(float(r))}%।", "%", "%", step=2)

    @t
    def ci_three():
        P, r = C([(10000, 10), (8000, 10), (5000, 20), (8000, 5), (16000, 5), (25000, 4)])
        v = Fraction(P) * (100 + r) ** 3 / 1000000
        if v.denominator != 1:
            return
        num_q(bank, rng, f"What is the compound amount on ₹{fmt(P)} at {r}% per annum for 3 years?", f"₹{fmt(P)} का {r}% वार्षिक दर से 3 वर्ष का चक्रवृद्धि मिश्रधन क्या है?", int(v),
              f"{fmt(P)} × ({100 + r}/100)³ = {fmt(int(v))}.", f"{fmt(P)} × ({100 + r}/100)³ = {fmt(int(v))}।", prefix="₹")

    # ---- Time, speed and distance -------------------------------------------------
    @t
    def meet_opposite():
        s1, s2 = R(20, 60), R(20, 60)
        t_ = R(2, 6)
        d = (s1 + s2) * t_
        num_q(bank, rng, f"Two cyclists start from two places {d} km apart and ride towards each other at {s1} km/h and {s2} km/h. After how many hours do they meet?",
              f"दो साइकिल सवार {d} किमी दूर दो स्थानों से एक-दूसरे की ओर {s1} किमी/घंटा और {s2} किमी/घंटा की चाल से चलते हैं। वे कितने घंटे बाद मिलेंगे?", t_,
              f"Relative speed = {s1} + {s2} = {s1 + s2} km/h; time = {d}/{s1 + s2} = {t_} h.", f"सापेक्ष चाल = {s1} + {s2} = {s1 + s2} किमी/घं; समय = {d}/{s1 + s2} = {t_} घंटे।", " h", " घं", step=1)

    @t
    def chase():
        s1 = R(20, 50)
        s2 = s1 + R(5, 25)
        d = (s2 - s1) * R(2, 8)
        t_ = d // (s2 - s1)
        num_q(bank, rng, f"A car travelling at {s1} km/h is {d} km ahead of a bike travelling at {s2} km/h in the same direction. In how many hours will the bike catch the car?",
              f"{s1} किमी/घं की चाल से चल रही कार {s2} किमी/घं की चाल से उसी दिशा में चल रही बाइक से {d} किमी आगे है। बाइक कार को कितने घंटे में पकड़ लेगी?", t_,
              f"Relative speed = {s2} − {s1} = {s2 - s1} km/h; time = {d}/{s2 - s1} = {t_} h.", f"सापेक्ष चाल = {s2} − {s1} = {s2 - s1} किमी/घं; समय = {d}/{s2 - s1} = {t_} घंटे।", " h", " घं", step=1)

    @t
    def trains_cross():
        for _ in range(200):
            l1, l2 = C([100, 150, 200, 250, 300]), C([100, 150, 200, 250, 300])
            s1, s2 = C([36, 45, 54, 63, 72]), C([36, 45, 54, 63, 72])
            v = Fraction((l1 + l2) * 18, 5 * (s1 + s2))
            if v.denominator == 1 and 3 <= v <= 30:
                break
        else:
            return
        num_q(bank, rng, f"Two trains {l1} m and {l2} m long run in opposite directions at {s1} km/h and {s2} km/h. In how many seconds do they cross each other?",
              f"{l1} मी और {l2} मी लंबी दो रेलगाड़ियाँ विपरीत दिशाओं में {s1} किमी/घं और {s2} किमी/घं की चाल से चलती हैं। वे एक-दूसरे को कितने सेकंड में पार करेंगी?", int(v),
              f"Relative speed = {s1 + s2} km/h = {fmt(float(Fraction((s1 + s2) * 5, 18)))} m/s; time = {l1 + l2}/speed = {int(v)} s.",
              f"सापेक्ष चाल = {s1 + s2} किमी/घं = {fmt(float(Fraction((s1 + s2) * 5, 18)))} मी/से; समय = {l1 + l2}/चाल = {int(v)} से।", " s", " से", step=2)

    @t
    def boat_distance():
        u, v_, t_ = R(8, 20), R(1, 6), R(2, 6)
        if v_ >= u:
            return
        num_q(bank, rng, f"A boat goes at {u} km/h in still water and the stream flows at {v_} km/h. How far does it go downstream in {t_} hours?",
              f"एक नाव स्थिर जल में {u} किमी/घं की चाल से चलती है और धारा की चाल {v_} किमी/घं है। धारा के अनुकूल {t_} घंटे में वह कितनी दूरी तय करेगी?", (u + v_) * t_,
              f"Downstream speed = {u} + {v_} = {u + v_} km/h; distance = {u + v_} × {t_} = {(u + v_) * t_} km.",
              f"धारा के अनुकूल चाल = {u} + {v_} = {u + v_} किमी/घं; दूरी = {u + v_} × {t_} = {(u + v_) * t_} किमी।", " km", " किमी", step=3)

    @t
    def bells():
        a, b, c = C([(6, 8, 12), (10, 15, 20), (12, 18, 24), (9, 12, 15), (8, 12, 20), (15, 20, 30), (14, 21, 28), (16, 24, 36)])
        l = a * b // gcd(a, b)
        l = l * c // gcd(l, c)
        num_q(bank, rng, f"Three bells ring at intervals of {a}, {b} and {c} minutes. If they ring together now, after how many minutes will they ring together again?",
              f"तीन घंटियाँ {a}, {b} और {c} मिनट के अंतराल पर बजती हैं। यदि वे अभी साथ बजीं तो कितने मिनट बाद फिर साथ बजेंगी?", l,
              f"LCM of {a}, {b}, {c} = {l}.", f"{a}, {b}, {c} का ल.स. = {l}।", " minutes", " मिनट", step=6)

    # ---- Number system and algebra ------------------------------------------------
    @t
    def remainder():
        d = R(3, 13)
        N = R(200, 9999)
        num_q(bank, rng, f"What is the remainder when {N} is divided by {d}?", f"{N} को {d} से भाग देने पर शेषफल क्या होगा?", N % d,
              f"{N} = {d} × {N // d} + {N % d}.", f"{N} = {d} × {N // d} + {N % d}।", step=1)

    @t
    def count_multiples():
        m = R(3, 12)
        a = R(10, 60)
        b = a + R(60, 400)
        cnt = b // m - (a - 1) // m
        num_q(bank, rng, f"How many multiples of {m} are there from {a} to {b} (both included)?", f"{a} से {b} तक (दोनों सहित) {m} के कितने गुणज हैं?", cnt,
              f"{b} ÷ {m} gives {b // m} multiples up to {b}; {a - 1} ÷ {m} gives {(a - 1) // m} below {a}. {b // m} − {(a - 1) // m} = {cnt}.",
              f"{b} तक {b // m} गुणज; {a} से पहले {(a - 1) // m}। {b // m} − {(a - 1) // m} = {cnt}।", step=1)

    @t
    def two_digit_count():
        d = R(3, 17)
        cnt = 99 // d - 9 // d
        num_q(bank, rng, f"How many two-digit numbers are divisible by {d}?", f"दो अंकों की कितनी संख्याएँ {d} से विभाज्य हैं?", cnt,
              f"Multiples up to 99: {99 // d}; up to 9: {9 // d}; so {99 // d} − {9 // d} = {cnt}.", f"99 तक गुणज: {99 // d}; 9 तक: {9 // d}; अतः {99 // d} − {9 // d} = {cnt}।", step=1)

    @t
    def linear_eq():
        x, a, b = R(2, 15), R(2, 9), R(1, 25)
        c = a * x + b
        num_q(bank, rng, f"If {a}x + {b} = {c}, what is the value of x?", f"यदि {a}x + {b} = {c} हो तो x का मान क्या है?", x,
              f"{a}x = {c} − {b} = {c - b}, so x = {x}.", f"{a}x = {c} − {b} = {c - b}, अतः x = {x}।", step=1)

    @t
    def sq_identity():
        s_, p = R(5, 15), R(2, 25)
        v = s_ * s_ - 2 * p
        if v <= 0:
            return
        num_q(bank, rng, f"If a + b = {s_} and ab = {p}, what is the value of a² + b²?", f"यदि a + b = {s_} और ab = {p} हो तो a² + b² का मान क्या है?", v,
              f"a² + b² = (a + b)² − 2ab = {s_ * s_} − {2 * p} = {v}.", f"a² + b² = (a + b)² − 2ab = {s_ * s_} − {2 * p} = {v}।", step=2)

    @t
    def diff_squares():
        a = R(30, 99)
        b = R(10, a - 5)
        num_q(bank, rng, f"Find the value of {a}² − {b}².", f"{a}² − {b}² का मान ज्ञात कीजिए।", a * a - b * b,
              f"(a + b)(a − b) = {a + b} × {a - b} = {a * a - b * b}.", f"(a + b)(a − b) = {a + b} × {a - b} = {a * a - b * b}।", step=10)

    @t
    def ap_term():
        a, d, n = R(2, 20), R(2, 9), R(8, 30)
        v = a + (n - 1) * d
        num_q(bank, rng, f"What is the {n}th term of the series {a}, {a + d}, {a + 2 * d}, …?", f"श्रेणी {a}, {a + d}, {a + 2 * d}, … का {n}वाँ पद क्या है?", v,
              f"a + (n − 1)d = {a} + {n - 1} × {d} = {v}.", f"a + (n − 1)d = {a} + {n - 1} × {d} = {v}।", step=d)

    @t
    def ap_sum():
        a, d, n = R(1, 10), R(1, 6), C([8, 10, 12, 14, 16, 20])
        v = n * (2 * a + (n - 1) * d) // 2
        num_q(bank, rng, f"What is the sum of the first {n} terms of the series {a}, {a + d}, {a + 2 * d}, …?", f"श्रेणी {a}, {a + d}, {a + 2 * d}, … के प्रथम {n} पदों का योग क्या है?", v,
              f"S = n/2 × [2a + (n − 1)d] = {n}/2 × {2 * a + (n - 1) * d} = {v}.", f"S = n/2 × [2a + (n − 1)d] = {n}/2 × {2 * a + (n - 1) * d} = {v}।", step=max(3, v // 12))

    @t
    def gp_term():
        a, r, k = R(1, 5), C([2, 3, 4]), R(3, 6)
        v = a * r ** k
        seq = ", ".join(str(a * r ** i) for i in range(4))
        num_q(bank, rng, f"What is the next term after the 4th in the series {seq}, …? (Give the 5th term.)", f"श्रेणी {seq}, … में चौथे पद के बाद का (5वाँ) पद क्या है?", a * r ** 4,
              f"Common ratio = {r}; 5th term = {a * r ** 3} × {r} = {a * r ** 4}.", f"सार्व अनुपात = {r}; 5वाँ पद = {a * r ** 3} × {r} = {a * r ** 4}।", step=r)

    @t
    def fractions():
        for _ in range(60):
            n1, d1, n2, d2 = R(1, 7), C([2, 3, 4, 5, 6, 8]), R(1, 7), C([2, 3, 4, 5, 6, 8])
            if n1 < d1 and n2 < d2:
                break
        op = C(["+", "−"])
        f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
        v = f1 + f2 if op == "+" else f1 - f2
        if v <= 0 or v.denominator == 1:
            return
        wrong = []
        for dn, dd in [(1, 0), (-1, 0), (0, 1), (2, 0), (0, -1), (1, 1)]:
            w = Fraction(v.numerator + dn, v.denominator + dd) if v.denominator + dd > 0 else None
            if w and w != v and w > 0:
                wrong.append(frac_text(w))
        text_q(f"Simplify: {n1}/{d1} {op} {n2}/{d2}", f"सरल कीजिए: {n1}/{d1} {op} {n2}/{d2}", frac_text(v), wrong,
               f"LCM of denominators {d1}, {d2} = {d1 * d2 // gcd(d1, d2)}; the result is {frac_text(v)}.",
               f"हरों {d1}, {d2} का ल.स. = {d1 * d2 // gcd(d1, d2)}; परिणाम {frac_text(v)}।")

    @t
    def square_near_hundred():
        n = R(91, 109)
        if n == 100:
            return
        num_q(bank, rng, f"What is the value of {n}²?", f"{n}² का मान क्या है?", n * n,
              f"{n}² = (100 {'+' if n > 100 else '−'} {abs(n - 100)})² = {n * n}.", f"{n}² = (100 {'+' if n > 100 else '−'} {abs(n - 100)})² = {n * n}।", step=10)

    # ---- Geometry and mensuration -----------------------------------------------
    @t
    def triangle_angles():
        a, b = R(25, 85), R(25, 85)
        if a + b >= 170:
            return
        num_q(bank, rng, f"Two angles of a triangle are {a}° and {b}°. What is the third angle?", f"एक त्रिभुज के दो कोण {a}° और {b}° हैं। तीसरा कोण क्या है?", 180 - a - b,
              f"180° − ({a}° + {b}°) = {180 - a - b}°.", f"180° − ({a}° + {b}°) = {180 - a - b}°।", "°", "°", step=5)

    @t
    def polygon_angle():
        n = C([5, 6, 8, 9, 10, 12, 15, 18, 20])
        v = Fraction((n - 2) * 180, n)
        if v.denominator != 1:
            return
        num_q(bank, rng, f"What is each interior angle of a regular polygon with {n} sides?", f"{n} भुजाओं वाले समबहुभुज का प्रत्येक आंतरिक कोण कितना होता है?", int(v),
              f"(n − 2) × 180°/n = {n - 2} × 180°/{n} = {int(v)}°.", f"(n − 2) × 180°/n = {n - 2} × 180°/{n} = {int(v)}°।", "°", "°", step=6)

    @t
    def pythagoras():
        a, b, c = C([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)])
        k = R(1, 6)
        a, b, c = a * k, b * k, c * k
        if C([True, False]):
            num_q(bank, rng, f"The two sides of a right-angled triangle (other than the hypotenuse) are {a} cm and {b} cm. What is the hypotenuse?",
                  f"एक समकोण त्रिभुज की (कर्ण के अतिरिक्त) दो भुजाएँ {a} सेमी और {b} सेमी हैं। कर्ण कितना है?", c,
                  f"√({a}² + {b}²) = √{a * a + b * b} = {c} cm.", f"√({a}² + {b}²) = √{a * a + b * b} = {c} सेमी।", " cm", " सेमी", step=3)
        else:
            num_q(bank, rng, f"A {c} m long ladder leans against a wall with its foot {a} m from the wall. How high does it reach on the wall?",
                  f"{c} मी लंबी सीढ़ी का निचला सिरा दीवार से {a} मी दूर है। सीढ़ी दीवार पर कितनी ऊँचाई तक पहुँचती है?", b,
                  f"√({c}² − {a}²) = √{c * c - a * a} = {b} m.", f"√({c}² − {a}²) = √{c * c - a * a} = {b} मी।", " m", " मी", step=3)

    @t
    def trapezium():
        a, b, h = R(5, 20), R(8, 30), R(4, 16)
        v = Fraction((a + b) * h, 2)
        if v.denominator != 1:
            return
        num_q(bank, rng, f"The parallel sides of a trapezium are {a} cm and {b} cm and the distance between them is {h} cm. What is its area?",
              f"एक समलंब की समांतर भुजाएँ {a} सेमी और {b} सेमी हैं तथा उनके बीच की दूरी {h} सेमी है। इसका क्षेत्रफल क्या है?", int(v),
              f"½ × ({a} + {b}) × {h} = {int(v)} cm².", f"½ × ({a} + {b}) × {h} = {int(v)} सेमी²।", " cm²", " सेमी²", step=10)

    @t
    def cylinder_sphere():
        r = C([7, 14, 21])
        if C([True, False]):
            h = R(2, 12)
            v = Fraction(22, 7) * r * r * h
            num_q(bank, rng, f"What is the volume of a cylinder of radius {r} cm and height {h} cm? (π = 22/7)", f"{r} सेमी त्रिज्या और {h} सेमी ऊँचाई वाले बेलन का आयतन क्या है? (π = 22/7)", int(v),
                  f"πr²h = 22/7 × {r}² × {h} = {int(v)} cm³.", f"πr²h = 22/7 × {r}² × {h} = {int(v)} सेमी³।", " cm³", " सेमी³", step=max(10, int(v) // 10))
        else:
            v = Fraction(88, 7) * r * r
            num_q(bank, rng, f"What is the surface area of a sphere of radius {r} cm? (π = 22/7)", f"{r} सेमी त्रिज्या वाले गोले का पृष्ठीय क्षेत्रफल क्या है? (π = 22/7)", int(v),
                  f"4πr² = 4 × 22/7 × {r}² = {int(v)} cm².", f"4πr² = 4 × 22/7 × {r}² = {int(v)} सेमी²।", " cm²", " सेमी²", step=max(10, int(v) // 10))

    @t
    def circle_circumference():
        r = C([7, 14, 21, 28, 35])
        v = 44 * r // 7
        num_q(bank, rng, f"What is the circumference of a circle of radius {r} cm? (π = 22/7)", f"{r} सेमी त्रिज्या वाले वृत्त की परिधि क्या है? (π = 22/7)", v,
              f"2πr = 2 × 22/7 × {r} = {v} cm.", f"2πr = 2 × 22/7 × {r} = {v} सेमी।", " cm", " सेमी", step=6)

    # ---- Trigonometry and data ----------------------------------------------------
    TRIG = [("sin 30°", "1/2"), ("cos 60°", "1/2"), ("sin 90°", "1"), ("cos 0°", "1"), ("tan 45°", "1"), ("sin 0°", "0"), ("cos 90°", "0"),
            ("sin 45°", "1/√2"), ("cos 45°", "1/√2"), ("sin 60°", "√3/2"), ("cos 30°", "√3/2"), ("tan 30°", "1/√3"), ("tan 60°", "√3"),
            ("sin 30° + cos 60°", "1"), ("sin²45° + cos²45°", "1"), ("tan 45° × cos 0°", "1"), ("2 sin 30° × cos 60°", "1/2")]
    POOL = ["0", "1/2", "1", "1/√2", "√3/2", "1/√3", "√3", "2", "√2"]

    @t
    def trig_value():
        name, ans = C(TRIG)
        wrong = [w for w in POOL if w != ans]
        text_q(f"What is the value of {name}?", f"{name} का मान क्या है?", ans, wrong, f"{name} = {ans}.", f"{name} = {ans}।")

    @t
    def di_percent():
        for _ in range(60):
            p1, p2, p3 = C([20, 25, 30, 40, 10]), C([20, 25, 30, 40, 10, 35]), 0
            p3 = 100 - p1 - p2
            if p3 > 0 and len({p1, p2, p3}) == 3:
                break
        else:
            return
        T = R(2, 12) * 100
        x, y, z = T * p1 // 100, T * p2 // 100, T * p3 // 100
        if x + y + z != T:
            return
        pick = C([(1, "A", x, p1), (2, "B", y, p2), (3, "C", z, p3)])
        _, name, cnt, pc = pick
        num_q(bank, rng, f"A school has classes A, B and C with {x}, {y} and {z} students respectively. What percent of all students are in class {name}?",
              f"एक विद्यालय की कक्षाओं A, B और C में क्रमशः {x}, {y} और {z} विद्यार्थी हैं। कक्षा {name} में सभी विद्यार्थियों का कितना प्रतिशत है?", pc,
              f"Total = {T}; {cnt}/{T} × 100 = {pc}%.", f"कुल = {T}; {cnt}/{T} × 100 = {pc}%।", "%", "%", step=5)

    @t
    def di_difference():
        T = R(3, 12) * 100
        p1, p2 = C([(40, 25), (50, 30), (60, 20), (35, 15), (45, 25)])
        a, b = T * p1 // 100, T * p2 // 100
        num_q(bank, rng, f"In a survey of {T} people, {p1}% like tea and {p2}% like coffee. How many more people like tea than coffee?",
              f"{T} लोगों के सर्वेक्षण में {p1}% चाय और {p2}% कॉफ़ी पसंद करते हैं। चाय पसंद करने वाले कॉफ़ी पसंद करने वालों से कितने अधिक हैं?", a - b,
              f"Tea = {a}, coffee = {b}; difference = {a - b}.", f"चाय = {a}, कॉफ़ी = {b}; अंतर = {a - b}।", step=max(5, (a - b) // 6))
