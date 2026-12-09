"""Corrects OCR spelling slips in the bundled past papers (assets/content/pyq).
Run after extract.py; safe to run again. Writes build/pyq_spellfix_log.json
listing every change so it can be reviewed."""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spell  # noqa: E402

CORRECTIONS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "corrections.json"), encoding="utf-8"))
PYQ = os.path.join(spell.ROOT, "assets", "content", "pyq")
LOG = os.path.join(spell.ROOT, "build", "pyq_spellfix_log.json")


def _fields(q):
    """Every {en, hi} text of a question (the stem and the four options)."""
    yield q["q"]
    for o in q["options"]:
        yield o


INLINE_OPTIONS = re.compile(r"\(A\).*\(B\)", re.S)
BOILERPLATE = re.compile(r"सही उत्तर|correct answer|एक ही सही|उत्तर है")


def keyed_papers():
    """Papers with an answer sheet: their questions are kept even when the scan lost the first words,
    because the sheet holds the corrected text (answers.py only uses it for the right question)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "answer_keys.json")
    try:
        return set(json.load(open(path, encoding="utf-8"))["papers"])
    except (OSError, ValueError, KeyError):
        return set()


def broken(q, keyed=False):
    """True for questions the parser could not separate cleanly: the options
    printed inside the stem, an instruction line read as an option, or an
    option that has swallowed the next question."""
    stem = q["q"]["en"] + " " + q["q"]["hi"]
    if INLINE_OPTIONS.search(stem):
        return True
    if not keyed and re.match(r"[a-z]", q["q"]["en"].strip()):  # the first words were not read
        return True
    for o in q["options"]:
        if BOILERPLATE.search(o["en"] + " " + o["hi"]) or max(len(o["en"]), len(o["hi"])) > 200:
            return True
    return False


def tidy(papers, index_path):
    """Drops broken questions and keeps the index counts in step."""
    index = json.load(open(index_path, encoding="utf-8"))
    by_id = {e["id"]: e for e in index}
    dropped = 0
    keyed = keyed_papers()
    for f, p in papers.items():
        keep = [q for q in p["questions"] if not broken(q, p["id"] in keyed)]
        n = len(p["questions"]) - len(keep)
        if n:
            dropped += n
            p["questions"] = keep
            e = by_id.get(p["id"])
            if e is not None:
                e["count"] = len(keep)
                e["skipped"] = e.get("skipped", 0) + n
            p["skipped"] = p.get("skipped", 0) + n
    open(index_path, "w", encoding="utf-8").write(json.dumps(index, ensure_ascii=False, indent=1))
    return dropped


def main():
    files = [f for f in sorted(glob.glob(os.path.join(PYQ, "*.json"))) if not f.endswith("index.json")]
    papers = {f: json.load(open(f, encoding="utf-8")) for f in files}
    dropped = tidy(papers, os.path.join(PYQ, "index.json"))
    for f, p in papers.items():
        open(f, "w", encoding="utf-8").write(json.dumps(p, ensure_ascii=False, separators=(",", ":")))
    en, hi = collections.Counter(), collections.Counter()
    for p in papers.values():
        for q in p["questions"]:
            for t in spell._texts(list(_fields(q))):
                for w in spell.EN_TOKEN.findall(t):
                    en[w.lower()] += 1
                for w in spell.HI_TOKEN.findall(t):
                    hi[spell.norm_hi(w)] += 1
    sp = spell.Speller(en, hi)
    cache_en, cache_hi, log = {}, {}, collections.Counter()

    split_word = re.compile(r"\b([A-Za-z]{1,5}) ([A-Za-z]{3,12})\b")
    unit_fix = re.compile(r"(?<=\d)(\s?)(" + "|".join(map(re.escape, CORRECTIONS["units_after_number"])) + r")\b")

    def join_split(m):
        a, b = m.group(1), m.group(2)
        joined = a + b
        if f"{a} {b}" in CORRECTIONS["joins"]:
            log[("en", f"{a} {b}", CORRECTIONS["joins"][f"{a} {b}"])] += 1
            return CORRECTIONS["joins"][f"{a} {b}"]
        known = lambda w: w.lower() in sp.en_dict or w.lower() in sp.app_en  # noqa: E731
        # a lone capital letter cut off a word ("K umaun"), or two fragments that are no words
        if b[0].islower() and len(joined) >= 5 and known(joined) and b.lower() not in sp.en_dict and (len(a) == 1 or (not known(a) and not known(b))):
            log[("en", f"{a} {b}", joined)] += 1
            return joined
        return m.group(0)

    def fix_text(text):
        for bad, good in CORRECTIONS.get("text_fixes", {}).items():
            text = text.replace(bad, good)
        text = split_word.sub(join_split, text)

        def hi_sub(m):
            w = spell.norm_hi(m.group(0))
            if w not in cache_hi:
                cache_hi[w] = CORRECTIONS["hi"].get(w) or spell.fix_hindi(sp, w)
            c = cache_hi[w]
            if c:
                log[("hi", w, c)] += 1
            return c or m.group(0)

        def en_sub(m):
            w = m.group(0)
            first = not text[:m.start()].strip()
            key = (w, first)
            if key not in cache_en:
                fixed = CORRECTIONS["en"].get(w.lower())
                if fixed and w[0].isupper() and not w.isupper():
                    fixed = fixed[0].upper() + fixed[1:]
                cache_en[key] = fixed or spell.fix_english(sp, w, first)
            c = cache_en[key]
            if c:
                log[("en", w, c)] += 1
            return c or w

        text = spell.HI_TOKEN.sub(hi_sub, text)
        text = text.replace("ः:", "ः")  # a colon after a visarga is the same mark read twice
        text = spell.EN_TOKEN.sub(en_sub, text)
        return unit_fix.sub(lambda m: m.group(1) + CORRECTIONS["units_after_number"][m.group(2)], text)

    changed = 0
    for f, p in papers.items():
        touched = False
        for q in p["questions"]:
            for d in _fields(q):
                for lang in ("en", "hi"):
                    if isinstance(d.get(lang), str):
                        new = fix_text(d[lang])
                        if new != d[lang]:
                            d[lang] = new
                            touched = True
        if touched:
            changed += 1
            open(f, "w", encoding="utf-8").write(json.dumps(p, ensure_ascii=False, separators=(",", ":")))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    rows = sorted(([k[0], k[1], k[2], n] for k, n in log.items()), key=lambda r: -r[3])
    json.dump(rows, open(LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"tidy: {dropped} broken questions dropped")
    print(f"spellfix: {sum(log.values())} words corrected ({len(rows)} different) in {changed} papers; log: {LOG}")


if __name__ == "__main__":
    main()
