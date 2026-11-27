"""Original diagrams for the study notes (assets/content/diagrams.json).

Each diagram is drawn by the app from this data (no images), shown at the top
of the study topic named in "topic" ("subject/topic id").
Types: flow, cycle, tree, layers (pyramid=True draws a pyramid), timeline,
nested, venn (syllogism figures), compass.
Item text: (en, hi) or (en, hi, note en, note hi).
"""


def _t(x):
    return {"en": x[0], "hi": x[1]}


def _item(x):
    out = {"label": _t(x)}
    if len(x) >= 4:
        out["note"] = {"en": x[2], "hi": x[3]}
    return out


def D(did, topic, kind, title, items, **extra):
    d = {"id": did, "topic": topic, "type": kind, "title": _t(title), "items": [_item(i) for i in items]}
    if "children" in extra:
        d["items"] = [dict(_item(i), children=[_item(c) for c in kids]) for i, kids in extra.pop("children")]
    if "caption" in extra:
        extra["caption"] = _t(extra["caption"])
    d.update(extra)
    return d


DIAGRAMS = [
    # ---- Uttarakhand -------------------------------------------------------
    D("panch_prayag", "uk_gk/rivers", "flow", ("Panch Prayag: the Alaknanda's journey to the Ganga", "पंच प्रयाग: अलकनंदा की गंगा तक यात्रा"), [
        ("Vishnuprayag", "विष्णुप्रयाग", "Alaknanda + Dhauliganga (Chamoli)", "अलकनंदा + धौलीगंगा (चमोली)"),
        ("Nandprayag", "नंदप्रयाग", "Alaknanda + Nandakini (Chamoli)", "अलकनंदा + नंदाकिनी (चमोली)"),
        ("Karnaprayag", "कर्णप्रयाग", "Alaknanda + Pindar (Chamoli)", "अलकनंदा + पिंडर (चमोली)"),
        ("Rudraprayag", "रुद्रप्रयाग", "Alaknanda + Mandakini (Rudraprayag)", "अलकनंदा + मंदाकिनी (रुद्रप्रयाग)"),
        ("Devprayag", "देवप्रयाग", "Alaknanda + Bhagirathi = Ganga (Tehri)", "अलकनंदा + भागीरथी = गंगा (टिहरी)"),
    ], caption=("Order from upstream to downstream – a favourite exam question.", "ऊपर से नीचे का क्रम – परीक्षा का प्रिय प्रश्न।")),
    D("divisions", "uk_gk/districts", "tree", ("Two divisions, 13 districts", "दो मंडल, 13 ज़िले"),
      [], children=[
          (("Garhwal division (HQ Pauri)", "गढ़वाल मंडल (मुख्यालय पौड़ी)"), [
              ("Dehradun", "देहरादून"), ("Haridwar", "हरिद्वार"), ("Tehri Garhwal", "टिहरी गढ़वाल"), ("Uttarkashi", "उत्तरकाशी"),
              ("Chamoli", "चमोली"), ("Rudraprayag", "रुद्रप्रयाग"), ("Pauri Garhwal", "पौड़ी गढ़वाल")]),
          (("Kumaon division (HQ Nainital)", "कुमाऊँ मंडल (मुख्यालय नैनीताल)"), [
              ("Nainital", "नैनीताल"), ("Almora", "अल्मोड़ा"), ("Pithoragarh", "पिथौरागढ़"), ("Bageshwar", "बागेश्वर"),
              ("Champawat", "चंपावत"), ("Udham Singh Nagar", "ऊधमसिंह नगर")]),
      ], root=_t(("Uttarakhand", "उत्तराखंड"))),
    D("statehood_timeline", "uk_gk/statehood", "timeline", ("Road to statehood", "राज्य निर्माण की राह"), [
        ("1 Sep 1994", "1 सित. 1994", "Khatima firing", "खटीमा गोलीकांड"),
        ("2 Sep 1994", "2 सित. 1994", "Mussoorie firing", "मसूरी गोलीकांड"),
        ("2 Oct 1994", "2 अक्टू. 1994", "Rampur Tiraha (Muzaffarnagar) incident", "रामपुर तिराहा (मुज़फ़्फ़रनगर) कांड"),
        ("9 Nov 2000", "9 नव. 2000", "State formed as Uttaranchal – 27th state of India", "उत्तरांचल के रूप में राज्य गठन – भारत का 27वाँ राज्य"),
        ("1 Jan 2007", "1 जन. 2007", "Renamed Uttarakhand", "नाम बदलकर उत्तराखंड"),
        ("4 Mar 2020", "4 मार्च 2020", "Gairsain (Bhararisain) declared summer capital", "गैरसैंण (भराड़ीसैंण) ग्रीष्मकालीन राजधानी घोषित"),
    ]),
    D("dynasties", "uk_gk/ancient", "flow", ("Rulers of Uttarakhand through time", "समय के साथ उत्तराखंड के शासक"), [
        ("Katyuri dynasty", "कत्यूरी वंश", "Capital Kartikeyapura (Baijnath)", "राजधानी कार्तिकेयपुर (बैजनाथ)"),
        ("Chand (Kumaon) & Panwar/Parmar (Garhwal)", "चंद (कुमाऊँ) एवं पंवार/परमार (गढ़वाल)", "Champawat → Almora; Chandpur Garhi → Srinagar", "चंपावत → अल्मोड़ा; चाँदपुर गढ़ी → श्रीनगर"),
        ("Gorkha rule", "गोरखा शासन", "Kumaon 1790, Garhwal 1804", "कुमाऊँ 1790, गढ़वाल 1804"),
        ("British rule", "ब्रिटिश शासन", "After the Anglo-Gorkha war; Treaty of Sugauli (1816)", "आंग्ल-गोरखा युद्ध के बाद; सुगौली संधि (1816)"),
        ("Tehri princely state", "टिहरी रियासत", "Merged with India on 1 August 1949", "1 अगस्त 1949 को भारत में विलय"),
    ]),
    D("uk_relief", "uk_gk/physical", "layers", ("Physical divisions from north to south", "उत्तर से दक्षिण भौतिक विभाग"), [
        ("Trans-Himalaya", "ट्रांस हिमालय", "Beyond the main range, near Tibet", "मुख्य श्रेणी के पार, तिब्बत के निकट"),
        ("Greater Himalaya (Himadri)", "वृहत् हिमालय (हिमाद्रि)", "Highest peaks, glaciers – Nanda Devi", "सर्वोच्च शिखर, हिमनद – नंदा देवी"),
        ("Lesser Himalaya (Himachal)", "लघु हिमालय (हिमाचल)", "Hill towns – Mussoorie, Nainital", "पर्वतीय नगर – मसूरी, नैनीताल"),
        ("Shivalik & Doon valleys", "शिवालिक एवं दून घाटियाँ", "Outer hills; Dehradun valley", "बाहरी पहाड़ियाँ; देहरादून घाटी"),
        ("Bhabar", "भाबर", "Porous gravel belt at the foot of the hills", "पहाड़ों की तलहटी की कंकरीली पट्टी"),
        ("Terai", "तराई", "Marshy, fertile plain – Udham Singh Nagar", "दलदली उपजाऊ मैदान – ऊधमसिंह नगर"),
    ], caption=("Top of the figure = north (Tibet side); bottom = south (plains).", "चित्र का ऊपरी भाग = उत्तर (तिब्बत की ओर); निचला = दक्षिण (मैदान)।")),
    # ---- Geography / environment -----------------------------------------------
    D("atmosphere", "gs_geography/earth", "layers", ("Layers of the atmosphere", "वायुमंडल की परतें"), [
        ("Exosphere", "बहिर्मंडल", "Outermost; merges into space", "सबसे बाहरी; अंतरिक्ष में विलीन"),
        ("Thermosphere", "तापमंडल", "Ionosphere – reflects radio waves; auroras", "आयनमंडल – रेडियो तरंगें परावर्तित; ध्रुवीय ज्योति"),
        ("Mesosphere", "मध्यमंडल", "Coldest layer; meteors burn up", "सबसे ठंडी परत; उल्काएँ जल जाती हैं"),
        ("Stratosphere", "समतापमंडल", "Ozone layer; jet aircraft", "ओज़ोन परत; जेट विमान"),
        ("Troposphere", "क्षोभमंडल", "Weather happens here; temperature falls with height", "मौसम की घटनाएँ; ऊँचाई के साथ तापमान घटता है"),
    ], caption=("Lowest layer at the bottom.", "सबसे निचली परत नीचे।")),
    D("earth_interior", "gs_geography/earth", "nested", ("Interior of the Earth", "पृथ्वी की आंतरिक संरचना"), [
        ("Crust", "भूपर्पटी", "Thinnest; SiAl (continents), SiMa (ocean floor)", "सबसे पतली; सियाल (महाद्वीप), सीमा (महासागर तल)"),
        ("Mantle", "मैंटल", "Largest by volume; magma source", "आयतन में सबसे बड़ी; मैग्मा का स्रोत"),
        ("Outer core", "बाह्य क्रोड", "Liquid iron–nickel", "तरल लोहा–निकल"),
        ("Inner core", "आंतरिक क्रोड", "Solid iron–nickel (NiFe)", "ठोस लोहा–निकल (निफ़े)"),
    ]),
    D("water_cycle", "environment/ecology", "cycle", ("The water cycle", "जल चक्र"), [
        ("Evaporation", "वाष्पीकरण", "Sun heats water bodies", "सूर्य जल को गर्म करता है"),
        ("Condensation", "संघनन", "Vapour cools into clouds", "वाष्प ठंडी होकर बादल बनती है"),
        ("Precipitation", "वर्षण", "Rain, snow, hail", "वर्षा, हिम, ओले"),
        ("Collection", "संग्रहण", "Rivers, lakes, ground water", "नदियाँ, झीलें, भूजल"),
    ]),
    D("food_chain", "environment/ecology", "flow", ("A food chain", "एक खाद्य शृंखला"), [
        ("Grass – producer", "घास – उत्पादक", "Makes food by photosynthesis", "प्रकाश संश्लेषण से भोजन बनाती है"),
        ("Grasshopper – primary consumer", "टिड्डा – प्राथमिक उपभोक्ता", "Herbivore", "शाकाहारी"),
        ("Frog – secondary consumer", "मेंढक – द्वितीयक उपभोक्ता", "Eats insects", "कीट खाता है"),
        ("Snake – tertiary consumer", "साँप – तृतीयक उपभोक्ता", "Eats frogs", "मेंढक खाता है"),
        ("Eagle – top consumer", "बाज़ – शीर्ष उपभोक्ता", "No natural predator", "कोई प्राकृतिक शिकारी नहीं"),
    ], caption=("Only about 10% of energy passes to the next level (Lindeman's 10% law).", "अगले स्तर तक लगभग 10% ऊर्जा ही पहुँचती है (लिंडमैन का 10% नियम)।")),
    D("energy_pyramid", "environment/ecology", "layers", ("Pyramid of energy", "ऊर्जा का पिरामिड"), [
        ("Top carnivores", "शीर्ष मांसाहारी", "≈ 10 units", "≈ 10 इकाई"),
        ("Secondary consumers", "द्वितीयक उपभोक्ता", "≈ 100 units", "≈ 100 इकाई"),
        ("Primary consumers", "प्राथमिक उपभोक्ता", "≈ 1,000 units", "≈ 1,000 इकाई"),
        ("Producers", "उत्पादक", "≈ 10,000 units", "≈ 10,000 इकाई"),
    ], pyramid=True, caption=("The pyramid of energy is always upright.", "ऊर्जा का पिरामिड सदैव सीधा होता है।")),
    # ---- Polity --------------------------------------------------------------
    D("parliament", "gs_polity/union", "tree", ("Parliament of India (Article 79)", "भारत की संसद (अनुच्छेद 79)"), [], children=[
        (("President", "राष्ट्रपति"), [("Summons and prorogues the Houses", "सदनों को आहूत एवं सत्रावसान करते हैं"), ("Assent makes a bill a law", "स्वीकृति से विधेयक क़ानून बनता है")]),
        (("Lok Sabha", "लोक सभा"), [("543 elected seats", "543 निर्वाचित सीटें"), ("Term 5 years; minimum age 25", "कार्यकाल 5 वर्ष; न्यूनतम आयु 25"), ("Presided over by the Speaker", "अध्यक्षता: अध्यक्ष (स्पीकर)")]),
        (("Rajya Sabha", "राज्य सभा"), [("Maximum 250; 12 nominated", "अधिकतम 250; 12 मनोनीत"), ("Permanent house; 1/3 retire every 2 years", "स्थायी सदन; हर 2 वर्ष में 1/3 सदस्य सेवानिवृत्त"), ("Chairman: Vice-President", "सभापति: उपराष्ट्रपति")]),
    ], root=_t(("Parliament", "संसद"))),
    D("bill_to_law", "gs_polity/parliament_procedure", "flow", ("How an ordinary bill becomes a law", "साधारण विधेयक क़ानून कैसे बनता है"), [
        ("Introduction & first reading", "पुरःस्थापन एवं प्रथम वाचन", "In either House", "किसी भी सदन में"),
        ("Second reading", "द्वितीय वाचन", "Clause-by-clause; may go to a committee", "खंडवार विचार; समिति को भेजा जा सकता है"),
        ("Third reading", "तृतीय वाचन", "Passed or rejected as a whole", "पूर्ण रूप से पारित या अस्वीकृत"),
        ("Other House", "दूसरा सदन", "Same three stages; deadlock → joint sitting (Art. 108)", "यही तीन चरण; गतिरोध → संयुक्त बैठक (अनु. 108)"),
        ("President's assent (Art. 111)", "राष्ट्रपति की स्वीकृति (अनु. 111)", "Assent, withhold, or return once", "स्वीकृति, रोकना या एक बार लौटाना"),
        ("Act", "अधिनियम", "Published in the Gazette", "राजपत्र में प्रकाशित"),
    ]),
    D("panchayati_raj", "gs_polity/local_bodies", "flow", ("Three tiers of Panchayati Raj (73rd Amendment, 1992)", "पंचायती राज के तीन स्तर (73वाँ संशोधन, 1992)"), [
        ("Zila Panchayat", "ज़िला पंचायत", "District level", "ज़िला स्तर"),
        ("Kshetra Panchayat", "क्षेत्र पंचायत", "Block level", "विकासखंड स्तर"),
        ("Gram Panchayat", "ग्राम पंचायत", "Village level; Gram Sabha = all adult voters", "ग्राम स्तर; ग्राम सभा = सभी वयस्क मतदाता"),
    ], caption=("States with population under 20 lakh may skip the middle tier.", "20 लाख से कम जनसंख्या वाले राज्य मध्य स्तर छोड़ सकते हैं।")),
    D("courts", "gs_polity/judiciary_states", "flow", ("Hierarchy of courts", "न्यायालयों का पदानुक्रम"), [
        ("Supreme Court", "सर्वोच्च न्यायालय", "Article 124; New Delhi", "अनुच्छेद 124; नई दिल्ली"),
        ("High Courts", "उच्च न्यायालय", "Article 214; Uttarakhand HC at Nainital", "अनुच्छेद 214; उत्तराखंड उच्च न्यायालय नैनीताल में"),
        ("District & Sessions Courts", "ज़िला एवं सत्र न्यायालय", "Civil (District Judge) and criminal (Sessions Judge)", "दीवानी (ज़िला न्यायाधीश) एवं फ़ौजदारी (सत्र न्यायाधीश)"),
        ("Subordinate courts", "अधीनस्थ न्यायालय", "Civil Judge, Judicial Magistrate", "सिविल जज, न्यायिक मजिस्ट्रेट"),
    ]),
    # ---- Economy ---------------------------------------------------------------
    D("banking", "gs_economy/banking", "tree", ("Structure of banking in India", "भारत में बैंकिंग की संरचना"), [], children=[
        (("Scheduled commercial banks", "अनुसूचित वाणिज्यिक बैंक"), [("Public sector (SBI, PNB …)", "सार्वजनिक क्षेत्र (एसबीआई, पीएनबी …)"), ("Private sector", "निजी क्षेत्र"), ("Foreign banks", "विदेशी बैंक"), ("Regional Rural Banks", "क्षेत्रीय ग्रामीण बैंक")]),
        (("Cooperative banks", "सहकारी बैंक"), [("Urban cooperative banks", "शहरी सहकारी बैंक"), ("State & district cooperative banks", "राज्य एवं ज़िला सहकारी बैंक")]),
        (("Differentiated banks", "विभेदित बैंक"), [("Small finance banks", "लघु वित्त बैंक"), ("Payments banks", "भुगतान बैंक")]),
    ], root=_t(("Reserve Bank of India (1935)", "भारतीय रिज़र्व बैंक (1935)"))),
    D("sectors", "gs_economy/concepts", "tree", ("Sectors of the economy", "अर्थव्यवस्था के क्षेत्र"), [], children=[
        (("Primary", "प्राथमिक"), [("Agriculture, forestry, fishing, mining", "कृषि, वानिकी, मत्स्य, खनन")]),
        (("Secondary", "द्वितीयक"), [("Manufacturing, construction, electricity", "विनिर्माण, निर्माण, विद्युत")]),
        (("Tertiary", "तृतीयक"), [("Services: trade, transport, banking, tourism", "सेवाएँ: व्यापार, परिवहन, बैंकिंग, पर्यटन")]),
    ], root=_t(("Economy", "अर्थव्यवस्था"))),
    # ---- Science -----------------------------------------------------------------
    D("heart", "science/human_body", "cycle", ("Path of blood through the heart", "हृदय में रक्त का मार्ग"), [
        ("Right atrium", "दायाँ आलिंद", "Receives impure blood (vena cava)", "अशुद्ध रक्त प्राप्त (महाशिरा)"),
        ("Right ventricle", "दायाँ निलय", "Pumps to lungs (pulmonary artery)", "फेफड़ों को (फुफ्फुसीय धमनी)"),
        ("Lungs", "फेफड़े", "Blood gets oxygen", "रक्त ऑक्सीजन लेता है"),
        ("Left atrium", "बायाँ आलिंद", "Receives pure blood (pulmonary vein)", "शुद्ध रक्त प्राप्त (फुफ्फुसीय शिरा)"),
        ("Left ventricle", "बायाँ निलय", "Pumps to body (aorta)", "शरीर को (महाधमनी)"),
        ("Body", "शरीर", "Oxygen used; blood returns", "ऑक्सीजन उपयोग; रक्त लौटता है"),
    ], caption=("Double circulation: blood passes through the heart twice per round.", "दोहरा परिसंचरण: एक चक्र में रक्त दो बार हृदय से गुज़रता है।")),
    D("photosynthesis", "science/plants_space", "flow", ("Photosynthesis", "प्रकाश संश्लेषण"), [
        ("Carbon dioxide + water", "कार्बन डाइऑक्साइड + जल", "CO₂ from air, water from roots", "CO₂ वायु से, जल जड़ों से"),
        ("Sunlight + chlorophyll", "सूर्य प्रकाश + पर्णहरित", "In chloroplasts of leaves", "पत्तियों के हरितलवक में"),
        ("Glucose + oxygen", "ग्लूकोज़ + ऑक्सीजन", "Food is stored; oxygen released", "भोजन संचित; ऑक्सीजन मुक्त"),
    ], caption=("6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂", "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂")),
    D("em_spectrum", "science/light_electricity", "layers", ("Electromagnetic spectrum (longest wavelength at top)", "विद्युत चुंबकीय स्पेक्ट्रम (सबसे लंबी तरंगदैर्ध्य ऊपर)"), [
        ("Radio waves", "रेडियो तरंगें", "Radio, TV broadcast", "रेडियो, टीवी प्रसारण"),
        ("Microwaves", "सूक्ष्म तरंगें", "Radar, mobile, oven", "रडार, मोबाइल, ओवन"),
        ("Infrared", "अवरक्त", "Heat, remote controls", "ऊष्मा, रिमोट कंट्रोल"),
        ("Visible light", "दृश्य प्रकाश", "VIBGYOR", "बैनीआहपीनाला"),
        ("Ultraviolet", "पराबैंगनी", "Vitamin D; absorbed by ozone", "विटामिन D; ओज़ोन द्वारा अवशोषित"),
        ("X-rays", "एक्स-किरणें", "Medical imaging", "चिकित्सा इमेजिंग"),
        ("Gamma rays", "गामा किरणें", "Highest energy; cancer therapy", "सर्वाधिक ऊर्जा; कैंसर उपचार"),
    ], caption=("Going down: wavelength decreases, frequency and energy increase.", "नीचे जाने पर: तरंगदैर्ध्य घटती, आवृत्ति एवं ऊर्जा बढ़ती है।")),
    # ---- Maths & reasoning ---------------------------------------------------------
    D("number_sets", "maths/number_system", "nested", ("Number sets inside one another", "संख्या समुच्चय एक-दूसरे के भीतर"), [
        ("Real numbers", "वास्तविक संख्याएँ", "Rational + irrational (√2, π)", "परिमेय + अपरिमेय (√2, π)"),
        ("Rational numbers", "परिमेय संख्याएँ", "p/q, q ≠ 0", "p/q, q ≠ 0"),
        ("Integers", "पूर्णांक", "… −2, −1, 0, 1, 2 …", "… −2, −1, 0, 1, 2 …"),
        ("Whole numbers", "पूर्ण संख्याएँ", "0, 1, 2, 3 …", "0, 1, 2, 3 …"),
        ("Natural numbers", "प्राकृत संख्याएँ", "1, 2, 3 …", "1, 2, 3 …"),
    ]),
    D("syllogism_venn", "reasoning/syllogism_puzzles", "venn", ("Syllogism statements as Venn diagrams", "न्याय निगमन कथन वेन आरेख में"), [
        ("All A are B", "सभी A, B हैं", "inside", "inside"),
        ("Some A are B", "कुछ A, B हैं", "overlap", "overlap"),
        ("No A is B", "कोई A, B नहीं है", "apart", "apart"),
    ], caption=("Draw the smallest possible diagram for each statement, then test every conclusion.", "प्रत्येक कथन का न्यूनतम आरेख बनाएँ, फिर हर निष्कर्ष की जाँच करें।")),
    D("compass", "reasoning/direction_ranking", "compass", ("Directions and turns", "दिशाएँ एवं मोड़"), [
        ("Right turn = clockwise 90°", "दायाँ मोड़ = दक्षिणावर्त 90°"),
        ("Left turn = anticlockwise 90°", "बायाँ मोड़ = वामावर्त 90°"),
        ("Sun rises in the east: in the morning your shadow falls to the west", "सूर्य पूर्व में उगता है: सुबह छाया पश्चिम की ओर"),
    ]),
    # ---- History -------------------------------------------------------------------
    D("freedom_timeline", "gs_history/national_movement", "timeline", ("Milestones of the freedom struggle", "स्वतंत्रता संग्राम के पड़ाव"), [
        ("1857", "1857", "First War of Independence", "प्रथम स्वतंत्रता संग्राम"),
        ("1885", "1885", "Indian National Congress founded", "भारतीय राष्ट्रीय कांग्रेस की स्थापना"),
        ("1905", "1905", "Partition of Bengal; Swadeshi movement", "बंगाल विभाजन; स्वदेशी आंदोलन"),
        ("1919", "1919", "Jallianwala Bagh massacre", "जलियाँवाला बाग़ हत्याकांड"),
        ("1920", "1920", "Non-Cooperation Movement", "असहयोग आंदोलन"),
        ("1930", "1930", "Dandi March – Civil Disobedience", "दांडी मार्च – सविनय अवज्ञा"),
        ("1942", "1942", "Quit India Movement", "भारत छोड़ो आंदोलन"),
        ("1947", "1947", "Independence – 15 August", "स्वतंत्रता – 15 अगस्त"),
    ]),
    D("mughals", "gs_history/mughals", "flow", ("Great Mughals in order", "महान मुग़ल क्रम से"), [
        ("Babur (1526–30)", "बाबर (1526–30)", "First Battle of Panipat, 1526", "पानीपत का प्रथम युद्ध, 1526"),
        ("Humayun", "हुमायूँ", "Lost to Sher Shah; returned 1555", "शेरशाह से हारा; 1555 में वापसी"),
        ("Akbar (1556–1605)", "अकबर (1556–1605)", "Second Battle of Panipat; Din-i-Ilahi", "पानीपत का द्वितीय युद्ध; दीन-ए-इलाही"),
        ("Jahangir", "जहाँगीर", "Chain of justice", "न्याय की ज़ंजीर"),
        ("Shah Jahan", "शाहजहाँ", "Taj Mahal", "ताजमहल"),
        ("Aurangzeb (1658–1707)", "औरंगज़ेब (1658–1707)", "Largest extent of the empire", "साम्राज्य का अधिकतम विस्तार"),
    ]),
    # ---- Pedagogy & computer -----------------------------------------------------------
    D("piaget", "pedagogy/cognitive", "flow", ("Piaget's stages of cognitive development", "पियाजे की संज्ञानात्मक विकास अवस्थाएँ"), [
        ("Sensorimotor (0–2 years)", "संवेदी-गामक (0–2 वर्ष)", "Object permanence", "वस्तु स्थायित्व"),
        ("Pre-operational (2–7 years)", "पूर्व-संक्रियात्मक (2–7 वर्ष)", "Egocentrism, symbolic play", "आत्मकेंद्रितता, प्रतीकात्मक खेल"),
        ("Concrete operational (7–11 years)", "मूर्त संक्रियात्मक (7–11 वर्ष)", "Conservation, reversibility", "संरक्षण, उत्क्रमणीयता"),
        ("Formal operational (11+ years)", "औपचारिक संक्रियात्मक (11+ वर्ष)", "Abstract, hypothetical thinking", "अमूर्त, परिकल्पनात्मक चिंतन"),
    ]),
    D("bloom", "pedagogy/assessment_policy", "layers", ("Bloom's taxonomy – cognitive domain (revised)", "ब्लूम का वर्गीकरण – संज्ञानात्मक पक्ष (संशोधित)"), [
        ("Create", "सृजन करना"), ("Evaluate", "मूल्यांकन करना"), ("Analyse", "विश्लेषण करना"),
        ("Apply", "अनुप्रयोग करना"), ("Understand", "समझना"), ("Remember", "स्मरण करना"),
    ], pyramid=True, caption=("Lower-order thinking at the base, higher-order at the top.", "निम्न स्तरीय चिंतन आधार पर, उच्च स्तरीय शीर्ष पर।")),
    D("computer_blocks", "computer/fundamentals", "tree", ("Block diagram of a computer", "कंप्यूटर का ब्लॉक आरेख"), [], children=[
        (("Input unit", "इनपुट इकाई"), [("Keyboard, mouse, scanner", "कीबोर्ड, माउस, स्कैनर")]),
        (("CPU", "सीपीयू"), [("Control Unit (CU)", "नियंत्रण इकाई (CU)"), ("Arithmetic Logic Unit (ALU)", "अंकगणितीय तार्किक इकाई (ALU)"), ("Memory: registers, RAM, ROM", "मेमोरी: रजिस्टर, RAM, ROM")]),
        (("Output unit", "आउटपुट इकाई"), [("Monitor, printer, speaker", "मॉनिटर, प्रिंटर, स्पीकर")]),
    ], root=_t(("Computer system", "कंप्यूटर प्रणाली"))),
]


def as_json():
    return DIAGRAMS
