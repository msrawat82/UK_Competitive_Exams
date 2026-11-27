"""Deeper Uttarakhand questions in the style of recent UKPSC/UKSSSC papers:
passes, glaciers, river confluences, Census 2011 district data, dynasties,
movements and tribes, plus multi-statement, match, order, 'NOT' and
assertion–reason formats. Only well-established facts are used."""
from . import formats
from .uk_gk import EVENTS, FAIRS, GLACIERS, INSTITUTES, PEOPLE, PLACES, D

PASSES = [  # pass, district
    ("Lipulekh Pass", "लिपुलेख दर्रा", "Pithoragarh", "पिथौरागढ़"),
    ("Untadhura Pass", "ऊँटाधुरा दर्रा", "Pithoragarh", "पिथौरागढ़"),
    ("Lampiya Dhura Pass", "लंपिया धुरा दर्रा", "Pithoragarh", "पिथौरागढ़"),
    ("Mana Pass", "माणा दर्रा", "Chamoli", "चमोली"),
    ("Niti Pass", "नीति दर्रा", "Chamoli", "चमोली"),
    ("Muling La", "मुलिंग ला", "Uttarkashi", "उत्तरकाशी"),
]

PASS_FACTS = [  # question, hi, answer, wrong, explanation en, hi
    ("Which pass in Pithoragarh district is used on the Kailash–Mansarovar Yatra route?", "पिथौरागढ़ ज़िले का कौन-सा दर्रा कैलाश-मानसरोवर यात्रा मार्ग पर है?",
     ("Lipulekh Pass", "लिपुलेख दर्रा"), [("Mana Pass", "माणा दर्रा"), ("Niti Pass", "नीति दर्रा"), ("Muling La", "मुलिंग ला")],
     "Lipulekh (Pithoragarh) is on the Kailash–Mansarovar route.", "लिपुलेख (पिथौरागढ़) कैलाश-मानसरोवर मार्ग पर है।"),
    ("Which pass lies near the Milam glacier in the Johar valley?", "जोहार घाटी में मिलम हिमनद के निकट कौन-सा दर्रा स्थित है?",
     ("Untadhura Pass", "ऊँटाधुरा दर्रा"), [("Lipulekh Pass", "लिपुलेख दर्रा"), ("Mana Pass", "माणा दर्रा"), ("Kalindi Khal", "कालिंदी खाल")],
     "Untadhura is on the Johar (Milam) route in Pithoragarh.", "ऊँटाधुरा पिथौरागढ़ के जोहार (मिलम) मार्ग पर है।"),
    ("The Kalindi Khal pass trek connects which two pilgrim areas?", "कालिंदी खाल दर्रा ट्रेक किन दो तीर्थ क्षेत्रों को जोड़ता है?",
     ("Gangotri and Badrinath", "गंगोत्री एवं बद्रीनाथ"), [("Kedarnath and Badrinath", "केदारनाथ एवं बद्रीनाथ"), ("Yamunotri and Gangotri", "यमुनोत्री एवं गंगोत्री"), ("Gangotri and Kedarnath", "गंगोत्री एवं केदारनाथ")],
     "Kalindi Khal links Gangotri (Uttarkashi) with Badrinath (Chamoli).", "कालिंदी खाल गंगोत्री (उत्तरकाशी) को बद्रीनाथ (चमोली) से जोड़ता है।"),
    ("Traill's Pass lies between which two glaciers?", "ट्रेल्स दर्रा किन दो हिमनदों के बीच स्थित है?",
     ("Pindari and Milam", "पिंडारी एवं मिलम"), [("Gangotri and Satopanth", "गंगोत्री एवं सतोपंथ"), ("Khatling and Dokriani", "खतलिंग एवं डोकरियानी"), ("Kafni and Chorabari", "कफ़नी एवं चोराबाड़ी")],
     "Traill's Pass links the Pindari (Bageshwar) and Milam (Pithoragarh) glaciers.", "ट्रेल्स दर्रा पिंडारी (बागेश्वर) एवं मिलम (पिथौरागढ़) हिमनदों को जोड़ता है।"),
]

GLACIERS_DISTRICT = [  # glacier, district
    ("Pindari glacier", "पिंडारी हिमनद", "Bageshwar", "बागेश्वर"), ("Kafni glacier", "कफ़नी हिमनद", "Bageshwar", "बागेश्वर"),
    ("Sunderdhunga glacier", "सुंदरढूंगा हिमनद", "Bageshwar", "बागेश्वर"), ("Milam glacier", "मिलम हिमनद", "Pithoragarh", "पिथौरागढ़"),
    ("Ralam glacier", "रालम हिमनद", "Pithoragarh", "पिथौरागढ़"), ("Namik glacier", "नामिक हिमनद", "Pithoragarh", "पिथौरागढ़"),
    ("Gangotri glacier", "गंगोत्री हिमनद", "Uttarkashi", "उत्तरकाशी"), ("Dokriani glacier", "डोकरियानी हिमनद", "Uttarkashi", "उत्तरकाशी"),
    ("Satopanth glacier", "सतोपंथ हिमनद", "Chamoli", "चमोली"), ("Chorabari glacier", "चोराबाड़ी हिमनद", "Rudraprayag", "रुद्रप्रयाग"),
    ("Khatling glacier", "खतलिंग हिमनद", "Tehri Garhwal", "टिहरी गढ़वाल"),
]

