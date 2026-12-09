"""Applies tool/pyq/answer_keys.json to assets/content/pyq/ (standard library only).

For every paper in the key file it replaces each question's text and options with the
corrected text, adds the official answer ("a": 0-3), marks questions the commission
cancelled ("x": "cancelled") or that have no key ("x": "nokey"), and updates
index.json (count = questions that can be scored, plus "keyed", "cancelled", "nokey").

Safe to run again and again.  tool/pyq/extract.py runs it after the spelling fixes, so
`./dev.sh pyq` never loses the answers.  Create the key file with import_answers.py.
"""
import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PYQ = HERE.parent.parent / "assets" / "content" / "pyq"
KEYS = HERE / "answer_keys.json"
TRANSLATIONS = HERE / "translations"
DEVANAGARI = re.compile(r"[\u0900-\u097F]")

# Titles the scan read badly or only as "Question paper", fixed by hand from the paper itself
# (the question numbers and subjects show which paper each is).  value = id of a paper whose
# title is reused, minutes.
TITLE_FROM = {
    "ukpsc_upper_pcs_2025_cbbf8c_p2": ("ukpsc_upper_pcs_2024_b2a801", 120),  # 149 questions: General Studies
    "ukpsc_upper_pcs_2012_508c0c_p2": ("ukpsc_upper_pcs_2024_dba786", 120),  # 99 questions: General Aptitude
    "ukpsc_lower_pcs_2010_befd66": ("ukpsc_lower_pcs_2024_1b886d_p1", 120),  # title was read as "General Aptitt'De Test"
}


def norm(text):
    return re.sub(r"[^a-z0-9\u0900-\u097f]", "", (text or "").lower())


def same_question(q, k):
    """True when the key entry `k` was made for the extracted question `q`.  Keys are by question
    number, and reading the scan better can renumber or re-cut things, so the text is checked too:
    the question now at that number is compared with `k["src"]`, the text of the question as the
    answer sheet first showed it (before anyone corrected it).  Without this check an answer
    could land on a different question."""
    src = k.get("src")
    if src:
        def forms(en, hi):  # the sheet shows Hindi first, then English; a one-language text shows once
            return [norm(hi + en), norm(en + hi), norm(en), norm(hi)]

        def best(s, candidates, size):
            return max(difflib.SequenceMatcher(None, s, c[:size]).ratio() for c in candidates if c)

        sq = src["q"]
        stems = forms(q["q"]["en"], q["q"]["hi"])
        stem_ok = bool(sq) and (
            any(len(sq) > 8 and (sq[:60] in c or sq[-60:] in c) for c in stems)
            or best(sq, stems, len(sq) + 40) >= 0.7)
        opts = [forms(o["en"], o["hi"]) for o in q["options"]]
        joined = ["".join(o[i] for o in opts) for i in range(4)]
        opt_ok = bool(src["o"]) and best(src["o"], joined, 400) >= 0.5
        return stem_ok and opt_ok
    def stems(x):
        return {norm(x["q"]["en"]), norm(x["q"]["hi"])} - {""}
    a, b = stems(q), stems(k)
    ok = False
    for s in a:
        for t in b:
            if len(s) > 8 and len(t) > 8 and (s in t or t in s):
                ok = True
            elif difflib.SequenceMatcher(None, s[:400], t[:400]).ratio() >= 0.6:
                ok = True
    if not ok:
        return False
    qo = norm(" ".join(o["en"] + o["hi"] for o in q["options"]))
    ko = norm(" ".join(o["en"] + o["hi"] for o in k["o"]))
    return difflib.SequenceMatcher(None, qo[:600], ko[:600]).ratio() >= 0.5


def recovered_stem(q, k):
    """If the extracted stem is a longer version of the key's (the key was made from a cut-off
    stem), the extracted text is used."""
    for lang in ("en", "hi"):
        s, t = norm(q["q"][lang]), norm(k["q"][lang])
        if len(t) > 8 and t in s and len(s) > len(t) + 10:
            return True
    return False


def load_translations():
    """qid ("<paper id>|<question number>") -> {"q": text, "o": {"0": text, ...}} from translations/*.json.
    Each text fills the language that question text is missing: Hindi text fills "hi", otherwise "en"."""
    out = {}
    for f in sorted(TRANSLATIONS.glob("*.json")):
        out.update(json.loads(f.read_text(encoding="utf-8")))
    return out


def fill_missing(field, text):
    """Puts a translation into the language `field` lacks. Returns that language, or None if the
    field already has both languages (or the translation's language is already there)."""
    lang = "hi" if DEVANAGARI.search(text) else "en"
    other = "en" if lang == "hi" else "hi"
    if field[lang] == field[other]:
        field[lang] = text
        return lang
    return None


def apply_translation(q, t):
    """Fills the missing language of a question and its options; marks the question as translated."""
    langs = set()
    if t.get("q"):
        langs.add(fill_missing(q["q"], t["q"]))
    for k, text in (t.get("o") or {}).items():
        k = int(k)
        if 0 <= k < len(q["options"]) and text:
            langs.add(fill_missing(q["options"][k], text))
    langs.discard(None)
    if langs:
        q["t"] = sorted(langs)


def main():
    if not KEYS.exists():
        print("answers: no answer_keys.json, nothing to apply")
        return 0
    keys = json.loads(KEYS.read_text(encoding="utf-8"))["papers"]
    index_path = PYQ / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    by_id = {p["id"]: p for p in index}
    titles = {}
    for src_id, _ in TITLE_FROM.values():
        titles[src_id] = by_id.get(src_id, {}).get("title")

    translations = load_translations()
    skipped_keys = []
    applied = 0
    for pid, qkeys in keys.items():
        f = PYQ / f"{pid}.json"
        if not f.exists():
            print(f"answers: {pid} is not in the app data; skipped")
            continue
        paper = json.loads(f.read_text(encoding="utf-8"))
        for q in paper["questions"]:
            q.pop("a", None)
            q.pop("x", None)
            q.pop("t", None)
            k = qkeys.get(str(q["n"]))
            if not k or not same_question(q, k):
                if k:
                    skipped_keys.append(f"{pid}|{q['n']}")
                q["x"] = "nokey"  # not in the answer sheet (or numbered differently): left out until keyed
                continue
            longer = recovered_stem(q, k)
            if not longer:
                q["q"] = k["q"]
            q["options"] = k["o"]
            if "a" in k:
                q["a"] = k["a"]
            else:
                q["x"] = k["x"]
            t = translations.get(f"{pid}|{q['n']}")
            if t and not longer:
                apply_translation(q, t)
        if pid in TITLE_FROM:
            src, minutes = TITLE_FROM[pid]
            if titles.get(src):
                paper["title"] = titles[src]
            paper["minutes"] = paper.get("minutes") or minutes
        scorable = sum(1 for q in paper["questions"] if "a" in q)
        cancelled = sum(1 for q in paper["questions"] if q.get("x") == "cancelled")
        nokey = sum(1 for q in paper["questions"] if q.get("x") == "nokey")
        paper["keyed"] = scorable > 0
        f.write_text(json.dumps(paper, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        row = by_id[pid]
        row.update(title=paper["title"], minutes=paper["minutes"], count=scorable,
                   keyed=paper["keyed"], cancelled=cancelled, nokey=nokey)
        applied += 1
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"answers: applied to {applied} papers, {sum(1 for _ in translations)} translation entries")
    if skipped_keys:
        print(f"answers: {len(skipped_keys)} answer-sheet rows did not match the question now at that number and were not used")
    return 0


if __name__ == "__main__":
    sys.exit(main())
