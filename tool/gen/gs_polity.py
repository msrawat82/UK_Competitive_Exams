"""Indian polity from fact tables."""
from . import more_ped_hist_pol
from . import round3_hist_pol_env
from . import round4_topup
from .common import Bank, new_rng

ARTICLES = [
    ("14", "Equality before law", "विधि के समक्ष समता"), ("17", "Abolition of untouchability", "अस्पृश्यता का अंत"),
    ("18", "Abolition of titles", "उपाधियों का अंत"), ("19", "Six freedoms (speech, assembly etc.)", "छह स्वतंत्रताएँ (वाक्, सभा आदि)"),
    ("21", "Protection of life and personal liberty", "प्राण एवं दैहिक स्वतंत्रता का संरक्षण"), ("21A", "Right to education (6–14 years)", "शिक्षा का अधिकार (6–14 वर्ष)"),
    ("24", "No child labour in factories below 14", "14 से कम आयु के बच्चों से कारखानों में काम निषेध"), ("32", "Right to constitutional remedies", "संवैधानिक उपचारों का अधिकार"),
    ("40", "Organisation of village panchayats", "ग्राम पंचायतों का गठन"), ("44", "Uniform Civil Code", "समान नागरिक संहिता"),
    ("48A", "Protection of environment and forests", "पर्यावरण एवं वनों का संरक्षण"), ("50", "Separation of judiciary from executive", "न्यायपालिका का कार्यपालिका से पृथक्करण"),
    ("51A", "Fundamental Duties", "मौलिक कर्तव्य"), ("52", "The President of India", "भारत का राष्ट्रपति"),
    ("61", "Impeachment of the President", "राष्ट्रपति पर महाभियोग"), ("63", "The Vice-President", "उपराष्ट्रपति"),
    ("72", "Pardoning power of the President", "राष्ट्रपति की क्षमादान शक्ति"), ("75", "Appointment of the Prime Minister and ministers", "प्रधानमंत्री एवं मंत्रियों की नियुक्ति"),
    ("76", "Attorney General of India", "भारत का महान्यायवादी"), ("108", "Joint sitting of both Houses", "दोनों सदनों की संयुक्त बैठक"),
    ("110", "Definition of a Money Bill", "धन विधेयक की परिभाषा"), ("112", "Annual Financial Statement (Budget)", "वार्षिक वित्तीय विवरण (बजट)"),
    ("123", "Ordinance-making power of the President", "राष्ट्रपति की अध्यादेश शक्ति"), ("124", "Establishment of the Supreme Court", "सर्वोच्च न्यायालय की स्थापना"),
    ("148", "Comptroller and Auditor General", "नियंत्रक एवं महालेखा परीक्षक"), ("155", "Appointment of the Governor", "राज्यपाल की नियुक्ति"),
    ("164", "Appointment of the Chief Minister", "मुख्यमंत्री की नियुक्ति"), ("214", "High Courts for states", "राज्यों के उच्च न्यायालय"),
    ("226", "Writ powers of High Courts", "उच्च न्यायालयों की रिट शक्ति"), ("243", "Panchayats (Part IX)", "पंचायतें (भाग IX)"),
    ("279A", "GST Council", "जीएसटी परिषद"), ("280", "Finance Commission", "वित्त आयोग"),
    ("300A", "Right to property (legal right)", "संपत्ति का अधिकार (कानूनी अधिकार)"), ("315", "Public Service Commissions", "लोक सेवा आयोग"),
    ("324", "Election Commission", "निर्वाचन आयोग"), ("338", "National Commission for Scheduled Castes", "राष्ट्रीय अनुसूचित जाति आयोग"),
    ("343", "Hindi in Devanagari as official language of the Union", "देवनागरी में हिंदी संघ की राजभाषा"), ("352", "National Emergency", "राष्ट्रीय आपातकाल"),
    ("356", "President's Rule in a state", "राज्य में राष्ट्रपति शासन"), ("360", "Financial Emergency", "वित्तीय आपातकाल"),
    ("368", "Power of Parliament to amend the Constitution", "संविधान संशोधन की संसद की शक्ति"),
]

