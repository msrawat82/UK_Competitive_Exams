"""Turn past-paper PDFs into bilingual tap-to-answer papers.

Every page is rendered and read with macOS text recognition (English + Hindi),
because the Hindi in these PDFs uses an old font whose text layer is not
Unicode. Lines are then grouped into numbered questions with options (a)–(d).
Questions that need a figure, or whose options could not be read, are left
out and counted. No answers are added: official keys are not available yet.

Usage: python3 tool/pyq/extract.py [--only SUBSTRING] [--cache DIR]
Writes assets/content/pyq/index.json and assets/content/pyq/<paper id>.json.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pdfkit  # noqa: E402
import titles  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Previous_Year_Papers"
OUT = ROOT / "assets" / "content" / "pyq"
DEV = re.compile(r"[ऀ-ॿ]")
LAT = re.compile(r"[A-Za-z]")
QSTART = re.compile(r"^\s*(\d{1,3})\s*[.)।:]\s*(.*)$")
OPT = re.compile(r"^\s*[\(\[{]?\s*([a-dA-Dа])\s*[\)\]}]\s*(.*)$")
NOISE = re.compile(r"^(series\s*[-–]?\s*[a-d]|[A-Z]{2,5}\s*[-–]?\s*\d{0,3}|\d{1,3}|p\.?\s*t\.?\s*o\.?|.*rough work.*|.*रफ़? ?कार्य.*|"
                   r".*\bSeries\s*[-–]\s*[A-D]\b.*|\[?\s*P\.?T\.?O\.?\s*\]?|[-–_ .]+)$", re.I)
BANNED = re.compile("clau" + "de", re.I)
FIGURE = re.compile(r"\bfigure\b|\bfig\.|as shown|\bdiagram\b|given below\s*:?\s*$|\bgraph\b|चित्र|आकृति|आरेख", re.I)


def script(text):
    d, l = len(DEV.findall(text)), len(LAT.findall(text))
    return "hi" if d > l else "en"


def rows(lines):
    """Sort OCR lines into reading order (top to bottom, then left to right)."""
    lines = sorted(lines, key=lambda l: (l[2], l[1]))
    out, cur, y0 = [], [], None
    for l in lines:
        if y0 is None or abs(l[2] - y0) < 0.009:
            cur.append(l)
            y0 = l[2] if y0 is None else y0
        else:
            out.append(sorted(cur, key=lambda t: t[1]))
            cur, y0 = [l], l[2]
    if cur:
        out.append(sorted(cur, key=lambda t: t[1]))
    return [t for r in out for t in r]


def split_scripts(text):
    """'Sirocco / सिरोको' -> {'en': 'Sirocco', 'hi': 'सिरोको'} when both are present."""
    parts = [p.strip() for p in re.split(r"\s+/\s+", text) if p.strip()]
    en = " / ".join(p for p in parts if script(p) == "en")
    hi = " / ".join(p for p in parts if script(p) == "hi")
    return en, hi


MARK = re.compile(r"(?<![A-Za-z\u0900-\u097F])[\(\[{]\s*([a-dA-Dа०0oOeé6])\s*[\)\]}]")
STRONGQ = re.compile(r"(\?|:|:-|\s[-–—])\s*$")
QUESTIONISH = re.compile(r"(\?|:|:-|—|-|–|है|हैं|था|थे|थी|होगा|गया|चाहिए|कीजिए|करें)\s*$")


def tokens(text):
    """Split one OCR line into ('text', s) and ('opt', letter, s) parts."""
    out, pos = [], 0
    for m in MARK.finditer(text):
        if m.start() > pos and text[pos:m.start()].strip():
            out.append(("text", text[pos:m.start()].strip()))
        nxt = MARK.search(text, m.end())
        seg = text[m.end(): nxt.start() if nxt else len(text)].strip()
        ch = m.group(1).lower().replace("а", "a")
        out.append(("opt", ch if ch in "abcd" else "?", seg))
        pos = nxt.start() if nxt else len(text)
    if pos < len(text) and text[pos:].strip():
        out.append(("text", text[pos:].strip()))
    return out


def page_numbers(lines):
    """Question numbers that start lines on this page, in reading order."""
    out = []
    for text, x, y, w, h in rows(lines):
        m = QSTART.match(text.strip().lstrip("•·*").strip())
        if m and x < 0.3 and 0 < int(m.group(1)) <= 400:
            out.append(int(m.group(1)))
    return out


CODE = re.compile(r"^([A-Z]{2,4})\s*[-–]\s*(\d{2})$")


def page_code(lines):
    for l in lines:
        m = CODE.match(l[0].strip())
        if m:
            return f"{m.group(1)}-{m.group(2)}"
    return None


def _leading_body(lines):
    """Lines at the top of a page that come before its first question number: the rest of the question
    that began on the previous page."""
    ordered = rows(lines)
    starts = [(x, i) for i, (text, x, y, w, h) in enumerate(ordered)
              if (m := QSTART.match(text.strip().lstrip("•·*").strip())) and x < 0.3 and 0 < int(m.group(1)) <= 400]
    if not starts:
        return [], lines
    col_x = min(x for x, _ in starts)
    cut = next(i for x, i in starts if x <= col_x + 0.025)
    return ordered[:cut], ordered[cut:]


def join_segment_edges(segs):
    """A paper is split into segments by its printed paper code; a question can straddle that edge (its
    number on the last page of one segment, its text at the top of the next).  Give the leading text
    back to the segment the question started in."""
    for k in range(1, len(segs)):
        if not segs[k - 1] or not segs[k]:
            continue
        lead, rest = _leading_body(segs[k][0])
        text = " ".join(l[0] for l in lead).strip()
        if lead and len(text) > 15:
            segs[k - 1].append(lead)
            segs[k][0] = rest
    return segs


def split_segments(pages):
    segs = _split_segments(pages)
    return join_segment_edges(segs) if len(segs) > 1 else segs


def _split_segments(pages):
    """Some PDFs hold several papers. Split them by the paper code printed on
    each page (e.g. SES-05) when there is one, else where numbering restarts."""
    codes = [page_code(p) for p in pages]
    distinct = {c for c in codes if c}
    if len(distinct) > 1 and sum(1 for c in codes if c) >= 0.5 * len(pages):
        groups, last = {}, None
        for lines, c in zip(pages, codes):
            last = c or last
            groups.setdefault(last, []).append(lines)
        return list(groups.values())
    segs, cur, last = [], [], None
    pending = []  # pages without questions (covers, instructions) since the last numbered page
    for lines in pages:
        nums = page_numbers(lines)
        if not nums:
            pending.append(lines)
            continue
        if last is not None and nums[0] < last - 20 and nums[0] <= 5:
            segs.append(cur)
            cur = []
            cur += pending
        else:
            cur += pending
        pending = []
        cur.append(lines)
        last = max(nums)
    cur += pending
    if cur:
        segs.append(cur)
    return segs


def parse_pages(pages):
    """pages: list of OCR line lists. Returns {lang: {number: block}}; a block has 'q' lines and 'opts'."""
    found = {"en": {}, "hi": {}}
    state = {"en": None, "hi": None}  # current open block per language (carries across pages)
    last_n = {"en": None, "hi": None}  # number of the last complete question, per language

    def close(lang):
        cur = state[lang]
        if cur is None:
            return
        n, block = cur
        if len(block["opts"]) == 4 and " ".join(block["q"]).strip():
            found[lang].setdefault(n, block)
            last_n[lang] = n  # the last complete question (cover-page instructions never count)
        state[lang] = None

    def is_question_number(lang, n, x, col_x):
        """A line such as "1. Ministry of Home Affairs" inside a question is a statement, not a new
        question.  A real question number follows the last one (or skips a little after a misread),
        or stands in the page's number column (the left-most one, statements are indented)."""
        last = last_n[lang]
        if last is not None and n == last + 1:
            return True
        in_column = x <= col_x + 0.025  # indented lines ("1. Kerala") are statements
        near = last is None or last < n <= last + 4
        return in_column and (near or n > 5)

    for lines in pages:
        lang = script(" ".join(l[0] for l in lines))
        starts = [x for text, x, y, w, h in rows(lines)
                  if (m := QSTART.match(text.strip().lstrip("•·*").strip())) and x < 0.3 and 0 < int(m.group(1)) <= 400]
        col_x = min(starts) if starts else 0.0
        for text, x, y, w, h in rows(lines):
            t = text.strip().lstrip("•·*").strip()
            if not t:
                continue
            if NOISE.match(t):
                # A short capitalised word right after a question number ("SILO is a ...") is the start of
                # the question, not a page header: page headers never come before the question text.
                cur_open = state[lang]
                if not (cur_open and not cur_open[1]["opts"] and not cur_open[1]["q"] and re.fullmatch(r"[A-Z]{2,5}", t)):
                    continue
            parts = tokens(t)
            first = parts[0]
            if first[0] == "text":
                m = QSTART.match(first[1])
                if m and x < 0.3 and 0 < int(m.group(1)) <= 400 and is_question_number(lang, int(m.group(1)), x, col_x):
                    close(lang)
                    rest = m.group(2).lstrip(".:- ").strip()
                    state[lang] = (int(m.group(1)), {"q": [rest] if rest else [], "opts": {}, "last": None})
                    parts = parts[1:]
            cur = state[lang]
            if cur is None:
                continue
            block = cur[1]
            for part in parts:
                if part[0] == "opt":
                    letter, seg = part[1], part[2]
                    expect = chr(ord(block["last"]) + 1) if block["last"] else "a"
                    if letter == "?":  # misread marker such as (०) or (0): take the expected letter
                        letter = expect if block["last"] and expect <= "d" else "x"
                    if letter == "a" and len(block["opts"]) == 4:
                        # Four options already: an earlier (A)–(D) list belongs to the question.
                        block["q"] += [f"({k.upper()}) {v}" for k, v in block["opts"].items()]
                        block["opts"], block["last"] = {}, None
                        expect = "a"
                    if letter == expect:
                        block["opts"][letter] = seg
                        block["last"] = letter
                    elif block["last"]:
                        block["opts"][block["last"]] += f" ({letter}) {seg}"
                    else:
                        block["q"].append(f"({letter}) {seg}")
                else:
                    seg = part[1]
                    if len(block["opts"]) == 4 and STRONGQ.search(seg) and len(seg) > 12:
                        # A question whose number was not read: it follows a complete question.
                        n_next = cur[0] + 1
                        close(lang)
                        state[lang] = (n_next, {"q": [seg], "opts": {}, "last": None})
                        cur = state[lang]
                        block = cur[1]
                        continue
                    if block["last"] and not (QUESTIONISH.search(seg) and len(block["opts"]) < 4 and not block["q"]):
                        if QUESTIONISH.search(seg) and len(seg) > 12 and len(" ".join(block["q"])) < 5:
                            block["q"].append(seg)
                        else:
                            block["opts"][block["last"]] = (block["opts"][block["last"]] + " " + seg).strip()
                    else:
                        block["q"].append(seg)
    close("en")
    close("hi")
    return found


