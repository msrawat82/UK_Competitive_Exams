"""Adds exam-style formats (multi-statement, match-the-list, chronology,
'which is NOT', assertion–reason) to the general-studies banks, built from
each subject's own fact tables. Called by generate_questions.py after a
subject's bank is built."""
from . import formats


def _art(rows):
    return [(f"Article {n}", f"अनुच्छेद {n}", en, hi) for n, en, hi in rows]


GEO_AR = [
    ("Western Rajasthan receives very little rainfall.", "पश्चिमी राजस्थान में बहुत कम वर्षा होती है।",
     "The Aravalli range lies parallel to the south-west monsoon winds.", "अरावली पर्वतमाला दक्षिण-पश्चिमी मानसूनी पवनों के समानांतर स्थित है।", 0,
     "Both true; the parallel Aravallis fail to block the winds.", "दोनों सही; समानांतर अरावली पवनों को नहीं रोक पाती।"),
    ("The Coriolis force deflects winds to the right in the northern hemisphere.", "उत्तरी गोलार्ध में कोरिऑलिस बल पवनों को दाहिनी ओर मोड़ता है।",
     "The earth rotates from west to east.", "पृथ्वी पश्चिम से पूर्व की ओर घूमती है।", 0,
     "Both true; the rotation causes the deflection.", "दोनों सही; घूर्णन ही विक्षेपण का कारण है।"),
    ("The Narmada does not form a delta.", "नर्मदा डेल्टा नहीं बनाती।",
     "The Narmada flows into the Bay of Bengal.", "नर्मदा बंगाल की खाड़ी में गिरती है।", 2,
     "A true; R false – it flows west through a rift valley into the Arabian Sea and forms an estuary.", "A सही; R गलत – यह भ्रंश घाटी से पश्चिम की ओर अरब सागर में गिरकर ज्वारनदमुख बनाती है।"),
    ("Black soil is well suited to cotton.", "काली मिट्टी कपास के लिए उपयुक्त है।",
     "Black soil holds moisture for a long time.", "काली मिट्टी लंबे समय तक नमी रोके रखती है।", 0,
     "Both true; moisture retention explains it.", "दोनों सही; नमी धारण क्षमता ही कारण है।"),
    ("The Tropic of Cancer passes through Uttarakhand.", "कर्क रेखा उत्तराखंड से होकर गुज़रती है।",
     "The Tropic of Cancer passes through eight Indian states.", "कर्क रेखा भारत के आठ राज्यों से होकर गुज़रती है।", 3,
     "A false (it does not pass through Uttarakhand); R true.", "A गलत (यह उत्तराखंड से नहीं गुज़रती); R सही।"),
]

SCI_AR = [
    ("A ship floats on water.", "जहाज़ पानी पर तैरता है।", "The weight of water displaced by it equals its own weight.", "इसके द्वारा विस्थापित जल का भार इसके अपने भार के बराबर होता है।", 0,
     "Both true; Archimedes' principle explains floating.", "दोनों सही; आर्किमिडीज़ का सिद्धांत तैरने की व्याख्या करता है।"),
    ("The sky appears blue.", "आकाश नीला दिखाई देता है।", "Shorter (blue) wavelengths are scattered more by air molecules.", "छोटी (नीली) तरंगदैर्ध्य वायु के अणुओं द्वारा अधिक प्रकीर्णित होती है।", 0,
     "Both true; Rayleigh scattering explains it.", "दोनों सही; रैले प्रकीर्णन इसकी व्याख्या करता है।"),
    ("Vitamin C deficiency causes scurvy.", "विटामिन C की कमी से स्कर्वी होता है।", "Vitamin C is a fat-soluble vitamin.", "विटामिन C वसा में घुलनशील विटामिन है।", 2,
     "A true; R false – vitamin C is water-soluble.", "A सही; R गलत – विटामिन C जल में घुलनशील है।"),
    ("Ice floats on water.", "बर्फ़ पानी पर तैरती है।", "Water is densest at 4 °C.", "जल का घनत्व 4 °C पर अधिकतम होता है।", 1,
     "Both true, but ice floats because it is less dense than water, not because of the 4 °C maximum.", "दोनों सही, पर बर्फ़ इसलिए तैरती है क्योंकि वह जल से कम घनी है, 4 °C के कारण नहीं।"),
    ("Sound cannot travel through vacuum.", "ध्वनि निर्वात में नहीं चल सकती।", "Sound is an electromagnetic wave.", "ध्वनि एक विद्युत-चुंबकीय तरंग है।", 2,
     "A true; R false – sound is a mechanical wave needing a medium.", "A सही; R गलत – ध्वनि यांत्रिक तरंग है जिसे माध्यम चाहिए।"),
]

