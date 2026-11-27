"""Report how many more questions each subject needs for 20 fully separate
mock sets in every paper.  Usage: python3 tool/shortfall.py"""
import glob
import json
from collections import Counter, defaultdict

SETS = 20
cnt = Counter()
for f in glob.glob("assets/content/questions/**/*.json", recursive=True):
    for q in json.load(open(f)):
        cnt[q["subject"]] += 1
need = defaultdict(int)  # subject -> required pool size
worst = []
for e in json.load(open("assets/content/exams.json")):
    for p in e["papers"]:
        if p.get("descriptive"):
            continue
        for s in p.get("sections", []):
            subs, n = s["subjects"], s["questions"]
            if not n:
                continue
            pool = sum(cnt[x] for x in subs)
            sets = pool // n
            if sets < SETS:
                worst.append((sets, f"{e['id']}/{p['id']}", s["title"]["en"], subs, n, pool))
            # spread the requirement over the section's subjects by current share
            for x in subs:
                share = cnt[x] / pool if pool else 1 / len(subs)
                need[x] = max(need[x], int(SETS * n * share + 0.999))
for w in sorted(worst):
    print(f"{w[0]:2d} sets  {w[1]:28s} {w[2][:32]:32s} need {w[4]}/set, pool {w[5]}")
print()
for x in sorted(need):
    gap = need[x] - cnt[x]
    if gap > 0:
        print(f"{x:13s} have {cnt[x]:5d}  need {need[x]:5d}  short {gap:5d}")
