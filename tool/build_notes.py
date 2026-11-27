"""Collects the detailed study notes in tool/notes/*.py into
assets/content/notes_extra.json ({subject id: [topics]}).

Each module defines TOPICS = [(subject, id, title_en, title_hi, text_en, text_hi), ...].
Text uses the app's light markdown: ## / ### headings, - bullets, | tables |,
> tips and **bold**."""
import importlib
import json
import pkgutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))


def main():
    import notes  # noqa: PLC0415

    out = {}
    seen = set()
    for info in sorted(pkgutil.iter_modules(notes.__path__), key=lambda m: m.name):
        module = importlib.import_module(f"notes.{info.name}")
        for subject, tid, t_en, t_hi, en, hi in module.TOPICS:
            key = (subject, tid)
            if key in seen:
                raise SystemExit(f"duplicate topic {key}")
            seen.add(key)
            out.setdefault(subject, []).append({
                "id": tid,
                "title": {"en": t_en, "hi": t_hi},
                "content": {"en": en.strip(), "hi": hi.strip()},
            })
    (ROOT / "assets" / "content" / "notes_extra.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    words = sum(len(t["content"]["en"].split()) for ts in out.values() for t in ts)
    print({k: len(v) for k, v in out.items()}, "topics;", words, "English words")


if __name__ == "__main__":
    main()
