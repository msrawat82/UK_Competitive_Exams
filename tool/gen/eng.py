"""Helpers shared by the engineering question banks (civil, electrical, mechanical)."""
from .common import fmt, near


def F(a_en, a_hi, value):
    """A row whose answer is the same in both languages (formula, number, code)."""
    return (a_en, a_hi, value, value)


def group(bank, rng, tid, title_en, title_hi, rows, q_en, q_hi, exp_en="{a}: {b}.", exp_hi="{ah}: {bh}।",
          reverse=None, head=("Item", "विषय"), val=("Value", "मान"), area=None):
    """Adds questions from fact rows and a study-notes table built from the same rows.

    rows: (a_en, a_hi, b_en, b_hi). `reverse` = (q_en, q_hi) also asks which item matches
    an answer (only for rows whose answers differ from each other)."""
    bank.area = area
    bank.pairs(rng, rows, q_en, q_hi, exp_en, exp_hi)
    if not hasattr(bank, "groups"):
        bank.groups = []
    bank.groups.append((rows, head, val))  # reused for match/statement formats
    if reverse:
        bank.reverse_pairs(rng, rows, reverse[0], reverse[1], exp_en, exp_hi)
    bank.topic(tid, title_en, title_hi, [(title_en, title_hi, [head, val], [tuple(r) for r in rows])])


def facts(bank, rng, tid, title_en, title_hi, items, head=("Question", "प्रश्न"), val=("Answer", "उत्तर")):
    """Single facts with hand-picked wrong options (and a study table built from them).

    items: (q_en, q_hi, right, [three or more wrong], exp_en, exp_hi). Each answer is a
    string (same in both languages) or an (en, hi) pair."""
    bank.area = None
    rows = []
    for q_en, q_hi, right, wrong, exp_en, exp_hi in items:
        bank.add(rng, q_en, q_hi, right, wrong, exp_en, exp_hi)
        r = right if isinstance(right, tuple) else (right, right)
        rows.append((q_en.rstrip("?:. "), q_hi.rstrip("?:. "), r[0], r[1]))
    bank.topic(tid, title_en, title_hi, [(title_en, title_hi, [head, val], rows)])


def num(bank, rng, q_en, q_hi, ans, unit="", exp_en="", exp_hi="", step=None, unit_hi=None, positive=True):
    """A numeric question; wrong options are plausible nearby numbers."""
    unit_hi = unit if unit_hi is None else unit_hi
    wrong = [(f"{fmt(v)}{unit}", f"{fmt(v)}{unit_hi}") for v in near(ans, rng, step, positive=positive)]
    return bank.add(rng, q_en, q_hi, (f"{fmt(ans)}{unit}", f"{fmt(ans)}{unit_hi}"), wrong, exp_en, exp_hi)
