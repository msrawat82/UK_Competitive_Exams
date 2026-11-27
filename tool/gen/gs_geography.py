"""Geography from fact tables."""
from . import more_geo_eco_sci
from . import round3_eco_geo
from . import round4_topup
from .common import Bank, new_rng

CAPITALS = [
    ("Andhra Pradesh", "आंध्र प्रदेश", "Amaravati", "अमरावती"), ("Arunachal Pradesh", "अरुणाचल प्रदेश", "Itanagar", "ईटानगर"),
    ("Assam", "असम", "Dispur", "दिसपुर"), ("Bihar", "बिहार", "Patna", "पटना"), ("Chhattisgarh", "छत्तीसगढ़", "Raipur", "रायपुर"),
    ("Goa", "गोवा", "Panaji", "पणजी"), ("Gujarat", "गुजरात", "Gandhinagar", "गांधीनगर"), ("Haryana", "हरियाणा", "Chandigarh", "चंडीगढ़"),
    ("Himachal Pradesh", "हिमाचल प्रदेश", "Shimla", "शिमला"), ("Jharkhand", "झारखंड", "Ranchi", "राँची"),
    ("Karnataka", "कर्नाटक", "Bengaluru", "बेंगलुरु"), ("Kerala", "केरल", "Thiruvananthapuram", "तिरुवनंतपुरम"),
    ("Madhya Pradesh", "मध्य प्रदेश", "Bhopal", "भोपाल"), ("Maharashtra", "महाराष्ट्र", "Mumbai", "मुंबई"), ("Manipur", "मणिपुर", "Imphal", "इंफाल"),
    ("Meghalaya", "मेघालय", "Shillong", "शिलांग"), ("Mizoram", "मिज़ोरम", "Aizawl", "आइज़ोल"), ("Nagaland", "नागालैंड", "Kohima", "कोहिमा"),
    ("Odisha", "ओडिशा", "Bhubaneswar", "भुवनेश्वर"), ("Punjab", "पंजाब", "Chandigarh", "चंडीगढ़"), ("Rajasthan", "राजस्थान", "Jaipur", "जयपुर"),
    ("Sikkim", "सिक्किम", "Gangtok", "गंगटोक"), ("Tamil Nadu", "तमिलनाडु", "Chennai", "चेन्नई"), ("Telangana", "तेलंगाना", "Hyderabad", "हैदराबाद"),
    ("Tripura", "त्रिपुरा", "Agartala", "अगरतला"), ("Uttar Pradesh", "उत्तर प्रदेश", "Lucknow", "लखनऊ"),
    ("Uttarakhand", "उत्तराखंड", "Dehradun", "देहरादून"), ("West Bengal", "पश्चिम बंगाल", "Kolkata", "कोलकाता"),
]

PARKS = [
    ("Kaziranga National Park", "काज़ीरंगा राष्ट्रीय उद्यान", "Assam", "असम"), ("Gir National Park", "गिर राष्ट्रीय उद्यान", "Gujarat", "गुजरात"),
    ("Sundarbans National Park", "सुंदरबन राष्ट्रीय उद्यान", "West Bengal", "पश्चिम बंगाल"), ("Ranthambore National Park", "रणथंभौर राष्ट्रीय उद्यान", "Rajasthan", "राजस्थान"),
    ("Kanha National Park", "कान्हा राष्ट्रीय उद्यान", "Madhya Pradesh", "मध्य प्रदेश"), ("Periyar National Park", "पेरियार राष्ट्रीय उद्यान", "Kerala", "केरल"),
    ("Bandipur National Park", "बांदीपुर राष्ट्रीय उद्यान", "Karnataka", "कर्नाटक"), ("Keibul Lamjao National Park", "केबुल लामजाओ राष्ट्रीय उद्यान", "Manipur", "मणिपुर"),
    ("Hemis National Park", "हेमिस राष्ट्रीय उद्यान", "Ladakh", "लद्दाख"), ("Jim Corbett National Park", "जिम कॉर्बेट राष्ट्रीय उद्यान", "Uttarakhand", "उत्तराखंड"),
]

RIVERS = [
    ("Godavari", "गोदावरी", "Trimbakeshwar (Nashik)", "त्र्यंबकेश्वर (नासिक)"), ("Krishna", "कृष्णा", "Mahabaleshwar", "महाबलेश्वर"),
    ("Kaveri", "कावेरी", "Talakaveri (Karnataka)", "तलकावेरी (कर्नाटक)"), ("Narmada", "नर्मदा", "Amarkantak", "अमरकंटक"),
    ("Bhagirathi", "भागीरथी", "Gaumukh (Gangotri glacier)", "गोमुख (गंगोत्री हिमनद)"), ("Yamuna", "यमुना", "Yamunotri", "यमुनोत्री"),
    ("Indus", "सिंधु", "Near Mansarovar (Tibet)", "मानसरोवर के पास (तिब्बत)"), ("Brahmaputra", "ब्रह्मपुत्र", "Tibet (as Tsangpo)", "तिब्बत (सांगपो के रूप में)"),
]

