"""More exam-style questions for every subject that enrich.py did not cover:
pedagogy, computer, defence, Hindi, English, reasoning, maths, and extra
tables for the general-studies subjects.

Everything is built from the same fact tables as the plain questions, or
computed (maths and reasoning), so the answers stay correct."""
import re
import string

from . import formats
from .common import fmt

INTRO = ("Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:")
HI_INTRO = ("निम्नलिखित कथनों पर विचार कीजिए:", "निम्नलिखित कथनों पर विचार कीजिए:")


# ---- row shapes -----------------------------------------------------------
def r4(table):
    return [(r[0], r[1], r[2], r[3]) for r in table]


def r2(table):
    return [(r[0], r[0], r[1], r[1]) for r in table]


def r3(table):
    return [(r[0], r[0], r[1], r[2]) for r in table]


def st(bank, rng, rows, te, th, n, intro=INTRO):
    return formats.statements(bank, rng, rows, te, th, intro[0], intro[1], n)


def mt(bank, rng, rows, h1, h2, n):
    return formats.match(bank, rng, rows, h1, h2, n)


def chron(bank, rng, table, n, label):
    items = []
    for r in table:
        try:
            items.append((r[0], r[1], int(str(r[2]).strip()[:4]), str(r[2])))
        except ValueError:
            continue
    return formats.chronology(bank, rng, items, n, None, label)


# ---- pedagogy ---------------------------------------------------------------
PED_AR = [
    ("A teacher should use teaching aids in the classroom.", "शिक्षक को कक्षा में शिक्षण सहायक सामग्री का उपयोग करना चाहिए।",
     "Concrete objects help children understand abstract ideas.", "मूर्त वस्तुएँ बच्चों को अमूर्त विचार समझने में मदद करती हैं।", 0,
     "Both true; concrete objects make abstract ideas easier to grasp.", "दोनों सही; मूर्त वस्तुएँ अमूर्त विचारों को समझना आसान बनाती हैं।"),
    ("Children learn better by doing.", "बच्चे करके बेहतर सीखते हैं।",
     "Learning is an active process in which the learner builds knowledge.", "अधिगम एक सक्रिय प्रक्रिया है जिसमें सीखने वाला ज्ञान का निर्माण करता है।", 0,
     "Both true; the constructivist view explains it.", "दोनों सही; रचनावादी दृष्टिकोण इसकी व्याख्या करता है।"),
    ("Piaget's sensorimotor stage lasts from birth to about 2 years.", "पियाजे की संवेदी-गामक अवस्था जन्म से लगभग 2 वर्ष तक रहती है।",
     "Object permanence develops in the concrete operational stage.", "वस्तु स्थायित्व मूर्त संक्रियात्मक अवस्था में विकसित होता है।", 2,
     "A true; R false – object permanence develops in the sensorimotor stage.", "A सही; R गलत – वस्तु स्थायित्व संवेदी-गामक अवस्था में विकसित होता है।"),
    ("Formative assessment helps a teacher improve teaching.", "रचनात्मक आकलन शिक्षक को शिक्षण सुधारने में सहायता करता है।",
     "It is held only at the end of the year to award grades.", "यह केवल वर्ष के अंत में ग्रेड देने के लिए होता है।", 2,
     "A true; R false – formative assessment is held during learning, not only at the end.", "A सही; R गलत – रचनात्मक आकलन सीखने के दौरान होता है, केवल अंत में नहीं।"),
    ("Physical punishment is not allowed in schools.", "विद्यालयों में शारीरिक दंड की अनुमति नहीं है।",
     "The RTE Act prohibits physical punishment and mental harassment of children.", "आरटीई अधिनियम बच्चों को शारीरिक दंड एवं मानसिक उत्पीड़न से रोकता है।", 0,
     "Both true; Section 17 of the RTE Act prohibits it.", "दोनों सही; आरटीई अधिनियम की धारा 17 इसे प्रतिबंधित करती है।"),
    ("Intelligence cannot be judged by a single score alone.", "बुद्धि को केवल एक अंक से नहीं आँका जा सकता।",
     "Gardner proposed the theory of multiple intelligences.", "गार्डनर ने बहुबुद्धि का सिद्धांत दिया।", 1,
     "Both true, but R does not directly explain A, which is a general remark on testing.", "दोनों सही, पर R सीधे A की व्याख्या नहीं करता; A परीक्षण पर सामान्य टिप्पणी है।"),
    ("Vygotsky's Zone of Proximal Development supports guided learning.", "वाइगोत्स्की का समीपस्थ विकास क्षेत्र निर्देशित अधिगम का समर्थन करता है।",
     "The zone is what a learner can do alone without any help.", "यह क्षेत्र वह है जो सीखने वाला बिना किसी सहायता के अकेले कर सकता है।", 2,
     "A true; R false – the zone is what a learner can do only with help.", "A सही; R गलत – यह क्षेत्र वह है जो सीखने वाला केवल सहायता से कर सकता है।"),
    ("Reinforcement increases the chance that a behaviour is repeated.", "पुनर्बलन किसी व्यवहार के दोहराए जाने की संभावना बढ़ाता है।",
     "Skinner's operant conditioning is based on the consequences of behaviour.", "स्किनर का क्रिया-प्रसूत अनुबंधन व्यवहार के परिणामों पर आधारित है।", 0,
     "Both true; consequences strengthen or weaken behaviour.", "दोनों सही; परिणाम व्यवहार को मज़बूत या कमज़ोर करते हैं।"),
    ("Pavlov's theory is called operant conditioning.", "पावलव के सिद्धांत को क्रिया-प्रसूत अनुबंधन कहते हैं।",
     "Pavlov experimented on dogs.", "पावलव ने कुत्तों पर प्रयोग किए।", 3,
     "A false – it is classical conditioning; R is true.", "A गलत – यह शास्त्रीय अनुबंधन है; R सही।"),
    ("Dyslexia is a difficulty with mathematics.", "डिस्लेक्सिया गणित से संबंधित कठिनाई है।",
     "Dyslexia is a specific learning difficulty.", "डिस्लेक्सिया एक विशिष्ट अधिगम कठिनाई है।", 3,
     "A false – dyslexia concerns reading (dyscalculia concerns mathematics); R is true.", "A गलत – डिस्लेक्सिया पढ़ने से संबंधित है (डिस्कैलकुलिया गणित से); R सही।"),
]

COMP_AR = [
    ("RAM is called volatile memory.", "RAM को अस्थिर मेमोरी कहते हैं।",
     "Data in RAM is lost when the power is switched off.", "बिजली बंद होने पर RAM का डेटा मिट जाता है।", 0,
     "Both true; losing data without power is what 'volatile' means.", "दोनों सही; बिजली के बिना डेटा खोना ही 'अस्थिर' का अर्थ है।"),
    ("ROM is used to store the start-up instructions of a computer.", "ROM में कंप्यूटर के आरंभिक निर्देश संग्रहीत रहते हैं।",
     "ROM loses its contents when the computer is switched off.", "कंप्यूटर बंद करने पर ROM की सामग्री मिट जाती है।", 2,
     "A true; R false – ROM is non-volatile.", "A सही; R गलत – ROM अस्थिर नहीं होती।"),
    ("A firewall protects a network.", "फ़ायरवॉल नेटवर्क की सुरक्षा करता है।",
     "It filters incoming and outgoing traffic by rules.", "यह नियमों के आधार पर आने-जाने वाले ट्रैफ़िक को छानता है।", 0,
     "Both true; filtering by rules is how it protects.", "दोनों सही; नियमों से छानना ही इसकी सुरक्षा का तरीका है।"),
    ("A mouse is an output device.", "माउस एक आउटपुट उपकरण है।",
     "A mouse is used to point and select on the screen.", "माउस से स्क्रीन पर संकेत करके चुना जाता है।", 3,
     "A false – it is an input device; R is true.", "A गलत – यह इनपुट उपकरण है; R सही।"),
    ("An SSD is faster than an HDD.", "SSD, HDD से तेज़ होती है।",
     "An SSD has no moving mechanical parts.", "SSD में कोई गतिशील यांत्रिक भाग नहीं होता।", 0,
     "Both true; having no moving parts makes it faster.", "दोनों सही; गतिशील भाग न होने से यह तेज़ होती है।"),
    ("The Internet and the World Wide Web are the same thing.", "इंटरनेट और वर्ल्ड वाइड वेब एक ही चीज़ हैं।",
     "The Web is a service that runs on the Internet.", "वेब एक सेवा है जो इंटरनेट पर चलती है।", 3,
     "A false – the Web is only one service on the Internet; R is true.", "A गलत – वेब इंटरनेट की केवल एक सेवा है; R सही।"),
]

