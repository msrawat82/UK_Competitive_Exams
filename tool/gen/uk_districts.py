"""District-wise Uttarakhand GK: one profile per district (13), used for the
district screen (assets/content/districts.json) and for district questions.

Census 2011 figures (population, density, sex ratio = females per 1,000
males, literacy %) and areas follow the Census of India district tables;
formation dates are given only where they are well documented.
Each item is (name en, name hi, note en, note hi).
"""

DISTRICTS = [
    {
        "id": "dehradun", "en": "Dehradun", "hi": "देहरादून", "division": "garhwal",
        "hq": ("Dehradun", "देहरादून"), "formed": None,
        "area": 3088, "population": 1696694, "density": 549, "sex_ratio": 902, "literacy": 84.25,
        "borders": ("Himachal Pradesh (west) and Uttar Pradesh (south)", "हिमाचल प्रदेश (पश्चिम) एवं उत्तर प्रदेश (दक्षिण)"),
        "rivers": [("Yamuna", "यमुना"), ("Tons", "टोंस"), ("Asan", "आसन"), ("Song", "सौंग"), ("Ganga (Rishikesh)", "गंगा (ऋषिकेश)")],
        "places": [
            ("Mussoorie", "मसूरी", "'Queen of the Hills'; LBSNAA trains IAS officers here", "'पहाड़ों की रानी'; यहाँ लाल बहादुर शास्त्री राष्ट्रीय प्रशासन अकादमी है"),
            ("Rishikesh", "ऋषिकेश", "Yoga capital; Lakshman Jhula and Ram Jhula", "योग राजधानी; लक्ष्मण झूला एवं राम झूला"),
            ("Kalsi", "कालसी", "Rock edict of Emperor Ashoka", "सम्राट अशोक का शिलालेख"),
            ("Lakhamandal", "लाखामंडल", "Ancient Shiva temple linked with the Mahabharata", "महाभारत से जुड़ा प्राचीन शिव मंदिर"),
            ("Chakrata", "चकराता", "Cantonment town in Jaunsar-Bawar", "जौनसार-बावर का छावनी नगर"),
            ("Sahastradhara", "सहस्त्रधारा", "Sulphur springs near Dehradun", "देहरादून के पास गंधक युक्त जलधाराएँ"),
            ("Tapkeshwar Temple", "टपकेश्वर मंदिर", "Cave temple of Shiva on the Tons (Tamsa) stream", "टौंस (तमसा) धारा पर गुफा शिव मंदिर"),
            ("Asan Wetland", "आसन आर्द्रभूमि", "Asan Conservation Reserve – Uttarakhand's first Ramsar site (2020)", "आसन संरक्षण आरक्षित क्षेत्र – उत्तराखंड का पहला रामसर स्थल (2020)"),
        ],
        "fairs": [
            ("Jhanda Mela", "झंडा मेला", "Held at Guru Ram Rai Darbar, Dehradun, after Holi", "होली के बाद गुरु राम राय दरबार, देहरादून में"),
            ("Bissu Mela", "बिस्सू मेला", "Spring fair of the Jaunsari people", "जौनसारी लोगों का बसंत मेला"),
        ],
        "institutions": [
            ("Forest Research Institute (FRI)", "वन अनुसंधान संस्थान (FRI)", "Founded 1906", "स्थापना 1906"),
            ("Indian Military Academy (IMA)", "भारतीय सैन्य अकादमी (IMA)", "Trains Army officers; founded 1932", "सेना अधिकारियों का प्रशिक्षण; स्थापना 1932"),
            ("Survey of India (headquarters)", "भारतीय सर्वेक्षण विभाग (मुख्यालय)", "Oldest scientific department of India", "भारत का सबसे पुराना वैज्ञानिक विभाग"),
            ("Wadia Institute of Himalayan Geology", "वाडिया हिमालय भूविज्ञान संस्थान", "Research on Himalayan geology", "हिमालयी भूविज्ञान पर शोध"),
            ("ONGC (headquarters)", "ओएनजीसी (मुख्यालय)", "Oil and Natural Gas Corporation", "तेल एवं प्राकृतिक गैस निगम"),
            ("Indian Institute of Petroleum", "भारतीय पेट्रोलियम संस्थान", "CSIR laboratory on petroleum", "पेट्रोलियम पर सीएसआईआर प्रयोगशाला"),
        ],
        "facts": [
            ("Temporary (winter) capital of Uttarakhand.", "उत्तराखंड की अस्थायी (शीतकालीन) राजधानी।"),
            ("Highest literacy rate in the state – 84.25% (Census 2011).", "राज्य में सर्वाधिक साक्षरता दर – 84.25% (जनगणना 2011)।"),
            ("Jaunsar-Bawar is home to the Jaunsari tribe.", "जौनसार-बावर जौनसारी जनजाति का क्षेत्र है।"),
            ("Part of Rajaji National Park lies here.", "राजाजी राष्ट्रीय उद्यान का भाग यहाँ है।"),
        ],
    },
    {
        "id": "haridwar", "en": "Haridwar", "hi": "हरिद्वार", "division": "garhwal",
        "hq": ("Haridwar (Roshnabad)", "हरिद्वार (रोशनाबाद)"), "formed": ("28 December 1988", "28 दिसंबर 1988"),
        "area": 2360, "population": 1890422, "density": 801, "sex_ratio": 880, "literacy": 73.43,
        "borders": ("Uttar Pradesh (south and west)", "उत्तर प्रदेश (दक्षिण एवं पश्चिम)"),
        "rivers": [("Ganga", "गंगा"), ("Solani", "सोलानी")],
        "places": [
            ("Har Ki Pauri", "हर की पैड़ी", "Main ghat on the Ganga; evening Ganga aarti", "गंगा का प्रमुख घाट; संध्या गंगा आरती"),
            ("Piran Kaliyar", "पिरान कलियर", "Dargah of Sabir Pak", "साबिर पाक की दरगाह"),
            ("Roorkee", "रुड़की", "Home of IIT Roorkee", "आईआईटी रुड़की का नगर"),
            ("Mansa Devi Temple", "मनसा देवी मंदिर", "Temple on Bilwa hill", "बिल्व पर्वत पर मंदिर"),
            ("Chandi Devi Temple", "चंडी देवी मंदिर", "Temple on Neel hill", "नील पर्वत पर मंदिर"),
            ("Daksh Prajapati Temple", "दक्ष प्रजापति मंदिर", "At Kankhal", "कनखल में"),
            ("Shantikunj", "शांतिकुंज", "Headquarters of the Gayatri Parivar", "गायत्री परिवार का मुख्यालय"),
        ],
        "fairs": [
            ("Kumbh Mela", "कुंभ मेला", "Held every 12 years (Ardh Kumbh after 6 years)", "हर 12 वर्ष में (अर्धकुंभ 6 वर्ष बाद)"),
            ("Kanwar Yatra", "कांवड़ यात्रा", "Pilgrims carry Ganga water in Shravan", "श्रावण में श्रद्धालु गंगाजल ले जाते हैं"),
        ],
        "institutions": [
            ("IIT Roorkee", "आईआईटी रुड़की", "Began as Thomason College (1847), India's first engineering college", "थॉमसन कॉलेज (1847) के रूप में आरंभ, भारत का पहला अभियांत्रिकी कॉलेज"),
            ("Gurukul Kangri", "गुरुकुल कांगड़ी", "Founded by Swami Shraddhanand in 1902", "स्वामी श्रद्धानंद द्वारा 1902 में स्थापित"),
            ("BHEL Haridwar", "भेल हरिद्वार", "Heavy electrical equipment plant", "भारी विद्युत उपकरण संयंत्र"),
            ("Upper Ganga Canal", "ऊपरी गंगा नहर", "Starts at Haridwar; opened in 1854", "हरिद्वार से आरंभ; 1854 में खुली"),
        ],
        "facts": [
            ("Most populous district (Census 2011).", "सर्वाधिक जनसंख्या वाला ज़िला (जनगणना 2011)।"),
            ("Highest population density – 801 per km².", "सर्वाधिक जनसंख्या घनत्व – 801 प्रति वर्ग किमी।"),
            ("Lowest sex ratio – 880.", "सबसे कम लिंगानुपात – 880।"),
            ("The Ganga enters the plains at Haridwar.", "गंगा हरिद्वार में मैदान में प्रवेश करती है।"),
        ],
    },
    {
        "id": "tehri", "en": "Tehri Garhwal", "hi": "टिहरी गढ़वाल", "division": "garhwal",
        "hq": ("New Tehri", "नई टिहरी"), "formed": None,
        "area": 3642, "population": 618931, "density": 170, "sex_ratio": 1077, "literacy": 76.36,
        "borders": ("No state or international border (inner district)", "कोई राज्य या अंतरराष्ट्रीय सीमा नहीं (भीतरी ज़िला)"),
        "rivers": [("Bhagirathi", "भागीरथी"), ("Bhilangana", "भिलंगना"), ("Alaknanda", "अलकनंदा")],
        "places": [
            ("Tehri Dam", "टिहरी बाँध", "On the Bhagirathi; India's highest dam", "भागीरथी पर; भारत का सबसे ऊँचा बाँध"),
            ("Devprayag", "देवप्रयाग", "Bhagirathi and Alaknanda meet to form the Ganga", "भागीरथी और अलकनंदा मिलकर गंगा बनाती हैं"),
            ("Dhanaulti", "धनौल्टी", "Hill station with deodar forests", "देवदार वनों वाला पर्यटन स्थल"),
            ("Surkanda Devi", "सुरकंडा देवी", "Shakti temple near Dhanaulti", "धनौल्टी के पास शक्तिपीठ"),
            ("Kunjapuri", "कुंजापुरी", "Shakti temple known for sunrise views", "सूर्योदय दृश्य हेतु प्रसिद्ध शक्तिपीठ"),
            ("Chandrabadni", "चंद्रबदनी", "Shakti temple of Tehri", "टिहरी का शक्तिपीठ"),
            ("Narendranagar", "नरेंद्रनगर", "Former capital of the Tehri princely state", "टिहरी रियासत की पूर्व राजधानी"),
            ("Khatling Glacier", "खतलिंग हिमनद", "Source of the Bhilangana", "भिलंगना का उद्गम"),
        ],
        "fairs": [
            ("Sem Mukhem Mela", "सेम मुखेम मेला", "Fair of the Nagraja deity", "नागराजा देवता का मेला"),
        ],
        "institutions": [
            ("THDC India (Tehri Hydro Development Corporation)", "टीएचडीसी इंडिया (टिहरी जल विकास निगम)", "Runs the Tehri project", "टिहरी परियोजना का संचालन"),
        ],
        "facts": [
            ("Tehri princely state merged with India on 1 August 1949.", "टिहरी रियासत 1 अगस्त 1949 को भारत में विलय हुई।"),
            ("Sri Dev Suman died on 25 July 1944 after an 84-day hunger strike in Tehri jail.", "श्रीदेव सुमन का 84 दिन के अनशन के बाद 25 जुलाई 1944 को टिहरी जेल में निधन हुआ।"),
            ("The old Tehri town was submerged by the dam lake.", "पुराना टिहरी नगर बाँध की झील में डूब गया।"),
        ],
    },
    {
        "id": "uttarkashi", "en": "Uttarkashi", "hi": "उत्तरकाशी", "division": "garhwal",
        "hq": ("Uttarkashi", "उत्तरकाशी"), "formed": ("24 February 1960", "24 फ़रवरी 1960"),
        "area": 8016, "population": 330086, "density": 41, "sex_ratio": 958, "literacy": 75.81,
        "borders": ("China (Tibet) to the north and Himachal Pradesh to the west", "उत्तर में चीन (तिब्बत) एवं पश्चिम में हिमाचल प्रदेश"),
        "rivers": [("Bhagirathi", "भागीरथी"), ("Yamuna", "यमुना"), ("Tons", "टोंस"), ("Jadh Ganga", "जाड़ गंगा")],
        "places": [
            ("Gangotri", "गंगोत्री", "Char Dham shrine of Goddess Ganga", "माँ गंगा का चारधाम मंदिर"),
            ("Yamunotri", "यमुनोत्री", "Char Dham shrine; source area of the Yamuna", "चारधाम मंदिर; यमुना का उद्गम क्षेत्र"),
            ("Gaumukh", "गौमुख", "Snout of the Gangotri glacier, source of the Bhagirathi", "गंगोत्री हिमनद का मुहाना, भागीरथी का उद्गम"),
            ("Harsil", "हर्षिल", "Valley known for apples and deodar", "सेब एवं देवदार हेतु प्रसिद्ध घाटी"),
            ("Har Ki Dun", "हर की दून", "Trekking valley in Govind National Park", "गोविंद राष्ट्रीय उद्यान की ट्रेकिंग घाटी"),
            ("Dodital", "डोडीताल", "High-altitude lake", "ऊँचाई पर स्थित झील"),
            ("Dayara Bugyal", "दयारा बुग्याल", "Alpine meadow", "अल्पाइन घास का मैदान"),
            ("Nelong Valley", "नेलांग घाटी", "Cold-desert valley near the China border", "चीन सीमा के पास शीत मरुस्थल घाटी"),
            ("Silkyara Tunnel", "सिलक्यारा सुरंग", "41 workers rescued after 17 days (Nov 2023)", "17 दिन बाद 41 श्रमिक बचाए गए (नवंबर 2023)"),
        ],
        "fairs": [
            ("Magh Mela (Uttarkashi)", "माघ मेला (उत्तरकाशी)", "Held from Makar Sankranti", "मकर संक्रांति से आरंभ"),
        ],
        "institutions": [
            ("Nehru Institute of Mountaineering (NIM)", "नेहरू पर्वतारोहण संस्थान (NIM)", "Founded 1965", "स्थापना 1965"),
            ("Gangotri National Park", "गंगोत्री राष्ट्रीय उद्यान", "Snow leopard habitat", "हिम तेंदुए का आवास"),
            ("Govind National Park", "गोविंद राष्ट्रीय उद्यान", "Upper Tons valley", "ऊपरी टोंस घाटी"),
        ],
        "facts": [
            ("Lowest population density – 41 per km².", "सबसे कम जनसंख्या घनत्व – 41 प्रति वर्ग किमी।"),
            ("Second largest district by area (8,016 km²).", "क्षेत्रफल में दूसरा सबसे बड़ा ज़िला (8,016 वर्ग किमी)।"),
            ("Two of the Char Dham – Gangotri and Yamunotri – are here.", "चारधाम में से दो – गंगोत्री एवं यमुनोत्री – यहाँ हैं।"),
        ],
    },
    {
        "id": "chamoli", "en": "Chamoli", "hi": "चमोली", "division": "garhwal",
        "hq": ("Gopeshwar", "गोपेश्वर"), "formed": ("24 February 1960", "24 फ़रवरी 1960"),
        "area": 8030, "population": 391605, "density": 49, "sex_ratio": 1019, "literacy": 82.65,
        "borders": ("China (Tibet) to the north", "उत्तर में चीन (तिब्बत)"),
        "rivers": [("Alaknanda", "अलकनंदा"), ("Dhauliganga", "धौलीगंगा"), ("Pindar", "पिंडर"), ("Nandakini", "नंदाकिनी"), ("Rishiganga", "ऋषिगंगा")],
        "places": [
            ("Badrinath", "बद्रीनाथ", "Char Dham shrine of Lord Vishnu", "भगवान विष्णु का चारधाम मंदिर"),
            ("Hemkund Sahib", "हेमकुंड साहिब", "High-altitude Sikh shrine by a lake", "झील के किनारे ऊँचाई पर सिख तीर्थ"),
            ("Valley of Flowers", "फूलों की घाटी", "National park and UNESCO World Heritage Site", "राष्ट्रीय उद्यान एवं यूनेस्को विश्व धरोहर"),
            ("Auli", "औली", "Skiing destination", "स्कीइंग स्थल"),
            ("Joshimath (Jyotirmath)", "जोशीमठ (ज्योतिर्मठ)", "Math founded by Adi Shankaracharya", "आदि शंकराचार्य द्वारा स्थापित मठ"),
            ("Gairsain (Bhararisain)", "गैरसैंण (भराड़ीसैंण)", "Summer capital of Uttarakhand (declared 2020)", "उत्तराखंड की ग्रीष्मकालीन राजधानी (2020 में घोषित)"),
            ("Roopkund", "रूपकुंड", "'Skeleton lake' below Trishul", "त्रिशूल के नीचे 'कंकाल झील'"),
            ("Mana", "माणा", "Border village near Badrinath", "बद्रीनाथ के पास सीमांत गाँव"),
            ("Reni", "रैणी", "Village of Gaura Devi and the Chipko movement", "गौरा देवी एवं चिपको आंदोलन का गाँव"),
            ("Karnaprayag", "कर्णप्रयाग", "Confluence of the Alaknanda and Pindar", "अलकनंदा एवं पिंडर का संगम"),
            ("Nandprayag", "नंदप्रयाग", "Confluence of the Alaknanda and Nandakini", "अलकनंदा एवं नंदाकिनी का संगम"),
            ("Vishnuprayag", "विष्णुप्रयाग", "Confluence of the Alaknanda and Dhauliganga", "अलकनंदा एवं धौलीगंगा का संगम"),
        ],
        "fairs": [
            ("Nanda Devi Raj Jat", "नंदा देवी राजजात", "Pilgrimage held about every 12 years, from Nauti village", "लगभग हर 12 वर्ष में, नौटी गाँव से यात्रा"),
        ],
        "institutions": [
            ("Nanda Devi National Park", "नंदा देवी राष्ट्रीय उद्यान", "UNESCO World Heritage Site (1988)", "यूनेस्को विश्व धरोहर (1988)"),
            ("Kedarnath Wildlife Sanctuary", "केदारनाथ वन्यजीव अभयारण्य", "Shared with Rudraprayag; musk deer", "रुद्रप्रयाग के साथ साझा; कस्तूरी मृग"),
        ],
        "facts": [
            ("Largest district by area – 8,030 km².", "क्षेत्रफल में सबसे बड़ा ज़िला – 8,030 वर्ग किमी।"),
            ("Chipko movement: Gaura Devi led the women of Reni in 1974.", "चिपको आंदोलन: 1974 में गौरा देवी ने रैणी की महिलाओं का नेतृत्व किया।"),
            ("Three of the Panch Prayag are here: Vishnuprayag, Nandprayag and Karnaprayag.", "पंच प्रयाग में से तीन यहाँ हैं: विष्णुप्रयाग, नंदप्रयाग एवं कर्णप्रयाग।"),
            ("Rishiganga flash flood hit the Raini area in February 2021.", "फ़रवरी 2021 में रैणी क्षेत्र में ऋषिगंगा आपदा आई।"),
        ],
    },
    {
        "id": "rudraprayag", "en": "Rudraprayag", "hi": "रुद्रप्रयाग", "division": "garhwal",
        "hq": ("Rudraprayag", "रुद्रप्रयाग"), "formed": ("16 September 1997", "16 सितंबर 1997"),
        "area": 1984, "population": 242285, "density": 122, "sex_ratio": 1114, "literacy": 81.30,
        "borders": ("No state or international border (inner district)", "कोई राज्य या अंतरराष्ट्रीय सीमा नहीं (भीतरी ज़िला)"),
        "rivers": [("Mandakini", "मंदाकिनी"), ("Alaknanda", "अलकनंदा")],
        "places": [
            ("Kedarnath", "केदारनाथ", "Char Dham shrine and one of the 12 Jyotirlingas", "चारधाम मंदिर एवं 12 ज्योतिर्लिंगों में से एक"),
            ("Tungnath", "तुंगनाथ", "Highest Shiva temple in the world; one of the Panch Kedar", "विश्व का सबसे ऊँचा शिव मंदिर; पंच केदार में से एक"),
            ("Madhyamaheshwar", "मध्यमहेश्वर", "One of the Panch Kedar", "पंच केदार में से एक"),
            ("Triyuginarayan", "त्रियुगीनारायण", "Believed site of the wedding of Shiva and Parvati", "शिव-पार्वती विवाह का माना गया स्थल"),
            ("Ukhimath", "ऊखीमठ", "Winter seat of Lord Kedarnath (Omkareshwar temple)", "भगवान केदारनाथ का शीतकालीन गद्दी स्थल (ओंकारेश्वर मंदिर)"),
            ("Gaurikund", "गौरीकुंड", "Starting point of the trek to Kedarnath", "केदारनाथ पैदल यात्रा का आरंभ स्थल"),
            ("Chopta", "चोपता", "Meadow on the way to Tungnath", "तुंगनाथ मार्ग का बुग्याल"),
            ("Deoria Tal", "देवरिया ताल", "Lake reflecting the Chaukhamba peaks", "चौखंबा शिखरों के प्रतिबिंब वाली झील"),
            ("Guptkashi", "गुप्तकाशी", "Temple town on the Kedarnath route", "केदारनाथ मार्ग का मंदिर नगर"),
            ("Kalimath", "कालीमठ", "Shakti temple of Goddess Kali", "माँ काली का शक्तिपीठ"),
        ],
        "fairs": [
            ("Opening of Kedarnath doors", "केदारनाथ कपाट उद्घाटन", "Doors open in April–May and close after Diwali (Bhai Dooj)", "कपाट अप्रैल–मई में खुलते एवं भैया दूज पर बंद होते हैं"),
        ],
        "institutions": [],
        "facts": [
            ("Rudraprayag: confluence of the Alaknanda and Mandakini.", "रुद्रप्रयाग: अलकनंदा एवं मंदाकिनी का संगम।"),
            ("Least populous district (Census 2011).", "सबसे कम जनसंख्या वाला ज़िला (जनगणना 2011)।"),
            ("Formed in 1997 from parts of Chamoli, Tehri and Pauri.", "1997 में चमोली, टिहरी एवं पौड़ी के भागों से बना।"),
            ("Kedarnath disaster: June 2013.", "केदारनाथ आपदा: जून 2013।"),
        ],
    },
    {
        "id": "pauri", "en": "Pauri Garhwal", "hi": "पौड़ी गढ़वाल", "division": "garhwal",
        "hq": ("Pauri", "पौड़ी"), "formed": None,
        "area": 5329, "population": 687271, "density": 129, "sex_ratio": 1103, "literacy": 82.02,
        "borders": ("Uttar Pradesh (south)", "उत्तर प्रदेश (दक्षिण)"),
        "rivers": [("Alaknanda", "अलकनंदा"), ("Nayar", "नयार"), ("Ramganga (west)", "रामगंगा (पश्चिमी)"), ("Malini", "मालिनी"), ("Khoh", "खोह")],
        "places": [
            ("Lansdowne", "लैंसडौन", "Regimental centre of the Garhwal Rifles", "गढ़वाल राइफ़ल्स का रेजिमेंटल केंद्र"),
            ("Srinagar (Garhwal)", "श्रीनगर (गढ़वाल)", "Old capital of the Garhwal kingdom; university town", "गढ़वाल राज्य की पुरानी राजधानी; विश्वविद्यालय नगर"),
            ("Kotdwar", "कोटद्वार", "Gateway to Garhwal", "गढ़वाल का प्रवेश द्वार"),
            ("Kanvashram", "कण्वाश्रम", "On the Malini; linked with Shakuntala and Bharat", "मालिनी तट पर; शकुंतला एवं भरत से जुड़ा"),
            ("Dhari Devi", "धारी देवी", "Temple on the Alaknanda near Srinagar", "श्रीनगर के पास अलकनंदा पर मंदिर"),
            ("Neelkanth Mahadev", "नीलकंठ महादेव", "Shiva temple near Rishikesh", "ऋषिकेश के पास शिव मंदिर"),
            ("Tarkeshwar Mahadev", "ताड़केश्वर महादेव", "Shiva temple in deodar forest", "देवदार वन में शिव मंदिर"),
            ("Khirsu", "खिर्सू", "Hill resort near Pauri", "पौड़ी के पास पर्यटन स्थल"),
        ],
        "fairs": [
            ("Gindi Mela", "गिंदी मेला", "Ball game fair held on Makar Sankranti", "मकर संक्रांति पर गेंद खेल का मेला"),
        ],
        "institutions": [
            ("HNB Garhwal University", "हे.न.ब. गढ़वाल विश्वविद्यालय", "Srinagar; founded 1973; central university since 2009", "श्रीनगर; स्थापना 1973; 2009 से केंद्रीय विश्वविद्यालय"),
        ],
        "facts": [
            ("Headquarters of the Garhwal division (commissioner) is at Pauri.", "गढ़वाल मंडल (आयुक्त) का मुख्यालय पौड़ी में है।"),
            ("Veer Chandra Singh Garhwali (Peshawar incident, 1930) belonged to this district.", "वीर चंद्र सिंह गढ़वाली (पेशावर कांड, 1930) इसी ज़िले के थे।"),
            ("Part of Jim Corbett and Rajaji National Parks lies here.", "जिम कॉर्बेट एवं राजाजी राष्ट्रीय उद्यानों का भाग यहाँ है।"),
        ],
    },
    {
        "id": "nainital", "en": "Nainital", "hi": "नैनीताल", "division": "kumaon",
        "hq": ("Nainital", "नैनीताल"), "formed": None,
        "area": 4251, "population": 954605, "density": 225, "sex_ratio": 934, "literacy": 83.88,
        "borders": ("No international border", "कोई अंतरराष्ट्रीय सीमा नहीं"),
        "rivers": [("Kosi", "कोसी"), ("Gaula", "गौला")],
        "places": [
            ("Naini Lake", "नैनी झील", "Lake around which the town is built", "झील जिसके चारों ओर नगर बसा है"),
            ("Bhimtal", "भीमताल", "Largest lake of the Nainital area", "नैनीताल क्षेत्र की सबसे बड़ी झील"),
            ("Sattal", "सातताल", "Group of seven lakes", "सात झीलों का समूह"),
            ("Naukuchiatal", "नौकुचियाताल", "Lake with nine corners", "नौ कोनों वाली झील"),
            ("Haldwani", "हल्द्वानी", "Gateway to Kumaon; largest city of the region", "कुमाऊँ का प्रवेश द्वार; क्षेत्र का सबसे बड़ा नगर"),
            ("Ramnagar", "रामनगर", "Gateway to Jim Corbett National Park", "जिम कॉर्बेट राष्ट्रीय उद्यान का प्रवेश द्वार"),
            ("Kainchi Dham", "कैंची धाम", "Ashram of Neem Karoli Baba", "नीम करौली बाबा का आश्रम"),
            ("Mukteshwar", "मुक्तेश्वर", "Hill station; veterinary research centre", "पर्वतीय स्थल; पशु चिकित्सा अनुसंधान केंद्र"),
            ("Kathgodam", "काठगोदाम", "Railway terminus of Kumaon", "कुमाऊँ का रेल टर्मिनस"),
        ],
        "fairs": [
            ("Nanda Devi Mela (Nainital)", "नंदा देवी मेला (नैनीताल)", "Held in Bhadrapad at the Naina Devi temple", "भाद्रपद में नैना देवी मंदिर में"),
        ],
        "institutions": [
            ("Uttarakhand High Court", "उत्तराखंड उच्च न्यायालय", "Seat at Nainital", "पीठ नैनीताल में"),
            ("Kumaun University", "कुमाऊँ विश्वविद्यालय", "Founded 1973", "स्थापना 1973"),
            ("ARIES (Manora Peak)", "एरीज़ (मनोरा पीक)", "Aryabhatta Research Institute of Observational Sciences", "आर्यभट्ट प्रेक्षण विज्ञान शोध संस्थान"),
            ("Jim Corbett National Park", "जिम कॉर्बेट राष्ट्रीय उद्यान", "India's first national park (1936); Project Tiger began here (1973)", "भारत का पहला राष्ट्रीय उद्यान (1936); प्रोजेक्ट टाइगर यहीं से (1973)"),
        ],
        "facts": [
            ("Called the 'Lake District of India'.", "'भारत का झील ज़िला' कहलाता है।"),
            ("Headquarters of the Kumaon division (commissioner) is at Nainital.", "कुमाऊँ मंडल (आयुक्त) का मुख्यालय नैनीताल में है।"),
            ("Udham Singh Nagar district was carved out of Nainital in 1995.", "1995 में नैनीताल से ऊधमसिंह नगर ज़िला बनाया गया।"),
        ],
    },
    {
        "id": "almora", "en": "Almora", "hi": "अल्मोड़ा", "division": "kumaon",
        "hq": ("Almora", "अल्मोड़ा"), "formed": None,
        "area": 3144, "population": 622506, "density": 198, "sex_ratio": 1139, "literacy": 80.47,
        "borders": ("No state or international border (inner district)", "कोई राज्य या अंतरराष्ट्रीय सीमा नहीं (भीतरी ज़िला)"),
        "rivers": [("Kosi", "कोसी"), ("Suyal", "सुयाल"), ("Ramganga (west)", "रामगंगा (पश्चिमी)")],
        "places": [
            ("Jageshwar", "जागेश्वर", "Group of over 100 ancient Shiva temples", "100 से अधिक प्राचीन शिव मंदिरों का समूह"),
            ("Katarmal Sun Temple", "कटारमल सूर्य मंदिर", "Katyuri-era sun temple", "कत्यूरी काल का सूर्य मंदिर"),
            ("Ranikhet", "रानीखेत", "Regimental centre of the Kumaon Regiment", "कुमाऊँ रेजिमेंट का रेजिमेंटल केंद्र"),
            ("Binsar", "बिनसर", "Wildlife sanctuary with Himalayan views", "हिमालय दर्शन वाला वन्यजीव अभयारण्य"),
            ("Dwarahat", "द्वाराहाट", "Temple town; Syalde Bikhauti fair", "मंदिर नगर; स्याल्दे बिखौती मेला"),
            ("Chitai Golu Temple", "चितई गोलू मंदिर", "Temple of Golu Devta, god of justice; known for its bells", "न्याय के देवता गोलू देवता का मंदिर; घंटियों हेतु प्रसिद्ध"),
            ("Kasar Devi", "कसार देवी", "Temple on Kashyap hill visited by Swami Vivekananda", "कश्यप पहाड़ी पर मंदिर, जहाँ स्वामी विवेकानंद आए"),
        ],
        "fairs": [
            ("Syalde Bikhauti Mela", "स्याल्दे बिखौती मेला", "Held at Dwarahat in Vaishakh", "वैशाख में द्वाराहाट में"),
            ("Nanda Devi Mela (Almora)", "नंदा देवी मेला (अल्मोड़ा)", "Held in Bhadrapad, tradition from the Chand kings", "भाद्रपद में, चंद राजाओं की परंपरा"),
        ],
        "institutions": [
            ("G.B. Pant National Institute of Himalayan Environment", "जी.बी. पंत राष्ट्रीय हिमालयी पर्यावरण संस्थान", "Kosi-Katarmal", "कोसी-कटारमल"),
        ],
        "facts": [
            ("Highest sex ratio – 1,139 (Census 2011).", "सर्वाधिक लिंगानुपात – 1,139 (जनगणना 2011)।"),
            ("Capital of the Chand kings from the 16th century.", "16वीं सदी से चंद राजाओं की राजधानी।"),
            ("Birthplace of Govind Ballabh Pant (Khoont village).", "गोविंद बल्लभ पंत का जन्मस्थान (खूँट गाँव)।"),
        ],
    },
    {
        "id": "pithoragarh", "en": "Pithoragarh", "hi": "पिथौरागढ़", "division": "kumaon",
        "hq": ("Pithoragarh", "पिथौरागढ़"), "formed": ("24 February 1960", "24 फ़रवरी 1960"),
        "area": 7090, "population": 483439, "density": 68, "sex_ratio": 1020, "literacy": 82.25,
        "borders": ("Nepal to the east and China (Tibet) to the north", "पूर्व में नेपाल एवं उत्तर में चीन (तिब्बत)"),
        "rivers": [("Kali (Sharda)", "काली (शारदा)"), ("Gori Ganga", "गोरी गंगा"), ("Dhauliganga (east)", "धौलीगंगा (पूर्वी)"), ("Ramganga (east)", "रामगंगा (पूर्वी)")],
        "places": [
            ("Munsiyari", "मुनस्यारी", "Base for Milam glacier; views of Panchachuli", "मिलम हिमनद का आधार; पंचाचूली दर्शन"),
            ("Dharchula", "धारचूला", "Town on the Kali river at the Nepal border", "नेपाल सीमा पर काली नदी का नगर"),
            ("Askot", "अस्कोट", "Musk deer sanctuary", "कस्तूरी मृग अभयारण्य"),
            ("Patal Bhuvaneshwar", "पाताल भुवनेश्वर", "Limestone cave temple near Gangolihat", "गंगोलीहाट के पास चूना पत्थर की गुफा मंदिर"),
            ("Lipulekh Pass", "लिपुलेख दर्रा", "Route of the Kailash Mansarovar Yatra", "कैलाश मानसरोवर यात्रा का मार्ग"),
            ("Om Parvat", "ओम पर्वत", "Peak where snow forms the shape of 'Om'", "पर्वत जिस पर बर्फ़ 'ॐ' का आकार बनाती है"),
            ("Milam Glacier", "मिलम हिमनद", "Source of the Gori Ganga", "गोरी गंगा का उद्गम"),
            ("Jauljibi", "जौलजीबी", "Confluence of the Kali and Gori", "काली एवं गोरी का संगम"),
        ],
        "fairs": [
            ("Jauljibi Mela", "जौलजीबी मेला", "Trade fair in November at the Kali–Gori confluence", "नवंबर में काली–गोरी संगम पर व्यापारिक मेला"),
        ],
        "institutions": [],
        "facts": [
            ("Borders both Nepal and China.", "नेपाल एवं चीन दोनों से सीमा लगती है।"),
            ("Called 'Little Kashmir' for its valley.", "अपनी घाटी के कारण 'छोटा कश्मीर' कहलाता है।"),
            ("Home of the Van Raji (Van Rawat) – the smallest tribe of the state.", "वनराजि (वनरावत) – राज्य की सबसे छोटी जनजाति – यहाँ रहती है।"),
        ],
    },
    {
        "id": "bageshwar", "en": "Bageshwar", "hi": "बागेश्वर", "division": "kumaon",
        "hq": ("Bageshwar", "बागेश्वर"), "formed": ("16 September 1997", "16 सितंबर 1997"),
        "area": 2241, "population": 259898, "density": 116, "sex_ratio": 1090, "literacy": 80.01,
        "borders": ("No state or international border (inner district)", "कोई राज्य या अंतरराष्ट्रीय सीमा नहीं (भीतरी ज़िला)"),
        "rivers": [("Saryu", "सरयू"), ("Gomti", "गोमती"), ("Pindar", "पिंडर")],
        "places": [
            ("Bagnath Temple", "बागनाथ मंदिर", "Shiva temple at the Saryu–Gomti confluence", "सरयू–गोमती संगम पर शिव मंदिर"),
            ("Kausani", "कौसानी", "Gandhi's Anasakti Ashram; birthplace of Sumitranandan Pant", "गांधी जी का अनासक्ति आश्रम; सुमित्रानंदन पंत का जन्मस्थान"),
            ("Baijnath", "बैजनाथ", "Temple group at Katyuri capital Kartikeyapura", "कत्यूरी राजधानी कार्तिकेयपुर का मंदिर समूह"),
            ("Pindari Glacier", "पिंडारी हिमनद", "Source of the Pindar river", "पिंडर नदी का उद्गम"),
            ("Kafni Glacier", "कफनी हिमनद", "Glacier near Pindari", "पिंडारी के पास हिमनद"),
            ("Sunderdhunga", "सुंदरढूँगा", "Valley and glacier trek", "घाटी एवं हिमनद ट्रेक"),
        ],
        "fairs": [
            ("Uttarayani Mela", "उत्तरायणी मेला", "Held on Makar Sankranti at the Saryu–Gomti confluence", "मकर संक्रांति पर सरयू–गोमती संगम पर"),
        ],
        "institutions": [],
        "facts": [
            ("Kuli Begar ended at the Uttarayani fair on 14 January 1921, led by Badri Datt Pande.", "बद्री दत्त पांडे के नेतृत्व में 14 जनवरी 1921 को उत्तरायणी मेले में कुली बेगार समाप्त हुई।"),
            ("Gandhi called Kausani the 'Switzerland of India' (1929).", "गांधी जी ने कौसानी को 'भारत का स्विट्ज़रलैंड' कहा (1929)।"),
            ("Formed in 1997 from Almora district.", "1997 में अल्मोड़ा ज़िले से बना।"),
        ],
    },
    {
        "id": "champawat", "en": "Champawat", "hi": "चंपावत", "division": "kumaon",
        "hq": ("Champawat", "चंपावत"), "formed": ("16 September 1997", "16 सितंबर 1997"),
        "area": 1766, "population": 259648, "density": 147, "sex_ratio": 980, "literacy": 79.83,
        "borders": ("Nepal (east)", "नेपाल (पूर्व)"),
        "rivers": [("Kali (Sharda)", "काली (शारदा)"), ("Lohawati", "लोहावती")],
        "places": [
            ("Baleshwar Temple", "बालेश्वर मंदिर", "Chand-era stone temple of Shiva", "चंद काल का पत्थर का शिव मंदिर"),
            ("Purnagiri", "पूर्णागिरि", "Shakti temple above Tanakpur", "टनकपुर के ऊपर शक्तिपीठ"),
            ("Devidhura", "देवीधुरा", "Barahi temple; Bagwal on Raksha Bandhan", "बाराही मंदिर; रक्षाबंधन पर बग्वाल"),
            ("Lohaghat", "लोहाघाट", "Town on the Lohawati river", "लोहावती नदी पर नगर"),
            ("Mayavati (Advaita Ashram)", "मायावती (अद्वैत आश्रम)", "Ashram of the Ramakrishna Order", "रामकृष्ण संघ का आश्रम"),
            ("Abbott Mount", "एबट माउंट", "Hill station near Lohaghat", "लोहाघाट के पास पर्वतीय स्थल"),
            ("Tanakpur", "टनकपुर", "Gateway town on the Sharda at the Nepal border", "नेपाल सीमा पर शारदा तट का नगर"),
        ],
        "fairs": [
            ("Bagwal (Devidhura)", "बग्वाल (देवीधुरा)", "Ritual stone-fight on Raksha Bandhan", "रक्षाबंधन पर पत्थर युद्ध की परंपरा"),
            ("Purnagiri Mela", "पूर्णागिरि मेला", "Held around Chaitra Navratri", "चैत्र नवरात्र के आसपास"),
        ],
        "institutions": [],
        "facts": [
            ("Smallest district by area – 1,766 km².", "क्षेत्रफल में सबसे छोटा ज़िला – 1,766 वर्ग किमी।"),
            ("First capital of the Chand dynasty.", "चंद वंश की पहली राजधानी।"),
            ("Birthplace of the legend of Golu Devta.", "गोलू देवता की कथा का उद्गम स्थल।"),
        ],
    },
    {
        "id": "usnagar", "en": "Udham Singh Nagar", "hi": "ऊधमसिंह नगर", "division": "kumaon",
        "hq": ("Rudrapur", "रुद्रपुर"), "formed": ("29 September 1995", "29 सितंबर 1995"),
        "area": 2542, "population": 1648902, "density": 649, "sex_ratio": 920, "literacy": 73.10,
        "borders": ("Uttar Pradesh (south) and Nepal (east)", "उत्तर प्रदेश (दक्षिण) एवं नेपाल (पूर्व)"),
        "rivers": [("Sharda", "शारदा"), ("Kosi", "कोसी"), ("Dhela", "ढेला")],
        "places": [
            ("Pantnagar", "पंतनगर", "Agricultural university and industrial area", "कृषि विश्वविद्यालय एवं औद्योगिक क्षेत्र"),
            ("Kashipur", "काशीपुर", "Ancient Govishan; IIM Kashipur", "प्राचीन गोविषाण; आईआईएम काशीपुर"),
            ("Nanakmatta Sahib", "नानकमत्ता साहिब", "Gurdwara linked with Guru Nanak", "गुरु नानक से जुड़ा गुरुद्वारा"),
            ("Khatima", "खटीमा", "Town of the Tharu area; 1994 firing site", "थारू क्षेत्र का नगर; 1994 गोलीकांड स्थल"),
            ("Atariya Devi Temple", "अटरिया देवी मंदिर", "Temple at Rudrapur", "रुद्रपुर में मंदिर"),
            ("Jaspur", "जसपुर", "Terai town in the west of the district", "ज़िले के पश्चिम में तराई नगर"),
            ("Sitarganj", "सितारगंज", "Industrial town (SIDCUL)", "औद्योगिक नगर (सिडकुल)"),
        ],
        "fairs": [
            ("Chaiti Mela", "चैती मेला", "Held at Kashipur at the Bala Sundari temple in Chaitra", "चैत्र में काशीपुर के बाला सुंदरी मंदिर में"),
        ],
        "institutions": [
            ("G.B. Pant University of Agriculture and Technology", "गो.ब. पंत कृषि एवं प्रौद्योगिकी विश्वविद्यालय", "Pantnagar; India's first agricultural university (1960)", "पंतनगर; भारत का पहला कृषि विश्वविद्यालय (1960)"),
            ("IIM Kashipur", "आईआईएम काशीपुर", "Indian Institute of Management", "भारतीय प्रबंध संस्थान"),
            ("Nanak Sagar Dam", "नानक सागर बाँध", "Reservoir near Nanakmatta", "नानकमत्ता के पास जलाशय"),
        ],
        "facts": [
            ("Lowest literacy rate – 73.10% (Census 2011).", "सबसे कम साक्षरता दर – 73.10% (जनगणना 2011)।"),
            ("Home of the Tharu and Buksa tribes of the Terai.", "तराई की थारू एवं बोक्सा जनजातियों का क्षेत्र।"),
            ("Named after the revolutionary Udham Singh.", "क्रांतिकारी ऊधम सिंह के नाम पर नामकरण।"),
            ("Khatima firing on 1 September 1994 during the statehood movement.", "राज्य आंदोलन के दौरान 1 सितंबर 1994 को खटीमा गोलीकांड।"),
        ],
    },
]

