"""Uttarakhand GK from fact tables (same facts as the study notes)."""
from .common import Bank, new_rng
from . import current_affairs
from .uk_districts import DISTRICTS, add_questions

D = {  # district: (en, hi)
    "dd": ("Dehradun", "देहरादून"), "hw": ("Haridwar", "हरिद्वार"), "th": ("Tehri Garhwal", "टिहरी गढ़वाल"),
    "uk": ("Uttarkashi", "उत्तरकाशी"), "ch": ("Chamoli", "चमोली"), "rp": ("Rudraprayag", "रुद्रप्रयाग"),
    "pg": ("Pauri Garhwal", "पौड़ी गढ़वाल"), "nt": ("Nainital", "नैनीताल"), "al": ("Almora", "अल्मोड़ा"),
    "pt": ("Pithoragarh", "पिथौरागढ़"), "bg": ("Bageshwar", "बागेश्वर"), "cp": ("Champawat", "चंपावत"),
    "us": ("Udham Singh Nagar", "ऊधमसिंह नगर"),
}

PLACES = [  # place (en, hi), district key
    ("Kedarnath", "केदारनाथ", "rp"), ("Badrinath", "बद्रीनाथ", "ch"), ("Gangotri", "गंगोत्री", "uk"), ("Yamunotri", "यमुनोत्री", "uk"),
    ("Hemkund Sahib", "हेमकुंड साहिब", "ch"), ("Valley of Flowers", "फूलों की घाटी", "ch"), ("Auli", "औली", "ch"), ("Joshimath", "जोशीमठ", "ch"),
    ("Gairsain", "गैरसैंण", "ch"), ("Mussoorie", "मसूरी", "dd"), ("Chakrata", "चकराता", "dd"), ("Kalsi", "कालसी", "dd"),
    ("Rishikesh", "ऋषिकेश", "dd"), ("Har Ki Pauri", "हर की पैड़ी", "hw"), ("Roorkee", "रुड़की", "hw"), ("Piran Kaliyar", "पिरान कलियर", "hw"),
    ("Lansdowne", "लैंसडौन", "pg"), ("Srinagar (Garhwal)", "श्रीनगर (गढ़वाल)", "pg"), ("Kotdwar", "कोटद्वार", "pg"), ("Devprayag", "देवप्रयाग", "th"),
    ("New Tehri", "नई टिहरी", "th"), ("Dhanaulti", "धनौल्टी", "th"), ("Bhimtal", "भीमताल", "nt"), ("Haldwani", "हल्द्वानी", "nt"),
    ("Ramnagar", "रामनगर", "nt"), ("Kainchi Dham", "कैंची धाम", "nt"), ("Ranikhet", "रानीखेत", "al"), ("Jageshwar", "जागेश्वर", "al"),
    ("Binsar", "बिनसर", "al"), ("Dwarahat", "द्वाराहाट", "al"), ("Kausani", "कौसानी", "bg"), ("Baijnath", "बैजनाथ", "bg"),
    ("Pindari Glacier", "पिंडारी हिमनद", "bg"), ("Munsiyari", "मुनस्यारी", "pt"), ("Dharchula", "धारचूला", "pt"), ("Askot", "अस्कोट", "pt"),
    ("Jauljibi", "जौलजीबी", "pt"), ("Patal Bhuvaneshwar", "पाताल भुवनेश्वर", "pt"), ("Lohaghat", "लोहाघाट", "cp"), ("Devidhura", "देवीधुरा", "cp"),
    ("Purnagiri", "पूर्णागिरि", "cp"), ("Mayawati Ashram", "मायावती आश्रम", "cp"), ("Rudrapur", "रुद्रपुर", "us"), ("Pantnagar", "पंतनगर", "us"),
    ("Kashipur", "काशीपुर", "us"), ("Khatima", "खटीमा", "us"), ("Nanakmatta", "नानकमत्ता", "us"), ("Sitarganj", "सितारगंज", "us"),
    ("Tungnath", "तुंगनाथ", "rp"), ("Guptkashi", "गुप्तकाशी", "rp"), ("Ukhimath", "ऊखीमठ", "rp"), ("Deoria Tal", "देवरिया ताल", "rp"),
    ("Harsil", "हर्षिल", "uk"), ("Barkot", "बड़कोट", "uk"), ("Dodital", "डोडीताल", "uk"), ("Roopkund", "रूपकुंड", "ch"),
    ("Karnaprayag", "कर्णप्रयाग", "ch"), ("Gauchar", "गौचर", "ch"), ("Gopeshwar", "गोपेश्वर", "ch"), ("Almora town", "अल्मोड़ा नगर", "al"),
]