DEF_AR = [
    ("The Garhwal Rifles has its regimental centre at Lansdowne.", "गढ़वाल राइफल्स का रेजिमेंटल केंद्र लैंसडौन में है।",
     "Lansdowne is in Pauri Garhwal district of Uttarakhand.", "लैंसडौन उत्तराखंड के पौड़ी गढ़वाल ज़िले में है।", 1,
     "Both true, but the location of the district does not explain why the centre is there.", "दोनों सही, पर ज़िले की स्थिति यह नहीं बताती कि केंद्र वहाँ क्यों है।"),
    ("The Indian Military Academy is at Dehradun.", "भारतीय सैन्य अकादमी देहरादून में है।",
     "It trains officers for the Army.", "यह थल सेना के अधिकारियों को प्रशिक्षण देती है।", 1,
     "Both true, but the training role does not explain the location.", "दोनों सही, पर प्रशिक्षण की भूमिका स्थान की व्याख्या नहीं करती।"),
    ("The Param Vir Chakra is a peacetime award.", "परमवीर चक्र शांतिकाल का सम्मान है।",
     "It is the highest gallantry award for wartime bravery.", "यह युद्धकालीन वीरता का सर्वोच्च सम्मान है।", 3,
     "A false – it is a wartime award; R is true.", "A गलत – यह युद्धकाल का सम्मान है; R सही।"),
]


def pedagogy(bank, rng):
    from . import more_ped_hist_pol as a  # noqa: PLC0415
    from . import pedagogy as p  # noqa: PLC0415
    from . import round3_ped_sci_comp as b  # noqa: PLC0415
    from . import round4_topup as c  # noqa: PLC0415

    ped = ("Consider the following statements about education and psychology:", "शिक्षा एवं मनोविज्ञान के संबंध में निम्नलिखित कथनों पर विचार कीजिए:")
    st(bank, rng, r4(p.THEORISTS), "{a} is associated with {b}.", "{ah} का संबंध {bh} से है।", 40, ped)
    mt(bank, rng, r4(p.THEORISTS), ("Thinker", "विचारक"), ("Idea", "विचार"), 20)
    st(bank, rng, r4(p.METHODS), "The {a} is associated with {b}.", "{ah} का संबंध {bh} से है।", 6, ped)
    mt(bank, rng, r4(p.METHODS), ("Method", "विधि"), ("Associated with", "संबंधित"), 3)
    st(bank, rng, r4(p.POLICY + b.PED_POLICY2), "{a}: {b}.", "{ah}: {bh}।", 20, ped)
    mt(bank, rng, r4(p.POLICY + b.PED_POLICY2), ("Item", "विषय"), ("Answer", "उत्तर"), 10)
    st(bank, rng, r4(a.PED_CONCEPTS), "{a}: {b}.", "{ah}: {bh}।", 35, ped)
    mt(bank, rng, r4(a.PED_CONCEPTS), ("Term", "पद"), ("Meaning", "अर्थ"), 20)
    st(bank, rng, r4(b.PED_TERMS2 + c.PED_TERMS3), "{a}: {b}.", "{ah}: {bh}।", 30, ped)
    mt(bank, rng, r4(b.PED_TERMS2 + c.PED_TERMS3), ("Term", "पद"), ("Meaning", "अर्थ"), 16)
    st(bank, rng, r4(a.PED_IDEAS), "{a}: {b}.", "{ah}: {bh}।", 14, ped)
    mt(bank, rng, r4(a.PED_IDEAS), ("Idea", "विचार"), ("Thinker / source", "विचारक / स्रोत"), 8)
    st(bank, rng, r4(a.KOHLBERG), "{a} is {b}.", "{ah} {bh} है।", 4, ped)
    st(bank, rng, r4(a.ERIKSON), "The crisis '{a}' occurs in {b}.", "'{ah}' का संकट {bh} में आता है।", 6, ped)
    mt(bank, rng, r4(a.ERIKSON), ("Crisis", "संकट"), ("Stage of life", "जीवन अवस्था"), 3)
    st(bank, rng, r4(a.GARDNER), "'{a}' shows {b}.", "'{ah}' {bh} दर्शाता है।", 6, ped)
    mt(bank, rng, r4(a.GARDNER), ("Example", "उदाहरण"), ("Intelligence", "बुद्धि"), 3)
    st(bank, rng, r4(b.DEFENCE), "{a}: {b}.", "{ah}: {bh}।", 8, ped)
    mt(bank, rng, r4(b.DEFENCE), ("Defence mechanism", "रक्षा युक्ति"), ("Meaning", "अर्थ"), 4)
    st(bank, rng, r4(b.TESTS), "The {a} measures {b}.", "{ah} {bh} को मापता है।", 8, ped)
    mt(bank, rng, r4(b.TESTS), ("Test", "परीक्षण"), ("Measures", "मापता है"), 4)
    st(bank, rng, r4(b.PED_BOOKS), "'{a}' was written by {b}.", "'{ah}' के लेखक {bh} हैं।", 8, ped)
    mt(bank, rng, r4(b.PED_BOOKS), ("Book", "पुस्तक"), ("Author", "लेखक"), 4)
    st(bank, rng, r4(b.METHODS2), "{a}: {b}.", "{ah}: {bh}।", 12, ped)
    mt(bank, rng, r4(b.METHODS2), ("Method", "विधि"), ("Meaning", "अर्थ"), 6)
    st(bank, rng, r4(c.DOMAINS), "'{a}' belongs to the {b} domain.", "'{ah}' {bh} क्षेत्र का है।", 10, ped)
    mt(bank, rng, r4(c.DOMAINS), ("Objective", "उद्देश्य"), ("Domain", "क्षेत्र"), 5)
    formats.not_in_group(bank, rng, r4(c.DOMAINS), "Which of the following does NOT belong to the {b} domain?",
                         "निम्नलिखित में से कौन-सा {bh} क्षेत्र का नहीं है?", 8,
                         exp=("{o} is not in the {b} domain; the other three are.", "{oh} {bh} क्षेत्र का नहीं है; शेष तीनों हैं।"))
    st(bank, rng, r4(c.SCHOOLS), "{a} belongs to {b}.", "{ah} का संबंध {bh} से है।", 12, ped)
    mt(bank, rng, r4(c.SCHOOLS), ("Thinker", "विचारक"), ("School of thought", "विचारधारा"), 6)
    formats.not_in_group(bank, rng, r4(c.SCHOOLS), "Which of the following thinkers is NOT associated with {b}?",
                         "निम्नलिखित में से कौन-सा विचारक {bh} से संबंधित नहीं है?", 8,
                         exp=("{o} is not associated with {b}; the other three are.", "{oh} का संबंध {bh} से नहीं है; शेष तीनों का है।"))
    st(bank, rng, r4(c.MASLOW), "{a} are {b}.", "{ah} {bh} हैं।", 3, ped)
    formats.assertion_reason(bank, rng, PED_AR)


# ---- computer ---------------------------------------------------------------
def computer(bank, rng):
    from . import computer as m  # noqa: PLC0415
    from . import round3_ped_sci_comp as b  # noqa: PLC0415
    from . import more_geo_eco_sci as g  # noqa: PLC0415

    ci = ("Consider the following statements about computers:", "कंप्यूटर के संबंध में निम्नलिखित कथनों पर विचार कीजिए:")
    full = [(a, a, f, f) for a, f in m.FULL]
    st(bank, rng, full, "{a} stands for {b}.", "{a} का पूर्ण रूप {b} है।", 15, ci)
    mt(bank, rng, full, ("Short form", "संक्षिप्त रूप"), ("Full form", "पूर्ण रूप"), 8)
    sc = [(k, k, en, hi) for k, en, hi in m.SHORTCUTS]
    st(bank, rng, sc, "{a} is used to: {b}.", "{a} का उपयोग '{bh}' के लिए होता है।", 12, ci)
    mt(bank, rng, sc, ("Shortcut", "शॉर्टकट"), ("Action", "कार्य"), 6)
    ex = [(e, e, en, hi) for e, en, hi in m.EXT]
    st(bank, rng, ex, "A file with the extension {a} is a {b}.", "{a} एक्सटेंशन वाली फ़ाइल {bh} होती है।", 6, ci)
    st(bank, rng, r4(m.UNITS), "{a} equals {b}.", "{ah} = {bh}।", 4, ci)
    st(bank, rng, r4(m.GENERATIONS), "{a} computers used {b}.", "{ah} के कंप्यूटरों में {bh} प्रयुक्त हुआ।", 4, ci)
    st(bank, rng, r4(m.PEOPLE), "{a} is known as: {b}.", "{ah}: {bh}।", 3, ci)
    st(bank, rng, r4(b.CREATORS), "{a} was created by {b}.", "{ah} के निर्माता {bh} हैं।", 8, ci)
    mt(bank, rng, r4(b.CREATORS), ("Language / product", "भाषा / उत्पाद"), ("Creator", "निर्माता"), 4)
    st(bank, rng, r4(b.NET), "{a}: {b}.", "{ah}: {bh}।", 14, ci)
    mt(bank, rng, r4(b.NET), ("Term", "पद"), ("Use", "उपयोग"), 8)
    st(bank, rng, r4(b.EXCEL), "In Excel, {a}: {b}.", "एक्सेल में {ah}: {bh}।", 8, ci)
    mt(bank, rng, r4(b.EXCEL), ("Function", "फ़ंक्शन"), ("Result", "परिणाम"), 4)
    st(bank, rng, r4(b.CYBER), "{a}: {b}.", "{ah}: {bh}।", 8, ci)
    mt(bank, rng, r4(b.CYBER), ("Threat", "ख़तरा"), ("Meaning", "अर्थ"), 4)
    st(bank, rng, r4(b.OS), "{a}: {b}.", "{ah}: {bh}।", 5, ci)
    st(bank, rng, r4(g.COMP_TERMS), "{a}: {b}.", "{ah}: {bh}।", 18, ci)
    mt(bank, rng, r4(g.COMP_TERMS), ("Term", "पद"), ("Meaning", "अर्थ"), 10)
    io = ([(n, h, "an input device", "इनपुट उपकरण") for n, h in m.INPUT]
          + [(n, h, "an output device", "आउटपुट उपकरण") for n, h in m.OUTPUT])
    formats.not_in_group(bank, rng, io, "Which of the following is NOT {b}?", "निम्नलिखित में से कौन-सा {bh} नहीं है?", 10,
                         exp=("{o} is not {b}; the other three are.", "{oh} {bh} नहीं है; शेष तीनों हैं।"))
    formats.ordered(bank, rng, [("1 bit", "1 बिट", 1), ("1 byte", "1 बाइट", 8), ("1 KB", "1 KB", 8 * 1024),
                                ("1 MB", "1 MB", 8 * 1024 ** 2), ("1 GB", "1 GB", 8 * 1024 ** 3), ("1 TB", "1 TB", 8 * 1024 ** 4)],
                    "ascending order of size", "आकार के आरोही क्रम", 4)
    formats.assertion_reason(bank, rng, COMP_AR)