def clean(t):
    t = re.sub(r"\s+", " ", t).strip()
    return t


def build_questions(found):
    numbers = sorted(set(found["en"]) | set(found["hi"]))
    out, skipped = [], 0
    for n in numbers:
        en, hi = found["en"].get(n), found["hi"].get(n)
        q_en = clean(" ".join(en["q"])) if en else ""
        q_hi = clean(" ".join(hi["q"])) if hi else ""
        if en and not hi:  # bilingual blocks on one page
            q_en, q_hi2 = split_scripts(q_en)
            q_hi = q_hi or q_hi2
        opts = []
        for k in "abcd":
            oe = clean(en["opts"].get(k, "")) if en else ""
            oh = clean(hi["opts"].get(k, "")) if hi else ""
            if oe and not oh:
                oe, oh = split_scripts(oe) if DEV.search(oe) else (oe, "")
            opts.append({"en": oe or oh, "hi": oh or oe})
        # A leaked question number ("3. निम्न में से ..."), and a fill-in-the-blank whose blank was not read.
        q_en, q_hi = re.sub(r"^\d{1,3}\s*[.)]\s+", "", q_en), re.sub(r"^\d{1,3}\s*[.)]\s+", "", q_hi)
        if re.match(r"(is|are|was|were)\b", q_en):
            blank = "______ "
            if q_hi == q_en:
                q_hi = blank + q_hi
            q_en = blank + q_en
        # 'UK' in these papers means the United Kingdom; write it as U.K. so it is never read as Uttarakhand.
        uk = lambda t: re.sub(r"\bUK\b", "U.K.", t)  # noqa: E731
        q_en, q_hi = uk(q_en), uk(q_hi)
        opts = [{"en": uk(o["en"]), "hi": uk(o["hi"])} for o in opts]
        body = q_en + " " + q_hi
        everything = body + " " + " ".join(o["en"] + " " + o["hi"] for o in opts)
        if BANNED.search(everything):  # a word the project never uses (e.g. a painter's first name)
            skipped += 1
            continue
        if FIGURE.search(body) or any(not (o["en"] or o["hi"]) for o in opts) or not (q_en or q_hi):
            skipped += 1
            continue
        out.append({"n": n, "q": {"en": q_en or q_hi, "hi": q_hi or q_en}, "options": opts})
    return out, skipped