INSTITUTES = [
    ("Forest Research Institute", "वन अनुसंधान संस्थान", "Dehradun", "देहरादून"),
    ("Indian Military Academy", "भारतीय सैन्य अकादमी", "Dehradun", "देहरादून"),
    ("Wildlife Institute of India", "भारतीय वन्यजीव संस्थान", "Dehradun", "देहरादून"),
    ("Wadia Institute of Himalayan Geology", "वाडिया हिमालय भूविज्ञान संस्थान", "Dehradun", "देहरादून"),
    ("Survey of India (headquarters)", "भारतीय सर्वेक्षण विभाग (मुख्यालय)", "Dehradun", "देहरादून"),
    ("IIT Roorkee", "आईआईटी रुड़की", "Roorkee", "रुड़की"),
    ("Central Building Research Institute", "केंद्रीय भवन अनुसंधान संस्थान", "Roorkee", "रुड़की"),
    ("Nehru Institute of Mountaineering", "नेहरू पर्वतारोहण संस्थान", "Uttarkashi", "उत्तरकाशी"),
    ("Lal Bahadur Shastri National Academy of Administration", "लाल बहादुर शास्त्री राष्ट्रीय प्रशासन अकादमी", "Mussoorie", "मसूरी"),
    ("G.B. Pant University of Agriculture and Technology", "गो.ब. पंत कृषि एवं प्रौद्योगिकी विश्वविद्यालय", "Pantnagar", "पंतनगर"),
    ("ARIES observatory (astronomy research)", "एरीज़ वेधशाला (खगोल अनुसंधान)", "Nainital", "नैनीताल"),
    ("IIM Kashipur", "आईआईएम काशीपुर", "Kashipur", "काशीपुर"),
    ("AIIMS Rishikesh", "एम्स ऋषिकेश", "Rishikesh", "ऋषिकेश"),
    ("THDC (Tehri Hydro Development Corporation) headquarters", "टीएचडीसी (टिहरी जलविद्युत विकास निगम) मुख्यालय", "Rishikesh", "ऋषिकेश"),
    ("Uttarakhand High Court", "उत्तराखंड उच्च न्यायालय", "Nainital", "नैनीताल"),
    ("Uttarakhand Public Service Commission (UKPSC)", "उत्तराखंड लोक सेवा आयोग (UKPSC)", "Haridwar", "हरिद्वार"),
    ("Garhwal Rifles Regimental Centre", "गढ़वाल राइफल्स रेजिमेंटल केंद्र", "Lansdowne", "लैंसडौन"),
    ("Kumaon Regimental Centre", "कुमाऊँ रेजिमेंटल केंद्र", "Ranikhet", "रानीखेत"),
]

PRAYAG = [("Vishnuprayag", "विष्णुप्रयाग", "Dhauliganga", "धौलीगंगा"), ("Nandprayag", "नंदप्रयाग", "Nandakini", "नंदाकिनी"),
          ("Karnaprayag", "कर्णप्रयाग", "Pindar", "पिंडर"), ("Rudraprayag", "रुद्रप्रयाग", "Mandakini", "मंदाकिनी"),
          ("Devprayag", "देवप्रयाग", "Bhagirathi", "भागीरथी")]

PARKS = [("Jim Corbett National Park", "जिम कॉर्बेट राष्ट्रीय उद्यान", "1936", "1936"), ("Nanda Devi National Park", "नंदा देवी राष्ट्रीय उद्यान", "1982", "1982"),
         ("Rajaji National Park", "राजाजी राष्ट्रीय उद्यान", "1983", "1983"), ("Gangotri National Park", "गंगोत्री राष्ट्रीय उद्यान", "1989", "1989"),
         ("Govind National Park", "गोविंद राष्ट्रीय उद्यान", "1990", "1990")]

GLACIERS = [("Gangotri glacier", "गंगोत्री हिमनद", "Bhagirathi", "भागीरथी"), ("Milam glacier", "मिलम हिमनद", "Gori Ganga", "गोरी गंगा"),
            ("Satopanth glacier", "सतोपंथ हिमनद", "Alaknanda", "अलकनंदा"), ("Chorabari glacier", "चोराबाड़ी हिमनद", "Mandakini", "मंदाकिनी"),
            ("Khatling glacier", "खतलिंग हिमनद", "Bhilangana", "भिलंगना"), ("Pindari glacier", "पिंडारी हिमनद", "Pindar", "पिंडर"),
            ("Yamunotri (Champasar) glacier", "यमुनोत्री (चंपासर) हिमनद", "Yamuna", "यमुना")]