CONFLUENCES = [  # meeting place, rivers
    ("Devprayag", "देवप्रयाग", "Alaknanda and Bhagirathi (forming the Ganga)", "अलकनंदा एवं भागीरथी (गंगा का निर्माण)"),
    ("Bhaironghati", "भैरोंघाटी", "Jadh Ganga (Jahnavi) and Bhagirathi", "जाड़ गंगा (जाह्नवी) एवं भागीरथी"),
    ("Tehri (Ganesh Prayag)", "टिहरी (गणेश प्रयाग)", "Bhilangana and Bhagirathi", "भिलंगना एवं भागीरथी"),
    ("Jauljibi", "जौलजीबी", "Kali and Gori Ganga", "काली एवं गोरी गंगा"),
    ("Pancheshwar", "पंचेश्वर", "Kali and Saryu", "काली एवं सरयू"),
    ("Bageshwar", "बागेश्वर", "Saryu and Gomti", "सरयू एवं गोमती"),
    ("Rameshwar", "रामेश्वर", "Saryu and Ramganga (East)", "सरयू एवं रामगंगा (पूर्वी)"),
    ("Tawaghat", "तवाघाट", "Kali and Dhauliganga (East)", "काली एवं धौलीगंगा (पूर्वी)"),
]

LAKES = [  # lake, district
    ("Roopkund (skeleton lake)", "रूपकुंड (कंकाल झील)", "Chamoli", "चमोली"), ("Hemkund", "हेमकुंड", "Chamoli", "चमोली"),
    ("Satopanth Tal", "सतोपंथ ताल", "Chamoli", "चमोली"), ("Dodital", "डोडीताल", "Uttarkashi", "उत्तरकाशी"),
    ("Deoria Tal", "देवरिया ताल", "Rudraprayag", "रुद्रप्रयाग"), ("Bhimtal", "भीमताल", "Nainital", "नैनीताल"),
    ("Sattal", "सातताल", "Nainital", "नैनीताल"), ("Naukuchiatal", "नौकुचियाताल", "Nainital", "नैनीताल"),
    ("Kanatal", "काणाताल", "Tehri Garhwal", "टिहरी गढ़वाल"),
]

TRIBES = [  # tribe, main area
    ("Tharu", "थारू", "Udham Singh Nagar (Khatima, Sitarganj)", "ऊधम सिंह नगर (खटीमा, सितारगंज)"),
    ("Buksa", "बुक्सा", "Terai–Bhabar (Udham Singh Nagar, Dehradun, Nainital)", "तराई-भाबर (ऊधम सिंह नगर, देहरादून, नैनीताल)"),
    ("Jaunsari", "जौनसारी", "Jaunsar-Bawar (Chakrata, Dehradun)", "जौनसार-बावर (चकराता, देहरादून)"),
    ("Bhotia", "भोटिया", "High valleys of Chamoli, Pithoragarh and Uttarkashi", "चमोली, पिथौरागढ़ एवं उत्तरकाशी की ऊँची घाटियाँ"),
    ("Raji (Van Raji)", "राजी (वन राजी)", "Askot area of Pithoragarh", "पिथौरागढ़ का अस्कोट क्षेत्र"),
]

TRIBE_FACTS = [
    ("How many Scheduled Tribes are notified in Uttarakhand?", "उत्तराखंड में कितनी अनुसूचित जनजातियाँ अधिसूचित हैं?", "5", ["3", "7", "9"],
     "Tharu, Buksa, Jaunsari, Bhotia and Raji.", "थारू, बुक्सा, जौनसारी, भोटिया एवं राजी।"),
    ("Which is the most populous Scheduled Tribe of Uttarakhand?", "उत्तराखंड की सर्वाधिक जनसंख्या वाली अनुसूचित जनजाति कौन-सी है?",
     ("Tharu", "थारू"), [("Raji", "राजी"), ("Bhotia", "भोटिया"), ("Buksa", "बुक्सा")], "Tharus are the largest ST of the state.", "थारू राज्य की सबसे बड़ी अनुसूचित जनजाति है।"),
    ("Which is the smallest Scheduled Tribe of Uttarakhand by population?", "जनसंख्या के आधार पर उत्तराखंड की सबसे छोटी अनुसूचित जनजाति कौन-सी है?",
     ("Raji (Van Raji)", "राजी (वन राजी)"), [("Tharu", "थारू"), ("Jaunsari", "जौनसारी"), ("Buksa", "बुक्सा")], "The Van Raji of Askot are the smallest tribe.", "अस्कोट के वन राजी सबसे छोटी जनजाति हैं।"),
]

CENSUS = [  # Census 2011, district: population, density per sq km, sex ratio, literacy %
    ("Haridwar", "हरिद्वार", 1890422, 817, 880, 73.43),
    ("Dehradun", "देहरादून", 1696694, 549, 902, 84.25),
    ("Udham Singh Nagar", "ऊधम सिंह नगर", 1648902, 648, 920, 73.10),
    ("Nainital", "नैनीताल", 954605, 225, 934, 83.88),
    ("Pauri Garhwal", "पौड़ी गढ़वाल", 687271, 129, 1103, 82.02),
    ("Almora", "अल्मोड़ा", 622506, 198, 1139, 80.47),
    ("Tehri Garhwal", "टिहरी गढ़वाल", 618931, 170, 1077, 76.36),
    ("Pithoragarh", "पिथौरागढ़", 483439, 69, 1020, 82.25),
    ("Chamoli", "चमोली", 391605, 49, 1019, 82.65),
    ("Uttarkashi", "उत्तरकाशी", 330086, 41, 958, 75.81),
    ("Bageshwar", "बागेश्वर", 259898, 116, 1090, 80.01),
    ("Champawat", "चंपावत", 259648, 147, 980, 79.83),
    ("Rudraprayag", "रुद्रप्रयाग", 242285, 119, 1114, 81.30),
]