def _num(n):
    """Indian digit grouping: 1696694 -> 16,96,694."""
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def as_json():
    """Data for assets/content/districts.json."""
    out = []
    for d in DISTRICTS:
        def items(key):
            return [{"name": {"en": a, "hi": b}, "note": {"en": c, "hi": e}} for a, b, c, e in d[key]]
        div = {"garhwal": ("Garhwal", "गढ़वाल"), "kumaon": ("Kumaon", "कुमाऊँ")}[d["division"]]
        stats = [
            (("Headquarters", "मुख्यालय"), d["hq"]),
            (("Division", "मंडल"), div),
            *([(("Formed", "गठन"), d["formed"])] if d["formed"] else []),
            (("Area", "क्षेत्रफल"), (f"{d['area']:,} km²", f"{d['area']:,} वर्ग किमी")),
            (("Population (2011)", "जनसंख्या (2011)"), (_num(d["population"]),) * 2),
            (("Density", "घनत्व"), (f"{d['density']} per km²", f"{d['density']} प्रति वर्ग किमी")),
            (("Sex ratio", "लिंगानुपात"), (f"{d['sex_ratio']:,} females per 1,000 males", f"{d['sex_ratio']:,} महिलाएँ प्रति 1,000 पुरुष")),
            (("Literacy", "साक्षरता"), (f"{d['literacy']:.2f}%",) * 2),
            (("Borders", "सीमाएँ"), d["borders"]),
            (("Main rivers", "प्रमुख नदियाँ"), (", ".join(r[0] for r in d["rivers"]), ", ".join(r[1] for r in d["rivers"]))),
        ]
        out.append({
            "id": d["id"], "name": {"en": d["en"], "hi": d["hi"]}, "division": d["division"],
            "stats": [{"label": {"en": l[0], "hi": l[1]}, "value": {"en": v[0], "hi": v[1]}} for l, v in stats],
            "places": items("places"), "fairs": items("fairs"), "institutions": items("institutions"),
            "facts": [{"en": a, "hi": b} for a, b in d["facts"]],
        })
    return out


