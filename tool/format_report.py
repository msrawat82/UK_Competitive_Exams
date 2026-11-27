"""Share of exam-style questions (multi-statement, match-the-list, order,
'which is NOT', assertion-reason, conclusions/assumptions, sentence checks)
in each generated question bank."""
import glob
import json
import os
import re
import sys

PAT = re.compile(
    r"Consider the following|Statements?:|Assertion|Match List|Arrange the following|Arrange .* in (ascending|descending|chronolog)|"
    r"\bNOT\b|Conclusions?:|Assumptions?:|Courses of action|"
    r"निम्नलिखित (कथनों|वाक्यों|वर्तनियों|सूत्रों)|सुमेलित|व्यवस्थित कीजिए|नहीं (है|हैं|होता|होती|बना)\?|अभिकथन|कथन:|"
    r"Which of the following (statements|pairs|sentences)|statements? (is|are) correct|"
    r"Select the (correct|incorrect) (statement|pair)|Which (one )?of the (above|given)",
    re.I)


def share(path):
    d = json.load(open(path, encoding="utf-8"))
    qs = d if isinstance(d, list) else d.get("questions", d)
    n = len(qs)
    f = sum(1 for q in qs if PAT.search((q["q"]["en"] if isinstance(q["q"], dict) else str(q["q"]))))
    return n, f


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "content", "questions", "generated")
    tot = totf = 0
    for p in sorted(glob.glob(os.path.join(root, "*.json"))):
        n, f = share(p)
        tot += n
        totf += f
        print(f"{os.path.basename(p)[:-5]:16s} {n:5d}  exam-style {f:5d}  {100 * f / max(n, 1):5.1f}%")
    print(f"{'TOTAL':16s} {tot:5d}  exam-style {totf:5d}  {100 * totf / max(tot, 1):5.1f}%")


if __name__ == "__main__":
    sys.exit(main())