CENSUS_FACTS = [
    ("According to Census 2011, which district of Uttarakhand has the highest population?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले की जनसंख्या सर्वाधिक है?", "Haridwar", "हरिद्वार"),
    ("According to Census 2011, which district of Uttarakhand has the lowest population?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले की जनसंख्या न्यूनतम है?", "Rudraprayag", "रुद्रप्रयाग"),
    ("According to Census 2011, which district of Uttarakhand has the highest population density?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले का जनघनत्व सर्वाधिक है?", "Haridwar", "हरिद्वार"),
    ("According to Census 2011, which district of Uttarakhand has the lowest population density?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले का जनघनत्व न्यूनतम है?", "Uttarkashi", "उत्तरकाशी"),
    ("According to Census 2011, which district of Uttarakhand has the highest sex ratio?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले का लिंगानुपात सर्वाधिक है?", "Almora", "अल्मोड़ा"),
    ("According to Census 2011, which district of Uttarakhand has the lowest sex ratio?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले का लिंगानुपात न्यूनतम है?", "Haridwar", "हरिद्वार"),
    ("According to Census 2011, which district of Uttarakhand has the highest literacy rate?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले की साक्षरता दर सर्वाधिक है?", "Dehradun", "देहरादून"),
    ("According to Census 2011, which district of Uttarakhand has the lowest literacy rate?", "जनगणना 2011 के अनुसार उत्तराखंड के किस ज़िले की साक्षरता दर न्यूनतम है?", "Udham Singh Nagar", "ऊधम सिंह नगर"),
    ("Which is the largest district of Uttarakhand by area?", "क्षेत्रफल की दृष्टि से उत्तराखंड का सबसे बड़ा ज़िला कौन-सा है?", "Chamoli", "चमोली"),
    ("Which is the smallest district of Uttarakhand by area?", "क्षेत्रफल की दृष्टि से उत्तराखंड का सबसे छोटा ज़िला कौन-सा है?", "Champawat", "चंपावत"),
]

STATE_NUMBERS = [  # question, hi, answer, wrong
    ("What was the population of Uttarakhand in Census 2011?", "जनगणना 2011 में उत्तराखंड की जनसंख्या कितनी थी?", "1,00,86,292", ["84,89,349", "1,12,44,061", "96,18,452"]),
    ("What was the sex ratio of Uttarakhand in Census 2011?", "जनगणना 2011 में उत्तराखंड का लिंगानुपात कितना था?", "963", ["940", "933", "985"]),
    ("What was the child sex ratio (0–6 years) of Uttarakhand in Census 2011?", "जनगणना 2011 में उत्तराखंड का शिशु लिंगानुपात (0–6 वर्ष) कितना था?", "890", ["919", "908", "963"]),
    ("What was the literacy rate of Uttarakhand in Census 2011?", "जनगणना 2011 में उत्तराखंड की साक्षरता दर कितनी थी?", "78.82%", ["74.04%", "71.62%", "81.10%"]),
    ("What was the population density of Uttarakhand in Census 2011 (per sq km)?", "जनगणना 2011 में उत्तराखंड का जनघनत्व (प्रति वर्ग किमी) कितना था?", "189", ["159", "382", "247"]),
    ("What was the decadal population growth of Uttarakhand during 2001–2011?", "2001–2011 के दौरान उत्तराखंड की दशकीय जनसंख्या वृद्धि कितनी थी?", "18.81%", ["17.70%", "20.41%", "12.40%"]),
    ("What share of Uttarakhand's population was urban in Census 2011?", "जनगणना 2011 में उत्तराखंड की कितनी जनसंख्या नगरीय थी?", "30.23%", ["25.67%", "31.16%", "22.18%"]),
    ("Which two districts of Uttarakhand showed negative population growth during 2001–2011?", "2001–2011 में उत्तराखंड के किन दो ज़िलों में ऋणात्मक जनसंख्या वृद्धि दर्ज हुई?",
     ("Almora and Pauri Garhwal", "अल्मोड़ा एवं पौड़ी गढ़वाल"), [("Chamoli and Rudraprayag", "चमोली एवं रुद्रप्रयाग"), ("Tehri and Uttarkashi", "टिहरी एवं उत्तरकाशी"), ("Bageshwar and Champawat", "बागेश्वर एवं चंपावत")]),
]