# ---- defence ----------------------------------------------------------------
def defence(bank, rng):
    from . import defence as m  # noqa: PLC0415

    di = ("Consider the following statements about the armed forces:", "सशस्त्र बलों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:")
    st(bank, rng, r4(m.FORCES), "The {a} is responsible for {b}.", "{ah} का दायित्व {bh} है।", 5, di)
    st(bank, rng, r4(m.REGIMENTS), "The regimental centre of the {a} is at {b}.", "{ah} का रेजिमेंटल केंद्र {bh} में है।", 8, di)
    mt(bank, rng, r4(m.REGIMENTS), ("Regiment", "रेजिमेंट"), ("Centre", "केंद्र"), 3)
    st(bank, rng, r4(m.AWARDS), "{a}: {b}.", "{ah}: {bh}।", 5, di)
    st(bank, rng, r4(m.DAYS), "{a} is observed on {b}.", "{ah} {bh} को मनाया जाता है।", 6, di)
    mt(bank, rng, r4(m.DAYS), ("Day", "दिवस"), ("Date", "तिथि"), 3)
    st(bank, rng, r4(m.OPS), "{a}: {b}.", "{ah}: {bh}।", 5, di)
    mt(bank, rng, r4(m.OPS), ("Operation", "अभियान"), ("Place / year", "स्थान / वर्ष"), 3)
    st(bank, rng, r4(m.WEAPONS), "{a} is a {b}.", "{ah} एक {bh} है।", 5, di)
    st(bank, rng, r4(m.ACADEMIES), "The {a} is at {b}.", "{ah} {bh} में है।", 5, di)
    mt(bank, rng, r4(m.ACADEMIES), ("Institution", "संस्थान"), ("Place", "स्थान"), 2)
    formats.chronology(bank, rng, [(f[0], f[1], int(f[4]), f[4]) for f in m.FORCES], 4, None,
                       ("order of raising (earliest first)", "गठन के क्रम (सबसे पहले से)"))
    formats.assertion_reason(bank, rng, DEF_AR)


# ---- Hindi ------------------------------------------------------------------
def hindi(bank, rng):
    from . import hindi as h  # noqa: PLC0415
    from . import hindi_more as hm  # noqa: PLC0415

    start = len(bank.items)
    muh = r2(h.MUHAVARE + hm.MUHAVARE2)
    st(bank, rng, muh, "'{a}' मुहावरे का अर्थ '{b}' है।", "'{ah}' मुहावरे का अर्थ '{bh}' है।", 25, HI_INTRO)
    mt(bank, rng, muh, ("मुहावरा", "मुहावरा"), ("अर्थ", "अर्थ"), 12)
    vil = r2(h.VILOM + hm.VILOM2)
    st(bank, rng, vil, "'{a}' का विलोम शब्द '{b}' है।", "'{ah}' का विलोम शब्द '{bh}' है।", 30, HI_INTRO)
    mt(bank, rng, vil, ("शब्द", "शब्द"), ("विलोम", "विलोम"), 12)
    ek = r2(h.EK_SHABD + hm.EK_SHABD2)
    st(bank, rng, ek, "'{a}' के लिए एक शब्द '{b}' है।", "'{ah}' के लिए एक शब्द '{bh}' है।", 25, HI_INTRO)
    mt(bank, rng, ek, ("वाक्यांश", "वाक्यांश"), ("एक शब्द", "एक शब्द"), 12)
    tat = r2(h.TATSAM)
    st(bank, rng, tat, "'{a}' का तद्भव रूप '{b}' है।", "'{ah}' का तद्भव रूप '{bh}' है।", 20, HI_INTRO)
    mt(bank, rng, tat, ("तत्सम", "तत्सम"), ("तद्भव", "तद्भव"), 10)
    aut = r2(h.AUTHORS + hm.AUTHORS2)
    st(bank, rng, aut, "'{a}' के रचयिता {b} हैं।", "'{ah}' के रचयिता {bh} हैं।", 25, HI_INTRO)
    mt(bank, rng, aut, ("रचना", "रचना"), ("रचयिता", "रचयिता"), 12)
    st(bank, rng, r2(h.SANDHI), "'{a}' में {b} संधि है।", "'{ah}' में {bh} संधि है।", 12, HI_INTRO)
    st(bank, rng, r2(h.SAMAS), "'{a}' में {b} समास है।", "'{ah}' में {bh} समास है।", 12, HI_INTRO)
    st(bank, rng, r2(h.UPSARG), "'{a}' में '{b}' उपसर्ग है।", "'{ah}' में '{bh}' उपसर्ग है।", 10, HI_INTRO)
    st(bank, rng, r2(h.PRATYAY), "'{a}' में '{b}' प्रत्यय है।", "'{ah}' में '{bh}' प्रत्यय है।", 6, HI_INTRO)
    st(bank, rng, r2(h.RAS), "{a} रस का स्थायी भाव '{b}' है।", "{ah} रस का स्थायी भाव '{bh}' है।", 6, HI_INTRO)
    st(bank, rng, r2(h.LOKOKTI), "लोकोक्ति '{a}' का अर्थ '{b}' है।", "लोकोक्ति '{ah}' का अर्थ '{bh}' है।", 8, HI_INTRO)
    st(bank, rng, r2(hm.VACHAN), "'{a}' का बहुवचन '{b}' है।", "'{ah}' का बहुवचन '{bh}' है।", 10, HI_INTRO)
    st(bank, rng, r2(hm.LING), "'{a}' का स्त्रीलिंग '{b}' है।", "'{ah}' का स्त्रीलिंग '{bh}' है।", 10, HI_INTRO)
    for rows, q in ((r2(h.SANDHI), "निम्नलिखित में से किस शब्द में {bh} संधि नहीं है?"),
                    (r2(h.SAMAS), "निम्नलिखित में से किस शब्द में {bh} समास नहीं है?"),
                    (r2(h.UPSARG), "निम्नलिखित में से किस शब्द में '{bh}' उपसर्ग नहीं है?")):
        formats.not_in_group(bank, rng, rows, q, q, 8, exp=("{o} में {b} नहीं है; शेष तीनों में है।", "{oh} में {bh} नहीं है; शेष तीनों में है।"))
    # "which is NOT a synonym" – three synonyms of one word and one of another
    syn = list(h.PARYAY.items()) + list(hm.PARYAY2.items())
    made = 0
    for w, syns in syn:
        if len(syns) < 3:
            continue
        others = [x for w2, s2 in syn if w2 != w for x in s2 if x not in syns]
        if not others:
            continue
        for _ in range(2):
            out = rng.choice(others)
            bank.area = "hi_vocab"
            if bank.add(rng, f"निम्नलिखित में से कौन-सा '{w}' का पर्यायवाची नहीं है?", f"निम्नलिखित में से कौन-सा '{w}' का पर्यायवाची नहीं है?",
                        (out, out), [(x, x) for x in rng.sample(syns, 3)], f"'{out}' '{w}' का पर्यायवाची नहीं है; शेष तीनों हैं।",
                        f"'{out}' '{w}' का पर्यायवाची नहीं है; शेष तीनों हैं।"):
                made += 1
    # spelling: which of these words are spelt correctly
    pool = []
    for w, wrongs in hm.SHUDDH:
        wr = rng.choice(wrongs)
        pool.append((f"'{w}' शुद्ध वर्तनी है।", f"'{w}' शुद्ध वर्तनी है।", f"'{wr}' शुद्ध वर्तनी है।", f"'{wr}' शुद्ध वर्तनी है।",
                     f"शुद्ध वर्तनी '{w}' है।", f"शुद्ध वर्तनी '{w}' है।"))
    formats.mixed(bank, rng, pool, HI_INTRO[0], HI_INTRO[1], 14, "hi_words", ("उपर्युक्त में से कौन-सा/से कथन सही है/हैं?",) * 2)
    formats.same_language(bank, start)