POL_AR = [
    ("The Rajya Sabha is a permanent House.", "राज्यसभा एक स्थायी सदन है।", "One-third of its members retire every second year.", "इसके एक-तिहाई सदस्य प्रत्येक दूसरे वर्ष सेवानिवृत्त होते हैं।", 0,
     "Both true; staggered retirement keeps it permanent.", "दोनों सही; क्रमिक सेवानिवृत्ति इसे स्थायी बनाती है।"),
    ("Directive Principles are not enforceable in courts.", "नीति निदेशक तत्व न्यायालयों में प्रवर्तनीय नहीं हैं।", "Directive Principles are in Part III of the Constitution.", "नीति निदेशक तत्व संविधान के भाग III में हैं।", 2,
     "A true; R false – they are in Part IV (Fundamental Rights are in Part III).", "A सही; R गलत – वे भाग IV में हैं (मौलिक अधिकार भाग III में)।"),
    ("The President of India is elected indirectly.", "भारत के राष्ट्रपति का निर्वाचन अप्रत्यक्ष होता है।", "The electoral college has elected members of Parliament and of State Legislative Assemblies.", "निर्वाचक मंडल में संसद एवं राज्य विधानसभाओं के निर्वाचित सदस्य होते हैं।", 0,
     "Both true; the electoral college makes it indirect.", "दोनों सही; निर्वाचक मंडल इसे अप्रत्यक्ष बनाता है।"),
]

ECO_AR = [
    ("Raising the repo rate tends to reduce inflation.", "रेपो दर बढ़ाने से मुद्रास्फीति घटने की प्रवृत्ति होती है।", "It makes borrowing costlier and reduces money supply.", "इससे ऋण महँगा होता है और मुद्रा आपूर्ति घटती है।", 0,
     "Both true; costlier credit cools demand.", "दोनों सही; महँगा ऋण मांग को कम करता है।"),
    ("GST is an indirect tax.", "जीएसटी एक अप्रत्यक्ष कर है।", "GST is collected on income earned by individuals.", "जीएसटी व्यक्तियों की आय पर वसूला जाता है।", 2,
     "A true; R false – GST is on supply of goods and services.", "A सही; R गलत – जीएसटी वस्तुओं एवं सेवाओं की आपूर्ति पर है।"),
]


ENGINEERING = {"civil_theory", "civil_works", "elec_core", "elec_systems", "mech_core", "mech_thermal"}


def enrich(subject, module, bank, rng):
    _enrich(subject, module, bank, rng)
    from . import enrich_more  # noqa: PLC0415
    enrich_more.add(subject, bank, rng)


