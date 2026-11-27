"""Exam-style question formats built from the same verified fact tables.

Real UKPSC/UKSSSC papers mix plain recall with multi-statement questions,
match-the-list, chronological order, "which is NOT" and assertion–reason
questions. Each helper here turns fact rows (a, a_hi, b, b_hi) into one of
those formats, so the answer is still the fact in the table.
"""
import itertools

from .common import T, _key, _norm

STMT2 = [("1 only", "केवल 1"), ("2 only", "केवल 2"), ("Both 1 and 2", "1 और 2 दोनों"), ("Neither 1 nor 2", "न तो 1 और न ही 2")]
TRUTH2 = [(1, 0), (0, 1), (1, 1), (0, 0)]
STMT3 = [("1 and 2 only", "केवल 1 और 2"), ("2 and 3 only", "केवल 2 और 3"), ("1 and 3 only", "केवल 1 और 3"), ("1, 2 and 3", "1, 2 और 3")]
TRUTH3 = [(1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]
AR = [("Both A and R are true, and R is the correct explanation of A", "A और R दोनों सही हैं तथा R, A की सही व्याख्या है"),
      ("Both A and R are true, but R is not the correct explanation of A", "A और R दोनों सही हैं, परंतु R, A की सही व्याख्या नहीं है"),
      ("A is true, but R is false", "A सही है, परंतु R गलत है"),
      ("A is false, but R is true", "A गलत है, परंतु R सही है")]


def _rows(rows):
    out = []
    for r in rows:
        r = tuple(r)
        if len(r) == 3:  # (a_en, a_hi, value) – the same value in both languages
            r = (r[0], r[1], r[2], r[2])
        out.append(r)
    return out


def _false_b(rng, row, rows, truth):
    """Another row's answer that is NOT true for this row's subject."""
    a = row[0]
    choices = [(r[2], r[3]) for r in rows if _key(_norm((r[2], r[3]))) != _key(_norm((row[2], row[3])))
               and (a, r[2]) not in truth]
    return rng.choice(choices) if choices else None


def statements(bank, rng, rows, tmpl_en, tmpl_hi, intro_en, intro_hi, count, area=None):
    """'Consider the following statements' questions. tmpl uses {a} {ah} {b} {bh}."""
    rows = _rows(rows)
    truth = {(r[0], r[2]) for r in rows}
    if len(rows) < 4:
        return 0
    made = 0
    for k in range(count * 3):
        if made >= count:
            break
        three = len(rows) >= 6 and k % 2 == 1
        picks = rng.sample(rows, 3 if three else 2)
        if len({p[0] for p in picks}) < len(picks):
            continue
        pattern = rng.choice(TRUTH3 if three else TRUTH2)
        lines_en, lines_hi, exp_en, exp_hi = [], [], [], []
        ok = True
        for i, (row, true) in enumerate(zip(picks, pattern), 1):
            b = (row[2], row[3]) if true else _false_b(rng, row, rows, truth)
            if b is None:
                ok = False
                break
            f = dict(a=row[0], ah=row[1], b=b[0], bh=b[1])
            lines_en.append(f"{i}. " + tmpl_en.format(**f))
            lines_hi.append(f"{i}. " + tmpl_hi.format(**f))
            g = dict(a=row[0], ah=row[1], b=row[2], bh=row[3])
            exp_en.append(f"{i} {'is correct' if true else 'is wrong'}: " + tmpl_en.format(**g))
            exp_hi.append(f"{i} {'सही' if true else 'गलत'}: " + tmpl_hi.format(**g))
        if not ok:
            continue
        opts = STMT3 if three else STMT2
        idx = (TRUTH3 if three else TRUTH2).index(pattern)
        q_en = f"{intro_en}\n" + "\n".join(lines_en) + "\nWhich of the statements given above is/are correct?"
        q_hi = f"{intro_hi}\n" + "\n".join(lines_hi) + "\nउपर्युक्त में से कौन-सा/से कथन सही है/हैं?"
        bank.area = area
        if bank.add(rng, q_en, q_hi, opts[idx], [o for j, o in enumerate(opts) if j != idx], " ".join(exp_en), " ".join(exp_hi)):
            made += 1
    return made


def match(bank, rng, rows, head1, head2, count, area=None):
    """'Match List-I with List-II' questions with code options."""
    rows = _rows(rows)
    if len(rows) < 4:
        return 0
    made = 0
    letters = "ABCD"
    for _ in range(count * 3):
        if made >= count:
            break
        picks = rng.sample(rows, 4)
        if len({_key(_norm((p[2], p[3]))) for p in picks}) < 4 or len({p[0] for p in picks}) < 4:
            continue
        order = list(range(4))
        rng.shuffle(order)  # position in List-II of each List-I item
        list2 = [None] * 4
        for i, pos in enumerate(order):
            list2[pos] = picks[i]
        code = lambda perm: ", ".join(f"{letters[i]}-{perm[i] + 1}" for i in range(4))  # noqa: E731
        right = code(order)
        others = [p for p in itertools.permutations(range(4)) if list(p) != order]
        rng.shuffle(others)
        wrong = [code(p) for p in others[:3]]
        l1_en = "\n".join(f"{letters[i]}. {p[0]}" for i, p in enumerate(picks))
        l1_hi = "\n".join(f"{letters[i]}. {p[1]}" for i, p in enumerate(picks))
        l2_en = "\n".join(f"{i + 1}. {p[2]}" for i, p in enumerate(list2))
        l2_hi = "\n".join(f"{i + 1}. {p[3]}" for i, p in enumerate(list2))
        q_en = f"Match List-I ({head1[0]}) with List-II ({head2[0]}):\nList-I\n{l1_en}\nList-II\n{l2_en}"
        q_hi = f"सूची-I ({head1[1]}) को सूची-II ({head2[1]}) से सुमेलित कीजिए:\nसूची-I\n{l1_hi}\nसूची-II\n{l2_hi}"
        exp_en = "; ".join(f"{p[0]} – {p[2]}" for p in picks) + "."
        exp_hi = "; ".join(f"{p[1]} – {p[3]}" for p in picks) + "।"
        bank.area = area
        if bank.add(rng, q_en, q_hi, (right, right), [(w, w) for w in wrong], exp_en, exp_hi):
            made += 1
    return made


def chronology(bank, rng, items, count, area=None, label=("chronological order (earliest first)", "कालानुक्रम (सबसे पहले से)")):
    """Arrange 4 dated items. items: (name_en, name_hi, sortable value, shown value)."""
    items = [i for i in items]
    if len(items) < 4:
        return 0
    made = 0
    for _ in range(count * 4):
        if made >= count:
            break
        picks = rng.sample(items, 4)
        if len({p[2] for p in picks}) < 4:
            continue
        order = sorted(range(4), key=lambda i: picks[i][2])
        right = ", ".join(str(i + 1) for i in order)
        perms = [", ".join(str(i + 1) for i in p) for p in itertools.permutations(range(4))]
        wrong = [p for p in perms if p != right]
        rng.shuffle(wrong)
        q_en = f"Arrange the following in {label[0]}:\n" + "\n".join(f"{i + 1}. {p[0]}" for i, p in enumerate(picks))
        q_hi = f"निम्नलिखित को {label[1]} में व्यवस्थित कीजिए:\n" + "\n".join(f"{i + 1}. {p[1]}" for i, p in enumerate(picks))
        exp_en = "; ".join(f"{picks[i][0]} ({picks[i][3]})" for i in order) + "."
        exp_hi = "; ".join(f"{picks[i][1]} ({picks[i][3]})" for i in order) + "।"
        bank.area = area
        if bank.add(rng, q_en, q_hi, (right, right), [(w, w) for w in wrong[:3]], exp_en, exp_hi):
            made += 1
    return made


def not_in_group(bank, rng, rows, q_en, q_hi, count, area=None,
                 exp=("{o} does not belong here; the others are {b}.", "{oh} इस वर्ग में नहीं है; शेष सभी {bh} हैं।")):
    """'Which of the following is NOT …' – three members of a group and one outsider.
    q templates use {b} {bh} (the group)."""
    rows = _rows(rows)
    groups = {}
    for r in rows:
        groups.setdefault((r[2], r[3]), []).append((r[0], r[1]))
    made = 0
    for (b, bh), members in groups.items():
        if len(members) < 3:
            continue
        outsiders = [(r[0], r[1]) for r in rows if (r[2], r[3]) != (b, bh) and r[0] not in {m[0] for m in members}]
        for _ in range(min(count, 3)):
            if not outsiders or made >= count:
                break
            out = rng.choice(outsiders)
            ins = rng.sample(members, 3)
            f = dict(b=b, bh=bh, o=out[0], oh=out[1])
            bank.area = area
            if bank.add(rng, q_en.format(**f), q_hi.format(**f), out, ins, exp[0].format(**f), exp[1].format(**f)):
                made += 1
    return made


def assertion_reason(bank, rng, items, area=None):
    """items: (A_en, A_hi, R_en, R_hi, answer index 0-3, explanation en, hi)."""
    for a_en, a_hi, r_en, r_hi, ans, e_en, e_hi in items:
        q_en = f"Assertion (A): {a_en}\nReason (R): {r_en}\nChoose the correct option:"
        q_hi = f"अभिकथन (A): {a_hi}\nकारण (R): {r_hi}\nसही विकल्प चुनिए:"
        bank.area = area
        bank.add(rng, q_en, q_hi, AR[ans], [o for j, o in enumerate(AR) if j != ans], e_en, e_hi)


def ordered(bank, rng, items, label_en, label_hi, count, area=None, descending=False):
    """Arrange items by a number (census figures etc.). items: (name_en, name_hi, value)."""
    rows = [(n, nh, v, f"{v:,}" if isinstance(v, int) else str(v)) for n, nh, v in items]
    if descending:
        rows = [(n, nh, -v, s) for n, nh, v, s in rows]
    return chronology(bank, rng, rows, count, area, (label_en, label_hi))


def mixed(bank, rng, pool, intro_en, intro_hi, count, area=None, tail=None):
    """'Consider the following statements' from entries that each carry a true
    and a false version: (true_en, true_hi, false_en, false_hi, note_en, note_hi).
    Two or three different entries are picked and each is shown in its true or
    its false version; the answer is the set of true ones."""
    tail = tail or ("Which of the statements given above is/are correct?", "उपर्युक्त में से कौन-सा/से कथन सही है/हैं?")
    pool = list(pool)
    if len(pool) < 4:
        return 0
    made = 0
    for k in range(count * 4):
        if made >= count:
            break
        three = len(pool) >= 6 and k % 2 == 1
        picks = rng.sample(pool, 3 if three else 2)
        pattern = rng.choice(TRUTH3 if three else TRUTH2)
        lines_en, lines_hi, exp_en, exp_hi = [], [], [], []
        for i, (e, true) in enumerate(zip(picks, pattern), 1):
            lines_en.append(f"{i}. " + (e[0] if true else e[2]))
            lines_hi.append(f"{i}. " + (e[1] if true else e[3]))
            note_en = e[4] if len(e) > 4 and e[4] else e[0]
            note_hi = e[5] if len(e) > 5 and e[5] else e[1]
            exp_en.append(f"{i} {'is correct' if true else 'is wrong'}: {note_en}")
            exp_hi.append(f"{i} {'सही' if true else 'गलत'}: {note_hi}")
        opts = STMT3 if three else STMT2
        idx = (TRUTH3 if three else TRUTH2).index(pattern)
        q_en = f"{intro_en}\n" + "\n".join(lines_en) + f"\n{tail[0]}"
        q_hi = f"{intro_hi}\n" + "\n".join(lines_hi) + f"\n{tail[1]}"
        bank.area = area
        if bank.add(rng, q_en, q_hi, opts[idx], [o for j, o in enumerate(opts) if j != idx], " ".join(exp_en), " ".join(exp_hi)):
            made += 1
    return made


def same_language(bank, start, lang="hi"):
    """For subjects taught in one language (Hindi): make the English view show
    the same text, including the options and explanations, so the question
    never mixes two languages."""
    other = "en" if lang == "hi" else "hi"
    for q in bank.items[start:]:
        q["q"][other] = q["q"][lang]
        for o in q["options"]:
            o[other] = o[lang]
        q["explanation"][other] = q["explanation"][lang]
        for w in q.get("why") or []:
            if w:
                w[other] = w[lang]


__all__ = ["statements", "match", "chronology", "not_in_group", "assertion_reason", "ordered", "mixed", "same_language", "T"]