# ---- English ----------------------------------------------------------------
def english(bank, rng):
    from . import english as e  # noqa: PLC0415
    from . import english_bulk as eb  # noqa: PLC0415
    from . import english_more as em  # noqa: PLC0415

    en = ("Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:")
    syn = r2(e.SYN + em.SYN2 + eb.SYN3)
    st(bank, rng, syn, "'{a}' is a synonym of '{b}'.", "'{a}', '{b}' का पर्यायवाची है।", 70, en)
    mt(bank, rng, syn, ("Word", "शब्द"), ("Synonym", "पर्यायवाची"), 30)
    ant = r2(e.ANT + em.ANT2 + eb.ANT3)
    st(bank, rng, ant, "'{a}' is an antonym of '{b}'.", "'{a}', '{b}' का विलोम है।", 60, en)
    mt(bank, rng, ant, ("Word", "शब्द"), ("Antonym", "विलोम"), 30)
    one = r2(e.ONE_WORD + em.ONE_WORD2 + eb.ONE_WORD3)
    st(bank, rng, one, "'{b}' means {a}.", "'{b}' का अर्थ है: {a}।", 50, en)
    mt(bank, rng, [(b, b, a, a) for a, _, b, _ in one], ("One word", "एक शब्द"), ("Meaning", "अर्थ"), 30)
    idm = r2(e.IDIOMS + em.IDIOMS2 + eb.IDIOMS3)
    st(bank, rng, idm, "The idiom '{a}' means '{b}'.", "मुहावरे '{a}' का अर्थ '{b}' है।", 50, en)
    mt(bank, rng, idm, ("Idiom", "मुहावरा"), ("Meaning", "अर्थ"), 30)
    st(bank, rng, r2(eb.PLURALS), "The plural of '{a}' is '{b}'.", "'{a}' का बहुवचन '{b}' है।", 15, en)
    mt(bank, rng, r2(eb.PLURALS), ("Singular", "एकवचन"), ("Plural", "बहुवचन"), 6)
    st(bank, rng, r2(eb.GENDER), "The feminine of '{a}' is '{b}'.", "'{a}' का स्त्रीलिंग '{b}' है।", 12, en)
    mt(bank, rng, r2(eb.GENDER), ("Masculine", "पुल्लिंग"), ("Feminine", "स्त्रीलिंग"), 5)
    vf = [(a, a, b, b) for a, b, _ in eb.VERB_FORMS]
    st(bank, rng, vf, "The past tense of '{a}' is '{b}'.", "'{a}' का भूतकाल रूप '{b}' है।", 12, en)
    pp = [(a, a, c, c) for a, _, c in eb.VERB_FORMS]
    st(bank, rng, pp, "The past participle of '{a}' is '{b}'.", "'{a}' का भूतकालिक कृदंत '{b}' है।", 12, en)
    mt(bank, rng, pp, ("Verb", "क्रिया"), ("Past participle", "भूतकालिक कृदंत"), 5)
    adj = [(a, a, c, c) for a, _, c in eb.ADJ]
    st(bank, rng, adj, "The superlative of '{a}' is '{b}'.", "'{a}' की उत्तमावस्था '{b}' है।", 8, en)
    st(bank, rng, r2(em.VOICE), "The passive of '{a}' is '{b}'", "'{a}' का कर्मवाच्य '{b}' है।", 12, en)
    st(bank, rng, r2(em.NARRATION), "The indirect form of {a} is: {b}", "{a} का अप्रत्यक्ष कथन: {b}", 10, en)
    tags = [(a, a, b, b) for a, b, _ in eb.TAG_ROWS]
    st(bank, rng, tags, "The question tag for '{a}' is '{b}'.", "'{a}' का प्रश्नवाचक टैग '{b}' है।", 6, en)
    # which sentences are grammatically correct
    pool = []
    for p1, p2, p3, _, correct in em.ERRORS:
        wrong = f"{p1} {p2} {p3}".strip()
        if wrong.lower() == correct.lower():
            continue
        pool.append((f"\"{correct}\"", f"\"{correct}\"", f"\"{wrong}\"", f"\"{wrong}\"",
                     f"correct form: \"{correct}\".", f"सही रूप: \"{correct}\"।"))
    formats.mixed(bank, rng, pool, "Consider the following sentences:", "निम्नलिखित वाक्यों पर विचार कीजिए:", 30, "en_grammar",
                  ("Which of the sentences given above is/are grammatically correct?", "उपर्युक्त में से कौन-सा/से वाक्य व्याकरण की दृष्टि से सही है/हैं?"))
    pool = []
    for w, wrongs in e.SPELL:
        wr = rng.choice(wrongs)
        pool.append((f"'{w}' is spelt correctly.", f"'{w}' की वर्तनी सही है।", f"'{wr}' is spelt correctly.", f"'{wr}' की वर्तनी सही है।",
                     f"the correct spelling is '{w}'.", f"सही वर्तनी '{w}' है।"))
    formats.mixed(bank, rng, pool, "Consider the following spellings:", "निम्नलिखित वर्तनियों पर विचार कीजिए:", 12, "en_vocab",
                  ("Which of the statements given above is/are correct?", "उपर्युक्त में से कौन-सा/से कथन सही है/हैं?"))


# ---- reasoning --------------------------------------------------------------
ASSUMPTION = [
    ("The school will start a free evening class for weak students.", "विद्यालय कमज़ोर विद्यार्थियों के लिए निःशुल्क सायंकालीन कक्षा शुरू करेगा।",
     "Weak students will attend the class.", "कमज़ोर विद्यार्थी कक्षा में आएँगे।", "The class will be held in the school building.", "कक्षा विद्यालय भवन में लगेगी।", 0,
     "Without the first assumption there is no point in starting the class; the second is only a detail."),
    ("\"Buy our tea – it is the best in the hills.\" says an advertisement.", "\"हमारी चाय लीजिए – यह पहाड़ों में सबसे अच्छी है।\" – एक विज्ञापन।",
     "People like to buy the best product.", "लोग सबसे अच्छा उत्पाद खरीदना पसंद करते हैं।", "People in the plains do not drink tea.", "मैदानों के लोग चाय नहीं पीते।", 0,
     "The appeal works only if people prefer the best; nothing is said about the plains."),
    ("The government has banned plastic bags in the town.", "सरकार ने नगर में प्लास्टिक थैलियों पर प्रतिबंध लगाया है।",
     "People will find other ways to carry goods.", "लोग सामान ले जाने के अन्य तरीके खोज लेंगे।", "Plastic bags are the only cause of pollution.", "प्लास्टिक थैलियाँ ही प्रदूषण का एकमात्र कारण हैं।", 0,
     "A ban assumes alternatives exist; the second is too extreme to be assumed."),
    ("A notice: \"Visitors must wear a mask inside the hospital.\"", "सूचना: \"आगंतुक अस्पताल के अंदर मास्क पहनें।\"",
     "Masks reduce the spread of infection.", "मास्क संक्रमण का फैलाव घटाते हैं।", "All visitors carry an infection.", "सभी आगंतुक संक्रमित होते हैं।", 0,
     "The rule assumes masks help; it does not assume every visitor is infected."),
    ("The coach told the team, \"Practise daily to win the match.\"", "प्रशिक्षक ने टीम से कहा, \"मैच जीतने के लिए रोज़ अभ्यास करो।\"",
     "Practice improves performance.", "अभ्यास से प्रदर्शन सुधरता है।", "The team will certainly win if it practises.", "अभ्यास करने पर टीम अवश्य जीतेगी।", 0,
     "Advice to practise assumes practice helps; it does not promise victory."),
    ("The bus fare will be raised from next month.", "अगले महीने से बस किराया बढ़ाया जाएगा।",
     "The cost of running buses has gone up.", "बसें चलाने की लागत बढ़ गई है।", "No one will travel by bus after the rise.", "किराया बढ़ने के बाद कोई बस से यात्रा नहीं करेगा।", 0,
     "A rise in fare is usually due to higher cost; the second contradicts the aim of raising it."),
    ("He said, \"I will plant ten trees on my birthday.\"", "उसने कहा, \"मैं अपने जन्मदिन पर दस पेड़ लगाऊँगा।\"",
     "Planting trees is good for the environment.", "पेड़ लगाना पर्यावरण के लिए अच्छा है।", "He has no other work on his birthday.", "उसके जन्मदिन पर उसके पास कोई और काम नहीं है।", 0,
     "He values tree planting; having no other work is not needed."),
    ("A shopkeeper puts up a board: \"Fixed prices – no bargaining.\"", "एक दुकानदार ने बोर्ड लगाया: \"निश्चित दाम – मोलभाव नहीं।\"",
     "Customers prefer to know the price in advance.", "ग्राहक कीमत पहले से जानना पसंद करते हैं।", "Customers will not buy from any shop that allows bargaining.", "ग्राहक मोलभाव वाली किसी दुकान से नहीं खरीदेंगे।", 0,
     "The board assumes fixed prices attract customers; the second is far too broad."),
]
COURSE = [
    ("Many students in the city are not wearing helmets while riding two-wheelers.", "शहर में कई विद्यार्थी दोपहिया चलाते समय हेलमेट नहीं पहनते।",
     "Helmet use should be made compulsory and checked.", "हेलमेट अनिवार्य किया जाए और जाँच हो।", "Students should be stopped from riding two-wheelers for ever.", "विद्यार्थियों को दोपहिया चलाने से हमेशा के लिए रोक दिया जाए।", 0),
    ("The river water near the village has become dirty.", "गाँव के पास नदी का पानी गंदा हो गया है।",
     "The source of the dirt should be found and stopped.", "गंदगी का स्रोत खोजकर रोका जाए।", "The villagers should be moved to another state.", "गाँववालों को दूसरे राज्य में बसा दिया जाए।", 0),
    ("A large number of passengers were stranded as the train was late by 8 hours.", "ट्रेन 8 घंटे देरी से चलने के कारण बड़ी संख्या में यात्री फँस गए।",
     "The railway should arrange food and water for the passengers.", "रेलवे यात्रियों के लिए भोजन-पानी की व्यवस्था करे।", "All trains should be cancelled for a month.", "सभी ट्रेनें एक महीने के लिए रद्द कर दी जाएँ।", 0),
    ("The result of the class test shows that most students are weak in mathematics.", "कक्षा-परीक्षा का परिणाम बताता है कि अधिकांश विद्यार्थी गणित में कमज़ोर हैं।",
     "Extra classes in mathematics should be held.", "गणित की अतिरिक्त कक्षाएँ लगाई जाएँ।", "Mathematics should be removed from the syllabus.", "गणित को पाठ्यक्रम से हटा दिया जाए।", 0),
    ("There is a shortage of drinking water in a hill town during summer.", "गर्मियों में एक पहाड़ी कस्बे में पेयजल की कमी है।",
     "Water should be supplied by tankers to the affected areas.", "प्रभावित क्षेत्रों में टैंकरों से पानी पहुँचाया जाए।", "The town should be closed to all tourists for ever.", "कस्बे को सभी पर्यटकों के लिए हमेशा बंद कर दिया जाए।", 0),
    ("Forest fires have increased this year in the hills.", "इस वर्ष पहाड़ों में वनाग्नि की घटनाएँ बढ़ गई हैं।",
     "Fire lines should be cleared and watch towers set up.", "फ़ायर लाइनें साफ़ की जाएँ और निगरानी मीनारें बनाई जाएँ।", "All trees in the forest should be cut down.", "जंगल के सभी पेड़ काट दिए जाएँ।", 0),
]