DYNASTY_FACTS = [  # (question, hi, answer, wrong, explanation)
    ("Who is considered the founder of the Chand dynasty of Kumaon?", "कुमाऊँ के चंद राजवंश का संस्थापक किसे माना जाता है?", ("Som Chand", "सोमचंद"),
     [("Kalyan Chand", "कल्याण चंद"), ("Rudra Chand", "रुद्र चंद"), ("Baz Bahadur Chand", "बाज बहादुर चंद")], "Som Chand founded the Chand rule at Champawat.", "सोमचंद ने चंपावत में चंद शासन की स्थापना की।"),
    ("What was the first capital of the Chand rulers?", "चंद शासकों की प्रथम राजधानी कौन-सी थी?", ("Champawat", "चंपावत"),
     [("Almora", "अल्मोड़ा"), ("Bageshwar", "बागेश्वर"), ("Pithoragarh", "पिथौरागढ़")], "Champawat; later the capital moved to Almora.", "चंपावत; बाद में राजधानी अल्मोड़ा गई।"),
    ("Which Chand ruler shifted the capital to Almora (16th century)?", "किस चंद शासक ने राजधानी अल्मोड़ा स्थानांतरित की (16वीं सदी)?", ("Balo Kalyan Chand", "बालो कल्याण चंद"),
     [("Som Chand", "सोमचंद"), ("Rudra Chand", "रुद्र चंद"), ("Deep Chand", "दीप चंद")], "Balo Kalyan Chand moved the capital to Almora in 1563.", "बालो कल्याण चंद ने 1563 में राजधानी अल्मोड़ा स्थानांतरित की।"),
    ("Who is regarded as the founder of the Panwar (Parmar) dynasty of Garhwal?", "गढ़वाल के पंवार (परमार) राजवंश का संस्थापक किसे माना जाता है?", ("Kanakpal", "कनकपाल"),
     [("Ajay Pal", "अजयपाल"), ("Mahipati Shah", "महिपति शाह"), ("Pradyumna Shah", "प्रद्युम्न शाह")], "Kanakpal founded Panwar rule at Chandpur Garhi.", "कनकपाल ने चांदपुर गढ़ी में पंवार शासन की स्थापना की।"),
    ("Which Panwar king unified the 52 garhs and moved the capital to Devalgarh and then Srinagar?", "किस पंवार राजा ने 52 गढ़ों का एकीकरण कर राजधानी देवलगढ़ और फिर श्रीनगर स्थानांतरित की?", ("Ajay Pal", "अजयपाल"),
     [("Kanakpal", "कनकपाल"), ("Sudarshan Shah", "सुदर्शन शाह"), ("Prithvipati Shah", "पृथ्वीपति शाह")], "Ajay Pal unified Garhwal.", "अजयपाल ने गढ़वाल का एकीकरण किया।"),
    ("Which Garhwal king gave shelter to Dara Shikoh's son Suleman Shikoh?", "किस गढ़वाल नरेश ने दारा शिकोह के पुत्र सुलेमान शिकोह को शरण दी?", ("Prithvipati Shah", "पृथ्वीपति शाह"),
     [("Ajay Pal", "अजयपाल"), ("Pradyumna Shah", "प्रद्युम्न शाह"), ("Mahipati Shah", "महिपति शाह")], "Prithvipati Shah sheltered Suleman Shikoh.", "पृथ्वीपति शाह ने सुलेमान शिकोह को शरण दी।"),
    ("The Garhwal king Pradyumna Shah was killed fighting the Gorkhas in the battle of:", "गढ़वाल नरेश प्रद्युम्न शाह गोरखाओं से किस युद्ध में मारे गए?", ("Khurbura (Dehradun), 1804", "खुड़बुड़ा (देहरादून), 1804"),
     [("Plassey, 1757", "प्लासी, 1757"), ("Nalapani, 1814", "नालापानी, 1814"), ("Almora, 1815", "अल्मोड़ा, 1815")], "Khurbura, 1804.", "खुड़बुड़ा, 1804।"),
    ("Gorkha rule in Kumaon began in:", "कुमाऊँ में गोरखा शासन किस वर्ष आरंभ हुआ?", "1790", ["1804", "1815", "1757"], "Gorkhas took Almora in 1790.", "गोरखाओं ने 1790 में अल्मोड़ा लिया।"),
    ("Gorkha rule in Uttarakhand ended with the Treaty of:", "उत्तराखंड में गोरखा शासन किस संधि से समाप्त हुआ?", ("Sugauli (1815–16)", "सुगौली (1815–16)"),
     [("Salbai (1782)", "सालबाई (1782)"), ("Amritsar (1809)", "अमृतसर (1809)"), ("Purandar (1665)", "पुरंदर (1665)")], "Treaty of Sugauli.", "सुगौली की संधि।"),
    ("Who founded the princely state of Tehri Garhwal (1815)?", "टिहरी गढ़वाल रियासत की स्थापना (1815) किसने की?", ("Sudarshan Shah", "सुदर्शन शाह"),
     [("Pradyumna Shah", "प्रद्युम्न शाह"), ("Narendra Shah", "नरेंद्र शाह"), ("Kirti Shah", "कीर्ति शाह")], "Sudarshan Shah made Tehri his capital.", "सुदर्शन शाह ने टिहरी को राजधानी बनाया।"),
    ("When was Tehri state merged with the Indian Union?", "टिहरी रियासत का भारतीय संघ में विलय कब हुआ?", ("1 August 1949", "1 अगस्त 1949"),
     [("15 August 1947", "15 अगस्त 1947"), ("26 January 1950", "26 जनवरी 1950"), ("1 November 1956", "1 नवंबर 1956")], "Tehri merged on 1 August 1949.", "टिहरी का विलय 1 अगस्त 1949 को हुआ।"),
    ("The early capital of the Katyuri rulers, Kartikeyapura, is identified with:", "कत्यूरी शासकों की प्रारंभिक राजधानी कार्तिकेयपुर की पहचान किससे की जाती है?", ("Joshimath", "जोशीमठ"),
     [("Almora", "अल्मोड़ा"), ("Champawat", "चंपावत"), ("Srinagar", "श्रीनगर")], "Kartikeyapura was near Joshimath; the Katyuris later moved to Baijnath.", "कार्तिकेयपुर जोशीमठ के निकट था; बाद में कत्यूरी बैजनाथ गए।"),
]