AMENDMENTS = [
    ("1st (1951)", "पहला (1951)", "Added the Ninth Schedule", "नौवीं अनुसूची जोड़ी"),
    ("7th (1956)", "7वाँ (1956)", "Reorganised states on linguistic lines", "भाषायी आधार पर राज्यों का पुनर्गठन"),
    ("42nd (1976)", "42वाँ (1976)", "Added Socialist, Secular and Fundamental Duties", "समाजवादी, पंथनिरपेक्ष एवं मौलिक कर्तव्य जोड़े"),
    ("44th (1978)", "44वाँ (1978)", "Removed the right to property from Fundamental Rights", "संपत्ति का अधिकार मौलिक अधिकारों से हटाया"),
    ("52nd (1985)", "52वाँ (1985)", "Anti-defection law (Tenth Schedule)", "दल-बदल विरोधी कानून (दसवीं अनुसूची)"),
    ("61st (1989)", "61वाँ (1989)", "Lowered voting age from 21 to 18", "मतदान आयु 21 से 18"),
    ("73rd (1992)", "73वाँ (1992)", "Constitutional status to Panchayati Raj", "पंचायती राज को संवैधानिक दर्जा"),
    ("74th (1992)", "74वाँ (1992)", "Constitutional status to municipalities", "नगरपालिकाओं को संवैधानिक दर्जा"),
    ("86th (2002)", "86वाँ (2002)", "Right to Education (Article 21A)", "शिक्षा का अधिकार (अनुच्छेद 21क)"),
    ("91st (2003)", "91वाँ (2003)", "Limited the Council of Ministers to 15% of the House", "मंत्रिपरिषद सदन के 15% तक सीमित"),
    ("101st (2016)", "101वाँ (2016)", "Introduced GST", "जीएसटी लागू"),
    ("103rd (2019)", "103वाँ (2019)", "10% reservation for EWS", "ईडब्ल्यूएस हेतु 10% आरक्षण"),
    ("106th (2023)", "106वाँ (2023)", "One-third seats for women in Lok Sabha and Assemblies", "लोकसभा एवं विधानसभाओं में महिलाओं हेतु एक-तिहाई सीटें"),
]

SCHEDULES = [
    ("First", "पहली", "States and Union Territories", "राज्य एवं केंद्रशासित प्रदेश"), ("Third", "तीसरी", "Oaths and affirmations", "शपथ एवं प्रतिज्ञान"),
    ("Fourth", "चौथी", "Seats in the Rajya Sabha", "राज्यसभा की सीटें"), ("Sixth", "छठी", "Tribal areas of the North-East", "पूर्वोत्तर के जनजातीय क्षेत्र"),
    ("Seventh", "सातवीं", "Union, State and Concurrent Lists", "संघ, राज्य एवं समवर्ती सूची"), ("Eighth", "आठवीं", "22 official languages", "22 भाषाएँ"),
    ("Tenth", "दसवीं", "Anti-defection", "दल-बदल विरोधी"), ("Eleventh", "ग्यारहवीं", "Powers of Panchayats (29 subjects)", "पंचायतों के 29 विषय"),
    ("Twelfth", "बारहवीं", "Powers of Municipalities (18 subjects)", "नगरपालिकाओं के 18 विषय"),
]

SOURCES = [
    ("Directive Principles", "नीति निदेशक तत्व", "Ireland", "आयरलैंड"), ("Fundamental Rights", "मौलिक अधिकार", "USA", "अमेरिका"),
    ("Parliamentary system", "संसदीय प्रणाली", "United Kingdom", "ब्रिटेन"), ("Fundamental Duties", "मौलिक कर्तव्य", "USSR", "सोवियत संघ"),
    ("Concurrent List", "समवर्ती सूची", "Australia", "ऑस्ट्रेलिया"), ("Amendment procedure", "संशोधन प्रक्रिया", "South Africa", "दक्षिण अफ़्रीका"),
    ("Residuary powers with the Union", "संघ के पास अवशिष्ट शक्तियाँ", "Canada", "कनाडा"), ("Suspension of rights during emergency", "आपातकाल में अधिकारों का निलंबन", "Germany (Weimar)", "जर्मनी (वाइमर)"),
    ("Liberty, equality, fraternity", "स्वतंत्रता, समानता, बंधुत्व", "France", "फ़्रांस"), ("Procedure established by law", "विधि द्वारा स्थापित प्रक्रिया", "Japan", "जापान"),
]

FACTS = [
    ("Minimum age to become President", "राष्ट्रपति बनने की न्यूनतम आयु", "35 years", "35 वर्ष"),
    ("Minimum age to be a Lok Sabha member", "लोकसभा सदस्य बनने की न्यूनतम आयु", "25 years", "25 वर्ष"),
    ("Minimum age to be a Rajya Sabha member", "राज्यसभा सदस्य बनने की न्यूनतम आयु", "30 years", "30 वर्ष"),
    ("Retirement age of Supreme Court judges", "सर्वोच्च न्यायालय के न्यायाधीशों की सेवानिवृत्ति आयु", "65 years", "65 वर्ष"),
    ("Retirement age of High Court judges", "उच्च न्यायालय के न्यायाधीशों की सेवानिवृत्ति आयु", "62 years", "62 वर्ष"),
    ("Term of a Rajya Sabha member", "राज्यसभा सदस्य का कार्यकाल", "6 years", "6 वर्ष"),
]