def _stmt_pool():
    letters = string.ascii_uppercase
    pool = []
    ordn = lambda n: f"{n}th"  # noqa: E731
    ordh = lambda n: f"{n}वाँ"  # noqa: E731
    for n in range(2, 25):
        l_ = letters[n - 1]
        w = letters[(n + rng_fix(n, 3)) % 26]
        if w == l_:
            continue
        pool.append((f"The {ordn(n)} letter from the left in the English alphabet is {l_}.", f"अंग्रेज़ी वर्णमाला में बाएँ से {ordh(n)} अक्षर {l_} है।",
                     f"The {ordn(n)} letter from the left in the English alphabet is {w}.", f"अंग्रेज़ी वर्णमाला में बाएँ से {ordh(n)} अक्षर {w} है।",
                     f"The {ordn(n)} letter from the left is {l_}.", f"बाएँ से {ordh(n)} अक्षर {l_} है।"))
    for n in range(3, 24):
        l_ = letters[n - 1]
        pos = 27 - n
        wrong = pos + (2 if n % 2 else -2)
        pool.append((f"The position of {l_} from the right end of the English alphabet is {pos}.", f"अंग्रेज़ी वर्णमाला में दाएँ सिरे से {l_} का स्थान {pos} है।",
                     f"The position of {l_} from the right end of the English alphabet is {wrong}.", f"अंग्रेज़ी वर्णमाला में दाएँ सिरे से {l_} का स्थान {wrong} है।",
                     f"{l_} is at position {pos} from the right (27 − {n}).", f"{l_} दाएँ से {pos}वें स्थान पर है (27 − {n})।"))
    for word in ("CAB", "BAD", "FACE", "BEAD", "DEAF", "HEAD", "FADE", "DIG", "BIG", "CAGE", "ACE", "GAB", "BEEF", "DEED", "FIG", "HID", "ADD", "EGG"):
        v = sum(letters.index(c) + 1 for c in word)
        wv = v + (1 if len(word) % 2 else -1)
        pool.append((f"If A = 1, B = 2, C = 3 and so on, the sum of the letter values of {word} is {v}.",
                     f"यदि A = 1, B = 2, C = 3 आदि हों, तो {word} के अक्षर-मानों का योग {v} है।",
                     f"If A = 1, B = 2, C = 3 and so on, the sum of the letter values of {word} is {wv}.",
                     f"यदि A = 1, B = 2, C = 3 आदि हों, तो {word} के अक्षर-मानों का योग {wv} है।",
                     f"{word} = {v}.", f"{word} = {v}।"))
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    days_hi = ["सोमवार", "मंगलवार", "बुधवार", "बृहस्पतिवार", "शुक्रवार", "शनिवार", "रविवार"]
    for d in range(7):
        for k in (9, 10, 17, 20, 25, 30, 45, 100):
            ans = (d + k) % 7
            wrong = (ans + 1 + (k + d) % 5) % 7
            if wrong == ans:
                continue
            pool.append((f"If today is {days[d]}, the day after {k} days will be {days[ans]}.", f"यदि आज {days_hi[d]} है, तो {k} दिन बाद {days_hi[ans]} होगा।",
                         f"If today is {days[d]}, the day after {k} days will be {days[wrong]}.", f"यदि आज {days_hi[d]} है, तो {k} दिन बाद {days_hi[wrong]} होगा।",
                         f"{k} = {k // 7} weeks + {k % 7} days, so the day is {days[ans]}.", f"{k} = {k // 7} सप्ताह + {k % 7} दिन, इसलिए दिन {days_hi[ans]} होगा।"))
    for y in list(range(1896, 2024, 4)) + [1900, 1990, 2000, 2012, 2020, 2021, 2023, 2100, 1800, 1700]:
        leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        pool.append((f"{y} is a leap year.", f"{y} एक अधिवर्ष है।", f"{y} is not a leap year.", f"{y} अधिवर्ष नहीं है।",
                     f"{y} {'is' if leap else 'is not'} a leap year.", f"{y} {'अधिवर्ष है' if leap else 'अधिवर्ष नहीं है'}।") if leap else
                    (f"{y} is not a leap year.", f"{y} अधिवर्ष नहीं है।", f"{y} is a leap year.", f"{y} एक अधिवर्ष है।",
                     f"{y} is not a leap year.", f"{y} अधिवर्ष नहीं है।"))
    for h in range(1, 12):
        ang = abs(30 * h)
        ang = min(ang, 360 - ang)
        pool.append((f"At {h}:00 the angle between the hands of a clock is {ang}°.", f"{h}:00 बजे घड़ी की सुइयों के बीच का कोण {ang}° होता है।",
                     f"At {h}:00 the angle between the hands of a clock is {ang + 30}°.", f"{h}:00 बजे घड़ी की सुइयों के बीच का कोण {ang + 30}° होता है।",
                     f"At {h}:00 the angle is {ang}° (30° per hour, the smaller angle).", f"{h}:00 बजे कोण {ang}° है (प्रति घंटा 30°, छोटा कोण)।"))
    for a, d in ((2, 3), (3, 4), (5, 5), (4, 7), (1, 6), (7, 2), (10, 5), (6, 6), (8, 3), (9, 4), (11, 2), (12, 7)):
        seq = [a + i * d for i in range(4)]
        nxt = a + 4 * d
        txt = ", ".join(map(str, seq))
        pool.append((f"The next term of the series {txt} is {nxt}.", f"श्रेणी {txt} का अगला पद {nxt} है।",
                     f"The next term of the series {txt} is {nxt + d}.", f"श्रेणी {txt} का अगला पद {nxt + d} है।",
                     f"The common difference is {d}, so the next term is {nxt}.", f"सार्वअंतर {d} है, इसलिए अगला पद {nxt} है।"))
    for a, b, c in ((3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (9, 12, 15), (7, 24, 25), (12, 16, 20), (20, 21, 29)):
        pool.append((f"A man walks {a} km north and then {b} km east. His distance from the start is {c} km.",
                     f"एक व्यक्ति {a} किमी उत्तर और फिर {b} किमी पूर्व चलता है। प्रारंभ बिंदु से उसकी दूरी {c} किमी है।",
                     f"A man walks {a} km north and then {b} km east. His distance from the start is {a + b} km.",
                     f"एक व्यक्ति {a} किमी उत्तर और फिर {b} किमी पूर्व चलता है। प्रारंभ बिंदु से उसकी दूरी {a + b} किमी है।",
                     f"The two legs are at right angles, so the distance is √({a}² + {b}²) = {c} km.",
                     f"दोनों भुजाएँ समकोण पर हैं, इसलिए दूरी √({a}² + {b}²) = {c} किमी है।"))
    return pool


def rng_fix(n, base):
    return base + n % 5


def reasoning(bank, rng):
    pool = _stmt_pool()
    formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 220, None)
    opts = [("Only assumption I is implicit", "केवल पूर्वधारणा I निहित है"), ("Only assumption II is implicit", "केवल पूर्वधारणा II निहित है"),
            ("Both assumptions I and II are implicit", "पूर्वधारणा I और II दोनों निहित हैं"), ("Neither assumption I nor II is implicit", "न तो पूर्वधारणा I और न II निहित है")]
    for s_en, s_hi, a1, a1h, a2, a2h, ans, why in ASSUMPTION:
        # the answer index above is relative to the stated pair: I implicit, II not
        bank.area = None
        bank.add(rng, f"Statement: {s_en}\nAssumptions:\nI. {a1}\nII. {a2}",
                 f"कथन: {s_hi}\nपूर्वधारणाएँ:\nI. {a1h}\nII. {a2h}",
                 opts[ans], [o for i, o in enumerate(opts) if i != ans],
                 f"Only assumption I is implicit. {why}", f"केवल पूर्वधारणा I निहित है।")
        bank.add(rng, f"Statement: {s_en}\nAssumptions:\nI. {a2}\nII. {a1}",
                 f"कथन: {s_hi}\nपूर्वधारणाएँ:\nI. {a2h}\nII. {a1h}",
                 opts[1], [o for i, o in enumerate(opts) if i != 1],
                 f"Only assumption II is implicit. {why}", f"केवल पूर्वधारणा II निहित है।")
    copts = [("Only course of action I follows", "केवल कार्यवाही I अनुसरण करती है"), ("Only course of action II follows", "केवल कार्यवाही II अनुसरण करती है"),
             ("Both I and II follow", "I और II दोनों अनुसरण करती हैं"), ("Neither I nor II follows", "न तो I और न II अनुसरण करती है")]
    for s_en, s_hi, c1, c1h, c2, c2h, ans in COURSE:
        bank.add(rng, f"Statement: {s_en}\nCourses of action:\nI. {c1}\nII. {c2}", f"कथन: {s_hi}\nकार्यवाहियाँ:\nI. {c1h}\nII. {c2h}",
                 copts[ans], [o for i, o in enumerate(copts) if i != ans],
                 "Course I is practical and addresses the problem; course II is extreme or unrelated.",
                 "कार्यवाही I व्यावहारिक है और समस्या का समाधान करती है; कार्यवाही II अतिवादी या असंबद्ध है।")
        bank.add(rng, f"Statement: {s_en}\nCourses of action:\nI. {c2}\nII. {c1}", f"कथन: {s_hi}\nकार्यवाहियाँ:\nI. {c2h}\nII. {c1h}",
                 copts[1], [o for i, o in enumerate(copts) if i != 1],
                 "Course II is practical and addresses the problem; course I is extreme or unrelated.",
                 "कार्यवाही II व्यावहारिक है और समस्या का समाधान करती है; कार्यवाही I अतिवादी या असंबद्ध है।")