def _enrich(subject, module, bank, rng):
    m = module
    if subject in ENGINEERING:
        from . import eng_concepts  # noqa: PLC0415
        eng_concepts.add(bank, rng, subject)
        for rows, head, val in getattr(bank, "groups", []):
            if len(rows) >= 4:
                formats.match(bank, rng, rows, head, val, 2)
                formats.statements(bank, rng, rows, "{a}: {b}.", "{ah}: {bh}।", "Consider the following statements:",
                                   "निम्नलिखित कथनों पर विचार कीजिए:", 3)
        return
    if subject == "gs_history":
        formats.chronology(bank, rng, [(e, eh, int(y), y) for e, eh, y in m.EVENTS], 40)
        formats.statements(bank, rng, m.PEOPLE, "{a}: {b}.", "{ah}: {bh}।", "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 30)
        formats.match(bank, rng, m.PEOPLE, ("Person", "व्यक्ति"), ("Known for", "प्रसिद्धि"), 25)
    elif subject == "gs_polity":
        arts = _art(m.ARTICLES)
        formats.statements(bank, rng, arts, "{a} deals with {b}.", "{ah} {bh} से संबंधित है।", "Consider the following statements about the Constitution of India:",
                           "भारत के संविधान के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 35)
        formats.match(bank, rng, arts, ("Article", "अनुच्छेद"), ("Subject", "विषय"), 20)
        formats.statements(bank, rng, m.AMENDMENTS, "The {a} Amendment: {b}.", "{ah} संशोधन: {bh}।", "Consider the following statements about constitutional amendments:",
                           "संविधान संशोधनों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 15)
        formats.match(bank, rng, m.SOURCES, ("Feature", "विशेषता"), ("Borrowed from", "स्रोत"), 10)
        formats.match(bank, rng, m.SCHEDULES, ("Schedule", "अनुसूची"), ("Subject", "विषय"), 10)
        formats.assertion_reason(bank, rng, POL_AR)
    elif subject == "gs_geography":
        formats.statements(bank, rng, m.PARKS, "{a} is in {b}.", "{ah} {bh} में है।", "Consider the following statements about national parks:",
                           "राष्ट्रीय उद्यानों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 15)
        formats.statements(bank, rng, m.CAPITALS, "The capital of {a} is {b}.", "{ah} की राजधानी {bh} है।", "Consider the following statements:",
                           "निम्नलिखित कथनों पर विचार कीजिए:", 25)
        formats.match(bank, rng, m.PARKS, ("National park", "राष्ट्रीय उद्यान"), ("State", "राज्य"), 10)
        formats.match(bank, rng, m.CAPITALS, ("State", "राज्य"), ("Capital", "राजधानी"), 15)
        formats.match(bank, rng, m.RIVERS + m.DAMS + m.LAKES, ("Feature", "स्थल"), ("Related to", "संबंधित"), 10)
        formats.match(bank, rng, m.STATES_CROPS + m.SOILS, ("Crop / soil", "फसल / मिट्टी"), ("Related to", "संबंधित"), 6)
        formats.assertion_reason(bank, rng, GEO_AR)
    elif subject == "gs_economy":
        formats.chronology(bank, rng, [(a, ah, int(y), y) for a, ah, y, _ in m.INSTITUTIONS], 15, None,
                           ("order of establishment (earliest first)", "स्थापना के क्रम (सबसे पहले से)"))
        formats.statements(bank, rng, m.HQ, "The {a} is headquartered in {b}.", "{ah} का मुख्यालय {bh} में है।", "Consider the following statements:",
                           "निम्नलिखित कथनों पर विचार कीजिए:", 12)
        formats.match(bank, rng, m.SCHEMES, ("Scheme", "योजना"), ("Purpose", "उद्देश्य"), 15)
        formats.match(bank, rng, m.TERMS, ("Term", "शब्द"), ("Meaning", "अर्थ"), 15)
        formats.assertion_reason(bank, rng, ECO_AR)
    elif subject == "science":
        formats.statements(bank, rng, m.UNITS, "The SI unit of {a} is the {b}.", "{ah} का SI मात्रक {bh} है।", "Consider the following statements:",
                           "निम्नलिखित कथनों पर विचार कीजिए:", 15)
        formats.statements(bank, rng, m.VITAMINS, "Deficiency of {a} causes {b}.", "{ah} की कमी से {bh} होता है।", "Consider the following statements:",
                           "निम्नलिखित कथनों पर विचार कीजिए:", 12)
        formats.match(bank, rng, m.INVENTIONS, ("Invention", "आविष्कार"), ("Inventor", "आविष्कारक"), 15)
        formats.match(bank, rng, m.INSTRUMENTS, ("Instrument", "उपकरण"), ("Measures", "मापता है"), 12)
        formats.match(bank, rng, m.COMPOUNDS, ("Common name", "सामान्य नाम"), ("Formula", "सूत्र"), 10)
        formats.not_in_group(bank, rng, m.DISEASES, "Which of the following diseases is NOT caused by a {b}?", "निम्नलिखित में से कौन-सा रोग {bh} से नहीं होता?", 9,
                             exp=("{o} is not caused by a {b}; the other three are.", "{oh} {bh} से नहीं होता; शेष तीनों होते हैं।"))
        formats.assertion_reason(bank, rng, SCI_AR)
    elif subject == "environment":
        formats.match(bank, rng, m.DAYS, ("Day", "दिवस"), ("Date", "तिथि"), 10)
        formats.match(bank, rng, m.TREATIES, ("Convention", "सम्मेलन"), ("Concerned with", "संबंधित"), 8)
        formats.chronology(bank, rng, [(a, ah, int(y), y) for a, ah, y in m.LAWS], 12, None,
                           ("order of enactment (earliest first)", "अधिनियमन के क्रम (सबसे पहले से)"))
        formats.match(bank, rng, m.POLLUTANTS, ("Disease", "रोग"), ("Cause", "कारण"), 6)
