"""Adds to tool/pyq/answer_keys.json a "src" signature for every row: the question text as it was
printed in the answer sheet BEFORE anyone corrected it (the sheet exported by this project).
answers.py compares the question now at a number with that signature, so an answer is only
ever applied to the question it was given for, even after the scan reading is improved.

    python3 tool/pyq/add_sources.py docs/pyq_answer_sheets/PYQ-Answer-Sheet.xlsx
Needs openpyxl (only this step does).
"""
import json
import re
import sys
from pathlib import Path

KEYS = Path(__file__).resolve().parent / "answer_keys.json"


def norm(text):
    return re.sub(r"[^a-z0-9ऀ-ॿ]", "", (text or "").lower())


def main(path):
    from openpyxl import load_workbook

    wb = load_workbook(path, data_only=True)
    data = json.loads(KEYS.read_text(encoding="utf-8"))
    papers = data["papers"]
    added = 0
    for ws in wb.worksheets:
        if ws.title in ("How to fill", "Index", "Audit log"):
            continue
        for r in ws.iter_rows(min_row=2, values_only=True):
            qid = r[8]
            if not qid or "|" not in qid:
                continue
            pid, n = qid.rsplit("|", 1)
            k = papers.get(pid, {}).get(str(int(n)))
            if k is None:
                continue
            k["src"] = {"q": norm(r[1])[:300], "o": norm(" ".join(str(c or "") for c in r[2:6]))[:400]}
            added += 1
    KEYS.write_text(json.dumps(data, ensure_ascii=False, indent=0), encoding="utf-8")
    print("signatures added:", added)


if __name__ == "__main__":
    main(sys.argv[1])
