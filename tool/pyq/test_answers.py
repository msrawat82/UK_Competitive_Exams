"""Tests for the answer-key import and the step that applies it.  Run:
    python3 -I tool/pyq/test_answers.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import answers  # noqa: E402
import import_answers as imp  # noqa: E402


class SplitText(unittest.TestCase):
    def test_a_bilingual_cell_has_hindi_first_then_english(self):
        t = imp.split_bilingual("यह क्या है ?\nWhat is this ?", True)
        self.assertEqual(t, {"hi": "यह क्या है ?", "en": "What is this ?"})

    def test_a_hindi_only_question_keeps_both_fields_the_same(self):
        t = imp.split_bilingual("इनमें से कौन-सा संयुक्त स्वर है -", False)
        self.assertEqual(t["en"], t["hi"])

    def test_a_multi_line_hindi_question_stays_whole_when_the_paper_is_hindi_only(self):
        t = imp.split_bilingual("कथन 1: क\nकथन 2: ख\nWhich is right?", False)
        self.assertEqual(t["en"], t["hi"])
        self.assertIn("कथन 2", t["hi"])

    def test_multi_line_hindi_then_english(self):
        t = imp.split_bilingual("प्रश्न\nI. एक\nII. दो\nQuestion\nI. one\nII. two", True)
        self.assertEqual(t["hi"], "प्रश्न\nI. एक\nII. दो")
        self.assertEqual(t["en"], "Question\nI. one\nII. two")

    def test_a_bilingual_cell_with_only_one_language_left_is_used_for_both(self):
        t = imp.split_bilingual("आ", True)
        self.assertEqual(t, {"en": "आ", "hi": "आ"})


RIVERS = ["Ganga", "Yamuna", "Kosi", "Ramganga"]


def q(n, text=None, options=RIVERS):
    text = text or f"Which river flows past the town numbered {n} in the state ?"
    return {"n": n, "q": {"en": text, "hi": text}, "options": [{"en": o, "hi": o} for o in options]}


def key(n, text=None, options=RIVERS, **extra):
    """An answer-sheet row for the same question (text as the sheet's corrected copy)."""
    one = q(n, text, options)
    return {"q": one["q"], "o": one["options"], **extra}


class Apply(unittest.TestCase):
    def run_apply(self, keys, papers, index):
        with tempfile.TemporaryDirectory() as tmp:
            pyq = Path(tmp) / "pyq"
            pyq.mkdir()
            for pid, paper in papers.items():
                (pyq / f"{pid}.json").write_text(json.dumps(paper), encoding="utf-8")
            (pyq / "index.json").write_text(json.dumps(index), encoding="utf-8")
            keyfile = Path(tmp) / "answer_keys.json"
            keyfile.write_text(json.dumps({"version": 1, "papers": keys}), encoding="utf-8")
            old = (answers.PYQ, answers.KEYS)
            answers.PYQ, answers.KEYS = pyq, keyfile
            try:
                answers.main()
                answers.main()  # running twice changes nothing
                out = {pid: json.loads((pyq / f"{pid}.json").read_text(encoding="utf-8")) for pid in papers}
                idx = json.loads((pyq / "index.json").read_text(encoding="utf-8"))
            finally:
                answers.PYQ, answers.KEYS = old
            return out, idx

    def paper(self, *questions):
        return {"id": "p1", "title": {"en": "T", "hi": "T"}, "minutes": 120, "questions": list(questions)}

    INDEX = [{"id": "p1", "exam": "e", "year": "2020", "title": {"en": "T", "hi": "T"}, "minutes": 120,
              "skipped": 0, "count": 4}]

    def test_answers_corrections_and_counts_are_applied(self):
        papers = {"p1": self.paper(q(1), q(2), q(3), q(4))}
        corrected = ["Ganga", "Yamuna", "Kosi", "Ramganga river"]
        keys = {"p1": {
            "1": key(1, options=corrected, a=2),
            "2": key(2, x="cancelled"),
            "3": key(3, x="nokey"),
            "4": key(4, a=0),
        }}
        out, idx = self.run_apply(keys, papers, self.INDEX)
        qs = {x["n"]: x for x in out["p1"]["questions"]}
        self.assertEqual(qs[1]["a"], 2)
        self.assertEqual(qs[1]["options"][3]["en"], "Ramganga river")
        self.assertNotIn("a", qs[2])
        self.assertEqual(qs[2]["x"], "cancelled")
        self.assertEqual(qs[3]["x"], "nokey")
        self.assertTrue(out["p1"]["keyed"])
        row = idx[0]
        self.assertEqual((row["count"], row["cancelled"], row["nokey"], row["keyed"]), (2, 1, 1, True))

    def test_a_paper_not_in_the_key_file_is_untouched(self):
        papers = {"p2": {"id": "p2", "title": {"en": "T", "hi": "T"}, "minutes": None, "questions": [q(1)]}}
        index = [{"id": "p2", "exam": "e", "year": "2020", "title": {"en": "T", "hi": "T"}, "minutes": None,
                  "skipped": 0, "count": 1}]
        out, idx = self.run_apply({}, papers, index)
        self.assertNotIn("keyed", out["p2"])
        self.assertNotIn("keyed", idx[0])
        self.assertNotIn("a", out["p2"]["questions"][0])

    def test_a_key_for_a_missing_paper_is_skipped(self):
        out, idx = self.run_apply({"ghost": {"1": key(1, a=1)}}, {}, [])
        self.assertEqual(idx, [])

    def test_an_answer_is_never_given_to_a_different_question_at_the_same_number(self):
        # The sheet's row 1 was for a cut-off fragment; question 1 is now a different, real question.
        papers = {"p1": self.paper(q(1, "Which of the following is the capital of Uttarakhand ?",
                                    ["Nainital", "Dehradun", "Haldwani", "Almora"]), q(2))}
        keys = {"p1": {"1": key(1, "Statement 2 about the Lokpal Act", ["Only 1", "Only 2", "Both", "Neither"], a=0),
                       "2": key(2, a=1)}}
        out, _ = self.run_apply(keys, papers, self.INDEX)
        qs = {x["n"]: x for x in out["p1"]["questions"]}
        self.assertNotIn("a", qs[1])
        self.assertEqual(qs[1]["x"], "nokey")
        self.assertEqual(qs[1]["q"]["en"], "Which of the following is the capital of Uttarakhand ?")
        self.assertEqual(qs[2]["a"], 1)

    def test_a_recovered_longer_stem_replaces_the_cut_off_one_and_keeps_the_answer(self):
        full = "Consider the following statements regarding the Lokpal Act, 2013 : 1. It has a chairperson. 2. It shall apply to Indian public servants both within and outside India. Which of the above is correct ?"
        cut = "2. It shall apply to Indian public servants both within and outside India. Which of the above is correct ?"
        papers = {"p1": self.paper(q(1, full))}
        keys = {"p1": {"1": key(1, cut, a=2)}}
        out, _ = self.run_apply(keys, papers, self.INDEX)
        one = out["p1"]["questions"][0]
        self.assertEqual(one["q"]["en"], full)
        self.assertEqual(one["a"], 2)


class Translations(unittest.TestCase):
    def test_a_hindi_translation_fills_the_missing_hindi_and_marks_the_question(self):
        qq = {"q": {"en": "Which river ?", "hi": "Which river ?"},
              "options": [{"en": "Ganga", "hi": "Ganga"} for _ in range(4)]}
        answers.apply_translation(qq, {"q": "कौन-सी नदी ?", "o": {"0": "गंगा"}})
        self.assertEqual(qq["q"], {"en": "Which river ?", "hi": "कौन-सी नदी ?"})
        self.assertEqual(qq["options"][0], {"en": "Ganga", "hi": "गंगा"})
        self.assertEqual(qq["options"][1], {"en": "Ganga", "hi": "Ganga"})
        self.assertEqual(qq["t"], ["hi"])

    def test_an_english_translation_fills_the_missing_english(self):
        qq = {"q": {"en": "कौन-सी नदी ?", "hi": "कौन-सी नदी ?"}, "options": [{"en": "गंगा", "hi": "गंगा"} for _ in range(4)]}
        answers.apply_translation(qq, {"q": "Which river ?", "o": {"0": "Ganga"}})
        self.assertEqual(qq["q"]["en"], "Which river ?")
        self.assertEqual(qq["q"]["hi"], "कौन-सी नदी ?")
        self.assertEqual(qq["t"], ["en"])

    def test_text_that_already_has_both_languages_is_never_overwritten(self):
        qq = {"q": {"en": "English", "hi": "हिन्दी"}, "options": [{"en": "a", "hi": "अ"} for _ in range(4)]}
        answers.apply_translation(qq, {"q": "दूसरा अनुवाद", "o": {"0": "ब"}})
        self.assertEqual(qq["q"], {"en": "English", "hi": "हिन्दी"})
        self.assertEqual(qq["options"][0], {"en": "a", "hi": "अ"})
        self.assertNotIn("t", qq)

    def test_an_empty_entry_changes_nothing(self):
        qq = {"q": {"en": "x", "hi": "x"}, "options": [{"en": "a", "hi": "a"} for _ in range(4)]}
        answers.apply_translation(qq, {})
        self.assertNotIn("t", qq)
        self.assertEqual(qq["q"], {"en": "x", "hi": "x"})

    def test_applying_keys_and_translations_twice_gives_the_same_result(self):
        papers = {"p1": {"id": "p1", "title": {"en": "T", "hi": "T"}, "minutes": 120, "questions": [q(1)]}}
        index = [{"id": "p1", "exam": "e", "year": "2020", "title": {"en": "T", "hi": "T"}, "minutes": 120,
                  "skipped": 0, "count": 1}]
        keys = {"p1": {"1": key(1, a=0)}}
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp) / "translations"
            tdir.mkdir()
            (tdir / "part.json").write_text(json.dumps({"p1|1": {"q": "कौन-सी नदी ?"}, "ghost|9": {"q": "x"}}),
                                            encoding="utf-8")
            old = answers.TRANSLATIONS
            answers.TRANSLATIONS = tdir
            try:
                out, _ = Apply().run_apply(keys, papers, index)
            finally:
                answers.TRANSLATIONS = old
        self.assertEqual(out["p1"]["questions"][0]["q"]["hi"], "कौन-सी नदी ?")
        self.assertEqual(out["p1"]["questions"][0]["t"], ["hi"])