FAIRS = [("Kumbh Mela", "कुंभ मेला", "Haridwar", "हरिद्वार"), ("Uttarayani fair", "उत्तरायणी मेला", "Bageshwar", "बागेश्वर"),
         ("Bagwal (stone-throwing ritual)", "बग्वाल (पत्थर युद्ध)", "Devidhura", "देवीधुरा"), ("Jauljibi fair", "जौलजीबी मेला", "Pithoragarh", "पिथौरागढ़"),
         ("Gauchar fair", "गौचर मेला", "Chamoli", "चमोली"), ("Magh Mela", "माघ मेला", "Uttarkashi", "उत्तरकाशी"),
         ("Nanda Devi Raj Jat (starting point)", "नंदा देवी राजजात (आरंभ स्थल)", "Nauti", "नौटी")]

PEOPLE = [
    ("Badri Datt Pandey", "बद्रीदत्त पांडे", "Led the Kuli Begar movement ('Kumaon Kesari')", "कुली बेगार आंदोलन के नेता ('कुमाऊँ केसरी')"),
    ("Chandra Singh Garhwali", "चंद्र सिंह गढ़वाली", "Hero of the Peshawar incident, 1930", "पेशावर कांड (1930) के नायक"),
    ("Sri Dev Suman", "श्रीदेव सुमन", "Died on hunger strike in Tehri jail, 1944", "1944 में टिहरी जेल में अनशन के दौरान निधन"),
    ("Gaura Devi", "गौरा देवी", "Led Reni village women in Chipko, 1974", "1974 में चिपको में रैणी की महिलाओं का नेतृत्व"),
    ("Chandi Prasad Bhatt", "चंडी प्रसाद भट्ट", "Chipko leader; Ramon Magsaysay Award 1982", "चिपको नेता; रेमन मैग्सेसे पुरस्कार 1982"),
    ("Sunderlal Bahuguna", "सुंदरलाल बहुगुणा", "Chipko and anti-Tehri-dam campaigner", "चिपको एवं टिहरी बाँध विरोधी अभियान"),
    ("Kalyan Singh Rawat", "कल्याण सिंह रावत", "Started the Maiti movement", "मैती आंदोलन के प्रणेता"),
    ("Indramani Badoni", "इंद्रमणि बडोनी", "Called the 'Gandhi of Uttarakhand'", "'उत्तराखंड के गांधी'"),
    ("Govind Ballabh Pant", "गोविंद बल्लभ पंत", "First Chief Minister of Uttar Pradesh; Bharat Ratna 1957", "उत्तर प्रदेश के प्रथम मुख्यमंत्री; भारत रत्न 1957"),
    ("Sumitranandan Pant", "सुमित्रानंदन पंत", "First Hindi writer to win the Jnanpith (1968)", "ज्ञानपीठ पाने वाले पहले हिंदी साहित्यकार (1968)"),
    ("Bachendri Pal", "बछेंद्री पाल", "First Indian woman to climb Everest (1984)", "एवरेस्ट पर चढ़ने वाली पहली भारतीय महिला (1984)"),
    ("Nain Singh Rawat", "नैन सिंह रावत", "19th-century explorer who mapped Tibet", "19वीं सदी के अन्वेषक, तिब्बत का मानचित्रण"),
    ("Jaswant Singh Rawat", "जसवंत सिंह रावत", "Garhwal Rifles hero of the 1962 war", "1962 युद्ध के गढ़वाल राइफल्स नायक"),
    ("Teelu Rauteli", "तीलू रौतेली", "Legendary young warrior woman of Garhwal", "गढ़वाल की पौराणिक युवा वीरांगना"),
    ("Mola Ram", "मोलाराम", "Painter of the Garhwal school", "गढ़वाल चित्रशैली के चित्रकार"),
    ("Narendra Singh Negi", "नरेंद्र सिंह नेगी", "Leading Garhwali folk singer", "प्रमुख गढ़वाली लोकगायक"),
    ("Bipin Rawat", "बिपिन रावत", "India's first Chief of Defence Staff", "भारत के प्रथम चीफ़ ऑफ़ डिफ़ेंस स्टाफ़"),
    ("Shivani (Gaura Pant)", "शिवानी (गौरा पंत)", "Popular Hindi novelist", "लोकप्रिय हिंदी उपन्यासकार"),
    ("Nityanand Swami", "नित्यानंद स्वामी", "First Chief Minister of Uttarakhand", "उत्तराखंड के प्रथम मुख्यमंत्री"),
    ("Surjit Singh Barnala", "सुरजीत सिंह बरनाला", "First Governor of Uttarakhand", "उत्तराखंड के प्रथम राज्यपाल"),
]