DAMS = [
    ("Tehri Dam", "टिहरी बाँध", "Bhagirathi", "भागीरथी"), ("Hirakud Dam", "हीराकुंड बाँध", "Mahanadi", "महानदी"),
    ("Bhakra Dam", "भाखड़ा बाँध", "Sutlej", "सतलुज"), ("Sardar Sarovar Dam", "सरदार सरोवर बाँध", "Narmada", "नर्मदा"),
    ("Nagarjuna Sagar Dam", "नागार्जुन सागर बाँध", "Krishna", "कृष्णा"), ("Mettur Dam", "मेट्टूर बाँध", "Kaveri", "कावेरी"),
]

LAKES = [
    ("Wular Lake", "वुलर झील", "Jammu & Kashmir", "जम्मू-कश्मीर"), ("Chilika Lake", "चिल्का झील", "Odisha", "ओडिशा"),
    ("Sambhar Lake", "सांभर झील", "Rajasthan", "राजस्थान"), ("Loktak Lake", "लोकटक झील", "Manipur", "मणिपुर"),
    ("Dal Lake", "डल झील", "Jammu & Kashmir (Srinagar)", "जम्मू-कश्मीर (श्रीनगर)"), ("Vembanad Lake", "वेम्बनाड झील", "Kerala", "केरल"),
]

SOILS = [("Black soil", "काली मिट्टी", "Cotton", "कपास"), ("Alluvial soil", "जलोढ़ मिट्टी", "Wheat and rice", "गेहूँ एवं धान"),
         ("Laterite soil", "लैटेराइट मिट्टी", "Cashew and tea", "काजू एवं चाय"), ("Arid (desert) soil", "मरुस्थलीय मिट्टी", "Millets like bajra", "बाजरा जैसे मोटे अनाज")]

STATES_CROPS = [("Tea", "चाय", "Assam", "असम"), ("Coffee", "कॉफ़ी", "Karnataka", "कर्नाटक"), ("Rubber", "रबड़", "Kerala", "केरल"),
                ("Jute", "जूट", "West Bengal", "पश्चिम बंगाल"), ("Cotton", "कपास", "Gujarat", "गुजरात"), ("Sugarcane", "गन्ना", "Uttar Pradesh", "उत्तर प्रदेश")]

MINERALS = [("Jharia coalfield", "झरिया कोयला क्षेत्र", "Jharkhand", "झारखंड"), ("Digboi oilfield", "डिगबोई तेल क्षेत्र", "Assam", "असम"),
            ("Jaduguda uranium mine", "जादूगोड़ा यूरेनियम खान", "Jharkhand", "झारखंड"), ("Kolar gold fields", "कोलार स्वर्ण क्षेत्र", "Karnataka", "कर्नाटक"),
            ("Mumbai High (offshore oil)", "मुंबई हाई (अपतटीय तेल)", "Maharashtra", "महाराष्ट्र")]

WORLD = [
    ("Largest ocean", "सबसे बड़ा महासागर", "Pacific", "प्रशांत"), ("Smallest ocean", "सबसे छोटा महासागर", "Arctic", "आर्कटिक"),
    ("Largest continent", "सबसे बड़ा महाद्वीप", "Asia", "एशिया"), ("Smallest continent", "सबसे छोटा महाद्वीप", "Australia", "ऑस्ट्रेलिया"),
    ("Longest river", "सबसे लंबी नदी", "Nile", "नील"), ("Largest hot desert", "सबसे बड़ा गर्म मरुस्थल", "Sahara", "सहारा"),
    ("Highest peak", "सर्वोच्च शिखर", "Mount Everest", "माउंट एवरेस्ट"), ("Deepest lake", "सबसे गहरी झील", "Baikal", "बैकाल"),
    ("Largest country by area", "क्षेत्रफल में सबसे बड़ा देश", "Russia", "रूस"), ("Smallest country", "सबसे छोटा देश", "Vatican City", "वेटिकन सिटी"),
    ("Largest planet", "सबसे बड़ा ग्रह", "Jupiter", "बृहस्पति"), ("Planet nearest the Sun", "सूर्य के सबसे निकट ग्रह", "Mercury", "बुध"),
    ("Hottest planet", "सबसे गर्म ग्रह", "Venus", "शुक्र"), ("The 'Red Planet'", "'लाल ग्रह'", "Mars", "मंगल"),
]

GRASSLANDS = [("Prairies", "प्रेयरी", "North America", "उत्तरी अमेरिका"), ("Pampas", "पंपास", "Argentina", "अर्जेंटीना"),
              ("Steppes", "स्टेपी", "Central Asia", "मध्य एशिया"), ("Veld", "वेल्ड", "South Africa", "दक्षिण अफ़्रीका"), ("Downs", "डाउन्स", "Australia", "ऑस्ट्रेलिया")]

STRAITS = [("Palk Strait", "पाक जलडमरूमध्य", "India and Sri Lanka", "भारत एवं श्रीलंका"), ("Strait of Gibraltar", "जिब्राल्टर जलडमरूमध्य", "Europe and Africa", "यूरोप एवं अफ़्रीका"),
           ("Bering Strait", "बेरिंग जलडमरूमध्य", "Asia and North America", "एशिया एवं उत्तरी अमेरिका"), ("Strait of Malacca", "मलक्का जलडमरूमध्य", "Malaysia and Sumatra", "मलेशिया एवं सुमात्रा")]

