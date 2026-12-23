"""Shared helpers for building multiple-choice questions."""
import json
import random
import re


def T(en, hi=None):
    """Bilingual text; Hindi falls back to English when not given."""
    return {"en": en, "hi": en if hi is None else hi}


# Words that the fact tables put after "A {a}" / "is a {b}" and that need "an" (or, after "an", need "a").
_NEEDS_AN = "overhanging|indirect|audio|image|excel|anti-tank|indigenous|anemometer|ammeter|odometer|altimeter"
_NEEDS_A = "rectifier|super passage"


def _ordinal(m):
    n = int(m.group(1))
    return m.group(1) + ("th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def _tidy_text(s):
    """Grammar slips that come from filling numbers and words into a sentence template."""
    s = re.sub(r"\b(\d+)(?:st|nd|rd|th)\b", _ordinal, s)
    s = re.sub(r"(?<![\d.,/:^-])\b1 (day|hour|week|month|year|minute|cylinder)s\b", r"1 \1", s)
    s = re.sub(rf"\b([Aa]) (?=(?i:{_NEEDS_AN})\b)", r"\1n ", s)
    s = re.sub(rf"\b([Aa])n (?=(?:{_NEEDS_A})\b)", r"\1 ", s)
    return s.replace("D.C..", "D.C.")


def tidy(value):
    """_tidy_text on every string of a finished question or study topic. It runs after ids, option
    order and repeats have been settled, so it changes the wording only."""
    if isinstance(value, str):
        return _tidy_text(value)
    if isinstance(value, list):
        return [tidy(v) for v in value]
    if isinstance(value, dict):
        return {k: tidy(v) for k, v in value.items()}
    return value


def _norm(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, (tuple, list)):
        return T(x[0], x[1])
    return T(str(x))


def _key(t):
    return t["en"].strip().lower() + "|" + t["hi"].strip()


class Bank:
    """Collects questions for one subject; skips duplicates and weak options."""

    def __init__(self, subject, prefix):
        self.subject = subject
        self.prefix = prefix
        self.items = []
        self.topics = []  # "fact file" study topics built from the same tables
        self.area = None  # id from areas.py stamped on the questions added next
        self.district = None  # district id (uk_districts.py) stamped likewise
        self._seen = set()

    def topic(self, tid, title_en, title_hi, sections, intro=None):
        """Add a study-notes topic made of tables.
        sections: [(heading_en, heading_hi, [(col_en, col_hi), ...], rows)]
        Each row is flat (en, hi, en, hi, ...) or (en, hi, value) where value is the same in both."""
        en, hi = [], []
        if intro:
            en.append(intro[0])
            hi.append(intro[1])
        for s_en, s_hi, headers, rows in sections:
            n = len(headers)
            en += [f"## {s_en}", "| " + " | ".join(h[0] for h in headers) + " |", "|" + "---|" * n]
            hi += [f"## {s_hi}", "| " + " | ".join(h[1] for h in headers) + " |", "|" + "---|" * n]
            for r in rows:
                r = list(r)
                if len(r) == 2 * n - 1:  # last column has one value for both languages
                    r.append(r[-1])
                en.append("| " + " | ".join(str(r[2 * i]) for i in range(n)) + " |")
                hi.append("| " + " | ".join(str(r[2 * i + 1]) for i in range(n)) + " |")
        self.topics.append({"id": f"facts_{tid}", "title": T(title_en, title_hi), "content": T("\n".join(en), "\n".join(hi))})

    def add(self, rng, q_en, q_hi, correct, wrong, exp_en, exp_hi, difficulty=1, why=None, visual=None):
        """why: optional {option key: T(...)} saying why a wrong option is wrong
        (usually the fact that option really belongs to)."""
        correct = _norm(correct)
        keys = {_key(correct)}
        pool = []
        for w in wrong:
            w = _norm(w)
            k = _key(w)
            if k not in keys and w["en"].strip():
                keys.add(k)
                pool.append(w)
        if len(pool) < 3:
            return False
        # "visual" is the figure or table; the same words about another figure are another question.
        sig = (q_en.strip().lower(), _key(correct), json.dumps(visual, sort_keys=True))
        if sig in self._seen:
            return False
        self._seen.add(sig)
        options = [correct] + rng.sample(pool, 3)
        rng.shuffle(options)
        why_list = None
        if why:
            why_list = [None if o is correct else why.get(_key(o)) for o in options]
            if not any(why_list):
                why_list = None
        self.items.append({
            "id": f"{self.prefix}{len(self.items) + 1:04d}",
            "subject": self.subject,
            "difficulty": difficulty,
            "q": T(q_en, q_hi),
            "options": options,
            "answer": options.index(correct),
            "explanation": T(exp_en, exp_hi),
            **({"area": self.area} if self.area else {}),
            **({"district": self.district} if self.district else {}),
            **({"why": why_list} if why_list else {}),
            **(visual or {}),
        })
        return True

    def add_drawn(self, rng, q_en, q_hi, drawings, exp_en, exp_hi, difficulty=1, visual=None):
        """A question whose four options are drawings; drawings[0] is the right one.
        "<ans>" in the explanation becomes the right option's name."""
        marks = [json.dumps(d, sort_keys=True) for d in drawings]
        sig = (q_en.strip().lower(), marks[0], json.dumps(visual, sort_keys=True))
        if len(set(marks)) != 4 or sig in self._seen:
            return False
        self._seen.add(sig)
        order = rng.sample(range(4), 4)
        answer = order.index(0)
        letter = "ABCD"[answer]
        self.items.append({
            "id": f"{self.prefix}{len(self.items) + 1:04d}",
            "subject": self.subject,
            "difficulty": difficulty,
            "q": T(q_en, q_hi),
            "options": [T(f"Figure {c}", f"आकृति {c}") for c in "ABCD"],
            "answer": answer,
            "explanation": T(exp_en.replace("<ans>", f"Figure {letter}"), exp_hi.replace("<ans>", f"आकृति {letter}")),
            **({"area": self.area} if self.area else {}),
            "of": [drawings[i] for i in order],
            **(visual or {}),
        })
        return True

    def pairs(self, rng, rows, q_en, q_hi, exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।"):
        """rows: (a_en, a_hi, b_en, b_hi). Asks about a, answer b; wrong = other b's.
        Templates may use {a} {ah} {b} {bh}."""
        answers = [(r[2], r[3]) for r in rows]
        why = _why(rows, 2, exp_en, exp_hi)
        for a, ah, b, bh in rows:
            wrong = [x for x in answers if x[0] != b]
            f = dict(a=a, ah=ah, b=b, bh=bh)
            self.add(rng, q_en.format(**f), q_hi.format(**f), (b, bh), wrong,
                     exp_en.format(**f), exp_hi.format(**f), why=why)

    def reverse_pairs(self, rng, rows, q_en, q_hi, exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।"):
        """Same rows, asking 'which a goes with b'; wrong = a's with a different b."""
        why = _why(rows, 0, exp_en, exp_hi)
        for a, ah, b, bh in rows:
            wrong = [(r[0], r[1]) for r in rows if r[2] != b]
            f = dict(a=a, ah=ah, b=b, bh=bh)
            self.add(rng, q_en.format(**f), q_hi.format(**f), (a, ah), wrong,
                     exp_en.format(**f), exp_hi.format(**f), why=why)


def _why(rows, col, exp_en, exp_hi):
    """Option key -> the fact that option belongs to (first row that has it)."""
    out = {}
    for a, ah, b, bh in rows:
        k = _key(_norm((a, ah) if col == 0 else (b, bh)))
        if k not in out:
            f = dict(a=a, ah=ah, b=b, bh=bh)
            out[k] = T(exp_en.format(**f), exp_hi.format(**f))
    return out


def fmt(n):
    """12.0 -> '12', 12.5 -> '12.5', 1234 -> '1,234'."""
    if abs(n - round(n)) < 1e-9:
        return f"{int(round(n)):,}"
    return f"{n:,.2f}".rstrip("0").rstrip(".")


def near(ans, rng, step=None, count=6, positive=True):
    """Plausible wrong numbers around ans."""
    step = step or max(1, round(abs(ans) * 0.1)) or 1
    out = set()
    for k in (1, 2, 3, -1, -2, -3, 4, -4, 5):
        v = ans + k * step
        if (not positive or v > 0) and v != ans:
            out.add(v)
    for f in (0.5, 1.5, 2):
        v = ans * f
        if v != ans and (not positive or v > 0):
            out.add(round(v, 2))
    vals = list(out)
    rng.shuffle(vals)
    return vals[: max(count, 3)]


def new_rng(name):
    return random.Random(f"uk-exam-prep:{name}")