# ---- maths ------------------------------------------------------------------
def _is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _math_pool(rng):
    pool = []

    def add(t_en, t_hi, f_en, f_hi, n_en=None, n_hi=None):
        pool.append((t_en, t_hi, f_en, f_hi, n_en or t_en, n_hi or t_hi))

    for n in rng.sample(range(11, 200), 70):
        p = _is_prime(n)
        a, b = (f"{n} is a prime number.", f"{n} एक अभाज्य संख्या है।"), (f"{n} is not a prime number.", f"{n} अभाज्य संख्या नहीं है।")
        t, f = (a, b) if p else (b, a)
        add(t[0], t[1], f[0], f[1])
    for _ in range(80):
        d = rng.choice([3, 4, 6, 8, 9, 11])
        n = rng.randrange(100, 999)
        ok = n % d == 0
        a, b = (f"{n} is divisible by {d}.", f"{n}, {d} से विभाज्य है।"), (f"{n} is not divisible by {d}.", f"{n}, {d} से विभाज्य नहीं है।")
        t, f = (a, b) if ok else (b, a)
        add(t[0], t[1], f[0], f[1])
    for n in rng.sample(range(20, 400), 60):
        sq = int(n ** 0.5) ** 2 == n
        a, b = (f"{n} is a perfect square.", f"{n} एक पूर्ण वर्ग है।"), (f"{n} is not a perfect square.", f"{n} पूर्ण वर्ग नहीं है।")
        t, f = (a, b) if sq else (b, a)
        add(t[0], t[1], f[0], f[1])
    for k in rng.sample(range(2, 40), 30):
        sq = k * k
        add(f"The square of {k} is {sq}.", f"{k} का वर्ग {sq} है।", f"The square of {k} is {sq + k}.", f"{k} का वर्ग {sq + k} है।")
    for k in rng.sample(range(2, 22), 18):
        cu = k ** 3
        add(f"The cube of {k} is {cu}.", f"{k} का घन {cu} है।", f"The cube of {k} is {cu - k}.", f"{k} का घन {cu - k} है।")
    for _ in range(80):
        a, b = rng.randrange(6, 90), rng.randrange(6, 90)
        if a == b:
            continue
        g, l_ = _gcd(a, b), a * b // _gcd(a, b)
        add(f"The HCF of {a} and {b} is {g}.", f"{a} और {b} का म.स.प. {g} है।", f"The HCF of {a} and {b} is {g * 2 if g > 1 else 2}.", f"{a} और {b} का म.स.प. {g * 2 if g > 1 else 2} है।",
            f"HCF({a}, {b}) = {g}.", f"म.स.प.({a}, {b}) = {g}।")
        add(f"The LCM of {a} and {b} is {l_}.", f"{a} और {b} का ल.स.प. {l_} है।", f"The LCM of {a} and {b} is {a * b if l_ != a * b else a * b + g}.",
            f"{a} और {b} का ल.स.प. {a * b if l_ != a * b else a * b + g} है।", f"LCM({a}, {b}) = {l_}.", f"ल.स.प.({a}, {b}) = {l_}।")
    for _ in range(70):
        p = rng.choice([5, 10, 12, 15, 20, 25, 30, 40, 50, 60, 75])
        x = rng.choice([40, 80, 120, 160, 200, 240, 320, 400, 600, 800])
        v = p * x // 100
        add(f"{p}% of {x} is {fmt(v)}.", f"{x} का {p}% {fmt(v)} है।", f"{p}% of {x} is {fmt(v + p)}.", f"{x} का {p}% {fmt(v + p)} है।",
            f"{p}% of {x} = {fmt(v)}.", f"{x} का {p}% = {fmt(v)}।")
    for num, den, pc in ((1, 2, "50"), (1, 4, "25"), (3, 4, "75"), (1, 5, "20"), (2, 5, "40"), (3, 5, "60"), (1, 8, "12.5"), (3, 8, "37.5"),
                         (5, 8, "62.5"), (1, 10, "10"), (1, 20, "5"), (7, 20, "35"), (1, 3, "33.33"), (2, 3, "66.67"), (1, 6, "16.67"), (5, 6, "83.33")):
        add(f"{num}/{den} = {pc}%.", f"{num}/{den} = {pc}%।", f"{num}/{den} = {fmt(float(pc) + 5)}%.", f"{num}/{den} = {fmt(float(pc) + 5)}%।")
    for r in (3, 5, 7, 10, 14, 21):
        add(f"The area of a circle of radius {r} cm is {fmt(22 * r * r / 7)} cm² (π = 22/7).", f"{r} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल {fmt(22 * r * r / 7)} सेमी² है (π = 22/7)।",
            f"The area of a circle of radius {r} cm is {fmt(44 * r / 7)} cm² (π = 22/7).", f"{r} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल {fmt(44 * r / 7)} सेमी² है (π = 22/7)।",
            "Area = πr².", "क्षेत्रफल = πr²।")
    for a, b in ((6, 4), (9, 5), (12, 7), (15, 8), (20, 9), (25, 6)):
        add(f"The perimeter of a rectangle {a} m by {b} m is {2 * (a + b)} m.", f"{a} मी × {b} मी वाले आयत का परिमाप {2 * (a + b)} मी है।",
            f"The perimeter of a rectangle {a} m by {b} m is {a * b} m.", f"{a} मी × {b} मी वाले आयत का परिमाप {a * b} मी है।",
            "Perimeter = 2(l + b).", "परिमाप = 2(l + b)।")
    for s in (5, 8, 11, 13, 15):
        add(f"The area of a square of side {s} m is {s * s} m².", f"{s} मी भुजा वाले वर्ग का क्षेत्रफल {s * s} मी² है।",
            f"The area of a square of side {s} m is {4 * s} m².", f"{s} मी भुजा वाले वर्ग का क्षेत्रफल {4 * s} मी² है।", "Area = side².", "क्षेत्रफल = भुजा²।")
    return pool


