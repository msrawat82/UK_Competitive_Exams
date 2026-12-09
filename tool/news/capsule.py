#!/usr/bin/env python3
"""Builds the daily Uttarakhand current-affairs capsule from public news feeds.

    python3 tool/news/capsule.py                 # build only, write news_site/capsule.json
    python3 tool/news/capsule.py --publish       # build, then publish to the free hosting site
    python3 tool/news/capsule.py --publish --if-stale   # skip if today's capsule is already published

What it does
  1. Reads RSS feeds (Google News searches, Amar Ujala, Times of India, Hindustan
     Times, The Hindu, PIB) in Hindi and English.
  2. Drops crime, accident and gossip stories; keeps what matters for the state
     exams (governance, appointments, jobs, economy, environment, culture, law,
     awards). Each headline gets a topic and a score.
  3. Merges the same story reported by several publishers; a story that many
     publishers carry ranks higher.
  4. Writes a small JSON file with headlines only (title, publisher, link, time).
     Readers tap through to the publisher for the full story. Nothing is
     translated: Hindi headlines come from Hindi sources, English from English.

Only the Python standard library is used.
"""
import argparse
import email.utils
import html
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = Path(__file__).resolve().parent.parent.parent
SITE_DIR = ROOT / "news_site"
OUT = SITE_DIR / "capsule.json"
STATE = Path(__file__).resolve().parent / ".state.json"
FIREBASE_PROJECT = "ukcompetitiveexam"
SITE_URL = "https://uttarakhand-exam-news.web.app/capsule.json"

WINDOW_HOURS = 30  # news older than this is ignored
MAX_STATE = 12  # headlines per language
MAX_NATIONAL = 6
MAX_PER_CATEGORY = 4  # keeps one topic from filling the list
MIN_SCORE = 6.0
MIN_ITEMS_TO_PUBLISH = 4  # below this, keep yesterday's capsule

BROWSER_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def _gn(query, lang):
    """A Google News search feed."""
    q = urllib.parse.quote(query)
    ed = "hl=en-IN&gl=IN&ceid=IN:en" if lang == "en" else "hl=hi&gl=IN&ceid=IN:hi"
    return f"https://news.google.com/rss/search?q={q}&{ed}"


# (name, url, language, scope)
FEEDS = [
    ("Google News", _gn("Uttarakhand when:2d", "en"), "en", "state"),
    ("Google News", _gn("Uttarakhand (cabinet OR scheme OR policy OR recruitment OR UKSSSC OR UKPSC OR \"High Court\") when:2d", "en"), "en", "state"),
    ("Google News", _gn("उत्तराखंड when:2d", "hi"), "hi", "state"),
    ("Google News", _gn("उत्तराखंड (कैबिनेट OR योजना OR भर्ती OR आयोग OR नीति OR हाईकोर्ट) when:2d", "hi"), "hi", "state"),
    ("Amar Ujala", "https://www.amarujala.com/rss/uttarakhand.xml", "hi", "state"),
    ("Times of India", "https://timesofindia.indiatimes.com/rssfeeds/3947067.cms", "en", "state"),
    ("Hindustan Times", "https://www.hindustantimes.com/feeds/rss/cities/dehradun-news/rssfeed.xml", "en", "state"),
    ("PIB", "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3", "en", "national"),
    ("PIB", "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=2&Regid=3", "hi", "national"),
    ("The Hindu", "https://www.thehindu.com/news/national/feeder/default.rss", "en", "national"),
    ("Google News", _gn("India (Union Cabinet OR RBI OR \"Supreme Court\" OR ISRO OR \"Lok Sabha\") when:1d", "en"), "en", "national"),
    ("Google News", _gn("भारत (केंद्रीय कैबिनेट OR आरबीआई OR सुप्रीम कोर्ट OR इसरो) when:1d", "hi"), "hi", "national"),
]