EVENTS = [
    ("Kuli Begar movement", "कुली बेगार आंदोलन", "1921", "1921"), ("Peshawar incident", "पेशावर कांड", "1930", "1930"),
    ("Kumaon Parishad formed", "कुमाऊँ परिषद का गठन", "1916", "1916"), ("Death of Sri Dev Suman", "श्रीदेव सुमन का निधन", "1944", "1944"),
    ("Tehri state merged with India", "टिहरी रियासत का भारत में विलय", "1949", "1949"), ("Uttarakhand Kranti Dal founded", "उत्तराखंड क्रांति दल की स्थापना", "1979", "1979"),
    ("Khatima and Mussoorie firings", "खटीमा एवं मसूरी गोलीकांड", "1994", "1994"), ("Formation of Uttarakhand", "उत्तराखंड का गठन", "2000", "2000"),
    ("Name changed from Uttaranchal to Uttarakhand", "नाम उत्तरांचल से उत्तराखंड", "2007", "2007"), ("Gaura Devi's stand at Reni (Chipko)", "रैणी में गौरा देवी का प्रतिरोध (चिपको)", "1974", "1974"),
    ("Sanskrit made second official language", "संस्कृत द्वितीय राजभाषा बनी", "2010", "2010"), ("Kedarnath disaster", "केदारनाथ आपदा", "2013", "2013"),
    ("Gairsain declared summer capital", "गैरसैंण ग्रीष्मकालीन राजधानी घोषित", "2020", "2020"), ("Gorkha conquest of Garhwal", "गोरखाओं द्वारा गढ़वाल विजय", "1804", "1804"),
    ("Gorkha conquest of Kumaon", "गोरखाओं द्वारा कुमाऊँ विजय", "1790", "1790"), ("Treaty of Sugauli", "सुगौली संधि", "1815", "1815"),
    ("Uniform Civil Code implemented", "समान नागरिक संहिता लागू", "2025", "2025"), ("Jim Corbett National Park set up", "जिम कॉर्बेट राष्ट्रीय उद्यान की स्थापना", "1936", "1936"),
]

