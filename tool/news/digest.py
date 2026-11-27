"""The daily sections of the capsule: who's who, landmark events, economy & schemes,
and events, pilgrimage & governance.

Every night the job checks the news again:
  * New stories are added to the top of the matching section.
  * Nothing is ever blanked: when there is nothing new, the last items stay.
  * Each section keeps its newest few items (older ones fall off the end).
  * The first run starts from the hand-checked items in assets/content/current_affairs.json.

Who's who is handled much more carefully than headlines, because a wrong name is
worse than an old one. An office holder changes only when, in the last 30 days of
headlines, one name appears with that office at least 3 times, from at least 2
publishers, in at least 70% of the mentions, and the same name leads again the
next night. Otherwise the last confirmed name stays (and is marked as checked).
"""
import calendar
import collections
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path

import capsule as c

ROOT = Path(__file__).resolve().parent.parent.parent
SEED_FILE = ROOT / "assets" / "content" / "current_affairs.json"

SECTIONS = {  # key: (title en, title hi, how many items to keep)
    "landmark": ("Landmark events", "प्रमुख घटनाएँ", 12),
    "economy": ("Economy & schemes", "अर्थव्यवस्था एवं योजनाएँ", 8),
    "events": ("Events, pilgrimage & governance", "घटनाएँ, तीर्थाटन एवं शासन", 8),
}
MAX_NEW_PER_SECTION = 3  # new items added per night, so one busy day cannot flush the list

MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_HI = ["जन.", "फ़र.", "मार्च", "अप्रै.", "मई", "जून", "जुल.", "अग.", "सित.", "अक्टू.", "नव.", "दिस."]

SCHEME_RE = c.words(
    r"scheme|yojana|mission|policy|subsidy|compensation|pension|scholarship|grant|crore|"
    r"योजना|मिशन|नीति|सब्सिडी|मुआवज़ा|मुआवजा|पेंशन|छात्रवृत्ति|अनुदान|करोड़|राहत राशि|सहायता राशि|आर्थिक सहायता")


# --------------------------------------------------------------------------
# Dates
# --------------------------------------------------------------------------
def label(d, today):
    """'12 Nov' (English) and '12 नव.' (Hindi). The year is shown only when it is not this year."""
    year = "" if d.year == today.year else f" {d.year}"
    return {"en": f"{d.day} {MONTHS_EN[d.month - 1]}{year}", "hi": f"{d.day} {MONTHS_HI[d.month - 1]}{year}"}


def seed_date(label_en):
    """A sortable date for a hand-written label such as '27 Jan 2025', 'Jan–Feb 2025' or 'Mar 2026'."""
    m = re.search(r"(?:(\d{1,2})\s+)?([A-Z][a-z]{2})(?:[–-]([A-Z][a-z]{2}))?\s+(\d{4})", label_en)
    if not m:
        return date(2000, 1, 1)
    day, m1, m2, year = m.groups()
    month = MONTHS_EN.index(m2 or m1) + 1
    last = calendar.monthrange(int(year), month)[1]
    return date(int(year), month, min(int(day), last) if day else (last if m2 else 15))


def drop_year(text, year):
    """'Oct 2026' -> 'Oct' in the current year."""
    return re.sub(rf"\s*\b{year}\b", "", text).strip()


# --------------------------------------------------------------------------
# Starting content (hand-checked) so that nothing starts empty
# --------------------------------------------------------------------------
SEED_WHOS_WHO = [
    dict(key="governor", office=("Governor", "राज्यपाल"),
         name=("Dr. Dhal Singh Bisen", "डॉ. ढाल सिंह बिसेन"),
         note=("Took charge on 19 October 2026", "19 अक्टूबर 2026 को कार्यभार ग्रहण")),
    dict(key="chief_minister", office=("Chief Minister", "मुख्यमंत्री"),
         name=("Pushkar Singh Dhami", "पुष्कर सिंह धामी"),
         note=("In office since 2021; current term from 23 March 2022", "2021 से पदस्थ; वर्तमान कार्यकाल 23 मार्च 2022 से")),
]
# Hindi spellings of names we know, used if one of them comes back into an office.
KNOWN_HINDI = {"Dhal Singh Bisen": "ढाल सिंह बिसेन", "Pushkar Singh Dhami": "पुष्कर सिंह धामी",
               "Gurmit Singh": "गुरमीत सिंह"}