MOVEMENT_FACTS = [
    ("The Kuli Begar system was formally ended at the Uttarayani fair of Bageshwar in:", "कुली बेगार प्रथा का बागेश्वर के उत्तरायणी मेले में औपचारिक अंत किस वर्ष हुआ?", "1921", ["1916", "1930", "1942"],
     "January 1921, led by Badri Datt Pandey.", "जनवरी 1921, बद्रीदत्त पांडे के नेतृत्व में।"),
    ("In which year was the Kumaon Parishad founded?", "कुमाऊँ परिषद की स्थापना किस वर्ष हुई?", "1916", ["1921", "1926", "1939"], "Kumaon Parishad – 1916.", "कुमाऊँ परिषद – 1916।"),
    ("Who led the Garhwali soldiers who refused to fire on unarmed Pathans in the Peshawar incident (1930)?", "पेशावर कांड (1930) में निहत्थे पठानों पर गोली चलाने से इनकार करने वाले गढ़वाली सैनिकों का नेतृत्व किसने किया?",
     ("Chandra Singh Garhwali", "चंद्र सिंह गढ़वाली"), [("Sridev Suman", "श्रीदेव सुमन"), ("Badri Datt Pandey", "बद्रीदत्त पांडे"), ("Govind Ballabh Pant", "गोविंद बल्लभ पंत")],
     "Veer Chandra Singh Garhwali, 23 April 1930.", "वीर चंद्र सिंह गढ़वाली, 23 अप्रैल 1930।"),
    ("The Tilari incident of 30 May 1930 took place in which region?", "30 मई 1930 का तिलाड़ी कांड किस क्षेत्र में हुआ?", ("Rawain (Tehri state)", "रवाईं (टिहरी रियासत)"),
     [("Salt (Almora)", "सल्ट (अल्मोड़ा)"), ("Khatima", "खटीमा"), ("Dehradun city", "देहरादून नगर")], "Tilari Kand – Rawain, Tehri state.", "तिलाड़ी कांड – रवाईं, टिहरी रियासत।"),
    ("Sridev Suman died in Tehri jail in 1944 after a hunger strike of how many days?", "श्रीदेव सुमन की 1944 में टिहरी जेल में कितने दिन के अनशन के बाद मृत्यु हुई?", "84", ["21", "45", "63"],
     "He died on 25 July 1944 after an 84-day fast.", "84 दिन के अनशन के बाद 25 जुलाई 1944 को उनकी मृत्यु हुई।"),
    ("In which year was the Tehri Rajya Praja Mandal founded?", "टिहरी राज्य प्रजामंडल की स्थापना किस वर्ष हुई?", "1939", ["1930", "1944", "1947"], "Praja Mandal – 1939.", "प्रजामंडल – 1939।"),
    ("Who is known as the 'Gandhi of Uttarakhand'?", "'उत्तराखंड का गांधी' किसे कहा जाता है?", ("Indramani Badoni", "इंद्रमणि बडोनी"),
     [("Sundarlal Bahuguna", "सुंदरलाल बहुगुणा"), ("Anusuya Prasad Bahuguna", "अनुसूया प्रसाद बहुगुणा"), ("K.C. Pant", "के.सी. पंत")], "Indramani Badoni led the statehood movement.", "इंद्रमणि बडोनी ने राज्य आंदोलन का नेतृत्व किया।"),
    ("Who started the Maiti movement of tree planting at weddings?", "विवाह के समय वृक्ष लगाने का मैती आंदोलन किसने शुरू किया?", ("Kalyan Singh Rawat", "कल्याण सिंह रावत"),
     [("Sundarlal Bahuguna", "सुंदरलाल बहुगुणा"), ("Chandi Prasad Bhatt", "चंडी प्रसाद भट्ट"), ("Gaura Devi", "गौरा देवी")], "Kalyan Singh Rawat, Gwaldam (Chamoli), 1995.", "कल्याण सिंह रावत, ग्वालदम (चमोली), 1995।"),
    ("Who led the women of Reni village in the Chipko movement (1974)?", "चिपको आंदोलन (1974) में रैणी गाँव की महिलाओं का नेतृत्व किसने किया?", ("Gaura Devi", "गौरा देवी"),
     [("Tinchari Mai", "टिंचरी माई"), ("Bachendri Pal", "बछेंद्री पाल"), ("Teelu Rauteli", "तीलू रौतेली")], "Gaura Devi, Reni (Chamoli).", "गौरा देवी, रैणी (चमोली)।"),
    ("In which year was the Uttarakhand Kranti Dal founded?", "उत्तराखंड क्रांति दल की स्थापना किस वर्ष हुई?", "1979", ["1974", "1994", "2000"], "UKD – 1979, Mussoorie.", "उक्रांद – 1979, मसूरी।"),
    ("On which date did the Khatima firing of the statehood movement take place?", "राज्य आंदोलन का खटीमा गोलीकांड किस तिथि को हुआ?", ("1 September 1994", "1 सितंबर 1994"),
     [("2 September 1994", "2 सितंबर 1994"), ("2 October 1994", "2 अक्टूबर 1994"), ("9 November 2000", "9 नवंबर 2000")], "Khatima 1 Sept, Mussoorie 2 Sept, Rampur Tiraha 2 Oct 1994.", "खटीमा 1 सितंबर, मसूरी 2 सितंबर, रामपुर तिराहा 2 अक्टूबर 1994।"),
    ("The Rampur Tiraha incident of the statehood movement took place on:", "राज्य आंदोलन का रामपुर तिराहा कांड किस तिथि को हुआ?", ("2 October 1994", "2 अक्टूबर 1994"),
     [("1 September 1994", "1 सितंबर 1994"), ("2 September 1994", "2 सितंबर 1994"), ("15 August 1994", "15 अगस्त 1994")], "Rampur Tiraha (Muzaffarnagar), 2 October 1994.", "रामपुर तिराहा (मुज़फ़्फ़रनगर), 2 अक्टूबर 1994।"),
    ("The Nanda Devi Raj Jat yatra is held about once in how many years?", "नंदा देवी राजजात यात्रा लगभग कितने वर्षों में एक बार होती है?", "12", ["4", "6", "25"], "Once in about 12 years, from Nauti to Homkund.", "लगभग 12 वर्ष में एक बार, नौटी से होमकुंड तक।"),
]