LAYERS = [("Troposphere", "क्षोभमंडल", "All weather happens here", "सभी मौसमी घटनाएँ"), ("Stratosphere", "समतापमंडल", "Contains the ozone layer", "ओज़ोन परत"),
          ("Mesosphere", "मध्यमंडल", "Meteors burn up", "उल्काएँ जल जाती हैं"), ("Thermosphere (ionosphere)", "तापमंडल (आयनमंडल)", "Reflects radio waves", "रेडियो तरंगें परावर्तित")]


def build():
    rng = new_rng("gs_geography")
    bank = Bank("gs_geography", "ggeo")
    bank.area = "g_capitals"
    bank.pairs(rng, CAPITALS, "What is the capital of {a}?", "{ah} की राजधानी क्या है?")
    bank.area = "g_parks"
    bank.pairs(rng, PARKS, "{a} is in which state/UT?", "{ah} किस राज्य/केंद्रशासित प्रदेश में है?")
    bank.area = "g_rivers"
    bank.pairs(rng, RIVERS, "Where does the {a} river rise?", "{ah} नदी का उद्गम कहाँ है?")
    bank.area = "g_rivers"
    bank.pairs(rng, DAMS, "{a} is built on which river?", "{ah} किस नदी पर बना है?")
    bank.area = "g_rivers"
    bank.pairs(rng, LAKES, "{a} is in:", "{ah} कहाँ है?")
    bank.area = "g_agri"
    bank.pairs(rng, SOILS, "{a} is best suited for:", "{ah} किसके लिए सर्वाधिक उपयुक्त है?")
    bank.area = "g_agri"
    bank.pairs(rng, STATES_CROPS, "Which state is the leading producer of {a}?", "{ah} का अग्रणी उत्पादक राज्य कौन-सा है?")
    bank.area = "g_minerals"
    bank.pairs(rng, MINERALS, "{a} is in which state?", "{ah} किस राज्य में है?")
    bank.area = "g_world"
    bank.pairs(rng, WORLD, "{a}:", "{ah}:")
    bank.area = "g_world"
    bank.pairs(rng, GRASSLANDS, "The {a} grasslands are in:", "{ah} घास के मैदान कहाँ हैं?")
    bank.area = "g_world"
    bank.pairs(rng, STRAITS, "The {a} separates:", "{ah} किन्हें अलग करता है?")
    bank.area = "g_atmos"
    bank.pairs(rng, LAYERS, "Which is true of the {a}?", "{ah} के बारे में कौन-सा सही है?")
    bank.area = "g_atmos"
    bank.reverse_pairs(rng, LAYERS, "Which layer of the atmosphere: {b}?", "वायुमंडल की कौन-सी परत: {bh}?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("geo_india", "Fact file: states, parks, rivers & resources", "तथ्य संग्रह: राज्य, उद्यान, नदियाँ एवं संसाधन", [
        ("States and capitals", "राज्य एवं राजधानियाँ", [H("State", "राज्य"), H("Capital", "राजधानी")], CAPITALS),
        ("National parks", "राष्ट्रीय उद्यान", [H("Park", "उद्यान"), H("State/UT", "राज्य/के.प्र.")], PARKS),
        ("Origin of rivers", "नदियों का उद्गम", [H("River", "नदी"), H("Rises at", "उद्गम")], RIVERS),
        ("Dams", "बाँध", [H("Dam", "बाँध"), H("River", "नदी")], DAMS),
        ("Lakes", "झीलें", [H("Lake", "झील"), H("Location", "स्थान")], LAKES),
        ("Soils and crops", "मिट्टी एवं फ़सल", [H("Soil", "मिट्टी"), H("Suited for", "उपयुक्त")], SOILS),
        ("Leading states", "अग्रणी राज्य", [H("Crop", "फ़सल"), H("State", "राज्य")], STATES_CROPS),
        ("Minerals", "खनिज", [H("Site", "स्थल"), H("State", "राज्य")], MINERALS),
    ])
    bank.topic("geo_world", "Fact file: world geography & atmosphere", "तथ्य संग्रह: विश्व भूगोल एवं वायुमंडल", [
        ("World records", "विश्व रिकॉर्ड", [H("Feature", "विशेषता"), H("Answer", "उत्तर")], WORLD),
        ("Grasslands", "घास के मैदान", [H("Grassland", "घास का मैदान"), H("Region", "क्षेत्र")], GRASSLANDS),
        ("Straits", "जलडमरूमध्य", [H("Strait", "जलडमरूमध्य"), H("Separates", "अलग करता है")], STRAITS),
        ("Layers of the atmosphere", "वायुमंडल की परतें", [H("Layer", "परत"), H("Feature", "विशेषता")], LAYERS),
    ])
    more_geo_eco_sci.geography(bank, rng)
    round3_eco_geo.geography(bank, rng)
    round4_topup.geography(bank, rng)
    return bank
