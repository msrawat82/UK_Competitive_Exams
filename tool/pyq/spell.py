"""A small offline spelling checker for the past-paper text.

Word lists come from files already on this Mac (the Hindi and English
Hunspell dictionaries that ship with a PDF reader, and /usr/share/dict) plus
the words in the app's own written content. A word that is in none of them is
a possible OCR slip; it is only changed when exactly one clearly better known
word is one edit away. Nothing is downloaded or installed."""
import collections
import glob
import json
import os
import re
import unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HUNSPELL = "/Library/Application Support/Adobe/Acrobat/DC/Linguistics/Providers/Plugins2/AdobeHunspellPlugin.bundle/Contents/SharedSupport/Dictionaries"

EN_TOKEN = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
HI_TOKEN = re.compile(r"[\u0900-\u0963\u0970-\u097F]+")  # not the danda or Devanagari digits
EN_LETTERS = "abcdefghijklmnopqrstuvwxyz"
HI_LETTERS = [chr(c) for c in range(0x0901, 0x0964)] + ["़"]


def norm_hi(w):
    w = unicodedata.normalize("NFC", w)
    return w.replace("‍", "").replace("‌", "")


# ---- Hunspell reading ------------------------------------------------------
def _read_aff(path):
    rules = {"PFX": collections.defaultdict(list), "SFX": collections.defaultdict(list)}
    cross = {}
    if not os.path.exists(path):
        return rules, cross
    for line in open(path, encoding="utf-8", errors="ignore"):
        p = line.split()
        if len(p) >= 4 and p[0] in rules and p[2] in ("Y", "N") and p[3].isdigit():
            cross[(p[0], p[1])] = p[2] == "Y"
        elif len(p) >= 5 and p[0] in rules:
            strip = "" if p[2] == "0" else p[2]
            add = p[3].split("/")[0]
            add = "" if add == "0" else add
            cond = p[4]
            try:
                rx = re.compile((cond + "$") if p[0] == "SFX" else ("^" + cond))
            except re.error:
                continue
            rules[p[0]][p[1]].append((strip, add, rx))
    return rules, cross


def _expand(word, flags, rules, cross):
    out = {word}
    sfx_forms = []
    for f in flags:
        for strip, add, rx in rules["SFX"].get(f, ()):
            if rx.search(word) and (not strip or word.endswith(strip)):
                form = (word[: len(word) - len(strip)] if strip else word) + add
                out.add(form)
                if cross.get(("SFX", f)):
                    sfx_forms.append(form)
    for f in flags:
        for strip, add, rx in rules["PFX"].get(f, ()):
            if rx.search(word) and (not strip or word.startswith(strip)):
                out.add(add + word[len(strip):])
                if cross.get(("PFX", f)):
                    for s in sfx_forms:
                        if s.startswith(strip):
                            out.add(add + s[len(strip):])
    return out


def load_hunspell(folder):
    base = os.path.join(HUNSPELL, folder)
    rules, cross = _read_aff(os.path.join(base, folder + ".aff"))
    words = set()
    path = os.path.join(base, folder + ".dic")
    if not os.path.exists(path):
        return words
    first = True
    for line in open(path, encoding="utf-8", errors="ignore"):
        line = line.rstrip("\n")
        if first:
            first = False
            if line.strip().isdigit():
                continue
        if not line:
            continue
        w, _, fl = line.partition("/")
        words |= _expand(w, fl.split()[0] if fl else "", rules, cross)
    return words