GOV_FACTS = [
    ("Uttarakhand is a member of which Zonal Council?", "उत्तराखंड किस क्षेत्रीय परिषद का सदस्य है?", ("Central Zonal Council", "मध्य क्षेत्रीय परिषद"),
     [("Northern Zonal Council", "उत्तरी क्षेत्रीय परिषद"), ("Eastern Zonal Council", "पूर्वी क्षेत्रीय परिषद"), ("Western Zonal Council", "पश्चिमी क्षेत्रीय परिषद")],
     "Central Zonal Council: Chhattisgarh, Madhya Pradesh, Uttar Pradesh, Uttarakhand.", "मध्य क्षेत्रीय परिषद: छत्तीसगढ़, मध्य प्रदेश, उत्तर प्रदेश, उत्तराखंड।"),
    ("Uttarakhand became the first state to implement a Uniform Civil Code on:", "उत्तराखंड समान नागरिक संहिता लागू करने वाला पहला राज्य किस तिथि को बना?", ("27 January 2025", "27 जनवरी 2025"),
     [("9 November 2024", "9 नवंबर 2024"), ("26 January 2024", "26 जनवरी 2024"), ("15 August 2025", "15 अगस्त 2025")], "UCC came into force on 27 January 2025.", "समान नागरिक संहिता 27 जनवरी 2025 से लागू।"),
    ("Where is the head office of UREDA (Uttarakhand Renewable Energy Development Agency)?", "UREDA (उत्तराखंड अक्षय ऊर्जा विकास अभिकरण) का मुख्यालय कहाँ है?", ("Dehradun", "देहरादून"),
     [("Haridwar", "हरिद्वार"), ("Nainital", "नैनीताल"), ("Pithoragarh", "पिथौरागढ़")], "UREDA – Dehradun.", "UREDA – देहरादून।"),
    ("After Nanda Devi, which is the highest peak lying wholly in Uttarakhand?", "नंदा देवी के बाद पूर्णतः उत्तराखंड में स्थित सबसे ऊँची चोटी कौन-सी है?", ("Kamet", "कामेट"),
     [("Trishul", "त्रिशूल"), ("Chaukhamba", "चौखंबा"), ("Panchachuli", "पंचाचूली")], "Kamet (7,756 m) is second to Nanda Devi (7,816 m).", "कामेट (7,756 मी) नंदा देवी (7,816 मी) के बाद है।"),
    ("In which district did the Malpa landslide of 1998 occur?", "1998 का मालपा भूस्खलन किस ज़िले में हुआ?", ("Pithoragarh", "पिथौरागढ़"),
     [("Chamoli", "चमोली"), ("Rudraprayag", "रुद्रप्रयाग"), ("Uttarkashi", "उत्तरकाशी")], "Malpa (Kali valley), August 1998.", "मालपा (काली घाटी), अगस्त 1998।"),
    ("The Rishiganga–Dhauliganga flash flood near Raini village occurred on:", "रैणी गाँव के निकट ऋषिगंगा-धौलीगंगा की आकस्मिक बाढ़ कब आई?", ("7 February 2021", "7 फ़रवरी 2021"),
     [("16 June 2013", "16 जून 2013"), ("18 August 1998", "18 अगस्त 1998"), ("20 October 1991", "20 अक्टूबर 1991")], "Chamoli disaster, 7 February 2021.", "चमोली आपदा, 7 फ़रवरी 2021।"),
    ("The Uttarkashi earthquake of magnitude about 6.8 struck in:", "लगभग 6.8 तीव्रता का उत्तरकाशी भूकंप किस वर्ष आया?", "1991", ["1999", "2005", "1980"],
     "20 October 1991 (Chamoli earthquake followed in 1999).", "20 अक्टूबर 1991 (चमोली भूकंप 1999 में)।"),
    ("Which district of Uttarakhand borders both China (Tibet) and Nepal?", "उत्तराखंड का कौन-सा ज़िला चीन (तिब्बत) एवं नेपाल दोनों से लगता है?", ("Pithoragarh", "पिथौरागढ़"),
     [("Champawat", "चंपावत"), ("Chamoli", "चमोली"), ("Uttarkashi", "उत्तरकाशी")], "Pithoragarh touches both countries.", "पिथौरागढ़ दोनों देशों से लगता है।"),
    ("G.B. Pant University of Agriculture and Technology, India's first agricultural university, is at:", "भारत का पहला कृषि विश्वविद्यालय, जी.बी. पंत कृषि एवं प्रौद्योगिकी विश्वविद्यालय कहाँ है?", ("Pantnagar", "पंतनगर"),
     [("Ranichauri", "रानीचौरी"), ("Bharsar", "भरसार"), ("Roorkee", "रुड़की")], "Pantnagar, set up in 1960.", "पंतनगर, 1960 में स्थापित।"),
]

