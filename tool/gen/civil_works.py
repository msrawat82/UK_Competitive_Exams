"""Civil engineering, works papers: building materials and construction, surveying,
highways and railways, irrigation and water resources, water supply, sanitation,
environmental engineering, estimating and project planning."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "civil_works"


def build():
    rng = new_rng(S)
    bank = Bank(S, "ecvw")

    # ---- Materials and construction ----------------------------------------------------
    group(bank, rng, "cw_mix", "Nominal concrete mixes", "नामिक कंक्रीट मिश्रण", [
        ("M10", "M10", "1 : 3 : 6", "1 : 3 : 6"), ("M15", "M15", "1 : 2 : 4", "1 : 2 : 4"),
        ("M20", "M20", "1 : 1.5 : 3", "1 : 1.5 : 3"), ("M25", "M25", "1 : 1 : 2", "1 : 1 : 2"),
    ], "The nominal mix (cement : sand : coarse aggregate) of {a} concrete is:", "{ah} कंक्रीट का नामिक मिश्रण (सीमेंट : रेत : मोटा मसाला) है:",
        head=("Grade", "ग्रेड"), val=("Nominal mix", "नामिक मिश्रण"), exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।")

    group(bank, rng, "cw_rocks", "Building stones", "भवन निर्माण पत्थर", [
        ("Granite", "ग्रेनाइट", "Igneous rock", "आग्नेय चट्टान"), ("Basalt", "बेसाल्ट", "Igneous rock", "आग्नेय चट्टान"),
        ("Sandstone", "बलुआ पत्थर", "Sedimentary rock", "अवसादी चट्टान"), ("Limestone", "चूना पत्थर", "Sedimentary rock", "अवसादी चट्टान"),
        ("Marble", "संगमरमर", "Metamorphic rock", "रूपांतरित चट्टान"), ("Slate", "स्लेट", "Metamorphic rock", "रूपांतरित चट्टान"),
    ], "{a} is a:", "{ah} एक है:", head=("Stone", "पत्थर"), val=("Class", "वर्ग"), exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।")

    facts(bank, rng, "cw_materials", "Cement, bricks and concrete", "सीमेंट, ईंट एवं कंक्रीट", [
        ("What is the minimum initial setting time of ordinary Portland cement?", "साधारण पोर्टलैंड सीमेंट का न्यूनतम प्रारंभिक जमाव समय क्या है?", ("30 minutes", "30 मिनट"), [("10 minutes", "10 मिनट"), ("60 minutes", "60 मिनट"), ("90 minutes", "90 मिनट")], "OPC initial setting time ≥ 30 minutes.", "OPC का प्रारंभिक जमाव समय ≥ 30 मिनट।"),
        ("What is the maximum final setting time of ordinary Portland cement?", "साधारण पोर्टलैंड सीमेंट का अधिकतम अंतिम जमाव समय क्या है?", ("600 minutes", "600 मिनट"), [("60 minutes", "60 मिनट"), ("300 minutes", "300 मिनट"), ("1440 minutes", "1440 मिनट")], "Final setting time ≤ 600 minutes (10 hours).", "अंतिम जमाव समय ≤ 600 मिनट (10 घंटे)।"),
        ("Gypsum is added to cement clinker mainly to:", "सीमेंट क्लिंकर में जिप्सम मुख्यतः मिलाई जाती है:", ("control the setting time (prevent flash set)", "जमाव समय नियंत्रित करने (फ्लैश सेट रोकने) के लिए"), [("increase strength at 28 days", "28 दिन की सामर्थ्य बढ़ाने के लिए"), ("make cement waterproof", "सीमेंट जलरोधी बनाने के लिए"), ("improve colour", "रंग सुधारने के लिए")], "Gypsum retards the setting of C3A.", "जिप्सम C3A के जमाव को धीमा करती है।"),
        ("Which apparatus is used to find the initial and final setting time of cement?", "सीमेंट का प्रारंभिक एवं अंतिम जमाव समय किस उपकरण से ज्ञात किया जाता है?", ("Vicat apparatus", "विकैट उपकरण"), [("Le Chatelier apparatus", "ल-शातेलिये उपकरण"), ("Slump cone", "स्लंप शंकु"), ("Compression testing machine", "संपीडन परीक्षण मशीन")], "Vicat apparatus – consistency and setting time.", "विकैट उपकरण – संगति एवं जमाव समय।"),
        ("Which apparatus is used to test the soundness of cement?", "सीमेंट की सुदृढ़ता का परीक्षण किस उपकरण से होता है?", ("Le Chatelier apparatus", "ल-शातेलिये उपकरण"), [("Vicat apparatus", "विकैट उपकरण"), ("Slump cone", "स्लंप शंकु"), ("Vee-Bee consistometer", "वी-बी कंसिस्टोमीटर")], "Le Chatelier – expansion/soundness.", "ल-शातेलिये – प्रसार/सुदृढ़ता।"),
        ("Which compound of cement is mainly responsible for its early strength?", "सीमेंट का कौन-सा यौगिक मुख्यतः प्रारंभिक सामर्थ्य के लिए उत्तरदायी है?", "C₃S (tricalcium silicate)", ["C₂S (dicalcium silicate)", "C₃A (tricalcium aluminate)", "C₄AF (tetracalcium aluminoferrite)"], "C₃S hydrates fast and gives early strength.", "C₃S शीघ्र जलयोजित होकर प्रारंभिक सामर्थ्य देता है।"),
        ("Which test is used to measure the workability of concrete on site?", "स्थल पर कंक्रीट की कार्यक्षमता मापने हेतु कौन-सा परीक्षण प्रयुक्त होता है?", ("Slump test", "स्लंप परीक्षण"), [("Cube test", "घन परीक्षण"), ("Soundness test", "सुदृढ़ता परीक्षण"), ("Fineness test", "सूक्ष्मता परीक्षण")], "Slump test – workability.", "स्लंप परीक्षण – कार्यक्षमता।"),
        ("According to Abrams' law, strength of concrete decreases when:", "अब्राम्स नियम के अनुसार कंक्रीट की सामर्थ्य घटती है जब:", ("the water–cement ratio increases", "जल-सीमेंट अनुपात बढ़ता है"), [("the water–cement ratio decreases", "जल-सीमेंट अनुपात घटता है"), ("curing time increases", "तराई समय बढ़ता है"), ("the cement content increases", "सीमेंट की मात्रा बढ़ती है")], "Higher w/c ratio – lower strength.", "अधिक w/c अनुपात – कम सामर्थ्य।"),
        ("What is the nominal size of a modular brick (without mortar)?", "मॉड्यूलर ईंट का आकार (मसाला रहित) क्या है?", "190 × 90 × 90 mm", ["230 × 110 × 70 mm", "250 × 120 × 80 mm", "200 × 100 × 100 mm"], "Modular brick: 190 × 90 × 90 mm (200 × 100 × 100 with mortar).", "मॉड्यूलर ईंट: 190 × 90 × 90 mm (मसाले सहित 200 × 100 × 100)।"),
        ("Approximately how many modular bricks are needed for 1 m³ of brick masonry?", "1 m³ ईंट चिनाई में लगभग कितनी मॉड्यूलर ईंटें लगती हैं?", "500", ["250", "750", "1000"], "1 m³ / (0.2 × 0.1 × 0.1) = 500.", "1 m³ / (0.2 × 0.1 × 0.1) = 500।"),
        ("Efflorescence on brick walls is caused by:", "ईंट की दीवारों पर एफ्लोरेसेंस का कारण है:", ("soluble salts in the bricks", "ईंटों में घुलनशील लवण"), [("excess lime", "अधिक चूना"), ("poor curing of mortar only", "केवल मसाले की खराब तराई"), ("high ambient temperature", "उच्च तापमान")], "Soluble sulphates come out as white patches.", "घुलनशील सल्फेट सफ़ेद धब्बों के रूप में आते हैं।"),
        ("In English bond, the courses are laid:", "अंग्रेज़ी बंधन (इंग्लिश बॉन्ड) में पंक्तियाँ बिछाई जाती हैं:", ("alternate courses of headers and stretchers", "हेडर एवं स्ट्रेचर की बारी-बारी पंक्तियाँ"), [("headers and stretchers alternating within every course", "प्रत्येक पंक्ति में हेडर-स्ट्रेचर बारी-बारी से"), ("only as stretchers", "केवल स्ट्रेचर"), ("only as headers", "केवल हेडर")], "English bond – alternate courses of headers and stretchers.", "इंग्लिश बॉन्ड – हेडर एवं स्ट्रेचर की बारी-बारी पंक्तियाँ।"),
        ("In Flemish bond, each course contains:", "फ्लेमिश बंधन में प्रत्येक पंक्ति में होते हैं:", ("alternate headers and stretchers", "बारी-बारी से हेडर एवं स्ट्रेचर"), [("only headers", "केवल हेडर"), ("only stretchers", "केवल स्ट्रेचर"), ("only closers", "केवल क्लोज़र")], "Flemish bond – headers and stretchers alternate in the same course.", "फ्लेमिश बॉन्ड – एक ही पंक्ति में हेडर-स्ट्रेचर बारी-बारी।"),
        ("Where is a damp-proof course (DPC) normally provided in a building?", "भवन में नमी-रोधी परत (DPC) सामान्यतः कहाँ दी जाती है?", ("at plinth level", "प्लिंथ स्तर पर"), [("at roof level", "छत स्तर पर"), ("at lintel level", "लिंटल स्तर पर"), ("at the top of the parapet", "पैरापेट के ऊपर")], "DPC at plinth level stops rising damp.", "प्लिंथ पर DPC ऊपर चढ़ती नमी रोकती है।"),
        ("Which coat is applied on an existing bituminous surface before a new bituminous layer?", "नई बिटुमिनस परत से पहले मौजूदा बिटुमिनस सतह पर कौन-सा लेप लगाया जाता है?", ("tack coat", "टैक कोट"), [("prime coat", "प्राइम कोट"), ("seal coat", "सील कोट"), ("fog coat", "फॉग कोट")], "Tack coat – bonds new layer to old bituminous surface.", "टैक कोट – नई परत को पुरानी बिटुमिनस सतह से जोड़ता है।"),
        ("Which coat is applied on a granular base (such as WBM) before the bituminous layer?", "दानेदार आधार (जैसे WBM) पर बिटुमिनस परत से पहले कौन-सा लेप लगता है?", ("prime coat", "प्राइम कोट"), [("tack coat", "टैक कोट"), ("seal coat", "सील कोट"), ("grout coat", "ग्राउट कोट")], "Prime coat – on a granular base.", "प्राइम कोट – दानेदार आधार पर।"),
    ])

    # ---- Surveying ---------------------------------------------------------------------
    group(bank, rng, "cw_survey_f", "Surveying: formulas", "सर्वेक्षण: सूत्र", [
        F("check for levelling by the rise and fall method (last RL − first RL equals)", "समतलन में उत्थान-पतन विधि की जाँच (अंतिम RL − प्रथम RL बराबर)", "ΣBS − ΣFS"),
        F("height of instrument (collimation) method: reduced level of a point", "उपकरण ऊँचाई (संघट्टन) विधि में किसी बिंदु का समानीत तल", "HI − foresight"),
        F("tangent length of a simple circular curve", "सरल वृत्ताकार वक्र की स्पर्शरेखा लंबाई", "R tan(Δ/2)"),
        F("length of a simple circular curve (Δ in degrees)", "सरल वृत्ताकार वक्र की लंबाई (Δ अंशों में)", "πRΔ/180"),
        F("external distance (apex distance) of a simple curve", "सरल वक्र की बाह्य दूरी (शीर्ष दूरी)", "R(sec(Δ/2) − 1)"),
        F("long chord of a simple circular curve", "सरल वृत्ताकार वक्र की दीर्घ जीवा", "2R sin(Δ/2)"),
        F("Simpson's one-third rule area for equally spaced ordinates (spacing d)", "समान दूरी (d) की कोटियों के लिए सिम्पसन का एक-तिहाई नियम क्षेत्रफल", "(d/3)[first + last + 4(odd) + 2(even)]"),
        F("trapezoidal rule area for equally spaced ordinates (spacing d)", "समान दूरी (d) की कोटियों के लिए समलंब नियम क्षेत्रफल", "d[(first + last)/2 + sum of the others]"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "cw_survey", "Surveying: instruments and rules", "सर्वेक्षण: उपकरण एवं नियम", [
        ("How many links does Gunter's chain have?", "गंटर की ज़ंजीर में कितनी कड़ियाँ होती हैं?", "100", ["50", "150", "200"], "Gunter's chain: 66 ft, 100 links.", "गंटर ज़ंजीर: 66 फ़ीट, 100 कड़ियाँ।"),
        ("What is the length of the metric chain most commonly used in India?", "भारत में सर्वाधिक प्रयुक्त मीट्रिक ज़ंजीर की लंबाई कितनी है?", ("20 m (also 30 m)", "20 m (30 m भी)"), [("10 m", "10 m"), ("50 m", "50 m"), ("100 m", "100 m")], "Metric chains: 20 m and 30 m.", "मीट्रिक ज़ंजीरें: 20 m एवं 30 m।"),
        ("The fore bearing and back bearing of a line differ by:", "किसी रेखा का अग्र दिक्मान एवं पश्च दिक्मान आपस में अंतर रखते हैं:", "180°", ["90°", "270°", "360°"], "BB = FB ± 180°.", "BB = FB ± 180°।"),
        ("Closed contour lines with higher values inside indicate a:", "भीतर उच्च मान वाली बंद समोच्च रेखाएँ दर्शाती हैं:", ("hill", "पहाड़ी"), [("depression", "गड्ढा"), ("valley", "घाटी"), ("ridge line", "कटक रेखा")], "Higher values inside – hill; lower inside – depression.", "भीतर उच्च मान – पहाड़ी; निम्न मान – गड्ढा।"),
        ("Which plane-table method fixes a point by sighting from two known stations?", "समतल मेज़ की कौन-सी विधि दो ज्ञात स्टेशनों से दृष्टि द्वारा बिंदु स्थिर करती है?", ("Intersection", "प्रतिच्छेदन"), [("Radiation", "विकिरण"), ("Traversing", "चलन (ट्रैवर्स)"), ("Resection", "पश्च-प्रतिच्छेदन")], "Intersection – from two known stations.", "प्रतिच्छेदन – दो ज्ञात स्टेशनों से।"),
        ("Simpson's one-third rule requires:", "सिम्पसन के एक-तिहाई नियम में आवश्यक है:", ("an odd number of ordinates", "विषम संख्या में कोटियाँ"), [("an even number of ordinates", "सम संख्या में कोटियाँ"), ("exactly 3 ordinates", "ठीक 3 कोटियाँ"), ("any number of ordinates", "कोई भी संख्या में कोटियाँ")], "Even number of intervals = odd number of ordinates.", "सम अंतराल = विषम कोटियाँ।"),
        ("Rotating the telescope of a theodolite by 180° in the vertical plane about its horizontal axis is called:", "थियोडोलाइट की दूरदर्शी को क्षैतिज अक्ष पर ऊर्ध्वाधर तल में 180° घुमाना कहलाता है:", ("transiting", "ट्रांज़िटिंग"), [("swinging", "स्विंगिंग"), ("traversing", "ट्रैवर्सिंग"), ("centering", "सेंटरिंग")], "Transiting – plunging the telescope.", "ट्रांज़िटिंग – दूरदर्शी को पलटना।"),
        ("A permanent point of known elevation used as the starting point of levelling is called a:", "समतलन के आरंभ हेतु प्रयुक्त ज्ञात उन्नयन वाला स्थायी बिंदु कहलाता है:", ("bench mark", "बेंच मार्क"), [("back sight", "पश्च दर्शन"), ("change point", "परिवर्तन बिंदु"), ("datum plane", "आधार तल (डेटम)")], "Bench mark – point of known RL.", "बेंच मार्क – ज्ञात RL वाला बिंदु।"),
    ])

    # ---- Highways and railways ---------------------------------------------------------
    group(bank, rng, "cw_road_f", "Highway, runoff and irrigation formulas", "राजमार्ग, अपवाह एवं सिंचाई सूत्र", [
        F("superelevation: e + f in terms of speed V (km/h) and radius R (m)", "अधिवृत्ति: चाल V (km/h) एवं त्रिज्या R (m) के पदों में e + f", "V²/(127R)"),
        F("stopping sight distance (V in km/h, reaction time t in s, friction f)", "रोधन दृश्यता दूरी (V km/h, प्रतिक्रिया समय t s, घर्षण f)", "0.278Vt + V²/(254f)"),
        F("rational formula for peak runoff (A in ha, i in mm/h, Q in m³/s)", "अधिकतम अपवाह का तर्कसंगत सूत्र (A ha में, i mm/h में, Q m³/s में)", "Q = CiA/360"),
        F("delta Δ of a crop in terms of base period B (days) and duty D (ha/cumec), in metres", "आधार अवधि B (दिन) एवं ड्यूटी D (हेक्टेयर/क्यूमेक) के पदों में फसल का डेल्टा Δ (मीटर)", "8.64B/D"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "cw_roads", "Highways and railways: facts", "राजमार्ग एवं रेलवे: तथ्य", [
        ("Which test measures the hardness (consistency) of bitumen?", "बिटुमेन की कठोरता (संगति) कौन-सा परीक्षण मापता है?", ("Penetration test", "प्रवेश्यता परीक्षण"), [("Ductility test", "तन्यता परीक्षण"), ("Softening point test", "कोमलन बिंदु परीक्षण"), ("Flash point test", "ज्वलन बिंदु परीक्षण")], "Penetration test – grade of bitumen (e.g. 80/100).", "प्रवेश्यता परीक्षण – बिटुमेन का ग्रेड (जैसे 80/100)।"),
        ("Which test uses a ring and ball apparatus?", "रिंग एवं बॉल उपकरण किस परीक्षण में प्रयुक्त होता है?", ("Softening point test", "कोमलन बिंदु परीक्षण"), [("Penetration test", "प्रवेश्यता परीक्षण"), ("Ductility test", "तन्यता परीक्षण"), ("Abrasion test", "अपघर्षण परीक्षण")], "Ring and ball – softening point of bitumen.", "रिंग एवं बॉल – बिटुमेन का कोमलन बिंदु।"),
        ("The strength of a subgrade soil for flexible pavement design is expressed by its:", "लचीले फुटपाथ अभिकल्प में उपधरातल मृदा की सामर्थ्य किससे व्यक्त होती है?", ("CBR value", "CBR मान"), [("liquid limit", "तरल सीमा"), ("slump value", "स्लंप मान"), ("modulus of rupture", "भंजन मापांक")], "California Bearing Ratio.", "कैलिफ़ोर्निया बियरिंग रेशियो।"),
        ("Dowel bars in a concrete pavement are provided across:", "कंक्रीट फुटपाथ में डॉवेल छड़ें किस स्थान पर दी जाती हैं?", ("transverse expansion/contraction joints", "अनुप्रस्थ प्रसार/संकुचन जोड़"), [("longitudinal joints", "अनुदैर्ध्य जोड़"), ("pavement edges only", "केवल फुटपाथ किनारों पर"), ("the shoulder only", "केवल कंधे (शोल्डर) पर")], "Dowels transfer load across transverse joints; tie bars hold longitudinal joints.", "डॉवेल अनुप्रस्थ जोड़ों पर भार स्थानांतरित करते हैं; टाई बार अनुदैर्ध्य जोड़ों को बाँधते हैं।"),
        ("Who gave the theory for the analysis of stresses in rigid pavements?", "कठोर फुटपाथ में प्रतिबल विश्लेषण का सिद्धांत किसने दिया?", ("Westergaard", "वेस्टरगार्ड"), [("Terzaghi", "टरज़ाघी"), ("Lacey", "लेसी"), ("Bligh", "ब्लाई")], "Westergaard – rigid pavement stress analysis.", "वेस्टरगार्ड – कठोर फुटपाथ प्रतिबल विश्लेषण।"),
        ("What is the track gauge of Indian broad gauge?", "भारतीय ब्रॉड गेज की पटरी की चौड़ाई कितनी है?", "1676 mm", ["1000 mm", "1435 mm", "762 mm"], "Broad gauge – 1676 mm.", "ब्रॉड गेज – 1676 mm।"),
        ("What is the track gauge of metre gauge?", "मीटर गेज की पटरी की चौड़ाई कितनी है?", "1000 mm", ["1676 mm", "1435 mm", "762 mm"], "Metre gauge – 1000 mm.", "मीटर गेज – 1000 mm।"),
        ("What is the standard (international) track gauge?", "मानक (अंतर्राष्ट्रीय) पटरी चौड़ाई कितनी है?", "1435 mm", ["1676 mm", "1000 mm", "610 mm"], "Standard gauge – 1435 mm.", "मानक गेज – 1435 mm।"),
        ("What is the slope (coning) given to railway wheels?", "रेल पहियों को दिया जाने वाला ढाल (कोनिंग) कितना है?", "1 in 20", ["1 in 10", "1 in 40", "1 in 100"], "Coning of wheels – 1 in 20.", "पहियों की कोनिंग – 1 में 20।"),
        ("The road development plan of 1943 in India is known as the:", "भारत में 1943 की सड़क विकास योजना कहलाती है:", ("Nagpur Plan", "नागपुर योजना"), [("Bombay Plan", "बंबई योजना"), ("Jayakar Plan", "जयकर योजना"), ("Lucknow Plan", "लखनऊ योजना")], "Nagpur Plan (1943).", "नागपुर योजना (1943)।"),
    ])

    # ---- Irrigation and water resources ------------------------------------------------
    group(bank, rng, "cw_irrigation", "Irrigation and hydrology: who and what", "सिंचाई एवं जल विज्ञान: कौन और क्या", [
        ("Theory of creep for seepage under weirs", "बैराज के नीचे रिसाव का क्रीप सिद्धांत", "Bligh", "ब्लाई"),
        ("Theory of weighted creep", "भारित क्रीप का सिद्धांत", "Lane", "लेन"),
        ("Theory of independent variables for design of weirs on permeable foundations", "पारगम्य नींव पर वियर के अभिकल्प का स्वतंत्र चर सिद्धांत", "Khosla", "खोसला"),
        ("Regime theory for design of stable alluvial channels", "स्थिर जलोढ़ नहर अभिकल्प का रिजीम सिद्धांत", "Lacey", "लेसी"),
        ("Method of finding average rainfall using polygons around rain gauges", "वर्षामापी के चारों ओर बहुभुज द्वारा औसत वर्षा ज्ञात करने की विधि", "Thiessen polygon method", "थीसेन बहुभुज विधि"),
        ("Method of finding average rainfall using lines of equal rainfall", "समान वर्षा रेखाओं द्वारा औसत वर्षा ज्ञात करने की विधि", "Isohyetal method", "समवर्षा रेखा विधि"),
    ], "{a} is associated with:", "{ah} किससे संबंधित है?", reverse=("'{b}' is associated with:", "'{bh}' किससे संबंधित है?"),
        exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।", head=("Topic", "विषय"), val=("Associated with", "संबंधित"))

    facts(bank, rng, "cw_irr_facts", "Irrigation structures and dams", "सिंचाई संरचनाएँ एवं बाँध", [
        ("A structure that carries a canal over a natural drainage is called an:", "प्राकृतिक नाले के ऊपर से नहर ले जाने वाली संरचना कहलाती है:", ("aqueduct", "जलसेतु (एक्वाडक्ट)"), [("super passage", "सुपर पैसेज"), ("canal siphon", "नहर साइफन"), ("level crossing", "लेवल क्रॉसिंग")], "Aqueduct – canal over drain.", "एक्वाडक्ट – नाले के ऊपर नहर।"),
        ("A structure that carries a drainage over a canal is called a:", "नहर के ऊपर से नाला ले जाने वाली संरचना कहलाती है:", ("super passage", "सुपर पैसेज"), [("aqueduct", "जलसेतु (एक्वाडक्ट)"), ("syphon aqueduct", "साइफन एक्वाडक्ट"), ("escape", "एस्केप")], "Super passage – drain over canal.", "सुपर पैसेज – नहर के ऊपर नाला।"),
        ("The main difference between a barrage and a weir is that a barrage:", "बैराज एवं वियर में मुख्य अंतर यह है कि बैराज में:", ("has gates to regulate the water level", "जल स्तर नियंत्रित करने हेतु द्वार होते हैं"), [("has no gates", "द्वार नहीं होते"), ("is built of earth only", "केवल मिट्टी से बनता है"), ("is built only on hills", "केवल पहाड़ों पर बनता है")], "Barrage – gated; weir – fixed crest.", "बैराज – द्वार सहित; वियर – स्थिर शीर्ष।"),
        ("In a gravity dam, stability against sliding and overturning is obtained mainly from:", "गुरुत्व बाँध में फिसलन एवं उलटने के विरुद्ध स्थायित्व मुख्यतः मिलता है:", ("its own weight", "स्वयं के भार से"), [("arch action", "मेहराब क्रिया से"), ("tension cables", "तनन केबलों से"), ("the water level", "जल स्तर से")], "Gravity dams resist water thrust by self weight.", "गुरुत्व बाँध अपने भार से जल दाब सहते हैं।"),
        ("What is the height of Tehri Dam on the Bhagirathi (Uttarakhand)?", "भागीरथी (उत्तराखंड) पर टिहरी बाँध की ऊँचाई कितनी है?", "260.5 m", ["161 m", "100 m", "300 m"], "Tehri – 260.5 m earth and rockfill dam.", "टिहरी – 260.5 m मृदा एवं शैल भराव बाँध।"),
        ("What type of dam is the Tehri Dam?", "टिहरी बाँध किस प्रकार का बाँध है?", ("Earth and rockfill dam", "मृदा एवं शैल भराव बाँध"), [("Concrete arch dam", "कंक्रीट मेहराब बाँध"), ("Masonry gravity dam", "चिनाई गुरुत्व बाँध"), ("Buttress dam", "बट्रेस बाँध")], "Tehri – earth and rockfill.", "टिहरी – मृदा एवं शैल भराव।"),
        ("The ratio of the volume of water to the area irrigated by it is called the:", "जल की मात्रा एवं उससे सिंचित क्षेत्र का अनुपात कहलाता है:", ("delta (depth of water)", "डेल्टा (जल की गहराई)"), [("duty", "ड्यूटी"), ("base period", "आधार अवधि"), ("kor period", "कोर अवधि")], "Delta – depth of water on the crop; duty – area per cumec.", "डेल्टा – फसल पर जल की गहराई; ड्यूटी – प्रति क्यूमेक क्षेत्र।"),
        ("The area irrigated by one cumec of water during the base period is called the:", "आधार अवधि में एक क्यूमेक जल से सिंचित क्षेत्र कहलाता है:", ("duty", "ड्यूटी"), [("delta", "डेल्टा"), ("kor depth", "कोर गहराई"), ("outlet factor", "आउटलेट कारक")], "Duty – hectares per cumec.", "ड्यूटी – हेक्टेयर प्रति क्यूमेक।"),
    ])

    # ---- Water supply, sanitation and environment -------------------------------------
    group(bank, rng, "cw_water_f", "Population forecasting and project planning formulas", "जनसंख्या पूर्वानुमान एवं परियोजना नियोजन सूत्र", [
        F("arithmetic increase method of forecasting population after n decades", "n दशकों बाद जनसंख्या पूर्वानुमान की अंकगणितीय वृद्धि विधि", "P = P₀ + n·x̄"),
        F("geometric increase method of forecasting population (growth rate r %)", "जनसंख्या पूर्वानुमान की ज्यामितीय वृद्धि विधि (वृद्धि दर r %)", "P = P₀(1 + r/100)ⁿ"),
        F("expected time of an activity in PERT (optimistic to, most likely tm, pessimistic tp)", "PERT में गतिविधि का अपेक्षित समय (आशावादी to, संभावित tm, निराशावादी tp)", "(to + 4tm + tp)/6"),
        F("variance of an activity time in PERT", "PERT में गतिविधि समय का प्रसरण", "((tp − to)/6)²"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "cw_water", "Water supply and sewerage: facts", "जल आपूर्ति एवं मलजल: तथ्य", [
        ("Which chemical is most commonly used as a coagulant in water treatment?", "जल उपचार में सबसे अधिक प्रयुक्त स्कंदक रसायन कौन-सा है?", ("Alum (aluminium sulphate)", "फिटकरी (ऐल्युमिनियम सल्फेट)"), [("Bleaching powder", "ब्लीचिंग पाउडर"), ("Quicklime", "बिना बुझा चूना"), ("Sodium chloride", "सोडियम क्लोराइड")], "Alum causes flocculation.", "फिटकरी फ्लॉक बनाती है।"),
        ("Which filter works at the rate of about 3000–6000 litres per hour per square metre?", "लगभग 3000–6000 लीटर/घंटा/वर्ग मीटर की दर से कौन-सा फ़िल्टर कार्य करता है?", ("Rapid sand filter", "तीव्र बालू फ़िल्टर"), [("Slow sand filter", "मंद बालू फ़िल्टर"), ("Trickling filter", "ट्रिकलिंग फ़िल्टर"), ("Activated carbon filter", "सक्रिय कार्बन फ़िल्टर")], "Rapid sand filter – 3000–6000 L/h/m².", "तीव्र बालू फ़िल्टर – 3000–6000 L/h/m²।"),
        ("Which process is used to remove hardness of water by adding lime and soda ash?", "चूना एवं सोडा-ऐश मिलाकर जल की कठोरता हटाने की प्रक्रिया क्या है?", ("Lime–soda process", "चूना-सोडा प्रक्रिया"), [("Break-point chlorination", "ब्रेक-पॉइंट क्लोरीनेशन"), ("Aeration", "वातन"), ("Sedimentation", "अवसादन")], "Lime–soda softening.", "चूना-सोडा मृदुकरण।"),
        ("What is the desirable pH range of drinking water as per BIS?", "BIS के अनुसार पेयजल की वांछित pH सीमा क्या है?", "6.5 to 8.5", ["4.5 to 6.5", "7.5 to 9.5", "5 to 7"], "BIS drinking water pH – 6.5 to 8.5.", "BIS पेयजल pH – 6.5 से 8.5।"),
        ("What is the acceptable limit of fluoride in drinking water as per BIS?", "BIS के अनुसार पेयजल में फ्लोराइड की स्वीकार्य सीमा क्या है?", "1.0 mg/L", ["0.1 mg/L", "5.0 mg/L", "10 mg/L"], "Fluoride acceptable 1.0 mg/L, permissible 1.5 mg/L.", "फ्लोराइड स्वीकार्य 1.0 mg/L, अनुमेय 1.5 mg/L।"),
        ("BOD of sewage is measured over how many days at 20 °C?", "मलजल का BOD 20 °C पर कितने दिनों में मापा जाता है?", ("5 days", "5 दिन"), [("3 days", "3 दिन"), ("7 days", "7 दिन"), ("28 days", "28 दिन")], "Standard BOD – 5 days at 20 °C.", "मानक BOD – 20 °C पर 5 दिन।"),
        ("For the same sample of sewage, which is usually higher?", "एक ही मलजल नमूने के लिए सामान्यतः कौन अधिक होता है?", ("COD", "COD"), [("BOD", "BOD"), ("Both are always equal", "दोनों सदैव बराबर"), ("DO", "DO")], "COD ≥ BOD (it includes non-biodegradable matter).", "COD ≥ BOD (इसमें अजैव-अपघटनीय पदार्थ भी)।"),
        ("What is the minimum self-cleansing velocity usually adopted in sewers?", "मलजल नालियों में सामान्यतः न्यूनतम स्वतः-सफ़ाई वेग कितना रखा जाता है?", "0.6 m/s", ["0.1 m/s", "1.5 m/s", "3 m/s"], "Minimum velocity in sewers – about 0.6 m/s.", "नालियों में न्यूनतम वेग – लगभग 0.6 m/s।"),
        ("What is the flow velocity usually kept in a grit chamber?", "ग्रिट चैंबर में प्रवाह वेग सामान्यतः कितना रखा जाता है?", "0.3 m/s", ["0.03 m/s", "1 m/s", "3 m/s"], "Grit chamber – 0.3 m/s so that only grit settles.", "ग्रिट चैंबर – 0.3 m/s ताकि केवल कण बैठें।"),
        ("Which is the correct order of sewage treatment?", "मलजल उपचार का सही क्रम कौन-सा है?", ("Screening → grit removal → primary settling → biological treatment → disinfection", "जाली → ग्रिट निष्कासन → प्राथमिक अवसादन → जैविक उपचार → कीटाणुशोधन"), [("Biological treatment → screening → primary settling → grit removal", "जैविक उपचार → जाली → प्राथमिक अवसादन → ग्रिट निष्कासन"), ("Disinfection → screening → grit removal → settling", "कीटाणुशोधन → जाली → ग्रिट निष्कासन → अवसादन"), ("Primary settling → screening → disinfection → grit removal", "प्राथमिक अवसादन → जाली → कीटाणुशोधन → ग्रिट निष्कासन")], "Preliminary – primary – secondary – tertiary/disinfection.", "प्रारंभिक – प्राथमिक – द्वितीयक – तृतीयक/कीटाणुशोधन।"),
        ("Which sewage treatment process uses aeration with recycled biological sludge?", "वातन एवं पुनःचक्रित जैविक अवपंक वाली मलजल उपचार प्रक्रिया कौन-सी है?", ("Activated sludge process", "सक्रिय अवपंक प्रक्रिया"), [("Septic tank", "सेप्टिक टैंक"), ("Imhoff tank", "इमहॉफ़ टैंक"), ("Screening", "जाली निस्यंदन")], "ASP – aeration tank + secondary settling + sludge recycle.", "ASP – वातन टैंक + द्वितीयक अवसादन + अवपंक पुनःचक्रण।"),
        ("In a combined system of sewerage:", "संयुक्त मलजल प्रणाली में:", ("sewage and storm water flow in the same sewer", "मलजल एवं वर्षा जल एक ही नाली में बहते हैं"), [("sewage and storm water flow in separate sewers", "मलजल एवं वर्षा जल अलग नालियों में बहते हैं"), ("only storm water is collected", "केवल वर्षा जल एकत्र होता है"), ("only industrial waste is collected", "केवल औद्योगिक अपशिष्ट एकत्र होता है")], "Combined system – single sewer for both.", "संयुक्त प्रणाली – दोनों के लिए एक नाली।"),
        ("The minimum residual chlorine usually maintained at the consumer end is about:", "उपभोक्ता सिरे पर सामान्यतः बनाए रखा जाने वाला न्यूनतम अवशिष्ट क्लोरीन लगभग है:", "0.2 mg/L", ["2 mg/L", "5 mg/L", "0.02 mg/L"], "Residual chlorine – about 0.2 mg/L.", "अवशिष्ट क्लोरीन – लगभग 0.2 mg/L।"),
    ])

    facts(bank, rng, "cw_estimating", "Estimating and project planning", "आकलन एवं परियोजना नियोजन", [
        ("In the critical path method, the critical path is the:", "क्रांतिक पथ विधि में क्रांतिक पथ है:", ("longest path with zero total float", "शून्य कुल फ्लोट वाला सबसे लंबा पथ"), [("shortest path", "सबसे छोटा पथ"), ("path with maximum float", "अधिकतम फ्लोट वाला पथ"), ("path with the most activities", "सबसे अधिक गतिविधियों वाला पथ")], "Critical path – longest duration, zero float.", "क्रांतिक पथ – सबसे लंबी अवधि, शून्य फ्लोट।"),
        ("Who developed the bar chart used in construction planning?", "निर्माण नियोजन में प्रयुक्त बार चार्ट किसने विकसित किया?", ("Henry Gantt", "हेनरी गैंट"), [("Frederick Taylor", "फ्रेडरिक टेलर"), ("Hardy Cross", "हार्डी क्रॉस"), ("Karl Terzaghi", "कार्ल टरज़ाघी")], "Gantt chart – Henry Gantt.", "गैंट चार्ट – हेनरी गैंट।"),
        ("PERT is mainly used for projects whose activity durations are:", "PERT मुख्यतः उन परियोजनाओं के लिए है जिनमें गतिविधि अवधि:", ("uncertain (probabilistic)", "अनिश्चित (प्रायिकता आधारित)"), [("exactly known", "ठीक-ठीक ज्ञात"), ("always zero", "सदैव शून्य"), ("fixed by contract only", "केवल अनुबंध द्वारा निश्चित")], "PERT uses three time estimates.", "PERT तीन समय अनुमान प्रयोग करता है।"),
        ("Which estimate is prepared from the plinth area and the plinth area rate?", "प्लिंथ क्षेत्रफल एवं प्लिंथ क्षेत्र दर से कौन-सा आकलन बनता है?", ("Plinth area estimate", "प्लिंथ क्षेत्र आकलन"), [("Detailed estimate", "विस्तृत आकलन"), ("Revised estimate", "संशोधित आकलन"), ("Supplementary estimate", "पूरक आकलन")], "Plinth area estimate – approximate.", "प्लिंथ क्षेत्र आकलन – अनुमानित।"),
        ("Which method of earthwork or wall estimation uses the centre line length of walls?", "दीवारों की केंद्र रेखा लंबाई से आकलन करने वाली विधि कौन-सी है?", ("Centre line method", "केंद्र रेखा विधि"), [("Long wall–short wall method", "लंबी दीवार-छोटी दीवार विधि"), ("Mid-ordinate method", "मध्य कोटि विधि"), ("Prismoidal method", "प्रिज़्मॉइडल विधि")], "Centre line method – total centre line length × section.", "केंद्र रेखा विधि – कुल केंद्र रेखा लंबाई × परिच्छेद।"),
        ("Which document is the first record in which measurements of work done are entered?", "किए गए कार्य की माप जिस दस्तावेज़ में सर्वप्रथम दर्ज होती है, वह है:", ("Measurement book", "माप पुस्तिका (मेज़रमेंट बुक)"), [("Muster roll", "मस्टर रोल"), ("Cash book", "रोकड़ बही"), ("Stock register", "स्टॉक रजिस्टर")], "Measurement book – records measurements.", "माप पुस्तिका – मापों का अभिलेख।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for (to, tm, tp) in [(2, 4, 6), (3, 5, 13), (1, 4, 7), (4, 6, 14), (2, 3, 10), (5, 8, 17), (6, 9, 18), (2, 5, 8), (3, 7, 11)]:
        num(bank, rng, f"In PERT, an activity has optimistic time {to}, most likely time {tm} and pessimistic time {tp} days. What is the expected time?",
            f"PERT में किसी गतिविधि का आशावादी समय {to}, संभावित समय {tm} एवं निराशावादी समय {tp} दिन है। अपेक्षित समय क्या है?",
            round((to + 4 * tm + tp) / 6, 2), " days", "te = (to + 4tm + tp)/6.", "te = (to + 4tm + tp)/6।", unit_hi=" दिन", step=1)
    for fb in (30, 75, 120, 200, 250, 300, 45, 160):
        bb = fb + 180 if fb < 180 else fb - 180
        num(bank, rng, f"The fore bearing of a line is {fb}°. What is its back bearing?", f"किसी रेखा का अग्र दिक्मान {fb}° है। उसका पश्च दिक्मान क्या है?",
            bb, "°", "BB = FB ± 180°.", "BB = FB ± 180°।", step=10)
    for bm in (100, 150, 200):
        for bs in (1.5, 2.0, 2.5):
            for fs in (0.5, 1.0, 3.0):
                num(bank, rng, f"A bench mark has RL {bm} m. The back sight on it is {bs} m and the fore sight on a point is {fs} m. What is the RL of the point?",
                    f"एक बेंच मार्क का RL {bm} m है। उस पर पश्च दर्शन {bs} m एवं एक बिंदु पर अग्र दर्शन {fs} m है। उस बिंदु का RL क्या है?",
                    bm + bs - fs, " m", "RL = BM + BS − FS.", "RL = BM + BS − FS।", step=1)
    for R in (100, 200, 300):
        for D in (60, 90):
            num(bank, rng, f"Find the tangent length of a simple curve with radius {R} m and deflection angle {D}°.",
                f"त्रिज्या {R} m एवं विक्षेप कोण {D}° वाले सरल वक्र की स्पर्शरेखा लंबाई ज्ञात कीजिए।",
                round(R * math.tan(math.radians(D / 2)), 2), " m", "T = R tan(Δ/2).", "T = R tan(Δ/2)।", step=10)
    for R in (100, 200, 300):
        for D in (30, 60, 90):
            num(bank, rng, f"Find the length of a simple curve with radius {R} m and deflection angle {D}°.",
                f"त्रिज्या {R} m एवं विक्षेप कोण {D}° वाले सरल वक्र की लंबाई ज्ञात कीजिए।",
                round(math.pi * R * D / 180, 2), " m", "L = πRΔ/180.", "L = πRΔ/180।", step=10)
    for V in (60, 80, 100):
        for R in (200, 400):
            num(bank, rng, f"A road curve of radius {R} m is designed for {V} km/h. What is the value of e + f?",
                f"{R} m त्रिज्या का सड़क मोड़ {V} km/h के लिए अभिकल्पित है। e + f का मान क्या है?",
                round(V * V / (127 * R), 2), "", "e + f = V²/127R.", "e + f = V²/127R।", step=0.05)
    for V in (40, 60, 80):
        num(bank, rng, f"Find the stopping sight distance at {V} km/h (reaction time 2.5 s, f = 0.35).",
            f"{V} km/h पर रोधन दृश्यता दूरी ज्ञात कीजिए (प्रतिक्रिया समय 2.5 s, f = 0.35)।",
            round(0.278 * V * 2.5 + V * V / (254 * 0.35), 1), " m", "SSD = 0.278Vt + V²/254f.", "SSD = 0.278Vt + V²/254f।", step=5)
    for B in (120, 140):
        for D in (1000, 1400, 1800):
            num(bank, rng, f"A crop has a base period of {B} days and duty {D} hectares per cumec. What is its delta?",
                f"एक फसल की आधार अवधि {B} दिन एवं ड्यूटी {D} हेक्टेयर/क्यूमेक है। उसका डेल्टा क्या है?",
                round(8.64 * B / D, 2), " m", "Δ = 8.64B/D.", "Δ = 8.64B/D।", step=0.2)
    for C in (0.3, 0.6, 0.8):
        for i in (50, 100):
            for A in (36, 72, 108):
                num(bank, rng, f"Find the peak runoff by the rational formula for C = {C}, i = {i} mm/h and A = {A} ha.",
                    f"C = {C}, i = {i} mm/h एवं A = {A} हेक्टेयर के लिए तर्कसंगत सूत्र से अधिकतम अपवाह ज्ञात कीजिए।",
                    round(C * i * A / 360, 2), " m³/s", "Q = CiA/360.", "Q = CiA/360।", step=1)
    for pop in (20000, 50000, 100000):
        for lpcd in (135, 150, 200):
            num(bank, rng, f"A town of {pop:,} people needs {lpcd} litres per head per day. What is the daily water demand?",
                f"{pop:,} जनसंख्या वाले नगर को प्रति व्यक्ति प्रति दिन {lpcd} लीटर जल चाहिए। दैनिक जल मांग क्या है?",
                pop * lpcd / 1000, " m³/day", "Demand = population × per capita demand.", "मांग = जनसंख्या × प्रति व्यक्ति मांग।", unit_hi=" m³/दिन", step=500)
    for P0 in (10000, 20000):
        for r in (10, 20):
            for n in (1, 2):
                num(bank, rng, f"A town has {P0:,} people with a decadal growth rate of {r}%. What will its population be after {n} decade(s) by the geometric increase method?",
                    f"एक नगर की जनसंख्या {P0:,} एवं दशकीय वृद्धि दर {r}% है। ज्यामितीय वृद्धि विधि से {n} दशक बाद जनसंख्या क्या होगी?",
                    round(P0 * (1 + r / 100) ** n), "", "P = P₀(1 + r/100)ⁿ.", "P = P₀(1 + r/100)ⁿ।", step=500)
    for V in (10, 20, 35, 50):
        num(bank, rng, f"About how many modular bricks are needed for {V} m³ of brick masonry?", f"{V} m³ ईंट चिनाई के लिए लगभग कितनी मॉड्यूलर ईंटें चाहिए?",
            V * 500, "", "500 bricks per m³.", "500 ईंटें प्रति m³।", step=250)

    # ---- Second round: more computed practice --------------------------------------
    for d, ords in [(10, [2, 4, 5, 3, 1]), (5, [0, 3, 4, 2, 0]), (20, [1, 3, 6, 4, 2]), (10, [0, 2, 4, 6, 0]), (15, [2, 5, 7, 4, 1]), (4, [1, 2, 3, 2, 1]), (8, [0, 4, 6, 4, 0]), (6, [3, 5, 8, 5, 3])]:
        area = d * ((ords[0] + ords[-1]) / 2 + sum(ords[1:-1]))
        num(bank, rng, f"Ordinates {ords} m are measured at {d} m intervals. What is the area by the trapezoidal rule?",
            f"{d} m अंतराल पर कोटियाँ {ords} m मापी गईं। समलंब नियम से क्षेत्रफल क्या है?", area, " m²", "A = d[(first + last)/2 + sum of the others].", "A = d[(पहली + अंतिम)/2 + शेष का योग]।", step=10)
        simp = d / 3 * (ords[0] + ords[-1] + 4 * (ords[1] + ords[3]) + 2 * ords[2])
        num(bank, rng, f"Ordinates {ords} m are measured at {d} m intervals. What is the area by Simpson's one-third rule?",
            f"{d} m अंतराल पर कोटियाँ {ords} m मापी गईं। सिम्पसन के एक-तिहाई नियम से क्षेत्रफल क्या है?", round(simp, 2), " m²", "A = (d/3)[first + last + 4(odd) + 2(even)].", "A = (d/3)[पहली + अंतिम + 4(विषम) + 2(सम)]।", step=10)
    for L in (10, 20, 30):
        for B in (2, 3):
            for D in (1.5, 2):
                num(bank, rng, f"A trench is {L} m long, {B} m wide and {D} m deep. What is the volume of excavation?", f"एक खाई {L} m लंबी, {B} m चौड़ी एवं {D} m गहरी है। खुदाई का आयतन क्या है?",
                    L * B * D, " m³", "V = L × B × D.", "V = L × B × D।", step=10)
    for L in (5, 10):
        for H in (2, 3):
            for t in (0.1, 0.2, 0.3):
                num(bank, rng, f"About how many modular bricks are needed for a wall {L} m long, {H} m high and {t} m thick?", f"{L} m लंबी, {H} m ऊँची एवं {t} m मोटी दीवार हेतु लगभग कितनी मॉड्यूलर ईंटें चाहिए?",
                    round(L * H * t * 500), "", "Bricks = volume × 500.", "ईंटें = आयतन × 500।", step=100)
    for rain in [(40, 60, 80, 100), (20, 30, 50, 60), (55, 65, 75, 85), (10, 20, 30, 40), (90, 110, 70, 130), (45, 55, 65, 75), (12, 18, 24, 30), (100, 120, 140, 160)]:
        num(bank, rng, f"Four rain gauges record {rain[0]}, {rain[1]}, {rain[2]} and {rain[3]} mm. What is the average rainfall by the arithmetic mean method?",
            f"चार वर्षामापी {rain[0]}, {rain[1]}, {rain[2]} एवं {rain[3]} mm दर्ज करते हैं। समान्तर माध्य विधि से औसत वर्षा क्या है?", sum(rain) / 4, " mm", "Average = sum / number of gauges.", "औसत = योग / गेजों की संख्या।", step=5)
    for A in (2800, 5600, 8400, 14000):
        for D in (1400, 2800):
            num(bank, rng, f"A canal commands {A} hectares with a duty of {D} hectares per cumec. What discharge is needed?", f"एक नहर {A} हेक्टेयर क्षेत्र सींचती है, ड्यूटी {D} हेक्टेयर/क्यूमेक है। कितना निस्सरण चाहिए?",
                A / D, " cumec", "Q = A / D.", "Q = A / D।", step=1, unit_hi=" क्यूमेक")
    for supply in (2000, 5000, 10000, 20000):
        for pct in (75, 80, 85):
            num(bank, rng, f"A town supplies {supply:,} m³ of water a day and {pct}% reaches the sewers as sewage. What is the average sewage flow?", f"एक नगर प्रतिदिन {supply:,} m³ जल देता है और {pct}% मलजल बनकर नालियों में जाता है। औसत मलजल प्रवाह क्या है?",
                supply * pct / 100, " m³/day", "Sewage = 75–85% of water supplied.", "मलजल = आपूर्ति जल का 75–85%।", step=500, unit_hi=" m³/दिन")
    for D in (0.3, 0.45, 0.6, 0.9):
        for S_ in (0.001, 0.002, 0.004):
            v = (1 / 0.013) * (D / 4) ** (2 / 3) * math.sqrt(S_)
            num(bank, rng, f"A circular sewer of diameter {D} m (n = 0.013) runs full at a slope of {S_}. What is the velocity by Manning's formula?", f"{D} m व्यास की वृत्ताकार नाली (n = 0.013) {S_} ढाल पर पूर्ण बहती है। मैनिंग सूत्र से वेग क्या है?",
                round(v, 2), " m/s", "V = (1/n)(D/4)^(2/3) S^(1/2).", "V = (1/n)(D/4)^(2/3) S^(1/2)।", step=0.2)
    for dose in (1, 2, 3, 5):
        for Q in (5, 10, 20):
            num(bank, rng, f"Water flowing at {Q} million litres a day is dosed with chlorine at {dose} mg/L. How much chlorine is used per day?", f"{Q} मिलियन लीटर प्रतिदिन जल में {dose} mg/L क्लोरीन मिलाई जाती है। प्रतिदिन कितनी क्लोरीन लगती है?",
                dose * Q, " kg/day", "kg/day = dose (mg/L) × flow (ML/day).", "kg/दिन = मात्रा (mg/L) × प्रवाह (ML/दिन)।", step=5, unit_hi=" kg/दिन")
    for Vol in (500, 1000, 2000):
        for Qh in (100, 200, 250, 500):
            num(bank, rng, f"A settling tank of {Vol} m³ receives {Qh} m³/h. What is the detention time?", f"{Vol} m³ के अवसादन टैंक में {Qh} m³/h जल आता है। अवरोधन समय क्या है?",
                Vol / Qh, " hours", "t = V/Q.", "t = V/Q।", step=1, unit_hi=" घंटे")
    for s in (0.5, 0.8, 1.2, 1.5, 2.0, 2.4):
        num(bank, rng, f"In tacheometry with a horizontal sight, the staff intercept is {s} m and the multiplying constant is 100. What is the horizontal distance?", f"टैकियोमेट्री में क्षैतिज दृष्टि पर स्टाफ अंतरालक {s} m एवं गुणक 100 है। क्षैतिज दूरी क्या है?",
            100 * s, " m", "D = k·s.", "D = k·s।", step=10)
    for cm in (2, 4, 5):
        for scale in (10000, 25000, 50000, 100000):
            num(bank, rng, f"On a map of scale 1 : {scale:,}, two points are {cm} cm apart. What is the ground distance?", f"1 : {scale:,} पैमाने के मानचित्र पर दो बिंदु {cm} cm दूर हैं। भूमि पर दूरी क्या है?",
                cm * scale / 100, " m", "Ground = map × scale.", "भूमि = मानचित्र × पैमाना।", step=200)
    for rise, length in [(2, 100), (3, 100), (5, 100), (3, 60), (4, 80), (1, 50), (6, 120), (5, 200)]:
        num(bank, rng, f"A road rises {rise} m over a length of {length} m. What is the gradient in percent?", f"एक सड़क {length} m लंबाई में {rise} m ऊपर उठती है। ढाल प्रतिशत में क्या है?",
            round(rise / length * 100, 2), "%", "Gradient = rise / length × 100.", "ढाल = उत्थान / लंबाई × 100।", step=1)
    for vol, rate in [(100, 150), (250, 120), (500, 180), (60, 200), (320, 95), (1000, 75), (40, 250), (800, 110)]:
        num(bank, rng, f"{vol} m³ of earthwork costs ₹{rate} per m³. What is the total cost?", f"{vol} m³ मिट्टी कार्य की दर ₹{rate} प्रति m³ है। कुल लागत क्या है?",
            vol * rate, "", "Cost = quantity × rate.", "लागत = मात्रा × दर।", step=5000, unit_hi="")
    for L, B, t in [(5, 4, 0.12), (6, 4, 0.15), (8, 5, 0.15), (10, 6, 0.1), (4, 3, 0.12), (7, 5, 0.125)]:
        num(bank, rng, f"A roof slab is {L} m × {B} m and {t} m thick. What is the volume of concrete?", f"एक छत स्लैब {L} m × {B} m एवं {t} m मोटी है। कंक्रीट का आयतन क्या है?",
            round(L * B * t, 2), " m³", "V = L × B × t.", "V = L × B × t।", step=0.5)
    for P in (4, 9, 16, 25, 100):
        num(bank, rng, f"Using Kuichling's formula Q = 3182√P, what is the fire demand for a population of {P},000 (Q in litres/min)?", f"कुइचलिंग सूत्र Q = 3182√P से {P},000 जनसंख्या की अग्निशमन मांग क्या है (Q लीटर/मिनट)?",
            round(3182 * math.sqrt(P)), " L/min", "Q = 3182√P (P in thousands).", "Q = 3182√P (P हज़ार में)।", step=1000, unit_hi=" L/min")
    for C in (0.3, 0.6, 0.8):
        for A in (10, 20, 50):
            num(bank, rng, f"{A} hectares with runoff coefficient {C} receive 50 mm of rain. What is the runoff volume?", f"रन-ऑफ गुणांक {C} वाले {A} हेक्टेयर पर 50 mm वर्षा होती है। अपवाह आयतन क्या है?",
                round(C * 0.05 * A * 10000), " m³", "V = C × rainfall × area.", "V = C × वर्षा × क्षेत्रफल।", step=500)
    return bank
