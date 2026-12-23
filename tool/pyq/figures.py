"""Figure questions: previous-year questions that need their figure, chart or table.

The text reader cannot carry a figure, so these are typed out in drawn.py, with the figures
redrawn there.  figures.json lists each one: the paper, the question number, the answer and
where it is printed.  publish.py calls add() after it has pruned the papers.

An answer marked "from_answer_sheet": false did not come from the completed answer sheet; the
app says so under the question.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import drawn  # noqa: E402

ROOT = HERE.parent.parent
ASSETS = ROOT / "assets" / "content" / "pyq"
FULL = ROOT / "build" / "pyq_full"
SPEC = HERE / "figures.json"


def _text(value):
    """A string, or an (English, Hindi) pair, as the app reads it."""
    en, hi = value if isinstance(value, tuple) else (value, value)
    return {"en": en, "hi": hi}


def question(entry):
    typed = drawn.QUESTIONS[entry["paper"], entry["n"]]
    options = typed.get("options") or [(f"Figure ({c})", f"आकृति ({c})") for c in "abcd"]
    out = {"n": entry["n"], "q": _text(typed["q"]), "options": [_text(o) for o in options],
           "a": "abcd".index(entry["a"])}
    for key in ("fig", "tbl", "of", "t"):
        if key in typed:
            out[key] = typed[key]
    if "q2" in typed:
        out["q2"] = _text(typed["q2"])
    if not entry["from_answer_sheet"]:
        out["u"] = 1
    return out


def add():
    """Puts the figure questions into the pruned papers in assets/content/pyq/."""
    entries = json.loads(SPEC.read_text(encoding="utf-8"))["questions"]
    index = json.loads((ASSETS / "index.json").read_text(encoding="utf-8"))
    rows = {row["id"]: row for row in index}
    by_paper = {}
    for entry in entries:
        by_paper.setdefault(entry["paper"], []).append(question(entry))
    for pid, added in by_paper.items():
        if pid not in rows:  # every other question of the paper was left out
            full = json.loads((FULL / "index.json").read_text(encoding="utf-8"))
            rows[pid] = dict(next(r for r in full if r["id"] == pid), cancelled=0, nokey=0, skipped=0, keyed=True)
            index.append(rows[pid])
            paper = dict(json.loads((FULL / f"{pid}.json").read_text(encoding="utf-8")), questions=[], skipped=0)
        else:
            paper = json.loads((ASSETS / f"{pid}.json").read_text(encoding="utf-8"))
        numbers = {q["n"] for q in added}
        paper["questions"] = sorted([q for q in paper["questions"] if q["n"] not in numbers] + added,
                                    key=lambda q: q["n"])
        rows[pid]["count"] = len(paper["questions"])
        (ASSETS / f"{pid}.json").write_text(
            json.dumps(paper, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (ASSETS / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"figures: {len(entries)} figure questions added; {sum(r['count'] for r in index)} questions shipped")


if __name__ == "__main__":
    add()