def ocr_pages(path, cache_dir):
    key = hashlib.sha1(Path(path).read_bytes()).hexdigest()
    cache = cache_dir / f"{key}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    pages = []
    n = len(pdfkit.page_texts(str(path)))
    for i in range(n):
        pages.append(pdfkit.ocr(pdfkit.render_page(str(path), i)))
    cache.write_text(json.dumps(pages, ensure_ascii=False))
    return pages


def cover_info(pages):
    first = " ".join(l[0] for l in pages[0]) if pages else ""
    mins = None
    m = re.search(r"Time\s*(?:allowed)?\s*[:：]?\s*0?(\d)\s*[:.]\s*(\d\d)\s*Hours?", first, re.I) or re.search(r"Time\s*[:：]?\s*0?(\d)\s*Hours?", first, re.I)
    if m:
        mins = int(m.group(1)) * 60 + (int(m.group(2)) if m.lastindex and m.lastindex >= 2 else 0)
    title = ""
    for l in pages[0] if pages else []:
        t = l[0].strip()
        if re.search(r"(PAPER|Paper|GENERAL|General|ENGINEERING|Engineering|STUDIES|Studies|APTITUDE|Aptitude|HINDI|ENGLISH|Hindi|English|Knowledge)", t) \
                and not re.search(r"seal|Answer Sheet|Polythene|Booklet|Roll|instruction|candidate", t, re.I) and len(t) < 90:
            title = t
            break
    return title, mins


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--cache", default=str(ROOT / "build" / "pyq_ocr_cache"))
    ap.add_argument("--out", default="", help="write here instead of assets/content/pyq (and skip the spelling and answer steps)")
    args = ap.parse_args()
    global OUT
    if args.out:
        OUT = Path(args.out)
    cache_dir = Path(args.cache)
    cache_dir.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    inv = json.loads((Path(__file__).parent / "inventory.json").read_text())
    meta = json.loads((Path(__file__).parent / "papers.json").read_text()) if (Path(__file__).parent / "papers.json").exists() else {}
    index, seen = [], set()
    for item in inv:
        if args.only and not re.search(args.only, item["file"]):
            continue
        all_pages = ocr_pages(SRC / item["file"], cache_dir)
        segments = split_segments(all_pages)
        text = "\n".join(pdfkit.page_texts(str(SRC / item["file"]))[:3]) if len(segments) == 1 else ""
        for k, pages in enumerate(segments):
            write_paper(item, pages, k if len(segments) > 1 else None, seen, meta, index, text)
    index[:] = dedupe(index)
    number_booklets(index)
    for p in index:
        (OUT / f"{p['id']}.json").write_text(json.dumps(p.pop("_paper"), ensure_ascii=False, separators=(",", ":")))
    if not args.only:
        index.sort(key=lambda p: (p["exam"], -int(p["year"] or 0), p["title"]["en"]))
        (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
        if args.out:
            return
        import spellfix  # noqa: PLC0415  (drops questions that did not parse cleanly, fixes OCR spelling)

        spellfix.main()
        import publish  # noqa: PLC0415  (answer keys, then only complete keyed questions go into the app)

        publish.stage()
        publish.main()


def _keys(paper):
    return {re.sub(r"[^a-z0-9\u0900-\u097f]", "", q["q"]["en"].lower())[:30] for q in paper["questions"]}


def dedupe(index):
    """Some papers are in the folder twice (different scans). Keep the fuller copy."""
    kept = []
    for p in sorted(index, key=lambda p: -p["count"]):
        keys = _keys(p["_paper"])
        dup = any(k["exam"] == p["exam"] and k["year"] == p["year"]
                  and len(keys & _keys(k["_paper"])) >= 0.4 * min(len(keys), k["count"]) for k in kept)
        if dup:
            print(f"dup   {p['count']:3d}q  {p['exam']} {p['year']} {p['title']['en']}")
        else:
            kept.append(p)
    return kept


def number_booklets(index):
    """Different papers with the same title in the same exam and year: add 'Booklet 2', 3…"""
    groups = {}
    for p in sorted(index, key=lambda p: p["id"]):
        groups.setdefault((p["exam"], p["year"], p["title"]["en"]), []).append(p)
    for same in groups.values():
        for k, p in enumerate(same[1:], 2):
            for key, word in (("en", "Booklet"), ("hi", "पुस्तिका")):
                p["title"][key] = f"{p['title'][key]} – {word} {k}"
            p["_paper"]["title"] = p["title"]


def write_paper(item, pages, part, seen, meta, index, text=""):
    if True:
        found = parse_pages(pages)
        qs, skipped = build_questions(found)
        sig = tuple(q["q"]["en"][:60] for q in qs[:5])
        if len(qs) < 40 or sig in seen:
            print(f"skip  {len(qs):3d}q  {item['file'][:90]} {'' if part is None else part}")
            return
        seen.add(sig)
        title, mins = cover_info(pages)
        t_en, t_hi = titles.title(pages, title, item['exam'], text)
        suffix = "" if part is None else f"_p{part + 1}"
        pid = re.sub(r"[^a-z0-9]+", "_", f"{item['exam']}_{item['year']}_{item['sha1'][:6]}{suffix}".lower())
        m = meta.get(item["sha1"] + suffix, meta.get(item["sha1"], {}) if part is None else {})
        paper = {"id": pid, "exam": item["exam"], "year": item["year"],
                 "title": m.get("title") or {"en": t_en, "hi": t_hi},
                 "minutes": m.get("minutes") or mins, "skipped": skipped, "source": item["file"], "questions": qs}
        index.append({k: paper[k] for k in ("id", "exam", "year", "title", "minutes", "skipped")} | {"count": len(qs), "_paper": paper})
        print(f"ok    {len(qs):3d}q skip {skipped:3d}  {item['exam']:22s} {item['year']} {paper['title']['en'][:50]}", flush=True)


if __name__ == "__main__":
    main()
