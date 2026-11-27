"""List past papers for exams the app covers, drop duplicate files, and read
each cover page. Writes tool/pyq/inventory.json for review."""
import hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pdfkit

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Previous_Year_Papers"
RULES = [  # (regex on file name, app exam id)
    (r"Revenue Sub Inspector", "uksssc_graduate"),
    (r"Forest Guard Examination", "uksssc_forest_guard"),
    (r"Constable cadre", "uk_police_constable"),
    (r"^Junior Assistant Exam", "uksssc_inter_group_c"),
    (r"^Sub Inspector \(Civil Police", "uk_police_si"),
    (r"Lower Subordinate", "ukpsc_lower_pcs"),
    (r"Upper Subordinate|StateUpper Subordinate", "ukpsc_upper_pcs"),
    (r"Forest Range Officer|Logging Officer and Forest Range", "ukpsc_fro"),
    (r"Engineering Service Examination|Assistant Engineer \(AE\)", "ukpsc_ae"),
    (r"Junior Engineer", "ukpsc_je"),
    (r"Assistant Professor \(Govt", "ukpsc_asst_professor"),
]


def main():
    seen = {}
    out = []
    for f in sorted(SRC.glob("*.pdf")):
        exam = next((e for r, e in RULES if re.search(r, f.name)), None)
        if not exam:
            continue
        h = hashlib.sha1(f.read_bytes()).hexdigest()
        if h in seen:
            continue
        seen[h] = f.name
        year = (re.findall(r"(?:19|20)\d\d", f.name) or [""])[0]
        lines = [l[0] for l in pdfkit.ocr(pdfkit.render_page(str(f), 0, 1.6), ("en-US", "hi-IN"))]
        n = len(pdfkit.page_texts(str(f)))
        cover = " | ".join(l for l in lines if re.search(r"[A-Za-z]{4}", l))[:400]
        out.append({"file": f.name, "exam": exam, "year": year, "pages": n, "sha1": h, "cover": cover})
        print(exam, year, n, cover[:120], flush=True)
    (Path(__file__).parent / "inventory.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
