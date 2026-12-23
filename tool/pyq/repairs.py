"""Hand repairs to previous years questions, each checked against the printed paper.

The text reader sometimes garbles a question, joins two together or loses a superscript, and the
answer sheet was filled in from that damaged text.  publish.py applies these after it has pruned
the papers: REPAIRS replaces the parts that came out wrong, DROP leaves a question out.

A repair may give:
    q        the question (English, Hindi)
    options  {index: text}, text being one string or (English, Hindi)
    of       four drawings, when the options cannot be written as text
    a        the right option, when the damage had made the answer sheet's wrong; the app then
             says under the question that the answer did not come from the answer sheet
"""
from drawing import T, fig

F12 = "ukpsc_fro_2012_6e6eeb_p1"
F21 = "ukpsc_fro_2021_5711a2"
L10 = "ukpsc_lower_pcs_2010_befd66"
L21 = "ukpsc_lower_pcs_2021_383370"
L24 = "ukpsc_lower_pcs_2024_1b886d_p1"
U12G = "ukpsc_upper_pcs_2012_508c0c_p1"
U12A = "ukpsc_upper_pcs_2012_508c0c_p2"
U21G = "ukpsc_upper_pcs_2021_6aa03c"
U21 = "ukpsc_upper_pcs_2021_dbc29b"
U25A = "ukpsc_upper_pcs_2025_128d9c"
U25B = "ukpsc_upper_pcs_2025_e3b5bb"
INTER = "uksssc_inter_group_c_2022_d12c25"


def _letters(upside_down="", mirrored=""):
    """MALAYALAM with some letters flipped."""
    return fig(*[T(i * 20, 0, ch, 24, "c", -1 if ch in mirrored else 1, -1 if ch in upside_down else 1)
                 for i, ch in enumerate("MALAYALAM")])