def seed_sections(today, seed_file=SEED_FILE):
    out = {k: [] for k in SECTIONS}
    try:
        data = json.loads(Path(seed_file).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return out
    for section in data.get("sections", []):
        title = section["title"]["en"]
        key = ("landmark" if title.startswith("Landmark") else "economy" if title.startswith("Economy")
               else "events" if title.startswith("Events") else None)
        if key is None:
            continue
        for it in section["items"]:
            d = seed_date(it["date"]["en"])
            out[key].append({
                "id": f"seed-{key}-{len(out[key])}",
                "date": d.isoformat(),
                "label": {l: drop_year(it["date"][l], today.year) if d.year == today.year else it["date"][l]
                          for l in ("en", "hi")},
                "text": {"en": it["text"]["en"], "hi": it["text"]["hi"]},
                "source": "", "url": "",
            })
    return out


# --------------------------------------------------------------------------
# Rolling sections
# --------------------------------------------------------------------------
def assign_section(score, item, publishers):
    """Which section a story belongs to, or None. Routine news (transfers, jobs, awards) is left out."""
    if item["scope"] != "state":
        return None
    cat, title = item["category"], item["title"]
    if cat in ("admin", "jobs", "awards"):
        return None
    if publishers >= 4 and cat in ("governance", "law", "environment", "economy", "culture"):
        return "landmark"
    if publishers < 2 and score < 9:
        return None
    if cat == "economy" or (cat in ("governance", "environment") and SCHEME_RE.search(title)):
        return "economy"
    if cat in ("culture", "law", "governance", "environment"):
        return "events"
    return None


def _same_story(lang, tok, existing):
    """True if any entry in `existing` (a list of items) already tells this story."""
    for e in existing:
        text = e["text"].get(lang)
        if text and (c.similar(tok, c.tokens(text)) or c.loosely_similar(tok, c.tokens(text))):
            return True
    return False


def still_allowed(item):
    """Items taken from news are checked again against today's rules, so a rule
    added later also removes what an older rule let in. Hand-checked items stay."""
    if not item.get("url"):
        return True
    for text in item.get("text", {}).values():
        if c.classify(text)[1]:
            return False
    return True


def update_sections(previous, ranked, now):
    """previous: {key: [items]} or None. Returns ({key: {title, items}}, [log lines])."""
    today = now.date()
    sections = {}
    if previous:
        for k in SECTIONS:
            sections[k] = [i for i in previous.get(k, {}).get("items", []) if still_allowed(i)]
    else:
        sections = seed_sections(today)
    added = collections.Counter()
    notes = []
    clusters = [(s, it, n) for rows in ranked.values() for s, it, n in rows]
    for s, it, n in sorted(clusters, key=lambda r: -r[0]):
        key = assign_section(s, it, n)
        if key is None or added[key] >= MAX_NEW_PER_SECTION:
            continue
        lang = it["lang"]
        if _same_story(lang, it["_tok"], [i for items in sections.values() for i in items]):
            continue
        d = it["published"].date()
        sections[key].append({
            "id": f"{d.isoformat()}-{abs(hash(it['url'])) % 10**8}",
            "date": d.isoformat(),
            "label": label(d, today),
            "text": {lang: it["title"]},
            "source": it["source"], "url": it["url"],
        })
        added[key] += 1
        notes.append(f"added to {key}: {it['title'][:70]}")
    out = {}
    for k, (en, hi, cap) in SECTIONS.items():
        items = sorted(sections[k], key=lambda i: (i["date"], i["id"]), reverse=True)[:cap]
        out[k] = {"title": {"en": en, "hi": hi}, "items": items}
    return out, notes


# --------------------------------------------------------------------------
# Who's who
# --------------------------------------------------------------------------
# key, label (en, hi), search words, words that put the office in the headline,
# and a word the headline must also contain (for offices other states also have)
OFFICES = [
    ("governor", ("Governor", "राज्यपाल"), "Uttarakhand Governor", r"Governor", None),
    ("chief_minister", ("Chief Minister", "मुख्यमंत्री"), "Uttarakhand Chief Minister", r"Chief Minister|CM", None),
    ("chief_secretary", ("Chief Secretary", "मुख्य सचिव"), "Uttarakhand Chief Secretary", r"Chief Secretary",
     r"Uttarakhand|Dehradun"),
    ("dgp", ("Director General of Police", "पुलिस महानिदेशक"), "Uttarakhand DGP police chief",
     r"DGP|Director General of Police", r"Uttarakhand|Dehradun"),
    ("speaker", ("Assembly Speaker", "विधानसभा अध्यक्ष"), "Uttarakhand Vidhan Sabha Speaker",
     r"Assembly Speaker|Vidhan Sabha Speaker|Speaker", r"Uttarakhand|Dehradun|Gairsain"),
    ("chief_justice", ("Chief Justice, High Court", "मुख्य न्यायाधीश, उच्च न्यायालय"),
     "Uttarakhand High Court Chief Justice", r"High Court Chief Justice|Chief Justice",
     r"Uttarakhand|Nainital"),
]
_NAME = (r"((?:Dr\.?\s+|Justice\s+|Shri\s+|Smt\.?\s+|Mr\.?\s+|Ms\.?\s+|Lt\.?\s+Gen\.?\s+)?"
         r"[A-Z][a-zA-Z.'-]+(?:\s+[A-Z][a-zA-Z.'-]+){1,2})")
_HONORIFIC = re.compile(r"^(?:Dr\.?|Justice|Shri|Smt\.?|Mr\.?|Ms\.?|Lt\.?\s+Gen\.?|Gen\.?)\s+", re.I)
_NOT_NAMES = {"says", "said", "has", "will", "and", "the", "on", "in", "to", "for", "of", "at", "with", "from"}
MIN_MENTIONS, MIN_PUBLISHERS, MIN_SHARE = 3, 2, 0.7


def clean_name(raw):
    n = re.sub(r"['’]s?$", "", raw.strip())
    n = _HONORIFIC.sub("", n)
    words = []
    for w in n.split():
        if w.lower() in _NOT_NAMES:
            break  # "Dhami Says ..." : the name ended before the verb
        words.append(w)
    return " ".join(words)


def same_person(a, b):
    ta, tb = {w.lower().strip(".") for w in a.split()}, {w.lower().strip(".") for w in b.split()}
    return len(ta) >= 2 and len(tb) >= 2 and (ta <= tb or tb <= ta)


def count_names(headlines, office_re, must_contain=None):
    """Names that appear right after the office in the headlines: {name: (mentions, publishers)}."""
    counts = collections.Counter()
    pubs = collections.defaultdict(set)
    for title, source in headlines:
        if must_contain and not re.search(must_contain, title):
            continue
        for m in re.finditer(r"\b(?:" + office_re + r")\s+" + _NAME, title):
            name = clean_name(m.group(1))
            if len(name.split()) >= 2:
                counts[name] += 1
                pubs[name].add(source.lower())
    # "Pushkar Dhami" and "Pushkar Singh Dhami" are one person: count under the longer
    for short in sorted(counts, key=lambda n: len(n.split())):
        for long in counts:
            if long != short and same_person(short, long) and len(long.split()) > len(short.split()):
                counts[long] += counts.pop(short)
                pubs[long] |= pubs.pop(short)
                break
    return {n: (counts[n], len(pubs[n])) for n in counts}


def leader(stats, min_mentions=MIN_MENTIONS, min_publishers=MIN_PUBLISHERS, min_share=MIN_SHARE):
    """The one name that clearly leads, or None."""
    if not stats:
        return None
    total = sum(m for m, _ in stats.values())
    name, (mentions, pubs) = max(stats.items(), key=lambda kv: kv[1][0])
    if mentions >= min_mentions and pubs >= min_publishers and mentions / total >= min_share:
        return name
    return None


def gather_office_evidence(fetcher=c.fetch):
    """For each office, the leading name in the last 30 days of headlines (or None). Failures give None."""
    found = {}
    for key, _lab, query, office_re, must in OFFICES:
        try:
            items = c.parse_feed(fetcher(c._gn(query + " when:30d", "en")), "Google News", "en", "state")
            stats = count_names([(i["title"], i["source"]) for i in items], office_re, must)
            found[key] = leader(stats)
        except Exception:
            found[key] = None
    return found


def update_whos_who(previous, evidence, pending, today):
    """Returns (entries, pending, notes). `previous` is the last list (or None for the first run)."""
    entries = {e["key"]: dict(e) for e in (previous if previous is not None else seed_whos_who(today))}
    pending = dict(pending or {})
    notes = []
    for key, lab, _q, _re, _must in OFFICES:
        lead = evidence.get(key)
        cur = entries.get(key)
        if lead is None:
            if cur:
                cur["checked"] = today.isoformat()
            continue
        if cur and same_person(clean_name(cur["name"]["en"]), lead):
            cur["checked"] = today.isoformat()
            pending.pop(key, None)
            continue
        p = pending.get(key)
        if p and same_person(p["name"], lead) and date.fromisoformat(p["first_seen"]) < today:
            entries[key] = dict(
                key=key, office={"en": lab[0], "hi": lab[1]},
                name={"en": lead, "hi": KNOWN_HINDI.get(lead, lead)},
                note={"en": "From news reports", "hi": "समाचार रिपोर्टों के अनुसार"},
                checked=today.isoformat())
            pending.pop(key, None)
            notes.append(f"who's who: {lab[0]} is now {lead}")
        else:
            pending[key] = {"name": lead, "first_seen": p["first_seen"] if p and same_person(p["name"], lead)
                            else today.isoformat()}
            notes.append(f"who's who: {lab[0]} may be {lead}; waiting for a second night to confirm")
    order = [k for k, *_ in OFFICES]
    return sorted(entries.values(), key=lambda e: order.index(e["key"]) if e["key"] in order else 99), pending, notes


def seed_whos_who(today):
    return [dict(key=s["key"], office={"en": s["office"][0], "hi": s["office"][1]},
                 name={"en": s["name"][0], "hi": s["name"][1]},
                 note={"en": s["note"][0], "hi": s["note"][1]}, checked=today.isoformat())
            for s in SEED_WHOS_WHO]


# --------------------------------------------------------------------------
def add_daily_sections(capsule, ranked, now, previous, state, evidence=None):
    """Adds "whos_who" and "sections" to the capsule. Returns log lines. Saves pending
    who's-who changes in the state file."""
    notes = []
    prev_sections = previous.get("sections") if isinstance(previous, dict) else None
    prev_who = previous.get("whos_who") if isinstance(previous, dict) else None
    capsule["sections"], n = update_sections(prev_sections, ranked, now)
    notes += n
    if evidence is None:
        evidence = gather_office_evidence()
    who, pending, n = update_whos_who(prev_who, evidence, state.get("pending_whos_who"), now.date())
    capsule["whos_who"] = who
    notes += n
    c.save_state(pending_whos_who=pending)
    notes.append(f"daily sections: {sum(len(s['items']) for s in capsule['sections'].values())} items, "
                 f"{len(who)} office holders")
    return notes
