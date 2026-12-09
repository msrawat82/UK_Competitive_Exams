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


def q(n, text="q"):
    return {"n": n, "q": {"en": text, "hi": text}, "options": [{"en": o, "hi": o} for o in "abcd"]}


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

    def test_answers_corrections_and_counts_are_applied(self):
        papers = {"p1": {"id": "p1", "title": {"en": "T", "hi": "T"}, "minutes": 120,
                         "questions": [q(1), q(2), q(3), q(4)]}}
        index = [{"id": "p1", "exam": "e", "year": "2020", "title": {"en": "T", "hi": "T"}, "minutes": 120,
                  "skipped": 0, "count": 4}]
        fixed = {"en": "fixed", "hi": "fixed"}
        keys = {"p1": {
            "1": {"q": fixed, "o": [fixed] * 4, "a": 2},
            "2": {"q": fixed, "o": [fixed] * 4, "x": "cancelled"},
            "3": {"q": fixed, "o": [fixed] * 4, "x": "nokey"},
            "4": {"q": fixed, "o": [fixed] * 4, "a": 0},
        }}
        out, idx = self.run_apply(keys, papers, index)
        qs = {x["n"]: x for x in out["p1"]["questions"]}
        self.assertEqual(qs[1]["a"], 2)
        self.assertEqual(qs[1]["q"]["en"], "fixed")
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
        fixed = {"en": "x", "hi": "x"}
        out, idx = self.run_apply({"ghost": {"1": {"q": fixed, "o": [fixed] * 4, "a": 1}}}, {}, [])
        self.assertEqual(idx, [])


class RealData(unittest.TestCase):
    def test_the_bundled_keys_match_the_bundled_papers(self):
        keys = json.loads((HERE / "answer_keys.json").read_text(encoding="utf-8"))["papers"]
        pyq = HERE.parent.parent / "assets" / "content" / "pyq"
        for pid, qs in keys.items():
            paper = json.loads((pyq / f"{pid}.json").read_text(encoding="utf-8"))
            have = {str(x["n"]) for x in paper["questions"]}
            self.assertEqual(set(qs), have, pid)
            for k, v in qs.items():
                self.assertEqual(len(v["o"]), 4, f"{pid} Q{k}")
                self.assertTrue(("a" in v) != ("x" in v), f"{pid} Q{k} needs an answer or a status")


if __name__ == "__main__":
    unittest.main()