ASSERTIONS = [
    ("The Bhabar belt at the foot of the Shivaliks is largely dry on the surface.", "शिवालिक की तलहटी की भाबर पट्टी सतह पर अधिकांशतः शुष्क है।",
     "Streams sink into its coarse, porous gravel and re-emerge in the Terai.", "धाराएँ इसकी मोटी, सरंध्र बजरी में समा जाती हैं और तराई में पुनः निकलती हैं।", 0,
     "Both true; porosity explains the dry Bhabar.", "दोनों सही; सरंध्रता ही भाबर के शुष्क होने का कारण है।"),
    ("Almora showed negative population growth during 2001–2011.", "2001–2011 में अल्मोड़ा में ऋणात्मक जनसंख्या वृद्धि हुई।",
     "Out-migration from hill villages is high in the district.", "ज़िले के पर्वतीय गाँवों से पलायन अधिक है।", 0,
     "Both true; migration explains the fall.", "दोनों सही; पलायन ही कमी का कारण है।"),
    ("Haridwar has the lowest sex ratio among Uttarakhand's districts (Census 2011).", "उत्तराखंड के ज़िलों में हरिद्वार का लिंगानुपात न्यूनतम है (जनगणना 2011)।",
     "Haridwar has the lowest population density in the state.", "हरिद्वार का जनघनत्व राज्य में न्यूनतम है।", 2,
     "A is true; R is false – Haridwar has the highest density (Uttarkashi the lowest).", "A सही; R गलत – हरिद्वार का घनत्व सर्वाधिक (उत्तरकाशी का न्यूनतम) है।"),
    ("The Bhagirathi and the Alaknanda meet at Rudraprayag to form the Ganga.", "भागीरथी एवं अलकनंदा रुद्रप्रयाग में मिलकर गंगा बनाती हैं।",
     "The Mandakini joins the Alaknanda at Rudraprayag.", "मंदाकिनी रुद्रप्रयाग में अलकनंदा से मिलती है।", 3,
     "A is false (they meet at Devprayag); R is true.", "A गलत (वे देवप्रयाग में मिलती हैं); R सही।"),
    ("The Valley of Flowers is a UNESCO World Heritage Site.", "फूलों की घाटी यूनेस्को विश्व धरोहर स्थल है।",
     "It is part of the Nanda Devi and Valley of Flowers National Parks site.", "यह नंदा देवी एवं फूलों की घाटी राष्ट्रीय उद्यान स्थल का भाग है।", 0,
     "Both true; the joint listing explains it.", "दोनों सही; संयुक्त सूचीबद्धता ही कारण है।"),
    ("Jim Corbett National Park is India's oldest national park.", "जिम कॉर्बेट राष्ट्रीय उद्यान भारत का सबसे पुराना राष्ट्रीय उद्यान है।",
     "It was the first park where Project Tiger was launched in 1973.", "यह पहला उद्यान था जहाँ 1973 में प्रोजेक्ट टाइगर आरंभ हुआ।", 1,
     "Both true, but Project Tiger (1973) does not explain its age (1936).", "दोनों सही, पर प्रोजेक्ट टाइगर (1973) उसकी प्राचीनता (1936) की व्याख्या नहीं करता।"),
    ("Tehri Dam is built on the Bhagirathi.", "टिहरी बाँध भागीरथी पर बना है।",
     "Tehri Dam is a concrete arch dam.", "टिहरी बाँध एक कंक्रीट मेहराब बाँध है।", 2,
     "A is true; R is false – it is an earth and rockfill dam.", "A सही; R गलत – यह मृदा एवं शैल भराव बाँध है।"),
    ("Gairsain was declared the summer capital of Uttarakhand.", "गैरसैंण को उत्तराखंड की ग्रीष्मकालीन राजधानी घोषित किया गया।",
     "Gairsain is in Pauri Garhwal district.", "गैरसैंण पौड़ी गढ़वाल ज़िले में है।", 2,
     "A is true (2020); R is false – Gairsain is in Chamoli district.", "A सही (2020); R गलत – गैरसैंण चमोली ज़िले में है।"),
]


