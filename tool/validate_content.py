"""Validate the app's bundled content JSON.

Usage:
    python3 -I tool/validate_content.py [path/to/assets/content]

Checks that exams reference existing subjects, questions are well formed,
ids are unique, and every subject has notes and questions. Exits with
status 1 if any error is found.
"""

import json
import sys
from pathlib import Path


def text_ok(value, both=False):
    if isinstance(value, str):
        return bool(value.strip())
    if not isinstance(value, dict):
        return False
    en, hi = value.get("en", ""), value.get("hi", "")
    return bool(en.strip() and hi.strip()) if both else bool(en.strip() or hi.strip())


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets" / "content"
    errors, warnings = [], []

    exams = json.loads((root / "exams.json").read_text(encoding="utf-8"))
    subjects = json.loads((root / "subjects.json").read_text(encoding="utf-8"))
    subject_ids = [s["id"] for s in subjects]
    if len(subject_ids) != len(set(subject_ids)):
        errors.append("duplicate subject ids")

    questions = []
    for path in sorted((root / "questions").glob("*.json")) + sorted((root / "questions" / "generated").glob("*.json")):
        items = json.loads(path.read_text(encoding="utf-8"))
        if path.stem not in subject_ids:
            errors.append(f"{path.name}: no subject with id '{path.stem}'")
        for q in items:
            q["_file"] = path.name
            questions.append(q)

    # Questions
    seen = set()
    by_subject = {}
    for q in questions:
        qid = q.get("id", "?")
        where = f"{q['_file']}:{qid}"
        if qid in seen:
            errors.append(f"{where}: duplicate question id")
        seen.add(qid)
        if q.get("subject") != Path(q["_file"]).stem:
            errors.append(f"{where}: subject '{q.get('subject')}' does not match file name")
        by_subject[q.get("subject")] = by_subject.get(q.get("subject"), 0) + 1
        if not text_ok(q.get("q"), both=True):
            errors.append(f"{where}: question text must have both en and hi")
        opts = q.get("options", [])
        if len(opts) != 4:
            errors.append(f"{where}: expected 4 options, found {len(opts)}")
        if any(not text_ok(o) for o in opts):
            errors.append(f"{where}: empty option")
        texts = [json.dumps(o, ensure_ascii=False, sort_keys=True) for o in opts]
        if len(texts) != len(set(texts)):
            errors.append(f"{where}: duplicate options")
        ans = q.get("answer")
        if not isinstance(ans, int) or not 0 <= ans < len(opts):
            errors.append(f"{where}: answer index {ans} out of range")
        if not text_ok(q.get("explanation"), both=True):
            warnings.append(f"{where}: explanation missing en or hi")

    # Subjects
    for s in subjects:
        if not text_ok(s.get("name"), both=True):
            errors.append(f"subject {s['id']}: name needs en and hi")
        if not s.get("topics"):
            warnings.append(f"subject {s['id']}: no study notes")
        for t in s.get("topics", []):
            if not text_ok(t.get("content"), both=True):
                errors.append(f"subject {s['id']} topic {t.get('id')}: content needs en and hi")
        if by_subject.get(s["id"], 0) == 0:
            warnings.append(f"subject {s['id']}: no questions")

    # Exams
    exam_ids = set()
    short_papers = []
    needed = {}  # subject -> largest single-subject section that uses it
    for e in exams:
        eid = e.get("id", "?")
        if eid in exam_ids:
            errors.append(f"exam {eid}: duplicate id")
        exam_ids.add(eid)
        if e.get("category") not in ("state", "defence", "national"):
            errors.append(f"exam {eid}: bad category {e.get('category')}")
        for field in ("name", "short_name", "body", "posts", "eligibility", "applicants"):
            if not text_ok(e.get(field), both=True):
                errors.append(f"exam {eid}: '{field}' needs en and hi")
        for p in e.get("papers", []):
            scoring = p.get("scoring")
            if not scoring or scoring.get("type") not in ("merit", "min_marks", "qualifying"):
                errors.append(f"exam {eid}/{p.get('id')}: missing or bad scoring rule")
            elif scoring["type"] != "merit":
                mins = scoring.get("min_percent", {})
                # Either one pass mark for everyone ("ALL") or all five categories.
                if set(mins) not in ({"ALL"}, {"UR", "OBC", "EWS", "SC", "ST"}):
                    errors.append(f"exam {eid}/{p.get('id')}: min_percent must be {{ALL}} or cover UR, OBC, EWS, SC, ST")
            used = set()
            total = 0
            for sec in p.get("sections", []):
                total += sec.get("questions", 0)
                for sid in sec.get("subjects", []):
                    if sid not in subject_ids:
                        errors.append(f"exam {eid}/{p.get('id')}: unknown subject '{sid}'")
                    if sid in used:
                        errors.append(f"exam {eid}/{p.get('id')}: subject '{sid}' used in two sections")
                    used.add(sid)
            available = sum(min(sec["questions"], sum(by_subject.get(s, 0) for s in sec["subjects"])) for sec in p["sections"])
            flag = "" if available == total else "  <-- SHORT"
            print(f"  {eid:24s} {p['id']:8s} {available:3d} / {total:3d} questions available{flag}")
            if available < total:
                short_papers.append(f"{eid}/{p['id']}")
            for sec in p["sections"]:
                if len(sec["subjects"]) == 1:
                    sid = sec["subjects"][0]
                    needed[sid] = max(needed.get(sid, 0), sec["questions"])

    print(f"\n{len(exams)} exams, {len(subjects)} subjects, {len(questions)} questions")
    print("\nQuestions per subject (have / needed for full-length papers):")
    for sid in subject_ids:
        have, need = by_subject.get(sid, 0), needed.get(sid, 0)
        print(f"  {sid:14s} {have:3d} / {need:3d}{'  <-- add ' + str(need - have) if have < need else ''}")
    for sp in short_papers:
        errors.append(f"{sp}: not enough questions for a full-length paper")
    for w in warnings:
        print("WARNING:", w)
    for err in errors:
        print("ERROR:", err)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
