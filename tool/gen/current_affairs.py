"""Curated Uttarakhand current-affairs capsule (questions + the capsule page).

Sources: uk.gov.in (Governor, Chief Minister) and monthly Uttarakhand
current-affairs digests for 2026; the 2025 items are well-documented
landmark events. Update AS_OF and the items before each release.
"""

AS_OF = ("10 November 2026", "10 नवंबर 2026")

# (heading en, heading hi, [(date en, date hi, text en, text hi)])
SECTIONS = [
    ("Who's who", "कौन क्या है", [
        ("Oct 2026", "अक्टू. 2026", "Governor: Dr. Dhal Singh Bisen – took charge on 19 October 2026.",
         "राज्यपाल: डॉ. ढाल सिंह बिसेन – 19 अक्टूबर 2026 को कार्यभार ग्रहण किया।"),
        ("Since 2021", "2021 से", "Chief Minister: Pushkar Singh Dhami (current term from 23 March 2022).",
         "मुख्यमंत्री: पुष्कर सिंह धामी (वर्तमान कार्यकाल 23 मार्च 2022 से)।"),
    ]),
    ("Landmark events", "प्रमुख घटनाएँ", [
        ("27 Jan 2025", "27 जन. 2025", "Uniform Civil Code came into force – Uttarakhand is the first state of independent India to implement a UCC.",
         "समान नागरिक संहिता लागू हुई – उत्तराखंड यह लागू करने वाला स्वतंत्र भारत का पहला राज्य बना।"),
        ("Jan–Feb 2025", "जन.–फ़र. 2025", "Uttarakhand hosted the 38th National Games; mascot 'Mauli', based on the Himalayan monal.",
         "उत्तराखंड ने 38वें राष्ट्रीय खेलों की मेज़बानी की; शुभंकर 'मौली' (हिमालयी मोनाल पर आधारित)।"),
        ("Feb 2025", "फ़र. 2025", "Stricter land law passed: outsiders barred from buying farm and horticulture land in 11 of the 13 districts (not Haridwar and Udham Singh Nagar).",
         "सख़्त भू-क़ानून पारित: 13 में से 11 ज़िलों में बाहरी लोगों द्वारा कृषि एवं बागवानी भूमि ख़रीद पर रोक (हरिद्वार एवं ऊधमसिंह नगर को छोड़कर)।"),
        ("Mar 2025", "मार्च 2025", "Union Cabinet approved ropeways from Sonprayag to Kedarnath (12.9 km) and Govindghat to Hemkund Sahib (12.4 km).",
         "केंद्रीय मंत्रिमंडल ने सोनप्रयाग–केदारनाथ (12.9 किमी) एवं गोविंदघाट–हेमकुंड साहिब (12.4 किमी) रोपवे को मंज़ूरी दी।"),
        ("5 Aug 2025", "5 अग. 2025", "Flash flood in the Kheer Ganga stream devastated Dharali village, Uttarkashi district.",
         "खीर गंगा में आई बाढ़ ने उत्तरकाशी ज़िले के धराली गाँव को तबाह किया।"),
        ("9 Nov 2025", "9 नव. 2025", "Uttarakhand completed 25 years of statehood (silver jubilee).",
         "उत्तराखंड ने राज्य गठन के 25 वर्ष पूरे किए (रजत जयंती)।"),
    ]),
    ("Economy & schemes", "अर्थव्यवस्था एवं योजनाएँ", [
        ("Mar 2026", "मार्च 2026", "Economic Survey 2025-26: GSDP ₹3,81,880 crore; per-capita income ₹2,73,921; manufacturing is the largest sector (26.2%).",
         "आर्थिक सर्वेक्षण 2025-26: राज्य सकल घरेलू उत्पाद ₹3,81,880 करोड़; प्रति व्यक्ति आय ₹2,73,921; विनिर्माण सबसे बड़ा क्षेत्र (26.2%)।"),
        ("8 Sep 2026", "8 सित. 2026", "Mukhyamantri Yuva Bhavishya Nirman Yojana: free online coaching for competitive exams; 11,000 students in the first phase.",
         "मुख्यमंत्री युवा भविष्य निर्माण योजना: प्रतियोगी परीक्षाओं हेतु निःशुल्क ऑनलाइन कोचिंग; पहले चरण में 11,000 छात्र।"),
        ("1 Jul 2026", "1 जुल. 2026", "Minority Education Authority replaced the Madrasa Board system.",
         "अल्पसंख्यक शिक्षा प्राधिकरण ने मदरसा बोर्ड व्यवस्था का स्थान लिया।"),
        ("Jan 2026", "जन. 2026", "PMGSY-IV phase 1: 184 rural roads (about 1,228 km, about ₹1,700 crore) approved.",
         "पीएमजीएसवाई-IV प्रथम चरण: 184 ग्रामीण सड़कें (लगभग 1,228 किमी, लगभग ₹1,700 करोड़) स्वीकृत।"),
        ("Aug 2026", "अग. 2026", "Social-security pensions of ₹147.05 crore paid to 9,91,914 beneficiaries in one click.",
         "₹147.05 करोड़ की सामाजिक सुरक्षा पेंशन एक क्लिक में 9,91,914 लाभार्थियों को दी गई।"),
        ("Jul 2026", "जुल. 2026", "Recruitment ordered for 3,211 vacant Anganwadi posts (438 workers, 2,773 helpers).",
         "आंगनबाड़ी के 3,211 रिक्त पदों (438 कार्यकर्ता, 2,773 सहायिका) पर भर्ती के निर्देश।"),
    ]),
    ("Events, pilgrimage & governance", "घटनाएँ, तीर्थाटन एवं शासन", [
        ("19 Apr 2026", "19 अप्रैल 2026", "Char Dham Yatra began with the opening of Gangotri and Yamunotri; online registration had opened on 6 March.",
         "गंगोत्री एवं यमुनोत्री के कपाट खुलने के साथ चारधाम यात्रा आरंभ; ऑनलाइन पंजीकरण 6 मार्च से खुला था।"),
        ("Apr–May 2026", "अप्रैल–मई 2026", "Census 2027 house-listing: self-enumeration 9–24 April, field work 25 April–24 May 2026.",
         "जनगणना 2027 मकान सूचीकरण: स्व-गणना 9–24 अप्रैल, क्षेत्र कार्य 25 अप्रैल–24 मई 2026।"),
        ("Mar 2026", "मार्च 2026", "Himalayan O2 Tehri Lake Festival held at Koti Colony; a Koti Colony–New Tehri ropeway announced.",
         "कोटी कॉलोनी में हिमालयन O2 टिहरी झील महोत्सव; कोटी कॉलोनी–नई टिहरी रोपवे की घोषणा।"),
        ("Aug 2026", "अग. 2026", "Nainital's Mall Road became a no-horn zone from 1 August.",
         "नैनीताल की माल रोड 1 अगस्त से 'नो-हॉर्न' क्षेत्र बनी।"),
        ("Oct 2026", "अक्टू. 2026", "Final electoral roll after the Special Intensive Revision: 71,58,949 electors.",
         "विशेष गहन पुनरीक्षण के बाद अंतिम मतदाता सूची: 71,58,949 मतदाता।"),
        ("Oct 2026", "अक्टू. 2026", "Haridwar got 37 electric buses under the PM e-Bus Sewa scheme ahead of the Kumbh.",
         "कुंभ से पहले पीएम ई-बस सेवा योजना में हरिद्वार को 37 इलेक्ट्रिक बसें मिलीं।"),
        ("Oct 2026", "अक्टू. 2026", "High Court asked for a carrying-capacity based development plan for Mussoorie within nine months.",
         "उच्च न्यायालय ने नौ माह में मसूरी के लिए धारण क्षमता आधारित विकास योजना माँगी।"),
        ("Sep 2026", "सित. 2026", "₹49-crore project to treat the Sirobagad landslide zone on the Rishikesh–Badrinath highway.",
         "ऋषिकेश–बद्रीनाथ राजमार्ग पर सिरोबगड़ भूस्खलन क्षेत्र के उपचार हेतु ₹49 करोड़ की परियोजना।"),
    ]),
]