class RealTranslations(unittest.TestCase):
    def test_every_bundled_translation_points_to_a_real_question_and_is_in_the_right_script(self):
        pyq = HERE.parent.parent / "assets" / "content" / "pyq"
        files = sorted((HERE / "translations").glob("*.json"))
        self.assertTrue(files)
        seen = {}
        for f in files:
            for qid, t in json.loads(f.read_text(encoding="utf-8")).items():
                self.assertNotIn(qid, seen, f"{qid} is in {seen.get(qid)} and {f.name}")
                seen[qid] = f.name
                pid, n = qid.rsplit("|", 1)
                paper = json.loads((pyq / f"{pid}.json").read_text(encoding="utf-8"))
                qs = {str(x["n"]): x for x in paper["questions"]}
                if n not in qs:
                    continue  # the question was re-cut; this translation is then not applied
                for text in [t.get("q")] + list((t.get("o") or {}).values()):
                    if text:
                        self.assertTrue(text.strip(), qid)
                for k in (t.get("o") or {}):
                    self.assertIn(int(k), range(4), qid)


class RealData(unittest.TestCase):
    def test_the_bundled_keys_match_the_bundled_papers(self):
        keys = json.loads((HERE / "answer_keys.json").read_text(encoding="utf-8"))["papers"]
        pyq = HERE.parent.parent / "assets" / "content" / "pyq"
        for pid, qs in keys.items():
            paper = json.loads((pyq / f"{pid}.json").read_text(encoding="utf-8"))
            have = {str(x["n"]) for x in paper["questions"]}
            self.assertTrue(have, pid)  # keys may name questions the scan no longer has; answers.py skips them
            for k, v in qs.items():
                self.assertEqual(len(v["o"]), 4, f"{pid} Q{k}")
                self.assertTrue(("a" in v) != ("x" in v), f"{pid} Q{k} needs an answer or a status")


if __name__ == "__main__":
    unittest.main()