def maths(bank, rng):
    pool = _math_pool(rng)
    formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 360, None)
    # arrange in order
    for _ in range(40):
        vals = rng.sample([(1, 2), (3, 4), (2, 5), (3, 8), (5, 6), (7, 10), (4, 9), (5, 8), (2, 3), (1, 4), (3, 5), (7, 8), (4, 5), (1, 3), (5, 12), (7, 12)], 4)
        items = [(f"{a}/{b}", f"{a}/{b}", a / b, f"{a}/{b}") for a, b in vals]
        formats.chronology(bank, rng, items, 1, None, ("ascending order", "आरोही क्रम"))
    # match fractions to percentages, formulas to results
    rows = [("1/8", "1/8", "12.5%", "12.5%"), ("3/8", "3/8", "37.5%", "37.5%"), ("1/6", "1/6", "16.67%", "16.67%"), ("5/6", "5/6", "83.33%", "83.33%"),
            ("1/20", "1/20", "5%", "5%"), ("7/20", "7/20", "35%", "35%"), ("2/5", "2/5", "40%", "40%"), ("3/5", "3/5", "60%", "60%"),
            ("1/3", "1/3", "33.33%", "33.33%"), ("2/3", "2/3", "66.67%", "66.67%")]
    formats.match(bank, rng, rows, ("Fraction", "भिन्न"), ("Percentage", "प्रतिशत"), 8)
    shapes = [("Area of a circle", "वृत्त का क्षेत्रफल", "πr²", "πr²"), ("Circumference of a circle", "वृत्त की परिधि", "2πr", "2πr"),
              ("Area of a triangle", "त्रिभुज का क्षेत्रफल", "½ × base × height", "½ × आधार × ऊँचाई"), ("Area of a rectangle", "आयत का क्षेत्रफल", "length × breadth", "लंबाई × चौड़ाई"),
              ("Volume of a cube", "घन का आयतन", "side³", "भुजा³"), ("Volume of a cuboid", "घनाभ का आयतन", "l × b × h", "l × b × h"),
              ("Curved surface area of a cylinder", "बेलन का वक्र पृष्ठीय क्षेत्रफल", "2πrh", "2πrh"), ("Volume of a sphere", "गोले का आयतन", "(4/3)πr³", "(4/3)πr³"),
              ("Perimeter of a square", "वर्ग का परिमाप", "4 × side", "4 × भुजा"), ("Area of a parallelogram", "समांतर चतुर्भुज का क्षेत्रफल", "base × height", "आधार × ऊँचाई")]
    formats.match(bank, rng, shapes, ("Figure / quantity", "आकृति / राशि"), ("Formula", "सूत्र"), 10)
    formats.statements(bank, rng, shapes, "The {a} is {b}.", "{ah} {bh} होता है।", "Consider the following formulae:", "निम्नलिखित सूत्रों पर विचार कीजिए:", 8)


# ---- general-studies extras -------------------------------------------------
def extras(subject, bank, rng):
    from . import more_geo_eco_sci as g  # noqa: PLC0415
    from . import more_ped_hist_pol as ph  # noqa: PLC0415
    from . import round3_ped_sci_comp as r3_  # noqa: PLC0415
    from . import round4_topup as r4_  # noqa: PLC0415

    if subject == "gs_history":
        chron(bank, rng, ph.BATTLE_YEARS, 14, ("chronological order (earliest first)", "कालानुक्रम (सबसे पहले से)"))
        st(bank, rng, r4(ph.BATTLE_SIDES), "{a}: {b}.", "{ah}: {bh}।", 10)
        st(bank, rng, r4(ph.BOOKS), "'{a}' was written by {b}.", "'{ah}' के लेखक {bh} हैं।", 10)
        mt(bank, rng, r4(ph.BOOKS), ("Book", "पुस्तक"), ("Author", "लेखक"), 6)
        st(bank, rng, r4(ph.PAPERS), "'{a}' was associated with {b}.", "'{ah}' का संबंध {bh} से है।", 8)
        mt(bank, rng, r4(ph.PAPERS), ("Newspaper", "समाचार पत्र"), ("Founder / editor", "संस्थापक / संपादक"), 3)
        st(bank, rng, r4(ph.GOVERNORS), "{a}: {b}.", "{ah}: {bh}।", 8)
        mt(bank, rng, r4(ph.GOVERNORS), ("Governor-General", "गवर्नर-जनरल"), ("Known for", "प्रसिद्धि"), 5)
        st(bank, rng, r4(ph.INC), "{a}: {b}.", "{ah}: {bh}।", 5)
        st(bank, rng, r4(ph.FIRSTS), "{a}: {b}.", "{ah}: {bh}।", 8)
        mt(bank, rng, r4(ph.FIRSTS), ("First", "प्रथम"), ("Person", "व्यक्ति"), 5)
    elif subject == "gs_polity":
        st(bank, rng, r4(ph.BODY_ARTICLES), "The {a} is established under {b}.", "{ah} की स्थापना {bh} के अंतर्गत है।", 10)
        mt(bank, rng, r4(ph.BODY_ARTICLES), ("Body", "निकाय"), ("Article", "अनुच्छेद"), 6)
        st(bank, rng, r4(ph.WRITS), "{a}: {b}.", "{ah}: {bh}।", 4)
        st(bank, rng, r4(r4_.FR_ARTICLES), "{a} deals with the {b}.", "{ah} {bh} से संबंधित है।", 10)
        mt(bank, rng, r4(r4_.FR_ARTICLES), ("Article", "अनुच्छेद"), ("Right", "अधिकार"), 5)
        st(bank, rng, r4(r4_.APPOINTS), "The {a} is appointed by the {b}.", "{ah} की नियुक्ति {bh} द्वारा होती है।", 8)
        mt(bank, rng, r4(r4_.APPOINTS), ("Post", "पद"), ("Appointed by", "नियुक्तकर्ता"), 4)
        pool = [(f"{y[0]} is a Fundamental Duty of citizens.", f"{y[1]} नागरिकों का मूल कर्तव्य है।", f"{n[0]} is a Fundamental Duty of citizens.", f"{n[1]} नागरिकों का मूल कर्तव्य है।",
                 f"{y[0]} is a Fundamental Duty.", f"{y[1]} मूल कर्तव्य है।") for y, n in zip(r4_.DUTIES_YES, r4_.DUTIES_NO)]
        formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 6)
    elif subject == "gs_geography":
        st(bank, rng, r4(g.TRIBUTARIES), "{a} is a tributary of the {b}.", "{ah}, {bh} की सहायक नदी है।", 10)
        mt(bank, rng, r4(g.TRIBUTARIES), ("Tributary", "सहायक नदी"), ("Main river", "मुख्य नदी"), 6)
        st(bank, rng, r4(g.PASSES), "{a} is a mountain pass in {b}.", "{ah}, {bh} में स्थित दर्रा है।", 6)
        mt(bank, rng, r4(g.PASSES), ("Pass", "दर्रा"), ("Region", "क्षेत्र"), 3)
        st(bank, rng, r4(g.LAKES), "{a} is in {b}.", "{ah}, {bh} में है।", 8)
        mt(bank, rng, r4(g.LAKES), ("Lake", "झील"), ("State", "राज्य"), 4)
        st(bank, rng, r4(g.PORTS), "{a} is in {b}.", "{ah}, {bh} में है।", 6)
        mt(bank, rng, r4(g.PORTS), ("Port", "बंदरगाह"), ("State", "राज्य"), 3)
        st(bank, rng, r4(g.WORLD_CAPITALS), "The capital of {a} is {b}.", "{ah} की राजधानी {bh} है।", 12)
        mt(bank, rng, r4(g.WORLD_CAPITALS), ("Country", "देश"), ("Capital", "राजधानी"), 8)
        st(bank, rng, r4(g.CURRENCIES), "The currency of {a} is the {b}.", "{ah} की मुद्रा {bh} है।", 10)
        mt(bank, rng, r4(g.CURRENCIES), ("Country", "देश"), ("Currency", "मुद्रा"), 6)
        st(bank, rng, r4(r4_.HILLS), "{a} is a hill station in {b}.", "{ah}, {bh} में स्थित पर्वतीय स्थल है।", 8)
        mt(bank, rng, r4(r4_.HILLS), ("Hill station", "पर्वतीय स्थल"), ("State", "राज्य"), 4)
        st(bank, rng, r4(r4_.CITY_RIVER), "{a} is situated on the {b}.", "{ah}, {bh} के तट पर स्थित है।", 10)
        mt(bank, rng, r4(r4_.CITY_RIVER), ("City", "नगर"), ("River", "नदी"), 5)
        st(bank, rng, r4(r4_.WORLD_CITY_RIVER), "{a} is situated on the {b}.", "{ah}, {bh} के तट पर स्थित है।", 6)
        pool = [(f"The Tropic of Cancer passes through {y[0]}.", f"कर्क रेखा {y[1]} से होकर गुज़रती है।", f"The Tropic of Cancer passes through {n[0]}.", f"कर्क रेखा {n[1]} से होकर गुज़रती है।",
                 f"The Tropic of Cancer passes through {y[0]}.", f"कर्क रेखा {y[1]} से होकर गुज़रती है।") for y, n in zip(g.CANCER_YES, g.CANCER_NO)]
        formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 8)
        formats.not_in_group(bank, rng, [(y[0], y[1], "a state through which the Tropic of Cancer passes", "कर्क रेखा से होकर गुज़रने वाला राज्य") for y in g.CANCER_YES]
                             + [(n[0], n[1], "a state the Tropic of Cancer does not cross", "कर्क रेखा से अछूता राज्य") for n in g.CANCER_NO],
                             "Which of the following is NOT {b}?", "निम्नलिखित में से कौन-सा {bh} नहीं है?", 4)
    elif subject == "gs_economy":
        st(bank, rng, r4(g.SCHEMES), "{a}: {b}.", "{ah}: {bh}।", 12)
        mt(bank, rng, r4(g.SCHEMES), ("Scheme", "योजना"), ("Feature", "विशेषता"), 6)
        chron(bank, rng, g.SCHEME_YEARS, 8, ("order of launch (earliest first)", "आरंभ के क्रम (सबसे पहले से)"))
        st(bank, rng, r4(g.ECO_TERMS), "{a}: {b}.", "{ah}: {bh}।", 10)
        mt(bank, rng, r4(g.ECO_TERMS), ("Term", "पद"), ("Meaning", "अर्थ"), 6)
        st(bank, rng, r4(g.ECO_BODIES), "The {a} was established in {b}.", "{ah} की स्थापना {bh} में हुई।", 5)
        chron(bank, rng, g.ECO_BODIES, 3, ("order of establishment (earliest first)", "स्थापना के क्रम (सबसे पहले से)"))
        st(bank, rng, r4(r4_.TERMS4), "{a}: {b}.", "{ah}: {bh}।", 10)
        mt(bank, rng, r4(r4_.TERMS4), ("Term", "पद"), ("Meaning", "अर्थ"), 6)
        pool = [(f"{d[0]} is a direct tax.", f"{d[1]} एक प्रत्यक्ष कर है।", f"{d[0]} is an indirect tax.", f"{d[1]} एक अप्रत्यक्ष कर है।") for d in r4_.DIRECT] + \
               [(f"{i[0]} is an indirect tax.", f"{i[1]} एक अप्रत्यक्ष कर है।", f"{i[0]} is a direct tax.", f"{i[1]} एक प्रत्यक्ष कर है।") for i in r4_.INDIRECT]
        formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", 8)
    elif subject == "science":
        st(bank, rng, r4(g.SCI_NAMES), "The scientific name of {a} is {b}.", "{ah} का वैज्ञानिक नाम {bh} है।", 8)
        mt(bank, rng, r4(g.SCI_NAMES), ("Organism", "जीव"), ("Scientific name", "वैज्ञानिक नाम"), 4)
        st(bank, rng, r4(g.SCI_LAWS), "{a} was given by {b}.", "{ah} {bh} ने दिया।", 10)
        mt(bank, rng, r4(g.SCI_LAWS), ("Law / discovery", "नियम / खोज"), ("Scientist", "वैज्ञानिक"), 6)
        st(bank, rng, r4(g.COMMON_CHEM), "{a} is chemically {b}.", "{ah} रासायनिक रूप से {bh} है।", 10)
        mt(bank, rng, r4(g.COMMON_CHEM), ("Common name", "सामान्य नाम"), ("Chemical name", "रासायनिक नाम"), 6)
        st(bank, rng, r4(g.BODY_FACTS), "{a}: {b}.", "{ah}: {bh}।", 8)
        st(bank, rng, r4(r3_.ORGAN_DISEASE), "{a} affects the {b}.", "{ah} {bh} को प्रभावित करता है।", 8)
        mt(bank, rng, r4(r3_.ORGAN_DISEASE), ("Disease", "रोग"), ("Organ", "अंग"), 5)
        st(bank, rng, r4(r3_.PHENOMENA), "{a} is due to {b}.", "{ah} का कारण {bh} है।", 8)
        mt(bank, rng, r4(r3_.PHENOMENA), ("Phenomenon", "घटना"), ("Cause", "कारण"), 4)
        st(bank, rng, r4(r3_.SYMBOLS), "The chemical symbol of {a} is {b}.", "{ah} का रासायनिक प्रतीक {bh} है।", 8)
        mt(bank, rng, r4(r3_.SYMBOLS), ("Element", "तत्व"), ("Symbol", "प्रतीक"), 5)
        st(bank, rng, r4(r3_.GASES + r3_.METALS), "{a}: {b}.", "{ah}: {bh}।", 8)
        mt(bank, rng, r4(r3_.GASES + r3_.METALS), ("Description", "विवरण"), ("Answer", "उत्तर"), 6)
        st(bank, rng, r4(r3_.SCIENTISTS), "{a}: {b}.", "{ah}: {bh}।", 8)
        mt(bank, rng, r4(r3_.SCIENTISTS), ("Scientist", "वैज्ञानिक"), ("Known for", "प्रसिद्धि"), 5)
        st(bank, rng, r4(r3_.CELL + r3_.ENZYMES + r3_.BLOOD + r3_.PLANT_HORMONES), "{a}: {b}.", "{ah}: {bh}।", 12)
        mt(bank, rng, r4(r3_.CELL + r3_.ENZYMES + r3_.BLOOD + r3_.PLANT_HORMONES), ("Item", "विषय"), ("Function", "कार्य"), 8)
        st(bank, rng, r4(r4_.PLANETS + r4_.NUTRIENTS), "{a}: {b}.", "{ah}: {bh}।", 8)
        st(bank, rng, r4(r4_.NEWTON), "{a} illustrates {b}.", "{ah} का कारण {bh} है।", 5)
        st(bank, rng, r4(r4_.LEVERS), "{a} is a {b}.", "{ah} एक {bh} है।", 5)
        st(bank, rng, r4(g.SPACE), "{a}: {b}.", "{ah}: {bh}।", 4)
    elif subject == "environment":
        st(bank, rng, r4(g.BIOSPHERE), "The {a} is in {b}.", "{ah}, {bh} में है।", 8)
        mt(bank, rng, r4(g.BIOSPHERE), ("Biosphere reserve", "जैवमंडल आरक्षित क्षेत्र"), ("State", "राज्य"), 4)
        st(bank, rng, r4(g.RAMSAR), "{a} is a Ramsar site in {b}.", "{ah}, {bh} में स्थित रामसर स्थल है।", 8)
        mt(bank, rng, r4(g.RAMSAR), ("Ramsar site", "रामसर स्थल"), ("State", "राज्य"), 4)
        st(bank, rng, r4(g.POLLUTANTS), "{a} is caused by {b}.", "{ah} का कारण {bh} है।", 8)
        mt(bank, rng, r4(g.POLLUTANTS), ("Problem", "समस्या"), ("Cause", "कारण"), 4)
        st(bank, rng, r4(r4_.ENV_TERMS3), "{a}: {b}.", "{ah}: {bh}।", 6)
        mt(bank, rng, r4(r4_.ENV_TERMS3), ("Term", "पद"), ("Meaning", "अर्थ"), 4)