# (question en, question hi, answer (en, hi), wrong [(en, hi)], explanation en, hi)
QUESTIONS = [
    ("Who took charge as Governor of Uttarakhand in October 2026?", "अक्टूबर 2026 में उत्तराखंड के राज्यपाल के रूप में किसने कार्यभार ग्रहण किया?",
     ("Dhal Singh Bisen", "ढाल सिंह बिसेन"), [("Gurmit Singh", "गुरमीत सिंह"), ("Baby Rani Maurya", "बेबी रानी मौर्य"), ("Krishan Kant Paul", "कृष्ण कांत पॉल")],
     "Dr. Dhal Singh Bisen took charge on 19 October 2026, succeeding Lt Gen (Retd) Gurmit Singh.",
     "डॉ. ढाल सिंह बिसेन ने 19 अक्टूबर 2026 को लेफ्टिनेंट जनरल (से.नि.) गुरमीत सिंह के बाद कार्यभार ग्रहण किया।"),
    ("On which date did the Uniform Civil Code come into force in Uttarakhand?", "उत्तराखंड में समान नागरिक संहिता किस तिथि को लागू हुई?",
     ("27 January 2025", "27 जनवरी 2025"), [("26 January 2025", "26 जनवरी 2025"), ("9 November 2024", "9 नवंबर 2024"), ("1 July 2025", "1 जुलाई 2025")],
     "The UCC came into force on 27 January 2025.", "समान नागरिक संहिता 27 जनवरी 2025 को लागू हुई।"),
    ("Uttarakhand hosted which edition of the National Games in 2025?", "उत्तराखंड ने 2025 में राष्ट्रीय खेलों के किस संस्करण की मेज़बानी की?",
     ("38th", "38वें"), [("37th", "37वें"), ("36th", "36वें"), ("39th", "39वें")],
     "The 38th National Games (Jan–Feb 2025); mascot 'Mauli'.", "38वें राष्ट्रीय खेल (जन.–फ़र. 2025); शुभंकर 'मौली'।"),
    ("The mascot of the 38th National Games, 'Mauli', is based on which bird?", "38वें राष्ट्रीय खेलों का शुभंकर 'मौली' किस पक्षी पर आधारित है?",
     ("Himalayan monal", "हिमालयी मोनाल"), [("Peacock", "मोर"), ("Snow pigeon", "हिम कबूतर"), ("Great hornbill", "धनेश")],
     "The Himalayan monal is the state bird of Uttarakhand.", "हिमालयी मोनाल उत्तराखंड का राज्य पक्षी है।"),
    ("Under the 2025 land law, in how many districts are outsiders barred from buying farm land?", "2025 के भू-क़ानून के अंतर्गत कितने ज़िलों में बाहरी लोगों के कृषि भूमि ख़रीदने पर रोक है?",
     ("11", "11"), [("13", "13"), ("9", "9"), ("7", "7")],
     "11 of the 13 districts – all except Haridwar and Udham Singh Nagar.", "13 में से 11 ज़िले – हरिद्वार एवं ऊधमसिंह नगर को छोड़कर।"),
    ("The approved Kedarnath ropeway will start from:", "स्वीकृत केदारनाथ रोपवे कहाँ से आरंभ होगा?",
     ("Sonprayag", "सोनप्रयाग"), [("Gaurikund", "गौरीकुंड"), ("Guptkashi", "गुप्तकाशी"), ("Ukhimath", "ऊखीमठ")],
     "Sonprayag to Kedarnath, about 12.9 km.", "सोनप्रयाग से केदारनाथ, लगभग 12.9 किमी।"),
    ("The Hemkund Sahib ropeway will start from:", "हेमकुंड साहिब रोपवे कहाँ से आरंभ होगा?",
     ("Govindghat", "गोविंदघाट"), [("Joshimath", "जोशीमठ"), ("Ghangaria", "घांघरिया"), ("Badrinath", "बद्रीनाथ")],
     "Govindghat to Hemkund Sahib, about 12.4 km.", "गोविंदघाट से हेमकुंड साहिब, लगभग 12.4 किमी।"),
    ("Dharali village, hit by a flash flood in August 2025, is in which district?", "अगस्त 2025 में बाढ़ से प्रभावित धराली गाँव किस ज़िले में है?",
     ("Uttarkashi", "उत्तरकाशी"), [("Chamoli", "चमोली"), ("Rudraprayag", "रुद्रप्रयाग"), ("Pithoragarh", "पिथौरागढ़")],
     "Dharali (Uttarkashi) was hit by the Kheer Ganga flood on 5 August 2025.", "धराली (उत्तरकाशी) 5 अगस्त 2025 को खीर गंगा की बाढ़ से प्रभावित हुआ।"),
    ("According to the Economic Survey 2025-26, the largest sector of Uttarakhand's economy is:", "आर्थिक सर्वेक्षण 2025-26 के अनुसार उत्तराखंड की अर्थव्यवस्था का सबसे बड़ा क्षेत्र है:",
     ("Manufacturing", "विनिर्माण"), [("Agriculture", "कृषि"), ("Tourism", "पर्यटन"), ("Mining", "खनन")],
     "Manufacturing – 26.2% of the economy.", "विनिर्माण – अर्थव्यवस्था का 26.2%।"),
    ("Mukhyamantri Yuva Bhavishya Nirman Yojana (2026) provides:", "मुख्यमंत्री युवा भविष्य निर्माण योजना (2026) में क्या मिलता है?",
     ("Free online coaching for competitive exams", "प्रतियोगी परीक्षाओं हेतु निःशुल्क ऑनलाइन कोचिंग"),
     [("Interest-free loans for start-ups", "स्टार्ट-अप हेतु ब्याज-मुक्त ऋण"), ("Free laptops", "निःशुल्क लैपटॉप"), ("Monthly unemployment allowance", "मासिक बेरोज़गारी भत्ता")],
     "Launched 8 September 2026; 11,000 students in the first phase.", "8 सितंबर 2026 को आरंभ; पहले चरण में 11,000 छात्र।"),
    ("From 1 July 2026, which body replaced the Madrasa Board system in Uttarakhand?", "1 जुलाई 2026 से उत्तराखंड में मदरसा बोर्ड व्यवस्था का स्थान किसने लिया?",
     ("Minority Education Authority", "अल्पसंख्यक शिक्षा प्राधिकरण"),
     [("Waqf Board", "वक़्फ़ बोर्ड"), ("Sanskrit Education Council", "संस्कृत शिक्षा परिषद"), ("State Minority Commission", "राज्य अल्पसंख्यक आयोग")],
     "The Minority Education Authority took effect on 1 July 2026.", "अल्पसंख्यक शिक्षा प्राधिकरण 1 जुलाई 2026 से प्रभावी हुआ।"),
    ("The Char Dham Yatra 2026 began on 19 April with the opening of:", "चारधाम यात्रा 2026, 19 अप्रैल को किनके कपाट खुलने से आरंभ हुई?",
     ("Gangotri and Yamunotri", "गंगोत्री एवं यमुनोत्री"),
     [("Kedarnath and Badrinath", "केदारनाथ एवं बद्रीनाथ"), ("Badrinath and Gangotri", "बद्रीनाथ एवं गंगोत्री"), ("Kedarnath and Yamunotri", "केदारनाथ एवं यमुनोत्री")],
     "Gangotri and Yamunotri open first, on Akshaya Tritiya.", "गंगोत्री एवं यमुनोत्री के कपाट सबसे पहले, अक्षय तृतीया पर खुलते हैं।"),
    ("Which road in Nainital became a no-horn zone from 1 August 2026?", "नैनीताल की कौन-सी सड़क 1 अगस्त 2026 से 'नो-हॉर्न' क्षेत्र बनी?",
     ("Mall Road", "माल रोड"), [("Thandi Sadak", "ठंडी सड़क"), ("Kaladhungi Road", "कालाढूंगी रोड"), ("Bhowali Road", "भवाली रोड")],
     "Mall Road, Nainital – no-horn zone from 1 August 2026.", "माल रोड, नैनीताल – 1 अगस्त 2026 से 'नो-हॉर्न' क्षेत्र।"),
    ("The 'Himalayan O2' festival of March 2026 was held at which lake?", "मार्च 2026 का 'हिमालयन O2' महोत्सव किस झील पर आयोजित हुआ?",
     ("Tehri Lake", "टिहरी झील"), [("Naini Lake", "नैनी झील"), ("Bhimtal", "भीमताल"), ("Nanak Sagar", "नानक सागर")],
     "Himalayan O2 Tehri Lake Festival at Koti Colony.", "कोटी कॉलोनी में हिमालयन O2 टिहरी झील महोत्सव।"),
    ("Haridwar received 37 electric buses in 2026 under which scheme?", "2026 में हरिद्वार को किस योजना के अंतर्गत 37 इलेक्ट्रिक बसें मिलीं?",
     ("PM e-Bus Sewa", "पीएम ई-बस सेवा"), [("FAME-II", "फेम-II"), ("Smart Cities Mission", "स्मार्ट सिटी मिशन"), ("AMRUT 2.0", "अमृत 2.0")],
     "PM e-Bus Sewa, ahead of the Kumbh Mela.", "पीएम ई-बस सेवा, कुंभ मेले से पहले।"),
    ("The Sirobagad landslide zone lies on which highway?", "सिरोबगड़ भूस्खलन क्षेत्र किस राजमार्ग पर है?",
     ("Rishikesh–Badrinath", "ऋषिकेश–बद्रीनाथ"), [("Rishikesh–Gangotri", "ऋषिकेश–गंगोत्री"), ("Haldwani–Nainital", "हल्द्वानी–नैनीताल"), ("Tanakpur–Pithoragarh", "टनकपुर–पिथौरागढ़")],
     "Near Rudraprayag on the Rishikesh–Badrinath highway; ₹49-crore treatment project (2026).",
     "रुद्रप्रयाग के पास ऋषिकेश–बद्रीनाथ राजमार्ग पर; ₹49 करोड़ की उपचार परियोजना (2026)।"),
    ("In 2026 the High Court sought a carrying-capacity based plan for which hill town?", "2026 में उच्च न्यायालय ने किस पर्वतीय नगर के लिए धारण क्षमता आधारित योजना माँगी?",
     ("Mussoorie", "मसूरी"), [("Nainital", "नैनीताल"), ("Joshimath", "जोशीमठ"), ("Lansdowne", "लैंसडौन")],
     "Mussoorie – plan to be prepared within nine months.", "मसूरी – नौ माह में योजना बनानी है।"),
    ("In 2025 Uttarakhand celebrated which anniversary of statehood?", "2025 में उत्तराखंड ने राज्य गठन की कौन-सी वर्षगाँठ मनाई?",
     ("25th (silver jubilee)", "25वीं (रजत जयंती)"), [("20th", "20वीं"), ("50th (golden jubilee)", "50वीं (स्वर्ण जयंती)"), ("21st", "21वीं")],
     "The state was formed on 9 November 2000.", "राज्य का गठन 9 नवंबर 2000 को हुआ।"),
]


def as_json():
    return {
        "as_of": {"en": AS_OF[0], "hi": AS_OF[1]},
        "sections": [
            {"title": {"en": h, "hi": hh},
             "items": [{"date": {"en": d, "hi": dh}, "text": {"en": t, "hi": th}} for d, dh, t, th in items]}
            for h, hh, items in SECTIONS
        ],
    }


def add_questions(bank, rng):
    bank.area = "u_current"
    for q_en, q_hi, ans, wrong, e_en, e_hi in QUESTIONS:
        bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi)
    bank.area = None
    # Study topic so "Read more" can open the capsule as notes.
    rows = [(d, dh, t, th) for _, _, items in SECTIONS for d, dh, t, th in items]
    bank.topic("uk_current", f"Current affairs capsule (as of {AS_OF[0]})", f"समसामयिकी कैप्सूल ({AS_OF[1]} तक)",
               [("Uttarakhand in the news", "समाचारों में उत्तराखंड", [("When", "कब"), ("What", "क्या")], rows)])
