"""Build the generated question bank.

Usage:  python3 tool/generate_questions.py
Writes  assets/content/questions/generated/<subject>.json

Maths and reasoning questions come from templates (answers are computed).
The other subjects come from fact tables in tool/gen/*.py – edit a table and
re-run this script to add questions. Output is deterministic (seeded).
"""
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

MODULES = ["maths", "reasoning", "uk_gk", "gs_history", "gs_polity", "gs_geography", "gs_economy",
           "science", "environment", "computer", "defence", "pedagogy", "hindi", "english",
           "civil_theory", "civil_works", "elec_core", "elec_systems", "mech_core", "mech_thermal"]


def _text(x):
    return (x.get("en") or x.get("hi") or "") if isinstance(x, dict) else str(x)


def _signature(q):
    """Same question + same right answer, ignoring case and spacing."""
    flat = lambda t: " ".join(_text(t).lower().split())
    drawn = [q.get(k) for k in ("fig", "tbl", "of")]
    return (flat(q["q"]), flat(q["options"][q["answer"]]), json.dumps(drawn, sort_keys=True) if any(drawn) else "")


def hand_written_signatures():
    """Questions written by hand (not generated), which always win a clash."""
    seen = set()
    for f in (ROOT / "assets" / "content" / "questions").glob("*.json"):
        for q in json.loads(f.read_text(encoding="utf-8")):
            seen.add(_signature(q))
    return seen


def main():
    out_dir = ROOT / "assets" / "content" / "questions" / "generated"
    out_dir.mkdir(parents=True, exist_ok=True)
    notes = {}  # subject -> fact-file topics appended to the study notes
    total = 0
    dropped = 0
    taken = hand_written_signatures()  # also catches repeats across subjects
    for name in MODULES:
        try:
            module = importlib.import_module(f"gen.{name}")
        except ModuleNotFoundError as e:
            if e.name == f"gen.{name}":
                print(f"{name:14s} (no generator yet)")
                continue
            raise
        bank = module.build()
        from gen.enrich import enrich  # noqa: PLC0415
        enrich(bank.subject, module, bank, importlib.import_module('gen.common').new_rng(f'{name}:formats'))
        if name in ("reasoning", "maths"):  # figure questions go after the others, so their ids stay put
            visual = importlib.import_module("gen.visual")
            made = visual.add_reasoning(bank) if name == "reasoning" else visual.add_maths(bank)
            print(f"{name:14s} {made} figure questions")
            # Every figure question is reserved for one paper's mocks, and more are made for each.
            shared, own = importlib.import_module("gen.visual_exams").add(bank)
            print(f"{name:14s} {shared} shared out, {own} more made for single exams")
        kept = []
        for q in bank.items:
            sig = _signature(q)
            if sig in taken:
                dropped += 1
                continue
            taken.add(sig)
            kept.append(q)
        tidy = importlib.import_module("gen.common").tidy
        bank.items, bank.topics = tidy(kept), tidy(bank.topics)
        lines = [json.dumps(q, ensure_ascii=False) for q in bank.items]
        (out_dir / f"{bank.subject}.json").write_text("[\n  " + ",\n  ".join(lines) + "\n]\n", encoding="utf-8")
        total += len(bank.items)
        if bank.topics:
            notes[bank.subject] = bank.topics
        print(f"{bank.subject:14s} {len(bank.items):4d} questions, {len(bank.topics)} fact-file topics")
    (ROOT / "assets" / "content" / "notes_generated.json").write_text(
        json.dumps(notes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"total generated: {total} (dropped {dropped} copies of other questions)")

    from gen.areas import AREA_TOPIC, AREAS  # noqa: PLC0415

    missing = set(AREAS) - set(AREA_TOPIC)
    assert not missing, f"areas without a study topic: {missing}"
    (ROOT / "assets" / "content" / "areas.json").write_text(
        json.dumps({k: {"en": v[0], "hi": v[1], "topic": AREA_TOPIC[k]} for k, v in AREAS.items()},
                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    from gen.uk_districts import as_json  # noqa: PLC0415

    (ROOT / "assets" / "content" / "districts.json").write_text(
        json.dumps(as_json(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    from gen.current_affairs import as_json as ca_json  # noqa: PLC0415

    (ROOT / "assets" / "content" / "current_affairs.json").write_text(
        json.dumps(ca_json(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    from gen.official_links import as_json as links_json  # noqa: PLC0415

    (ROOT / "assets" / "content" / "links.json").write_text(
        json.dumps(links_json(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    from gen.diagrams import as_json as diagrams_json  # noqa: PLC0415

    (ROOT / "assets" / "content" / "diagrams.json").write_text(
        json.dumps(diagrams_json(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # Writing sets for descriptive papers (UPSC CAPF Paper II).
    writing = importlib.import_module("gen.capf_writing").build()
    (ROOT / "assets" / "content" / "writing.json").write_text(
        json.dumps(writing, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("writing sets:", {k: len(v["sets"]) for k, v in writing.items()})


if __name__ == "__main__":
    main()