# ---- sentence-completion questions turned into true/false statements --------
_IMPERATIVE = re.compile(r"^(find|calculate|determine|compute|choose|select|match|arrange|identify|which|what|how|name|state|fill|simplify|evaluate|solve|convert|"
                         r"if|in the|consider|complete|pick|give|write|the following)\b", re.I)
_IMPERATIVE_HI = re.compile(r"(कीजिए|चुनिए|बताइए|ज्ञात|कौन|क्या|कितन|कैसे|सुमेलित|भरिए)")


def completions(bank, rng, count, area=None):
    """'Consider the following statements' from the bank's own sentence-completion
    questions ('A shear key is used to:' + answer): the right answer makes the
    statement true, a wrong option makes it false."""
    pool = []
    for q in bank.items:
        en, hi = q["q"]["en"].strip(), q["q"]["hi"].strip()
        if not (en.endswith(":") and hi.endswith(":")) or "\n" in en or "\n" in hi or len(en) > 200 or "___" in en:
            continue
        if _IMPERATIVE.match(en) or _IMPERATIVE_HI.search(hi):
            continue
        ans = q["options"][q["answer"]]
        wrong = [o for i, o in enumerate(q["options"]) if i != q["answer"]]
        if any("\n" in o["en"] or len(o["en"]) > 90 for o in q["options"]):
            continue
        w = rng.choice(wrong)
        cut = lambda t: t.rstrip(" .।")  # noqa: E731
        stem_en, stem_hi = en[:-1].rstrip(), hi[:-1].rstrip()
        pool.append((f"{stem_en} {cut(ans['en'])}.", f"{stem_hi} {cut(ans['hi'])}।", f"{stem_en} {cut(w['en'])}.", f"{stem_hi} {cut(w['hi'])}।",
                     f"{stem_en} {cut(ans['en'])}.", f"{stem_hi} {cut(ans['hi'])}।"))
    made = formats.mixed(bank, rng, pool, "Consider the following statements:", "निम्नलिखित कथनों पर विचार कीजिए:", count, area)
    return made, len(pool)


DISPATCH = {"pedagogy": pedagogy, "computer": computer, "defence": defence, "hindi": hindi, "english": english,
            "reasoning": reasoning, "maths": maths}


COMPLETIONS = {"civil_theory": 130, "civil_works": 130, "elec_core": 130, "elec_systems": 130, "mech_core": 130, "mech_thermal": 130,
               "english": 120, "environment": 40}


def add(subject, bank, rng):
    if subject in COMPLETIONS:
        made, have = completions(bank, rng, COMPLETIONS[subject])
        print(f"   {subject}: {made} statement questions from {have} completion stems")
    fn = DISPATCH.get(subject)
    if fn:
        fn(bank, rng)
    extras(subject, bank, rng)
