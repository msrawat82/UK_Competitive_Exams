"""Reads the completed answer sheet (an Excel file made from tool/pyq's papers) and writes
tool/pyq/answer_keys.json: the corrected question text, the four options, and the official
answer for every question.  Run it again whenever the sheet changes:

    python3 tool/pyq/import_answers.py "/path/to/PYQ-Answer-Sheet-completed.xlsx"

It needs openpyxl (only this importer does).  tool/pyq/answers.py then applies
answer_keys.json to assets/content/pyq/ using the standard library only, and runs on every
`./dev.sh pyq` so a rebuild from the PDFs never loses the answers or the corrections.

Sheet layout (one sheet per paper): Q No. | Question | Option A-D | Correct answer | Notes | Q ID.
Correct answer: A, B, C, D, Cancelled (dropped by the commission) or blank (no key).
A cell holds the Hindi text first and the English text on the next line when a paper is
bilingual, as in the sheet this tool exported.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PYQ = HERE.parent.parent / "assets" / "content" / "pyq"
OUT = HERE / "answer_keys.json"
DEVANAGARI = re.compile(r"[ऀ-ॿ]")


def split_bilingual(text, was_bilingual):
    """Cell text -> {"en", "hi"}.  Hindi lines come first, English lines last."""
    text = (text or "").strip()
    if not was_bilingual:
        return {"en": text, "hi": text}
    lines = text.split("\n")
    if len(lines) > 1:
        for k in range(1, len(lines)):
            head, tail = lines[:k], lines[k:]
            if any(DEVANAGARI.search(l) for l in head) and not any(DEVANAGARI.search(l) for l in tail):
                return {"hi": "\n".join(head).strip(), "en": "\n".join(tail).strip()}
    return {"en": text, "hi": text}


def main(path, merge=False):
    """merge=True adds the rows of a partial sheet (e.g. the questions that still needed an answer)
    to the existing answer_keys.json instead of replacing it."""
    from openpyxl import load_workbook

    wb = load_workbook(path, data_only=True)
    originals = {}
    for f in PYQ.glob("*.json"):
        if f.name == "index.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        originals[d["id"]] = {q["n"]: q for q in d["questions"]}

    papers = json.loads(OUT.read_text(encoding="utf-8"))["papers"] if merge and OUT.exists() else {}
    stats = {"A": 0, "B": 0, "C": 0, "D": 0, "cancelled": 0, "nokey": 0}
    for ws in wb.worksheets:
        if ws.title in ("How to fill", "Index", "Audit log"):
            continue
        for r in ws.iter_rows(min_row=2, values_only=True):
            qid = r[8]
            if not qid or "|" not in qid:
                continue
            pid, n = qid.rsplit("|", 1)
            n = int(n)
            orig = originals.get(pid, {}).get(n)
            if orig is None:
                print(f"skip: {qid} is not in the app data")
                continue
            q_bi = orig["q"]["en"] != orig["q"]["hi"]
            opts = []
            for k in range(4):
                o_bi = orig["options"][k]["en"] != orig["options"][k]["hi"]
                opts.append(split_bilingual(r[2 + k], o_bi))
            ans = (str(r[6]).strip() if r[6] is not None else "")
            entry = {"q": split_bilingual(r[1], q_bi), "o": opts}
            if ans.upper() in ("A", "B", "C", "D"):
                entry["a"] = "ABCD".index(ans.upper())
                stats[ans.upper()] += 1
            elif ans.lower() == "cancelled":
                entry["x"] = "cancelled"
                stats["cancelled"] += 1
            else:
                entry["x"] = "nokey"
                stats["nokey"] += 1
            if r[7]:
                entry["note"] = str(r[7])
            if merge:
                norm = lambda t: re.sub(r"[^a-z0-9\u0900-\u097f]", "", (t or "").lower())  # noqa: E731
                entry["src"] = {"q": norm(orig["q"]["en"] + orig["q"]["hi"])[:300],
                                "o": norm("".join(o["en"] + o["hi"] for o in orig["options"]))[:400]}
            papers.setdefault(pid, {})[str(n)] = entry

    OUT.write_text(json.dumps({"version": 1, "papers": papers}, ensure_ascii=False, indent=0), encoding="utf-8")
    print("papers", len(papers), "questions", sum(len(v) for v in papers.values()), stats)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--merge"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], merge="--merge" in sys.argv)