BODIES = [
    ("Chairman of the Drafting Committee", "प्रारूप समिति के अध्यक्ष", "B.R. Ambedkar", "भीमराव आंबेडकर"),
    ("President of the Constituent Assembly", "संविधान सभा के अध्यक्ष", "Rajendra Prasad", "राजेंद्र प्रसाद"),
    ("Moved the Objectives Resolution", "उद्देश्य प्रस्ताव प्रस्तुत किया", "Jawaharlal Nehru", "जवाहरलाल नेहरू"),
    ("Committee that recommended Fundamental Duties", "मौलिक कर्तव्यों की संस्तुति करने वाली समिति", "Swaran Singh Committee", "स्वर्ण सिंह समिति"),
    ("Committee that recommended three-tier Panchayati Raj (1957)", "त्रिस्तरीय पंचायती राज की संस्तुति (1957)", "Balwant Rai Mehta Committee", "बलवंत राय मेहता समिति"),
    ("Chairs the Rajya Sabha", "राज्यसभा की अध्यक्षता", "Vice-President", "उपराष्ट्रपति"),
    ("Presides over a joint sitting of Parliament", "संसद की संयुक्त बैठक की अध्यक्षता", "Speaker of the Lok Sabha", "लोकसभा अध्यक्ष"),
    ("Chairs the GST Council", "जीएसटी परिषद की अध्यक्षता", "Union Finance Minister", "केंद्रीय वित्त मंत्री"),
]


def build():
    rng = new_rng("gs_polity")
    bank = Bank("gs_polity", "gpol")
    rows = [(f"Article {a}", f"अनुच्छेद {a}", en, hi) for a, en, hi in ARTICLES]
    bank.area = "p_articles"
    bank.pairs(rng, rows, "{a} of the Constitution deals with:", "संविधान का {ah} किससे संबंधित है?")
    bank.area = "p_articles"
    bank.reverse_pairs(rng, rows, "Which Article deals with: {b}?", "किस अनुच्छेद में है: {bh}?")
    bank.area = "p_amend"
    bank.pairs(rng, AMENDMENTS, "What did the {a} Amendment do?", "{ah} संशोधन ने क्या किया?")
    bank.area = "p_amend"
    bank.reverse_pairs(rng, AMENDMENTS, "Which Amendment: {b}?", "कौन-सा संशोधन: {bh}?")
    bank.area = "p_sched"
    bank.pairs(rng, SCHEDULES, "The {a} Schedule of the Constitution deals with:", "संविधान की {ah} अनुसूची किससे संबंधित है?")
    bank.area = "p_sched"
    bank.reverse_pairs(rng, SCHEDULES, "Which Schedule deals with: {b}?", "कौन-सी अनुसूची: {bh}?")
    bank.area = "p_sources"
    bank.pairs(rng, SOURCES, "The idea of '{a}' was borrowed from:", "'{ah}' की अवधारणा कहाँ से ली गई?")
    bank.area = "p_facts"
    bank.pairs(rng, FACTS, "{a}:", "{ah}:")
    bank.area = "p_bodies"
    bank.pairs(rng, BODIES, "Who/what: {a}?", "कौन: {ah}?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("polity_articles", "Fact file: important Articles", "तथ्य संग्रह: महत्वपूर्ण अनुच्छेद", [
        ("Articles of the Constitution", "संविधान के अनुच्छेद", [H("Article", "अनुच्छेद"), H("Subject", "विषय")], rows),
    ])
    bank.topic("polity_amend", "Fact file: amendments, schedules & sources", "तथ्य संग्रह: संशोधन, अनुसूचियाँ एवं स्रोत", [
        ("Key amendments", "प्रमुख संशोधन", [H("Amendment", "संशोधन"), H("Change", "परिवर्तन")], AMENDMENTS),
        ("Schedules", "अनुसूचियाँ", [H("Schedule", "अनुसूची"), H("Subject", "विषय")], SCHEDULES),
        ("Borrowed features", "लिए गए प्रावधान", [H("Feature", "प्रावधान"), H("Source", "स्रोत")], SOURCES),
        ("Numbers to remember", "याद रखने योग्य संख्याएँ", [H("Item", "विषय"), H("Value", "मान")], FACTS),
        ("People and bodies", "व्यक्ति एवं निकाय", [H("Role", "भूमिका"), H("Who", "कौन")], BODIES),
    ])
    more_ped_hist_pol.polity(bank, rng)
    round3_hist_pol_env.polity(bank, rng)
    round4_topup.polity(bank, rng)
    return bank