REPAIRS = {
    (F12, 69): {"q": ("COBOL language is used in", "कोबोल (COBOL) भाषा का प्रयोग किया जाता है"),
                "options": {2: ("Education of children", "बच्चों की शिक्षा में")}},
    (F12, 71): {"q": ("Which of these is not a social network ?", "इनमें से कौन सा सामाजिक संजाल नहीं है ?")},
    (F12, 72): {"q": ("Which of the following is biodegradable pollutant ?",
                      "निम्न में से कौन सा प्रदूषक जैव विघटक है ?")},
    (F12, 76): {"q": ("Corporation Tax is imposed by", "निगम कर लगाया जाता है"),
                "options": {0: ("State Government", "राज्य सरकार द्वारा"),
                            1: ("Central Government", "केन्द्रीय सरकार द्वारा"),
                            2: ("Both, Central and State Government", "केन्द्रीय एवं राज्य सरकार दोनों के द्वारा"),
                            3: ("Reserve Bank of India", "रिज़र्व बैंक ऑफ इण्डिया द्वारा")}},
    (F12, 79): {"q": ("The First Vice-President of India was", "भारत के प्रथम उपराष्ट्रपति थे")},
    (F12, 119): {"q": ("Find the missing sequence PRLN : XZTV : : JLFH : ____",
                       "लुप्त क्रम ज्ञात करें : PRLN : XZTV : : JLFH : ____"),
                 "options": {0: "NRPT", 1: "NPRT"}},
    (F21, 46): {
        "q": ("Arrange the following committees chronologically regarding Panchayati Raj : (i) G.V.K. Rao "
              "Committee (ii) L.M. Singhvi Committee (iii) Balwant Rai Mehta Committee (iv) Ashok Mehta "
              "Committee Choose the correct answer from the following codes :",
              "पंचायती राज से सम्बन्धित निम्नलिखित समितियों को कालक्रमानुसार व्यवस्थित कीजिए : (i) जी.वी.के. राव "
              "समिति (ii) एल.एम. सिंघवी समिति (iii) बलवन्त राय मेहता समिति (iv) अशोक मेहता समिति नीचे दिये गये "
              "कूटों में से सही उत्तर चुनिए :"),
        "options": {0: ("(ii), (iii), (i) and (iv)", "(ii), (iii), (i) एवं (iv)"),
                    1: ("(i), (iii), (iv) and (ii)", "(i), (iii), (iv) एवं (ii)"),
                    2: ("(iii), (iv), (i) and (ii)", "(iii), (iv), (i) एवं (ii)"),
                    3: ("(iv), (iii), (ii) and (i)", "(iv), (iii), (ii) एवं (i)")}},
    (F21, 66): {"options": {2: "46"}},
    (F21, 115): {"options": {0: "24.5 - 34.5", 2: "20 - 30", 3: "20.5 - 29.5"}},
    (F21, 135): {"q": ("If 'MINIATURE' is written as '495912395' in a code language, then how will 'PRIVATE' "
                       "be written in the same code language ?",
                       "एक निश्चित कूट भाषा में 'MINIATURE' को '495912395' लिखा जाता है, तो उसी कूट भाषा में "
                       "'PRIVATE' को कैसे लिखा जा सकता है ?")},
    (L10, 82): {"options": {1: "A/5", 3: "A⁵"}},
    (L10, 91): {"q": ("Out of the following, which city / town has been declared as fourth 'Smoking Free City' "
                      "of India ?",
                      "निम्नलिखित में कौन सा नगर / उपनगर भारत का चौथा \"धूम्रपान रहित\" नगर घोषित हुआ है ?")},
    (L10, 111): {"options": {1: "y = 3x+6", 2: "y = x+12", 3: "y = 2x+9"}},
    (L10, 119): {"options": {1: "- 6", 3: "- 36"}},
    (L21, 31): {"q": ("Which one of the following items is not included in Primary Sector to estimate Gross "
                      "State Domestic Product of Uttarakhand during the year 2019-20 ?",
                      "निम्नलिखित में से कौन सी मद उत्तराखण्ड राज्य सकल घरेलू उत्पाद के आंकलन में 2019-20 के दौरान "
                      "प्राथमिक क्षेत्र में सम्मिलित नहीं है ?")},
    (L21, 146): {"options": {0: "6"}},
    (L24, 16): {"q": ("Which of the following pairs (High Court - Permanent Bench) is not correctly matched ?",) * 2},
    (U12G, 5): {"q": ("The Lok Sabha Secretariat comes under the direct supervision of",
                      "लोकसभा सचिवालय प्रत्यक्ष रूप से किसकी देखरेख में कार्य करता है ?")},
    (U12G, 73): {"q": ("Indian Institute of Remote Sensing (IIRS) is situated at :",
                       "भारतीय सुदूर संवेदन संस्थान (IIRS) स्थित है :")},
    (U12G, 90): {"q": ("What is the name of the new museum that was inaugurated in the Rashtrapati Bhawan on "
                       "July 25, 2014 ?",
                       "25 जुलाई 2014 को राष्ट्रपति-भवन में जिस नए संग्रहालय का उद्घाटन किया गया उसका क्या नाम है ?")},
    (U12A, 43): {"options": {2: "WYYZ"}},
    (U12A, 55): {"options": {0: "1, 2, 3, 4, 5"}},
    (U12A, 85): {"options": {2: "He asked me what I was doing."}},
    (U12A, 87): {"q": ("Which of the given alternatives best expresses the word 'venerated' in the sentence ? "
                       "They venerated the old teacher.",) * 2},
    (U21G, 26): {"options": {2: ("Six", "छ: माह")}},
    (U21G, 61): {"q": ("'National Food Security Mission' was launched to increase the production of which "
                       "commodity/commodities ?",
                       "\"राष्ट्रीय खाद्य सुरक्षा मिशन\" की शुरुआत किस/किन, वस्तु/वस्तुओं के उत्पादन को बढ़ाने के लिए "
                       "की गयी थी ?")},
    (U21G, 88): {"q": ("Which among the following animal is called as - 'Ploughers of the soil' ?",
                       "निम्नलिखित में से किस जन्तु को भूमि का कृषक (जोतने वाला) कहा जाता है ?")},
    (U21, 14): {
        "q": ("If '−' means '÷', '+' means '×', '÷' means '−' and '×' means '+', then the value of "
              "52 ÷ 4 + 5 × 8 − 2 will be :",
              "यदि '−' का तात्पर्य '÷', '+' का तात्पर्य '×', '÷' का तात्पर्य '−' तथा '×' का तात्पर्य '+' है, तो "
              "52 ÷ 4 + 5 × 8 − 2 का मान होगा :"),
        "options": {0: "624", 1: "24", 2: "36", 3: "51"},
        "a": "c"},
    (U21, 97): {"options": {1: "मूल्यं + अकन", 2: "मूल + यंकन", 3: "मूल्य + अंकन"}, "a": "d"},
    (U25A, 78): {"options": {0: "12 : 37", 1: "7 : 22", 2: "8 : 27"}},
    (U25B, 62): {
        "q": ("Mirror image of the word MALAYALAM, with the mirror on its right, is :",
              "शब्द MALAYALAM के दाईं ओर दर्पण रखने पर उसका दर्पण प्रतिबिम्ब है :"),
        "options": {i: (f"Figure ({c})", f"आकृति ({c})") for i, c in enumerate("abcd")},
        "of": [_letters(mirrored="L"), _letters(), _letters(upside_down="ML"), _letters(upside_down="L")]},
    (U25B, 76): {"q": ("Evaluate the following : 7 × (5 × 3) - 2 × [(6 - 3) - 4²] + 1",
                       "निम्न को हल कीजिए : 7 × (5 × 3) - 2 × [(6 - 3) - 4²] + 1"),
                 "a": "b"},
    (INTER, 56): {"q": ("Which of the following terms comes next in the series : YEB, WFD, UHG, SKI, ?",
                        "श्रेणी : YEB, WFD, UHG, SKI, ? में अगला पद निम्नलिखित में से कौन सा है ?"),
                  "a": "a"},
}

# Left out: questions about a passage that the app does not have, and a jumbled copy of another question.
DROP = {
    (U12G, 85),   # three questions run together; what is left repeats Q90
    (U12A, 88),
    (U21, 89), (U21, 100),
    (U25A, 82), (U25A, 85),
    (U25B, 81), (U25B, 82), (U25B, 86), (U25B, 94),
}


def _text(value):
    en, hi = value if isinstance(value, tuple) else (value, value)
    return {"en": en, "hi": hi}


def apply(pid, q):
    """Puts the repair for this question, if there is one, into the question as the app reads it."""
    fix = REPAIRS.get((pid, q["n"]))
    if not fix:
        return q
    if "q" in fix:
        q["q"] = _text(fix["q"])
    for index, value in fix.get("options", {}).items():
        q["options"][index] = _text(value)
    if "of" in fix:
        q["of"] = fix["of"]
    if "a" in fix:
        q["a"] = "abcd".index(fix["a"])
        q["u"] = 1
    return q