# --------------------------------------------------------------------------
# Topics. Patterns mix English and Hindi. \b is used only on Latin words,
# because Hindi vowel signs are not "word" characters in regular expressions.
# --------------------------------------------------------------------------
CATEGORIES = [
    ("governance", 5, ("Governance & schemes", "शासन व योजनाएँ"),
     r"cabinet|approves|approved|sanction|scheme|yojana|mission|policy|\bbill\b|ordinance|notification|\bmou\b|"
     r"launch|inaugurat|foundation stone|कैबिनेट|मंजूर|स्वीकृ|योजना|मिशन|नीति|विधेयक|अध्यादेश|अधिनियम|अधिसूचना|एमओयू|शुभारंभ|लोकार्पण|शिलान्यास"),
    ("admin", 4, ("Administration & appointments", "प्रशासन व नियुक्तियाँ"),
     r"\bIAS\b|\bPCS\b|\bIPS\b|transfer|reshuffle|appoint|chief secretary|\bDGP\b|governor|new uniform|"
     r"तबादल|फेरबदल|नियुक्त|मुख्य सचिव|डीजीपी|राज्यपाल|आईएएस|पीसीएस|आईपीएस|नई वर्दी"),
    ("jobs", 5, ("Education & jobs", "शिक्षा व रोज़गार"),
     r"recruit|vacanc|UKSSSC|UKPSC|UTET|\bexam|\bresult|admit card|admission|scholarship|university|polytechnic|teacher|"
     r"भर्ती|रिक्त|आयोग|परीक्षा|परिणाम|प्रवेश|छात्रवृत्ति|विश्वविद्यालय|पॉलीटेक्निक|शिक्षक"),
    ("economy", 4, ("Economy & infrastructure", "अर्थव्यवस्था व अवसंरचना"),
     r"invest|summit|budget|\bGDP\b|revenue|railway|tunnel|highway|airport|ropeway|bridge|project|\bcrore|industr|startup|"
     r"निवेश|सम्मिट|बजट|राजस्व|रेल|सुरंग|हाईवे|एयरपोर्ट|रोपवे|पुल|परियोजना|करोड़|उद्योग|स्टार्टअप"),
    ("environment", 4, ("Environment & disaster", "पर्यावरण व आपदा"),
     r"cloudburst|landslide|glacier|avalanche|flood|earthquake|wildlife sanctuary|tiger reserve|national park|climate|disaster|"
     r"आपदा|बादल फट|भूस्खलन|ग्लेशियर|हिमस्खलन|बाढ़|भूकंप|वन्यजीव|बाघ संरक्षित|राष्ट्रीय उद्यान|जलवायु"),
    ("culture", 3, ("Culture, tourism & yatra", "संस्कृति, पर्यटन व यात्रा"),
     r"char dham|kedarnath|badrinath|gangotri|yamunotri|hemkund|festival|mahotsav|tourism|pilgrim|yatra|heritage|"
     r"चारधाम|केदारनाथ|बद्रीनाथ|गंगोत्री|यमुनोत्री|हेमकुंड|महोत्सव|पर्यटन|तीर्थ|यात्रा|विरासत"),
    ("law", 4, ("Law & courts", "कानून व न्यायालय"),
     r"high court|supreme court|\bUCC\b|uniform civil code|tribunal|हाईकोर्ट|हाई कोर्ट|सुप्रीम कोर्ट|समान नागरिक संहिता|यूसीसी"),
    ("awards", 3, ("Awards & sports", "सम्मान व खेल"),
     r"award|medal|national games|champion|पुरस्कार|सम्मानित|पदक|राष्ट्रीय खेल|चैंपियन"),
]


def words(pattern):
    """Compiles alternatives so each must START a word ('commissioner' must not
    match 'mission', and the Hindi 'रणनीति' must not match 'नीति'). Endings may vary."""
    parts = []
    for alt in pattern.split("|"):
        if re.search(r"[\u0900-\u097F]", alt):
            alt = "(?<![\u0900-\u097F])" + alt
        elif alt[:1].isalpha():
            alt = r"\b" + alt
        parts.append(alt)
    return re.compile("|".join(parts), re.I)


