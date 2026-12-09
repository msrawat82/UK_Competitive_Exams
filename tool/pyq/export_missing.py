"""Writes an Excel sheet of the questions in keyed papers that have no answer yet (for example the
questions the scan reader newly recovered).  Fill the 'Correct answer' column (A-D or Cancelled) and
merge the sheet back with:  python3 tool/pyq/import_answers.py --merge <sheet.xlsx>
Needs openpyxl."""
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PYQ = Path(__file__).resolve().parents[2] / "build" / "pyq_full"  # the full set; the app ships only part of it
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("PYQ-Answers-Needed.xlsx")


def both(t):
    return f"{t['hi']}\n{t['en']}" if t["en"] != t["hi"] else t["en"]


wb = Workbook()
wb.active.title = "How to fill"
wb.active["A1"] = ("Questions with no answer yet. Fill the yellow 'Correct answer' column: A, B, C, D or Cancelled. "
                   "Do not change the Q ID column. Hindi text is first, English below it.")
wb.active.column_dimensions["A"].width = 120
wb.active["A1"].alignment = Alignment(wrap_text=True)
total = 0
for p in json.loads((PYQ / "index.json").read_text(encoding="utf-8")):
    if not p.get("keyed"):
        continue
    d = json.loads((PYQ / f"{p['id']}.json").read_text(encoding="utf-8"))
    rows = [q for q in d["questions"] if q.get("x") == "nokey"]
    if not rows:
        continue
    ws = wb.create_sheet(("%s_%s" % (p["exam"][:14], p["id"][-9:]))[:31])
    ws.append(["Q No.", "Question", "Option A", "Option B", "Option C", "Option D", "Correct answer", "Notes", "Q ID (do not edit)"])
    for c in ws[1]:
        c.font = Font(bold=True)
    for q in rows:
        ws.append([q["n"], both(q["q"])] + [both(o) for o in q["options"]] + [None, None, f"{p['id']}|{q['n']:03d}"])
        total += 1
    for r in range(2, len(rows) + 2):
        for c in ws[r]:
            c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(r, 7).fill = PatternFill("solid", fgColor="FFF9DB")
    for col, w in zip("ABCDEFGHI", [7, 62, 28, 28, 28, 28, 14, 28, 34]):
        ws.column_dimensions[col].width = w
    dv = DataValidation(type="list", formula1='"A,B,C,D,Cancelled"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"G2:G{len(rows) + 1}")
    ws.freeze_panes = "C2"
wb.save(OUT)
print("questions needing an answer:", total, "->", OUT)
