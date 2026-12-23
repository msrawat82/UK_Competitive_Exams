"""Decides what the app ships.

The scan reader and answers.py work on the full set of questions, kept in build/pyq_full/ (not in the
app).  This step then copies into assets/content/pyq/ only what a candidate can use:

  * papers with an official answer key (papers without one are not shipped at all);
  * questions that have an answer key and were not cancelled;
  * questions printed in both languages (a question that exists in one language only is left out
    rather than shown with a machine translation);
  * questions that are complete: not flagged as garbled, with a lost passage, table, figure or
    list, or with a stem the scan cut short.

repairs.py mends questions that came through damaged, and names the ones found by hand to be unusable.

figures.py then adds back the figure questions listed in figures.json (retyped and redrawn in drawn.py).

Run it alone after changing answer_keys.json:  python3 tool/pyq/publish.py
(./dev.sh pyq runs the whole chain from the PDFs.)
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import answers  # noqa: E402
import figures  # noqa: E402
import repairs  # noqa: E402

ROOT = HERE.parent.parent
ASSETS = ROOT / "assets" / "content" / "pyq"
FULL = ROOT / "build" / "pyq_full"

# What the answer-sheet notes say when the text of a question is not whole.
NOTE_INCOMPLETE = re.compile(
    r"not verified|cannot be verified|cannot be rebuilt|garbled beyond|passage not in|answer kept"
    r"|partly lost|matches no option|no option fits|lost its pair|stem was lost in the scan, so"
    r"|example code in the stem was lost|codes \(lost|items? [\d ,and]+ of the list were lost",
    re.I)
# A question that is about a passage, picture or table the app does not have.
NEEDS_MISSING = re.compile(
    r"\b(passage|figure|diagram|venn|shaded)\b|गद्यांश|पद्यांश|(?<![\u0900-\u097F])(चित्र|आकृति|आरेख)(?![\u0900-\u097F])", re.I)
# Questions found by hand to be cut off or to need a picture.
MANUAL = {
    ("ukpsc_upper_pcs_2024_dba786", 96),   # about a passage that is not in the paper text
    ("ukpsc_upper_pcs_2021_dbc29b", 68),   # budget chart values jumbled
    ("ukpsc_upper_pcs_2025_128d9c", 70),   # mirror-image options garbled
}
STATEMENT_OPTION = re.compile(
    r"^(only\s*)?(I|II|III|IV|[1-4])(\s*(,|and|&|एवं|तथा)\s*(I|II|III|IV|[1-4]))+(\s*only|\s*केवल)?$"
    r"|^(only|केवल)\s*(I|II|III|IV|[1-4])$|^(both|neither|दोनों)", re.I)
HAS_STATEMENTS = re.compile(
    r"statement|assertion|कथन|following|निम्न|पर विचार|दिए|(^|\s)\(?(1|i|I|A)[.)]\s", re.I)


def stage():
    """Copies the freshly read papers to the full set."""
    if FULL.exists():
        shutil.rmtree(FULL)
    shutil.copytree(ASSETS, FULL)


def incomplete(pid, q, key):
    en, hi = q["q"]["en"].strip(), q["q"]["hi"].strip()
    note = (key or {}).get("note") or ""
    if q.get("t"):  # printed in one language only: the other language would be a translation
        return True
    if "[unreadable" in json.dumps(q, ensure_ascii=False):
        return True
    if (pid, q["n"]) in MANUAL or (pid, q["n"]) in repairs.DROP or NOTE_INCOMPLETE.search(note):
        return True
    stem = en + " " + hi
    if len(stem) < 300 and NEEDS_MISSING.search(stem) and not re.search(r"\btableau|\bpassage of\b", stem, re.I):
        return True
    if re.match(r"\d{1,3}\s*[.)]\s|[a-z]", en) and not re.match(r"\d+(st|nd|rd|th)\b|\d+\s*[:%]", en):
        return True
    for o in q["options"]:
        if not (o["en"].strip() or o["hi"].strip()):
            return True
    statements = sum(1 for o in q["options"] if STATEMENT_OPTION.match(o["en"].strip()) or STATEMENT_OPTION.match(o["hi"].strip()))
    return statements >= 3 and not HAS_STATEMENTS.search(stem)


def prune():
    keys = json.loads(answers.KEYS.read_text(encoding="utf-8"))["papers"]
    index = json.loads((FULL / "index.json").read_text(encoding="utf-8"))
    out, dropped = [], {"unkeyed papers": 0, "no key": 0, "cancelled": 0, "incomplete": 0}
    for f in ASSETS.glob("*.json"):
        f.unlink()
    for row in index:
        paper = json.loads((FULL / f"{row['id']}.json").read_text(encoding="utf-8"))
        if not paper.get("keyed"):
            dropped["unkeyed papers"] += 1
            continue
        keep = []
        for q in paper["questions"]:
            if q.get("x") == "cancelled":
                dropped["cancelled"] += 1
            elif "a" not in q:
                dropped["no key"] += 1
            elif incomplete(row["id"], q, keys.get(row["id"], {}).get(str(q["n"]))):
                dropped["incomplete"] += 1
            else:
                keep.append(repairs.apply(row["id"], q))
        if not keep:
            continue
        paper["questions"] = keep
        paper["skipped"] = 0
        (ASSETS / f"{row['id']}.json").write_text(
            json.dumps(paper, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        row.update(count=len(keep), cancelled=0, nokey=0, skipped=0, keyed=True)
        out.append(row)
    (ASSETS / "index.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"publish: {len(out)} papers, {sum(r['count'] for r in out)} questions shipped; left out: {dropped}")


def main():
    if not FULL.exists():
        stage()
    answers.PYQ = FULL
    answers.main()
    prune()
    figures.add()
    return 0


if __name__ == "__main__":
    sys.exit(main())