def _by(key):
    return {d["id"]: d for d in DISTRICTS}[key]


def add_questions(bank, rng):
    """District questions, each stamped with its district id."""
    names = [(d["en"], d["hi"]) for d in DISTRICTS]

    def name_of(d):
        return (d["en"], d["hi"])

    def others(d):
        return [n for n in names if n[0] != d["en"]]

    def item_rows(kind):
        return [(a, b, d["en"], d["hi"], d) for d in DISTRICTS for a, b, _, _ in d[kind]]

    bank.area = "u_district"
    # 1. "<place> is in which district?" and "<note> – which district?"
    for kind, q_en, q_hi in [
        ("places", "{a} is in which district of Uttarakhand?", "{ah} उत्तराखंड के किस ज़िले में है?"),
        ("fairs", "The {a} is held in which district?", "{ah} किस ज़िले में आयोजित होता है?"),
        ("institutions", "{a} is located in which district?", "{ah} किस ज़िले में स्थित है?"),
    ]:
        rows = item_rows(kind)
        why = {}
        for a, ah, den, dhi, d in rows:
            why.setdefault(den.lower() + "|" + dhi, {"en": f"{a} is in {den} district.", "hi": f"{ah} {dhi} ज़िले में है।"})
        asked = {x["q"]["en"].split(" is in which district")[0] for x in bank.items}
        for a, ah, den, dhi, d in rows:
            if a in asked:  # already asked by the older place table
                continue
            bank.district = d["id"]
            bank.add(rng, q_en.format(a=a), q_hi.format(ah=ah), name_of(d), others(d),
                     f"{a} is in {den} district.", f"{ah} {dhi} ज़िले में है।", why=why)
    # 2. "Which of these is in <district>?"
    for d in DISTRICTS:
        bank.district = d["id"]
        own = [(a, b) for a, b, _, _ in d["places"] + d["institutions"]]
        outside = [(a, b) for o in DISTRICTS if o is not d for a, b, _, _ in o["places"]]
        for a, b in own:
            pool = [x for x in outside if x[0] != a]
            rng.shuffle(pool)
            bank.add(rng, f"Which of these is in {d['en']} district?", f"इनमें से कौन-सा {d['hi']} ज़िले में है?",
                     (a, b), pool[:12], f"{a} is in {d['en']} district.", f"{b} {d['hi']} ज़िले में है।")
    # 3. Descriptions: "Which place: <note>?"
    for d in DISTRICTS:
        bank.district = d["id"]
        same_kind = [(a, b) for o in DISTRICTS for a, b, _, _ in o["places"]]
        for a, b, c, e in d["places"]:
            bank.add(rng, f"Which place in {d['en']} district is known for this: {c}?",
                     f"{d['hi']} ज़िले का कौन-सा स्थान इसके लिए जाना जाता है: {e}?",
                     (a, b), [x for x in same_kind if x[0] != a],
                     f"{a} ({d['en']}): {c}.", f"{b} ({d['hi']}): {e}।", difficulty=2)
    # 4. Headquarters, both ways.
    hq_rows = [(d["en"], d["hi"], d["hq"][0], d["hq"][1]) for d in DISTRICTS if d["hq"][0] != d["en"]]
    for den, dhi, h, hh in hq_rows:
        d = next(x for x in DISTRICTS if x["en"] == den)
        bank.district = d["id"]
        bank.add(rng, f"What is the headquarters of {den} district?", f"{dhi} ज़िले का मुख्यालय कहाँ है?", (h, hh),
                 [(x["hq"][0], x["hq"][1]) for x in DISTRICTS if x is not d],
                 f"The headquarters of {den} is {h}.", f"{dhi} का मुख्यालय {hh} है।")
        bank.add(rng, f"{h} is the headquarters of which district?", f"{hh} किस ज़िले का मुख्यालय है?", (den, dhi),
                 others(d), f"{h} is the headquarters of {den}.", f"{hh} {dhi} का मुख्यालय है।")
    # 5. Division.
    for d in DISTRICTS:
        bank.district = d["id"]
        div_en, div_hi = ("Kumaon", "कुमाऊँ") if d["division"] == "kumaon" else ("Garhwal", "गढ़वाल")
        other = [name_of(o) for o in DISTRICTS if o["division"] != d["division"]]
        bank.add(rng, f"Which of these districts is in the {div_en} division?", f"इनमें से कौन-सा ज़िला {div_hi} मंडल में है?",
                 name_of(d), other, f"{d['en']} is in the {div_en} division.", f"{d['hi']} {div_hi} मंडल में है।")
    # 6. Formation dates (only well-documented ones).
    for d in DISTRICTS:
        if not d["formed"]:
            continue
        bank.district = d["id"]
        year = d["formed"][0][-4:]
        wrong = [y for y in ("1960", "1988", "1995", "1997", "2000", "1974", "1991") if y != year]
        bank.add(rng, f"In which year was {d['en']} district formed?", f"{d['hi']} ज़िले का गठन किस वर्ष हुआ?",
                 (year, year), [(y, y) for y in wrong],
                 f"{d['en']} district was formed on {d['formed'][0]}.", f"{d['hi']} ज़िले का गठन {d['formed'][1]} को हुआ।",
                 difficulty=2)
    # 7. Census superlatives and borders.
    def best(key, high):
        return (max if high else min)(DISTRICTS, key=lambda d: d[key])

    for key, high, en, hi, unit in [
        ("area", True, "largest by area", "क्षेत्रफल में सबसे बड़ा", "{v:,} km²"),
        ("area", False, "smallest by area", "क्षेत्रफल में सबसे छोटा", "{v:,} km²"),
        ("population", True, "most populous (Census 2011)", "सर्वाधिक जनसंख्या वाला (जनगणना 2011)", "{v:,}"),
        ("population", False, "least populous (Census 2011)", "सबसे कम जनसंख्या वाला (जनगणना 2011)", "{v:,}"),
        ("density", True, "most densely populated", "सर्वाधिक जनसंख्या घनत्व वाला", "{v} per km²"),
        ("density", False, "least densely populated", "सबसे कम जनसंख्या घनत्व वाला", "{v} per km²"),
        ("sex_ratio", True, "with the highest sex ratio", "सर्वाधिक लिंगानुपात वाला", "{v}"),
        ("sex_ratio", False, "with the lowest sex ratio", "सबसे कम लिंगानुपात वाला", "{v}"),
        ("literacy", True, "with the highest literacy rate", "सर्वाधिक साक्षरता दर वाला", "{v}%"),
        ("literacy", False, "with the lowest literacy rate", "सबसे कम साक्षरता दर वाला", "{v}%"),
    ]:
        d = best(key, high)
        bank.district = d["id"]
        v = unit.format(v=d[key])
        bank.add(rng, f"Which is the {en} district of Uttarakhand?", f"उत्तराखंड का {hi} ज़िला कौन-सा है?",
                 name_of(d), others(d), f"{d['en']} – {v}.", f"{d['hi']} – {v}।", difficulty=2)
    for country_en, country_hi, keys in [("Nepal", "नेपाल", {"pithoragarh", "champawat", "usnagar"}),
                                         ("China (Tibet)", "चीन (तिब्बत)", {"uttarkashi", "chamoli", "pithoragarh"})]:
        for k in sorted(keys):
            d = _by(k)
            bank.district = k
            inner = [name_of(o) for o in DISTRICTS if o["id"] not in keys]
            bank.add(rng, f"Which of these districts shares a border with {country_en}?",
                     f"इनमें से किस ज़िले की सीमा {country_hi} से लगती है?", name_of(d), inner,
                     f"Districts bordering {country_en}: " + ", ".join(_by(x)["en"] for x in sorted(keys)) + ".",
                     f"{country_hi} से लगे ज़िले: " + ", ".join(_by(x)["hi"] for x in sorted(keys)) + "।")
    bank.district = None
    bank.area = None