_CATEGORY_RE = [(k, w, words(p)) for k, w, _l, p in CATEGORIES]

# Crime, accidents and gossip. A story is dropped unless a strong policy topic
# (governance, jobs, law, administration) also matches.
NOISE_RE = words(
    r"murder|stabb|killed|\bdies\b|\bdied\b|dead body|found dead|suicide|\brape|molest|assault|\bloot|theft|robbery|"
    r"road accident|crushed|drown|dog bite|bitten|viral|bollywood|celebrity|wedding|horoscope|rashifal|gold price|petrol price|"
    r"हत्या|मौत|मृत|शव|आत्महत्या|दुष्कर्म|छेड़छाड़|लूट|चोरी|हादसा|दुर्घटना|कुत्ते ने|वायरल|बॉलीवुड|शादी|राशिफल|सोने|पेट्रोल|"
    r"खाई में गिरी|ठगी|तस्कर|गिरफ्तार|धोखाधड़ी|मारपीट|वारदात|survives|steps on|stepped on|biker")
STRONG_TOPICS = {"governance", "jobs", "law", "admin"}

# "10 big stories of the day" style roundups repeat other headlines and are always dropped.
ROUNDUP_RE = words(r"दिनभर|बड़ी खबरें|top \d+|news roundup|morning bulletin|live updates|headlines today|दिन भर की")

# Party strategy and rallies are not exam material: the score is lowered.
PARTY_RE = words(r"congress|\bBJP\b|\bAAP\b|opposition|rally|\bUKD\b|कांग्रेस|भाजपा|विपक्ष|रैली|चुनावी|उत्थान यात्रा|दल का")
PARTY_PENALTY = 3.0

# National scope: the story must really be about India as a whole.
NATIONAL_RE = words(r"union cabinet|union minister|union government|union budget|centre|cabinet|supreme court|parliament|lok sabha|rajya sabha|\bRBI\b|\bISRO\b|prime minister|"
                    r"\bPM\b|president|india|niti aayog|election commission|केंद्र|कैबिनेट|सुप्रीम कोर्ट|संसद|लोकसभा|राज्यसभा|"
                    r"आरबीआई|इसरो|प्रधानमंत्री|राष्ट्रपति|भारत|निर्वाचन आयोग")

SOURCE_WEIGHT = [
    (re.compile(r"pib|press information|ddnews|prasar|newsonair|government of|\.gov", re.I), 3.0),
    (re.compile(r"press trust|\bpti\b|the hindu|hindustan times|times of india|economic times|et government|theprint|"
                r"indian express|livemint|business standard|ndtv|india today|news18|firstpost", re.I), 2.0),
    (re.compile(r"amar ujala|jagran|bhaskar|live hindustan|hindustan|aajtak|aaj tak|abp|zee|navbharat|dainik", re.I), 1.5),
]

# Sites that only re-post other people's stories, or post unchecked material.
BLOCKED_SOURCES = re.compile(r"taxcorp|head ?topics|whispers in the corridors|liveskgnews|newsbreak|msn|yahoo", re.I)

STOPWORDS = set("""the a an of in on to for and at by with from is are as be it its after over into new says say
के में को से की का और ने पर है हैं भी एक यह इस कि या तो लिए हो गया गई गए रहे रहा रही अब जा करने किया
uttarakhand उत्तराखंड dhami धामी government govt सरकार state राज्य news today बड़ा बड़ी big major
""".split())

# The same word written in Hindi and English, or in another form, counts as one.
ALIASES = {"आईएएस": "ias", "पीसीएस": "pcs", "आईपीएस": "ips", "सीएम": "cm", "देहरादून": "dehradun",
           "तबादले": "transfer", "तबादला": "transfer", "ट्रांसफर": "transfer", "transfers": "transfer",
           "transferred": "transfer", "फेरबदल": "reshuffle", "अधिकारियों": "officer", "अफसरों": "officer",
           "अधिकारी": "officer", "अफसर": "officer", "officers": "officer", "सुप्रीम": "supreme", "कोर्ट": "court",
           "कैबिनेट": "cabinet", "मंजूरी": "approve", "approved": "approve", "approves": "approve"}