# ---- word lists --------------------------------------------------------------
def _texts(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _texts(v)


def app_corpus():
    """Words in the app's own content (not the past papers)."""
    en, hi = collections.Counter(), collections.Counter()
    files = glob.glob(os.path.join(ROOT, "assets", "content", "*.json")) + glob.glob(os.path.join(ROOT, "assets", "content", "questions", "**", "*.json"), recursive=True)
    for f in files:
        try:
            data = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for t in _texts(data):
            for w in EN_TOKEN.findall(t):
                en[w.lower().replace("’", "'")] += 1
            for w in HI_TOKEN.findall(t):
                hi[norm_hi(w)] += 1
    return en, hi


class Speller:
    def __init__(self, pyq_en, pyq_hi):
        self.en_dict = set()
        for folder in ("en_US", "en_GB"):
            self.en_dict |= {w.lower() for w in load_hunspell(folder)}
        for f in ("/usr/share/dict/web2", "/usr/share/dict/propernames"):
            if os.path.exists(f):
                self.en_dict |= {w.strip().lower() for w in open(f, encoding="utf-8", errors="ignore")}
        self.hi_dict = {norm_hi(w) for w in load_hunspell("hi_IN")}
        self.app_en, self.app_hi = app_corpus()
        self.pyq_en, self.pyq_hi = pyq_en, pyq_hi

    # a word is known if it is in a dictionary or appears in the app's content
    def known(self, w, lang):
        if lang == "en":
            return w in self.en_dict or self.app_en.get(w, 0) >= 1
        return w in self.hi_dict or self.app_hi.get(w, 0) >= 1

    def score(self, w, lang):
        if lang == "en":
            return self.app_en.get(w, 0) * 3 + self.pyq_en.get(w, 0) + (2 if w in self.en_dict else 0)
        return self.app_hi.get(w, 0) * 3 + self.pyq_hi.get(w, 0) + (2 if w in self.hi_dict else 0)

    def edits1(self, w, lang):
        letters = EN_LETTERS if lang == "en" else HI_LETTERS
        splits = [(w[:i], w[i:]) for i in range(len(w) + 1)]
        out = set()
        for a, b in splits:
            if b:
                out.add(a + b[1:])
            if len(b) > 1:
                out.add(a + b[1] + b[0] + b[2:])
            for c in letters:
                if b:
                    out.add(a + c + b[1:])
                out.add(a + c + b)
        out.discard(w)
        return out

    def suggest(self, w, lang):
        """The one known word that is clearly the best single-edit fix, else None."""
        cands = [(self.score(c, lang), c) for c in self.edits1(w, lang) if self.known(c, lang)]
        if not cands:
            return None
        cands.sort(reverse=True)
        best = cands[0]
        if len(cands) > 1 and cands[1][0] * 2 > best[0]:
            return None  # two similar candidates: do not guess
        return best[1]


# ---- conservative fixing -----------------------------------------------------
HI_MARKS = ["ं", "ँ", "ः"]
HI_MATRA_SWAPS = [("ि", "ी"), ("ी", "ि"), ("ु", "ू"), ("ू", "ु"), ("े", "ै"), ("ै", "े"), ("ो", "ौ"), ("ौ", "ो"), ("ं", "ँ"), ("ँ", "ं")]


def hi_candidates(w):
    """Edits that undo what OCR typically does to Devanagari: dropped
    anusvara / chandrabindu / visarga / nukta, or a swapped vowel sign."""
    out = set()
    for i in range(len(w) + 1):
        for m in HI_MARKS:
            out.add(w[:i] + m + w[i:])
        out.add(w[:i] + "़" + w[i:])
    for i, ch in enumerate(w):
        for a, b in HI_MATRA_SWAPS:
            if ch == a:
                out.add(w[:i] + b + w[i + 1:])
        if ch in HI_MARKS or ch == "़":
            out.add(w[:i] + w[i + 1:])
    out.discard(w)
    return {norm_hi(c) for c in out}


HI_FIXED = {"मे": "में", "क्रमश": "क्रमशः"}
# a ':' after these words is read by OCR as a visarga; other words (Sanskrit forms like अश्वः) keep theirs
HI_VISARGA_OK = {"होगा", "होगी", "स्वीकृत", "जब", "तब", "यदि", "जबकि", "सके", "चाहिए", "रहा", "हो", "है"}
HI_KEEP = {"स्लीप", "मिया", "स्पैन", "अन्तः"}
EN_KEEP = {"dict", "mili", "shori", "litt", "poct", "highi", "leats", "hori", "bindu", "beiing", "srts", "panr"}
EN_FIXED = {"beiing": "Beijing"}
# words with a stray anusvara or chandrabindu at the end that OCR adds; the plain form is certain
HI_STRAY = {"सें": "से", "समयं": "समय", "कियां": "किया", "होतां": "होता", "लिएं": "लिए", "लगायां": "लगाया", "स्थिरं": "स्थिर",
            "हेतुं": "हेतु", "कहतें": "कहते", "होतें": "होते", "सिरें": "सिरे", "सामनें": "सामने", "लम्बें": "लम्बे", "संभी": "सभी"}


def fix_hindi(sp, w):
    """A corrected form of the Devanagari word w, or None to leave it alone.
    Only the usual OCR slips are undone: a dropped anusvara / chandrabindu, a
    stray visarga, or a swapped vowel sign. Spelling variants (nukta, old-style
    conjuncts) are left as printed."""
    w = norm_hi(w)
    if w in HI_FIXED:
        return HI_FIXED[w]
    if w in HI_KEEP:
        return None
    if w in HI_STRAY:
        return HI_STRAY[w]
    if len(w) < 3 or sp.known(w, "hi"):
        return None
    own = sp.score(w, "hi")
    best = None
    for c in hi_candidates(w):
        if not sp.known(c, "hi"):
            continue
        if c.replace("़", "") == w.replace("़", ""):
            continue  # nukta-only differences are spelling variants, not mistakes
        sc = sp.score(c, "hi")
        added = len(c) - len(w)
        mark_added = added == 1 and c.replace("ं", "").replace("ँ", "") == w
        visarga = added == -1 and w.endswith("ः") and w[:-1] == c and c in HI_VISARGA_OK
        swap = added == 0
        if mark_added:
            ok = sc >= 15 and sc >= 8 * (own + 1)
        elif visarga:
            ok = sc >= 15
        elif swap and len(w) >= 4:
            ok = sc >= 60 and sc >= 60 * (own + 1)
        else:
            ok = False
        if ok and (best is None or sc > best[0]):
            best = (sc, c)
    return best[1] if best else None


# letters OCR mistakes for each other, and two-letter shapes it merges or splits
CONFUSABLE = {"c": "e", "e": "c", "f": "t", "t": "fi", "i": "lrnt", "l": "i", "r": "i", "n": "i", "h": "b", "b": "h", "u": "v", "v": "u", "q": "g"}
DIGRAPHS = [("rn", "m"), ("m", "rn"), ("cl", "d"), ("vv", "w")]


def _ocr_variants(w):
    out = set()
    for i, ch in enumerate(w):
        for r in CONFUSABLE.get(ch, ""):
            out.add(w[:i] + r + w[i + 1:])
    for a, b in DIGRAPHS:
        start = 0
        while True:
            i = w.find(a, start)
            if i < 0:
                break
            out.add(w[:i] + b + w[i + len(a):])
            start = i + 1
    out.discard(w)
    return out


def fix_english(sp, w, first_in_field=False):
    """A corrected form of the Latin word w, or None. Only an ordinary
    lowercase word that is in no dictionary, and that becomes exactly one
    dictionary word when one look-alike letter is swapped, is changed."""
    if len(w) < 4 or "'" in w or "’" in w:
        return None
    low = w.lower()
    if low in EN_FIXED:
        return EN_FIXED[low]
    if low in EN_KEEP:
        return None
    if w != low and not (first_in_field and w[0].isupper() and w[1:] == low[1:]):
        return None  # proper nouns and abbreviations stay as printed
    if low in sp.en_dict or sp.app_en.get(low, 0) >= 1:
        return None
    own = sp.score(low, "en")
    capital = w[0].isupper()
    best = sorted(((sp.score(c, "en"), c) for c in _ocr_variants(low)
                   if c in sp.en_dict and sp.score(c, "en") >= max(2, 3 * own) and (not capital or sp.app_en.get(c, 0) >= 1)), reverse=True)
    if not best or (len(best) > 1 and best[1][0] * 3 > best[0][0]):
        return None
    c = best[0][1]
    return c.capitalize() if w[0].isupper() else c