MISC = [  # (question en, question hi, answer, wrong list, explanation en, hi)
    ("Which lake is the largest in Kumaon?", "कुमाऊँ की सबसे बड़ी झील कौन-सी है?", ("Bhimtal", "भीमताल"),
     [("Naini Lake", "नैनी झील"), ("Sattal", "सातताल"), ("Naukuchiatal", "नौकुचियाताल")], "Bhimtal is the largest lake in Kumaon.", "भीमताल कुमाऊँ की सबसे बड़ी झील है।"),
    ("Which lake is known as the 'mystery lake' with ancient skeletons?", "प्राचीन कंकालों वाली 'रहस्यमयी झील' कौन-सी है?", ("Roopkund", "रूपकुंड"),
     [("Dodital", "डोडीताल"), ("Deoria Tal", "देवरिया ताल"), ("Hemkund", "हेमकुंड")], "Roopkund in Chamoli.", "चमोली का रूपकुंड।"),
    ("Which is the largest Scheduled Tribe of Uttarakhand?", "उत्तराखंड की सबसे बड़ी अनुसूचित जनजाति कौन-सी है?", ("Tharu", "थारू"),
     [("Raji", "राजी"), ("Bhotia", "भोटिया"), ("Buksa", "बुक्सा")], "Tharu is the largest; Raji the smallest.", "थारू सबसे बड़ी; राजी सबसे छोटी।"),
    ("Which is the smallest Scheduled Tribe of Uttarakhand?", "उत्तराखंड की सबसे छोटी अनुसूचित जनजाति कौन-सी है?", ("Raji", "राजी"),
     [("Tharu", "थारू"), ("Jaunsari", "जौनसारी"), ("Buksa", "बुक्सा")], "Raji (Van Rawat) of Pithoragarh.", "पिथौरागढ़ के राजी (वनरावत)।"),
    ("Jaunsari people live mainly in which area?", "जौनसारी लोग मुख्यतः किस क्षेत्र में रहते हैं?", ("Jaunsar-Bawar, Dehradun", "जौनसार-बावर, देहरादून"),
     [("Terai, Udham Singh Nagar", "तराई, ऊधमसिंह नगर"), ("Johar valley, Pithoragarh", "जोहार घाटी, पिथौरागढ़"), ("Niti valley, Chamoli", "नीती घाटी, चमोली")], "Jaunsar-Bawar is in Dehradun district.", "जौनसार-बावर देहरादून ज़िले में है।"),
    ("Chholiya is a folk dance of which region?", "छोलिया किस क्षेत्र का लोकनृत्य है?", ("Kumaon", "कुमाऊँ"),
     [("Jaunsar", "जौनसार"), ("Terai", "तराई"), ("Tehri", "टिहरी")], "Chholiya is Kumaon's sword dance.", "छोलिया कुमाऊँ का तलवार नृत्य है।"),
    ("Barada Nati is a folk dance of which area?", "बराड़ा नाटी किस क्षेत्र का लोकनृत्य है?", ("Jaunsar", "जौनसार"),
     [("Kumaon", "कुमाऊँ"), ("Terai", "तराई"), ("Johar", "जोहार")], "Barada Nati belongs to Jaunsar-Bawar.", "बराड़ा नाटी जौनसार-बावर का नृत्य है।"),
    ("Aipan is a traditional art form of:", "ऐपण किसकी पारंपरिक कला है?", ("Kumaon (floor and wall art)", "कुमाऊँ (भूमि एवं भित्ति चित्रण)"),
     [("Garhwal (wood carving)", "गढ़वाल (काष्ठ नक्काशी)"), ("Jaunsar (weaving)", "जौनसार (बुनाई)"), ("Terai (pottery)", "तराई (मिट्टी के बर्तन)")], "Aipan is drawn on floors and walls in Kumaon.", "ऐपण कुमाऊँ में भूमि एवं दीवारों पर बनाई जाती है।"),
    ("Phool Dei is celebrated in which month?", "फूलदेई किस माह में मनाया जाता है?", ("Chaitra", "चैत्र"),
     [("Shravan", "श्रावण"), ("Kartik", "कार्तिक"), ("Magh", "माघ")], "Phool Dei falls on the first day of Chaitra.", "फूलदेई चैत्र के पहले दिन मनाया जाता है।"),
    ("Egas Bagwal is celebrated how many days after Diwali?", "इगास बग्वाल दीवाली के कितने दिन बाद मनाया जाता है?", ("11", "11"),
     [("5", "5"), ("15", "15"), ("21", "21")], "Egas is Garhwal's Diwali, 11 days after Diwali.", "इगास, दीवाली के 11 दिन बाद गढ़वाल की दीवाली है।"),
    ("Which pass in Pithoragarh is on the Kailash Mansarovar route?", "पिथौरागढ़ का कौन-सा दर्रा कैलाश मानसरोवर मार्ग पर है?", ("Lipulekh", "लिपुलेख"),
     [("Mana", "माणा"), ("Niti", "नीती"), ("Rohtang", "रोहतांग")], "Lipulekh pass, Pithoragarh.", "लिपुलेख दर्रा, पिथौरागढ़।"),
    ("Which is the second-highest peak of Uttarakhand?", "उत्तराखंड की दूसरी सबसे ऊँची चोटी कौन-सी है?", ("Kamet", "कामेट"),
     [("Trishul", "त्रिशूल"), ("Panchachuli", "पंचाचूली"), ("Bandarpunch", "बंदरपूँछ")], "Kamet (7,756 m) after Nanda Devi.", "नंदा देवी के बाद कामेट (7,756 मी.)।"),
    ("Which river is the largest tributary of the Yamuna in Uttarakhand?", "उत्तराखंड में यमुना की सबसे बड़ी सहायक नदी कौन-सी है?", ("Tons", "टौंस"),
     [("Kosi", "कोसी"), ("Pindar", "पिंडर"), ("Ramganga", "रामगंगा")], "The Tons joins the Yamuna near Kalsi.", "टौंस कालसी के पास यमुना में मिलती है।"),
    ("Where does the Gori Ganga meet the Kali river?", "गोरी गंगा, काली नदी से कहाँ मिलती है?", ("Jauljibi", "जौलजीबी"),
     [("Tanakpur", "टनकपुर"), ("Dharchula", "धारचूला"), ("Pancheshwar", "पंचेश्वर")], "At Jauljibi, Pithoragarh.", "जौलजीबी, पिथौरागढ़ में।"),
    ("The Ramganga dam is at:", "रामगंगा बाँध कहाँ है?", ("Kalagarh", "कालागढ़"),
     [("Koteshwar", "कोटेश्वर"), ("Maneri", "मनेरी"), ("Tanakpur", "टनकपुर")], "Ramganga dam at Kalagarh.", "रामगंगा बाँध कालागढ़ में।"),
    ("The capital of the Chand rulers was first at:", "चंद शासकों की पहली राजधानी कहाँ थी?", ("Champawat", "चंपावत"),
     [("Almora", "अल्मोड़ा"), ("Baijnath", "बैजनाथ"), ("Srinagar", "श्रीनगर")], "Champawat, later Almora.", "चंपावत, बाद में अल्मोड़ा।"),
    ("Which dynasty united the 52 garhs of Garhwal?", "गढ़वाल के 52 गढ़ों को किस राजवंश ने एक किया?", ("Panwar (Parmar)", "पंवार (परमार)"),
     [("Chand", "चंद"), ("Katyuri", "कत्यूरी"), ("Kuninda", "कुणिंद")], "Ajay Pal of the Panwar dynasty.", "पंवार वंश के अजयपाल।"),
    ("The early capital of the Katyuri dynasty was at:", "कत्यूरी राजवंश की प्रारंभिक राजधानी कहाँ थी?", ("Kartikeyapura (Joshimath)", "कार्तिकेयपुर (जोशीमठ)"),
     [("Champawat", "चंपावत"), ("Devalgarh", "देवलगढ़"), ("Tehri", "टिहरी")], "Later moved to Baijnath.", "बाद में बैजनाथ।"),
    ("Ashoka's rock edict in Uttarakhand is at:", "उत्तराखंड में अशोक का शिलालेख कहाँ है?", ("Kalsi", "कालसी"),
     [("Lakhamandal", "लाखामंडल"), ("Jageshwar", "जागेश्वर"), ("Baijnath", "बैजनाथ")], "Kalsi, Dehradun district.", "कालसी, देहरादून ज़िला।"),
    ("Which committee recommended Gairsain as capital in 1994?", "1994 में किस समिति ने गैरसैंण को राजधानी बनाने की संस्तुति की?", ("Kaushik Committee", "कौशिक समिति"),
     [("Dixit Commission", "दीक्षित आयोग"), ("Sarkaria Commission", "सरकारिया आयोग"), ("Mandal Commission", "मंडल आयोग")], "The Kaushik Committee (1994).", "कौशिक समिति (1994)।"),
    ("How many Assembly seats are reserved for Scheduled Castes in Uttarakhand?", "उत्तराखंड विधानसभा में अनुसूचित जाति हेतु कितनी सीटें आरक्षित हैं?", ("13", "13"),
     [("2", "2"), ("10", "10"), ("15", "15")], "13 SC and 2 ST seats out of 70.", "70 में से 13 अ.जा. एवं 2 अ.ज.जा. सीटें।"),
    ("Which Lok Sabha seat of Uttarakhand is reserved for SC?", "उत्तराखंड की कौन-सी लोकसभा सीट अनुसूचित जाति हेतु आरक्षित है?", ("Almora", "अल्मोड़ा"),
     [("Tehri Garhwal", "टिहरी गढ़वाल"), ("Haridwar", "हरिद्वार"), ("Garhwal", "गढ़वाल")], "Almora is the SC-reserved seat.", "अल्मोड़ा अ.जा. आरक्षित सीट है।"),
    ("What is the headquarters of Chamoli district?", "चमोली ज़िले का मुख्यालय कहाँ है?", ("Gopeshwar", "गोपेश्वर"),
     [("Joshimath", "जोशीमठ"), ("Karnaprayag", "कर्णप्रयाग"), ("Gairsain", "गैरसैंण")], "Gopeshwar.", "गोपेश्वर।"),
    ("What is the headquarters of Udham Singh Nagar district?", "ऊधमसिंह नगर ज़िले का मुख्यालय कहाँ है?", ("Rudrapur", "रुद्रपुर"),
     [("Kashipur", "काशीपुर"), ("Khatima", "खटीमा"), ("Haldwani", "हल्द्वानी")], "Rudrapur.", "रुद्रपुर।"),
    ("What is the headquarters of Tehri Garhwal district?", "टिहरी गढ़वाल ज़िले का मुख्यालय कहाँ है?", ("New Tehri", "नई टिहरी"),
     [("Chamba", "चंबा"), ("Devprayag", "देवप्रयाग"), ("Narendranagar", "नरेंद्रनगर")], "New Tehri.", "नई टिहरी।"),
    ("Which division has its headquarters at Pauri?", "किस मंडल का मुख्यालय पौड़ी है?", ("Garhwal", "गढ़वाल"),
     [("Kumaon", "कुमाऊँ"), ("Terai", "तराई"), ("Jaunsar", "जौनसार")], "Garhwal – Pauri; Kumaon – Nainital.", "गढ़वाल – पौड़ी; कुमाऊँ – नैनीताल।"),
    ("Udham Singh Nagar district was created in:", "ऊधमसिंह नगर ज़िला कब बना?", ("1995", "1995"),
     [("1997", "1997"), ("2000", "2000"), ("1960", "1960")], "1995; Rudraprayag, Bageshwar and Champawat in 1997.", "1995; रुद्रप्रयाग, बागेश्वर एवं चंपावत 1997 में।"),
    ("Which district of Uttarakhand has the largest population?", "उत्तराखंड का सर्वाधिक जनसंख्या वाला ज़िला कौन-सा है?", ("Haridwar", "हरिद्वार"),
     [("Dehradun", "देहरादून"), ("Nainital", "नैनीताल"), ("Udham Singh Nagar", "ऊधमसिंह नगर")], "Haridwar (Census 2011).", "हरिद्वार (जनगणना 2011)।"),
    ("Uttarakhand's sex ratio in the 2011 Census was:", "2011 की जनगणना में उत्तराखंड का लिंगानुपात कितना था?", ("963", "963"),
     [("940", "940"), ("918", "918"), ("1,000", "1,000")], "963 females per 1,000 males.", "प्रति 1,000 पुरुषों पर 963 महिलाएँ।"),
    ("Which state borders Uttarakhand to the north-west?", "उत्तर-पश्चिम में उत्तराखंड की सीमा किस राज्य से लगती है?", ("Himachal Pradesh", "हिमाचल प्रदेश"),
     [("Haryana", "हरियाणा"), ("Punjab", "पंजाब"), ("Uttar Pradesh", "उत्तर प्रदेश")], "Himachal Pradesh to the north-west, UP to the south.", "उत्तर-पश्चिम में हिमाचल, दक्षिण में उ.प्र.।"),
    ("Uttarakhand's first Ramsar site (2020) is:", "उत्तराखंड का पहला रामसर स्थल (2020) कौन-सा है?", ("Asan Conservation Reserve", "आसन संरक्षण आरक्षित क्षेत्र"),
     [("Naini Lake", "नैनी झील"), ("Tehri Lake", "टिहरी झील"), ("Bhimtal", "भीमताल")], "Asan Conservation Reserve, Dehradun.", "आसन संरक्षण आरक्षित क्षेत्र, देहरादून।"),
    ("Which movement involves couples planting a tree at their wedding?", "किस आंदोलन में वर-वधू विवाह पर पेड़ लगाते हैं?", ("Maiti", "मैती"),
     [("Chipko", "चिपको"), ("Beej Bachao", "बीज बचाओ"), ("Paani Rakho", "पानी राखो")], "Maiti movement of Kalyan Singh Rawat.", "कल्याण सिंह रावत का मैती आंदोलन।"),
]