# --------------------------------------------------------------------------
# Reading feeds
# --------------------------------------------------------------------------
def clean_title(raw, source=""):
    t = html.unescape(re.sub(r"<[^>]+>", " ", raw or ""))
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"\s*[-–|]\s*(?:https?://|www\.)\S+\s*$", "", t)  # a web address left at the end
    if source:  # Google News appends " - Publisher"
        t = re.sub(r"\s*[-–|]\s*" + re.escape(source) + r"\s*$", "", t, flags=re.I)
    else:
        t = re.sub(r"\s+-\s+[^-]{2,40}$", "", t) if t.count(" - ") == 1 and len(t) > 60 else t
    return t.strip(" -–|")


def detect_lang(title, declared):
    """'hi' when most letters are Devanagari, 'en' when almost none are."""
    dev = len(re.findall(r"[\u0900-\u097F]", title))
    letters = len(re.findall(r"[A-Za-z\u0900-\u097F]", title)) or 1
    share = dev / letters
    return "hi" if share > 0.3 else "en" if share < 0.05 else declared


def clean_source(source, fallback):
    source = (source or "").strip()
    if source.startswith("http"):
        host = urllib.parse.urlparse(source).netloc.lower().removeprefix("www.")
        return host or fallback
    return source or fallback


def parse_time(text):
    if not text:
        return None
    text = text.strip()
    try:
        dt = email.utils.parsedate_to_datetime(text)
    except (TypeError, ValueError):
        dt = None
    if dt is None:
        try:
            dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=IST)
    return dt.astimezone(IST)