def add(bank, rng):
    def facts(items, area):
        for it in items:
            q_en, q_hi, ans, wrong = it[0], it[1], it[2], it[3]
            e_en = it[4] if len(it) > 4 else f"Answer: {ans if isinstance(ans, str) else ans[0]}."
            e_hi = it[5] if len(it) > 5 else f"उत्तर: {ans if isinstance(ans, str) else ans[1]}।"
            bank.area = area
            bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi)

    facts(PASS_FACTS, "u_glacier")
    facts(TRIBE_FACTS, "u_culture")
    facts(STATE_NUMBERS, "u_other")
    facts(DYNASTY_FACTS, "u_history")
    facts(MOVEMENT_FACTS, "u_history")
    facts(GOV_FACTS, "u_other")
    districts = [(n, nh) for n, nh, *_ in CENSUS]
    for q_en, q_hi, a_en, a_hi in CENSUS_FACTS:
        bank.area = "u_district"
        bank.add(rng, q_en, q_hi, (a_en, a_hi), [d for d in districts if d[0] != a_en],
                 f"{a_en} (Census 2011).", f"{a_hi} (जनगणना 2011)।")

    bank.area = "u_glacier"
    bank.pairs(rng, PASSES, "In which district is the {a}?", "{ah} किस ज़िले में है?", "{a} – {b} district.", "{ah} – {bh} ज़िला।")
    bank.pairs(rng, GLACIERS_DISTRICT, "In which district is the {a}?", "{ah} किस ज़िले में है?", "{a} – {b} district.", "{ah} – {bh} ज़िला।")
    bank.area = "u_rivers"
    bank.pairs(rng, CONFLUENCES, "Which rivers meet at {a}?", "{ah} में कौन-सी नदियाँ मिलती हैं?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, CONFLUENCES, "Where do these rivers meet: {b}?", "ये नदियाँ कहाँ मिलती हैं: {bh}?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "u_district"
    bank.pairs(rng, LAKES, "In which district is {a}?", "{ah} किस ज़िले में है?", "{a} – {b} district.", "{ah} – {bh} ज़िला।")
    bank.area = "u_culture"
    bank.pairs(rng, TRIBES, "The {a} tribe mainly lives in:", "{ah} जनजाति मुख्यतः कहाँ रहती है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, TRIBES, "Which tribe mainly lives in {b}?", "{bh} में मुख्यतः कौन-सी जनजाति रहती है?", "{a} – {b}.", "{ah} – {bh}।")

    # ---- Exam-style formats --------------------------------------------------------
    place_rows = [(p, ph, D[k][0], D[k][1]) for p, ph, k in PLACES]
    stmt_district = ("{a} is in {b} district.", "{ah} {bh} ज़िले में स्थित है।")
    formats.statements(bank, rng, place_rows + LAKES + GLACIERS_DISTRICT + PASSES, *stmt_district,
                       "Consider the following statements about Uttarakhand:", "उत्तराखंड के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 45, "u_district")
    formats.statements(bank, rng, INSTITUTES, "The {a} is located at {b}.", "{ah} {bh} में स्थित है।",
                       "Consider the following statements about institutions in Uttarakhand:", "उत्तराखंड के संस्थानों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 15, "u_institutes")
    formats.statements(bank, rng, PEOPLE, "{a}: {b}.", "{ah}: {bh}।",
                       "Consider the following statements about personalities of Uttarakhand:", "उत्तराखंड के व्यक्तित्वों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 15, "u_people")
    formats.statements(bank, rng, CONFLUENCES, "{b} meet at {a}.", "{bh} {ah} में मिलती हैं।",
                       "Consider the following statements about river confluences in Uttarakhand:", "उत्तराखंड के नदी संगमों के संबंध में निम्नलिखित कथनों पर विचार कीजिए:", 12, "u_rivers")
    formats.match(bank, rng, GLACIERS, ("Glacier", "हिमनद"), ("River", "नदी"), 8, "u_glacier")
    formats.match(bank, rng, INSTITUTES, ("Institution", "संस्थान"), ("Location", "स्थान"), 12, "u_institutes")
    formats.match(bank, rng, PEOPLE, ("Person", "व्यक्ति"), ("Known for", "प्रसिद्धि"), 12, "u_people")
    formats.match(bank, rng, FAIRS, ("Fair", "मेला"), ("Place", "स्थान"), 8, "u_culture")
    formats.match(bank, rng, TRIBES, ("Tribe", "जनजाति"), ("Main area", "मुख्य क्षेत्र"), 5, "u_culture")
    formats.match(bank, rng, CONFLUENCES, ("Place", "स्थान"), ("Rivers meeting", "मिलने वाली नदियाँ"), 8, "u_rivers")
    formats.chronology(bank, rng, [(e, eh, int(y), y) for e, eh, y, _ in EVENTS], 20, "u_history")
    formats.not_in_group(bank, rng, place_rows + LAKES + GLACIERS_DISTRICT, "Which of the following is NOT in {b} district?",
                         "निम्नलिखित में से कौन-सा {bh} ज़िले में नहीं है?", 30, "u_district",
                         ("{o} is not in {b} district; the other three are.", "{oh} {bh} ज़िले में नहीं है; शेष तीनों हैं।"))
    by = lambda col: [(n, nh, c[col]) for n, nh, *c in [(r[0], r[1], r[2], r[3], r[4], r[5]) for r in CENSUS]]  # noqa: E731
    formats.ordered(bank, rng, by(0), "descending order of population (Census 2011)", "जनसंख्या के अवरोही क्रम (जनगणना 2011)", 10, "u_district", descending=True)
    formats.ordered(bank, rng, by(1), "descending order of population density (Census 2011)", "जनघनत्व के अवरोही क्रम (जनगणना 2011)", 10, "u_district", descending=True)
    formats.ordered(bank, rng, by(2), "descending order of sex ratio (Census 2011)", "लिंगानुपात के अवरोही क्रम (जनगणना 2011)", 10, "u_district", descending=True)
    formats.ordered(bank, rng, by(3), "ascending order of literacy rate (Census 2011)", "साक्षरता दर के आरोही क्रम (जनगणना 2011)", 10, "u_district")
    formats.assertion_reason(bank, rng, ASSERTIONS, "u_other")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("uk_deep", "Fact file: passes, glaciers, confluences, tribes", "तथ्य संग्रह: दर्रे, हिमनद, संगम, जनजातियाँ", [
        ("Passes", "दर्रे", [H("Pass", "दर्रा"), H("District", "ज़िला")], PASSES),
        ("Glaciers by district", "ज़िलेवार हिमनद", [H("Glacier", "हिमनद"), H("District", "ज़िला")], GLACIERS_DISTRICT),
        ("River confluences", "नदी संगम", [H("Place", "स्थान"), H("Rivers", "नदियाँ")], CONFLUENCES),
        ("Lakes", "झीलें", [H("Lake", "झील"), H("District", "ज़िला")], LAKES),
        ("Scheduled Tribes", "अनुसूचित जनजातियाँ", [H("Tribe", "जनजाति"), H("Main area", "मुख्य क्षेत्र")], TRIBES),
    ])
    bank.topic("uk_census", "Fact file: Census 2011 by district", "तथ्य संग्रह: ज़िलेवार जनगणना 2011", [
        ("District data (Census 2011)", "ज़िलेवार आँकड़े (जनगणना 2011)",
         [H("District", "ज़िला"), H("Population", "जनसंख्या"), H("Density /km²", "घनत्व /वर्ग किमी"), H("Sex ratio", "लिंगानुपात"), H("Literacy %", "साक्षरता %")],
         [(n, nh, f"{p:,}", f"{p:,}", str(d), str(d), str(s), str(s), str(lit), str(lit)) for n, nh, p, d, s, lit in CENSUS]),
    ])
    bank.topic("uk_history_deep", "Fact file: dynasties and movements", "तथ्य संग्रह: राजवंश एवं आंदोलन", [
        ("Dynasties", "राजवंश", [H("Question", "प्रश्न"), H("Answer", "उत्तर")],
         [(q.rstrip("?: "), qh.rstrip("?: "), a if isinstance(a, str) else a[0], a if isinstance(a, str) else a[1]) for q, qh, a, *_ in DYNASTY_FACTS]),
        ("Movements", "आंदोलन", [H("Question", "प्रश्न"), H("Answer", "उत्तर")],
         [(q.rstrip("?: "), qh.rstrip("?: "), a if isinstance(a, str) else a[0], a if isinstance(a, str) else a[1]) for q, qh, a, *_ in MOVEMENT_FACTS]),
    ])
