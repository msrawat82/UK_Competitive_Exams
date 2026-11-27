"""Official recruitment bodies and links (notifications, old papers, answer
keys, syllabus). URLs were copied from each body's own website (checked
November 2026). The app links to them; it never copies the papers."""

CHECKED = ("November 2026", "नवंबर 2026")

L = {
    "notices": ("Recruitment notifications", "भर्ती विज्ञप्तियाँ"),
    "papers": ("Old question papers", "पुराने प्रश्न पत्र"),
    "keys": ("Answer keys & objections", "उत्तर कुंजी एवं आपत्ति"),
    "syllabus": ("Syllabus", "पाठ्यक्रम"),
    "results": ("Results", "परिणाम"),
    "calendar": ("Exam calendar", "परीक्षा कैलेंडर"),
    "admit": ("Admit cards", "प्रवेश पत्र"),
    "apply": ("Apply online", "ऑनलाइन आवेदन"),
    "home": ("Official website", "आधिकारिक वेबसाइट"),
    "rrbs": ("All RRB websites", "सभी आरआरबी वेबसाइटें"),
    "utet": ("UTET notices", "यूटीईटी सूचनाएँ"),
    "archive": ("Archived notices", "पुरानी सूचनाएँ"),
}

BODIES = [
    ("uksssc", "UKSSSC – Uttarakhand Subordinate Service Selection Commission", "यूकेएसएसएससी – उत्तराखंड अधीनस्थ सेवा चयन आयोग",
     ["uksssc_graduate", "uksssc_forest_guard", "uksssc_lt_teacher", "uksssc_inter_group_c", "uk_police_constable", "uk_police_si"],
     [("notices", "https://sssc.uk.gov.in/recruitment-notification/"),
      ("papers", "https://sssc.uk.gov.in/document-category/old-question-papers/"),
      ("keys", "https://sssc.uk.gov.in/document-category/answer-keys-online-objection-link/"),
      ("syllabus", "https://sssc.uk.gov.in/document-category/syllabus/"),
      ("results", "https://sssc.uk.gov.in/document-category/result-answer-keys/"),
      ("calendar", "https://sssc.uk.gov.in/exam-calender/"),
      ("admit", "https://sssc.uk.gov.in/admit-card/")]),
    ("ukpsc", "UKPSC – Uttarakhand Public Service Commission, Haridwar", "यूकेपीएससी – उत्तराखंड लोक सेवा आयोग, हरिद्वार",
     ["ukpsc_upper_pcs", "ukpsc_lower_pcs", "ukpsc_ae", "ukpsc_je", "ukpsc_fro", "ukpsc_asst_professor"],
     [("notices", "https://psc.uk.gov.in/candidate-corner/recruitment"),
      ("papers", "https://psc.uk.gov.in/candidate-corner/oldquestionpaper"),
      ("keys", "https://psc.uk.gov.in/candidate-corner/answerkey"),
      ("syllabus", "https://psc.uk.gov.in/candidate-corner/syllabus"),
      ("results", "https://psc.uk.gov.in/candidate-corner/results"),
      ("admit", "https://psc.uk.gov.in/candidate-corner/admitcards")]),
    ("ubse", "UBSE – Uttarakhand Board of School Education (UTET)", "उत्तराखंड विद्यालयी शिक्षा परिषद (यूटीईटी)",
     ["utet"],
     [("utet", "https://ubse.uk.gov.in/document-category/utet/"),
      ("notices", "https://ubse.uk.gov.in/document-category/notification-and-notices-en/"),
      ("home", "https://ubse.uk.gov.in/")]),
    ("ssc", "SSC – Staff Selection Commission", "एसएससी – कर्मचारी चयन आयोग",
     ["ssc_cpo", "ssc_gd", "ssc_cgl", "ssc_chsl"],
     [("home", "https://ssc.gov.in/")]),
    ("upsc", "UPSC – Union Public Service Commission", "यूपीएससी – संघ लोक सेवा आयोग",
     ["upsc_capf_ac"],
     [("home", "https://upsc.gov.in/"),
      ("papers", "https://upsc.gov.in/examinations/previous-question-papers")]),
    ("rrb", "RRB – Railway Recruitment Boards", "आरआरबी – रेलवे भर्ती बोर्ड",
     ["rrb_ntpc", "rrb_group_d"],
     [("rrbs", "https://rrb.indianrailways.gov.in/"),
      ("apply", "https://www.rrbapply.gov.in/")]),
    ("army", "Indian Army – Join Indian Army (Agniveer)", "भारतीय सेना – अग्निवीर भर्ती",
     ["agniveer_gd"],
     [("home", "https://joinindianarmy.nic.in/")]),
    ("crpf", "CRPF – Central Reserve Police Force", "सीआरपीएफ – केंद्रीय रिज़र्व पुलिस बल",
     ["crpf_constable"],
     [("notices", "https://rect.crpf.gov.in/"),
      ("archive", "https://rect.crpf.gov.in/Archived")]),
    ("bsf", "BSF – Border Security Force", "बीएसएफ – सीमा सुरक्षा बल",
     ["bsf_constable"],
     [("notices", "https://rectt.bsf.gov.in/")]),
    ("itbp", "ITBP – Indo-Tibetan Border Police", "आईटीबीपी – भारत-तिब्बत सीमा पुलिस",
     ["itbp_constable"],
     [("notices", "https://recruitment.itbpolice.nic.in/")]),
    ("ssb", "SSB – Sashastra Seema Bal", "एसएसबी – सशस्त्र सीमा बल",
     ["ssb_constable"],
     [("notices", "https://ssbrectt.gov.in/")]),
    ("news", "Employment News (Government of India weekly)", "रोज़गार समाचार (भारत सरकार साप्ताहिक)",
     [],
     [("notices", "https://employmentnews.gov.in/")]),
]


def as_json():
    return {
        "checked": {"en": CHECKED[0], "hi": CHECKED[1]},
        "bodies": [
            {"id": i, "name": {"en": en, "hi": hi}, "exams": exams,
             "links": [{"label": {"en": L[k][0], "hi": L[k][1]}, "kind": k, "url": u} for k, u in links]}
            for i, en, hi, exams, links in BODIES
        ],
    }