def parse_feed(xml_text, feed_name, lang, scope, undated_ok=False, now=None):
    """Returns raw items: dict(title, source, url, published, lang, scope)."""
    try:
        root = ET.fromstring(xml_text.lstrip("﻿").encode("utf-8"))
    except ET.ParseError:
        return []
    out = []
    for it in root.iter("item"):
        source = clean_source(it.findtext("source"), feed_name)
        title = clean_title(it.findtext("title"), source if feed_name == "Google News" else "")
        url = (it.findtext("link") or "").strip()
        when = parse_time(it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date"))
        if when is None and undated_ok:
            when = (now or datetime.now(IST)) - timedelta(hours=2)
        if not title or not url.startswith("https://") or when is None:
            continue
        out.append(dict(title=title, source=source, url=url, published=when,
                        lang=detect_lang(title, lang), scope=scope))
    return out


def fetch(url, tries=2, timeout=20):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": BROWSER_UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:  # network trouble: try again, then give up on this feed
            last = e
            time.sleep(2)
    raise RuntimeError(str(last))


def gather(feeds=FEEDS, fetcher=fetch):
    items, report = [], []
    for name, url, lang, scope in feeds:
        try:
            got = parse_feed(fetcher(url), name, lang, scope, undated_ok=(name == "PIB"))
            items += got
            report.append(dict(name=name, lang=lang, scope=scope, ok=True, count=len(got)))
        except Exception as e:
            report.append(dict(name=name, lang=lang, scope=scope, ok=False, count=0, error=str(e)[:120]))
    return items, report


# --------------------------------------------------------------------------
# Ranking
# --------------------------------------------------------------------------
def classify(title):
    """(category key or None, is_noise)"""
    hits = [(w, k) for k, w, rx in _CATEGORY_RE if rx.search(title)]
    best = max(hits)[1] if hits else None
    if ROUNDUP_RE.search(title):
        return best, True
    noise = bool(NOISE_RE.search(title))
    if noise and best not in STRONG_TOPICS:
        return best, True
    return best, False


def source_weight(source):
    for rx, w in SOURCE_WEIGHT:
        if rx.search(source or ""):
            return w
    return 1.0


def tokens(title):
    out = set()
    for w in re.findall(r"[\w\u0900-\u097F]+", title.lower()):
        w = ALIASES.get(w, w)
        if len(w) > 1 and w not in STOPWORDS:
            out.add(w)
    return out


def similar(a, b):
    if not a or not b:
        return False
    inter = len(a & b)
    return inter >= 3 and inter / min(len(a), len(b)) >= 0.5


def loosely_similar(a, b):
    """Used on the final shortlist, where a wrong merge costs little: two shared
    words are enough when they make up most of the shorter headline."""
    inter = len(a & b)
    return inter >= 2 and inter / min(len(a), len(b)) >= 0.6


def cluster(items):
    """Groups items about the same story (same language). Returns lists of items."""
    for it in items:
        it["_tok"] = tokens(it["title"])
    parent = list(range(len(items)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i]["lang"] == items[j]["lang"] and similar(items[i]["_tok"], items[j]["_tok"]):
                parent[find(i)] = find(j)
    groups = {}
    for i, it in enumerate(items):
        groups.setdefault(find(i), []).append(it)
    return list(groups.values())


def score_item(it, now, category, corroboration):
    age_h = (now - it["published"]).total_seconds() / 3600
    if age_h > WINDOW_HOURS or age_h < -1:
        return None
    weights = {k: w for k, w, _ in [(c[0], c[1], 0) for c in CATEGORIES]}
    s = weights[category] + source_weight(it["source"])
    s += 2 if age_h <= 6 else 1 if age_h <= 18 else 0
    s += min(6, 2 * (corroboration - 1))
    if PARTY_RE.search(it["title"]):
        s -= PARTY_PENALTY
    return s


def rank_items(items, now):
    """Cleans, groups and scores raw items. Returns {(scope, lang): [(score, item, publishers)]}."""
    fresh = []
    seen_urls = set()
    for it in items:
        if it["url"] in seen_urls or not (15 <= len(it["title"]) <= 220):
            continue
        if BLOCKED_SOURCES.search(it["source"]):
            continue
        seen_urls.add(it["url"])
        category, noise = classify(it["title"])
        if noise or category is None:
            continue
        if it["scope"] == "national" and not NATIONAL_RE.search(it["title"]):
            continue
        it["category"] = category
        fresh.append(it)

    ranked = {}
    for group in cluster(fresh):
        publishers = {g["source"].lower() for g in group}
        scored = []
        for g in group:
            s = score_item(g, now, g["category"], len(publishers))
            if s is not None:
                scored.append((s, g["published"], g))
        if not scored:
            continue
        s, _, best = max(scored, key=lambda x: (x[0], x[1]))
        if s < MIN_SCORE:
            continue
        ranked.setdefault((best["scope"], best["lang"]), []).append((s, best, len(publishers)))
    return ranked


def build(items, now=None, ranked=None):
    """Turns raw items into the capsule dict."""
    now = now or datetime.now(IST)
    if ranked is None:
        ranked = rank_items(items, now)

    def pick(scope, lang, limit):
        rows = sorted(ranked.get((scope, lang), []), key=lambda r: (-r[0], -r[1]["published"].timestamp()))
        per_cat, out, chosen = {}, [], []
        for s, it, n in rows:
            if per_cat.get(it["category"], 0) >= MAX_PER_CATEGORY:
                continue
            tok = it["_tok"]
            if any(loosely_similar(tok, t) for t in chosen):
                continue  # the same story under another headline
            chosen.append(tok)
            per_cat[it["category"]] = per_cat.get(it["category"], 0) + 1
            out.append(dict(title=it["title"], source=it["source"], url=it["url"],
                            published=it["published"].isoformat(timespec="minutes"),
                            category=it["category"], also=n - 1))
            if len(out) == limit:
                break
        return out

    return {
        "version": 1,
        "generated_at": now.isoformat(timespec="seconds"),
        "for_date": now.date().isoformat(),
        "window_hours": WINDOW_HOURS,
        "categories": {k: {"en": lab[0], "hi": lab[1]} for k, _w, lab, _p in CATEGORIES},
        "state": {"hi": pick("state", "hi", MAX_STATE), "en": pick("state", "en", MAX_STATE)},
        "national": {"hi": pick("national", "hi", MAX_NATIONAL), "en": pick("national", "en", MAX_NATIONAL)},
    }


def count_items(capsule):
    return sum(len(v) for scope in ("state", "national") for v in capsule[scope].values())


def state_count(capsule):
    return sum(len(v) for v in capsule["state"].values())


# --------------------------------------------------------------------------
# Publishing
# --------------------------------------------------------------------------
INDEX_HTML = """<!doctype html><meta charset="utf-8"><title>Uttarakhand Exam Saathi - daily capsule</title>
<p>This site only serves the daily current-affairs file for the Uttarakhand Exam Saathi app.</p>
"""


def write_site(capsule):
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "capsule.json").write_text(
        json.dumps(capsule, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (SITE_DIR / "index.html").write_text(INDEX_HTML, encoding="utf-8")


def today_ist():
    return datetime.now(IST).date().isoformat()


def load_state():
    try:
        data = json.loads(STATE.read_text())
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(**changes):
    state = load_state()
    state.update(changes)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1))


def already_published_today():
    return load_state().get("published_for") == today_ist()


def keep_todays_sections(previous):
    """True when the rolling sections were already updated today and the last capsule still has them."""
    return (load_state().get("sections_for") == today_ist() and isinstance(previous, dict)
            and "sections" in previous and "whos_who" in previous)


def previous_capsule():
    """Yesterday's capsule: the local copy, else the published one, else None."""
    try:
        return json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    try:
        return json.loads(fetch(SITE_URL, tries=1, timeout=15))
    except Exception:
        return None


def publish():
    subprocess.run(["firebase", "deploy", "--only", "hosting", "--project", FIREBASE_PROJECT,
                    "--non-interactive"], cwd=ROOT, check=True)
    save_state(published_for=today_ist(), at=datetime.now(IST).isoformat(timespec="seconds"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--publish", action="store_true", help="publish to the hosting site after building")
    ap.add_argument("--if-stale", action="store_true", help="do nothing if today's capsule is already published")
    ap.add_argument("--reset-sections", action="store_true",
                    help="start the daily sections again from the hand-checked items (forgets what news added)")
    args = ap.parse_args(argv)

    def log(msg):
        print(f"[{datetime.now(IST):%Y-%m-%d %H:%M:%S}] {msg}", flush=True)

    if args.if_stale and already_published_today():
        log("today's capsule is already published; nothing to do")
        return 0
    items, report = gather()
    for r in report:
        log(f"{'ok ' if r['ok'] else 'FAIL'} {r['name']:16s} {r['lang']} {r['scope']:8s} {r['count']:3d} items {r.get('error', '')}")
    now = datetime.now(IST)
    ranked = rank_items(items, now)
    capsule = build(items, now, ranked)
    capsule["sources"] = report
    log(f"kept {state_count(capsule)} state and {count_items(capsule) - state_count(capsule)} national headlines "
        f"from {len(items)} read")
    if state_count(capsule) < MIN_ITEMS_TO_PUBLISH:
        log("too few good headlines; keeping the previous capsule")
        return 2
    try:
        previous = None if args.reset_sections else previous_capsule()
        if keep_todays_sections(previous):
            # The headlines refresh on every run, but the rolling sections move once a day,
            # so an hourly schedule cannot flush them (at most 3 new items per section a day).
            capsule["sections"] = previous["sections"]
            capsule["whos_who"] = previous["whos_who"]
            log("daily sections already updated today; kept as they are")
        else:
            import digest  # the rolling sections: who's who, landmark events ...
            notes = digest.add_daily_sections(capsule, ranked, now, previous, load_state())
            for n in notes:
                log(n)
            save_state(sections_for=today_ist())
    except Exception as e:  # never lose the headlines because of the extra sections
        log(f"daily sections skipped: {e}")
    write_site(capsule)
    log(f"wrote {OUT}")
    if args.publish:
        publish()
        log(f"published to {SITE_URL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