def build():
    rng = new_rng("uk_gk")
    bank = Bank("uk_gk", "gukg")
    rows = [(p, ph, D[k][0], D[k][1]) for p, ph, k in PLACES]
    bank.area = "u_district"
    bank.pairs(rng, rows, "{a} is in which district?", "{ah} किस ज़िले में है?", "{a} is in {b} district.", "{ah} {bh} ज़िले में है।")
    for key, (den, dhi) in D.items():
        inside = [(p, ph) for p, ph, k in PLACES if k == key]
        outside = [(p, ph) for p, ph, k in PLACES if k != key]
        for p, ph in inside[:3]:
            bank.area = "u_district"
            bank.add(rng, f"Which of these is in {den} district?", f"इनमें से कौन-सा {dhi} ज़िले में है?", (p, ph), outside,
                     f"{p} is in {den} district.", f"{ph} {dhi} ज़िले में है।")
    bank.area = "u_institutes"
    bank.pairs(rng, INSTITUTES, "Where is the {a} located?", "{ah} कहाँ स्थित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "u_rivers"
    bank.pairs(rng, PRAYAG, "Which river joins the Alaknanda at {a}?", "{ah} में कौन-सी नदी अलकनंदा से मिलती है?")
    bank.area = "u_rivers"
    bank.reverse_pairs(rng, PRAYAG, "At which Prayag does the {b} join the Alaknanda?", "{bh} किस प्रयाग में अलकनंदा से मिलती है?")
    bank.area = "u_parks"
    bank.pairs(rng, PARKS, "In which year was {a} established?", "{ah} किस वर्ष स्थापित हुआ?")
    bank.area = "u_glacier"
    bank.pairs(rng, GLACIERS, "The {a} is the source of which river?", "{ah} किस नदी का स्रोत है?")
    bank.area = "u_culture"
    bank.pairs(rng, FAIRS, "Where is the {a} held?", "{ah} कहाँ आयोजित होता है?")
    bank.area = "u_people"
    bank.pairs(rng, PEOPLE, "{a} is known for:", "{ah} किसके लिए प्रसिद्ध हैं?")
    bank.area = "u_people"
    bank.reverse_pairs(rng, PEOPLE, "Who is described here: {b}?", "यहाँ किसका वर्णन है: {bh}?")
    bank.area = "u_history"
    bank.pairs(rng, EVENTS, "In which year did this happen: {a}?", "यह किस वर्ष हुआ: {ah}?")
    for q_en, q_hi, ans, wrong, e_en, e_hi in MISC:
        bank.area = "u_other"
        bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi)

    # Deeper, exam-style Uttarakhand questions (passes, census, dynasties, formats).
    from . import uk_gk_deep  # noqa: PLC0415 (imports this module's tables)
    uk_gk_deep.add(bank, rng)

    # District-wise GK (13 district profiles) and the current-affairs capsule.
    add_questions(bank, rng)
    current_affairs.add_questions(bank, rng)
    names = {d["en"]: d["id"] for d in DISTRICTS}
    for q in bank.items:  # tag older district questions with their district
        if q.get("area") == "u_district" and "district" not in q:
            ans = q["options"][q["answer"]]["en"]
            hit = names.get(ans) or next((i for n, i in names.items() if f"in {n} district" in q["explanation"]["en"]), None)
            if hit:
                q["district"] = hit

    H = lambda en, hi: (en, hi)  # noqa: E731
    by_district = [(den, dhi, ", ".join(p for p, _, k in PLACES if k == key), ", ".join(ph for _, ph, k in PLACES if k == key))
                   for key, (den, dhi) in D.items()]
    bank.topic("uk_places", "Fact file: places by district", "तथ्य संग्रह: ज़िलेवार प्रमुख स्थान",
               [("Important places in each district", "प्रत्येक ज़िले के प्रमुख स्थान", [H("District", "ज़िला"), H("Places", "स्थान")], by_district)])
    bank.topic("uk_institutes", "Fact file: institutions, rivers & parks", "तथ्य संग्रह: संस्थान, नदियाँ एवं उद्यान", [
        ("Institutions and their location", "संस्थान एवं स्थान", [H("Institution", "संस्थान"), H("Location", "स्थान")], INSTITUTES),
        ("Panch Prayag", "पंचप्रयाग", [H("Prayag", "प्रयाग"), H("River joining the Alaknanda", "अलकनंदा से मिलने वाली नदी")], PRAYAG),
        ("Glaciers and the rivers they feed", "हिमनद एवं उनसे निकलने वाली नदियाँ", [H("Glacier", "हिमनद"), H("River", "नदी")], GLACIERS),
        ("National parks – year established", "राष्ट्रीय उद्यान – स्थापना वर्ष", [H("Park", "उद्यान"), H("Year", "वर्ष")], PARKS),
    ])
    bank.topic("uk_people_events", "Fact file: personalities, fairs & timeline", "तथ्य संग्रह: व्यक्तित्व, मेले एवं समयरेखा", [
        ("Personalities", "व्यक्तित्व", [H("Person", "व्यक्ति"), H("Known for", "प्रसिद्धि")], PEOPLE),
        ("Fairs and where they are held", "मेले एवं स्थान", [H("Fair", "मेला"), H("Place", "स्थान")], FAIRS),
        ("Timeline", "समयरेखा", [H("Year", "वर्ष"), H("Event", "घटना")],
         [(y, y, e, eh) for e, eh, y, _ in sorted(EVENTS, key=lambda r: int(r[2]))]),
    ])
    bank.topic("uk_quick", "Fact file: quick revision Q&A", "तथ्य संग्रह: त्वरित पुनरावृत्ति प्रश्नोत्तर", [
        ("One-line facts", "एक-पंक्ति तथ्य", [H("Question", "प्रश्न"), H("Answer", "उत्तर")],
         [(q, qh, a[0], a[1]) for q, qh, a, _, _, _ in MISC]),
    ])
    return bank
