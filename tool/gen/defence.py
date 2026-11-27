"""Defence and security GK from fact tables."""
from .common import Bank, new_rng

FORCES = [("BSF", "बीएसएफ", "Pakistan and Bangladesh borders", "पाकिस्तान एवं बांग्लादेश सीमा", "1965"),
          ("ITBP", "आईटीबीपी", "India–China border", "भारत-चीन सीमा", "1962"),
          ("SSB", "एसएसबी", "Nepal and Bhutan borders", "नेपाल एवं भूटान सीमा", "1963"),
          ("CRPF", "सीआरपीएफ", "Internal security (largest CAPF)", "आंतरिक सुरक्षा (सबसे बड़ा बल)", "1939"),
          ("CISF", "सीआईएसएफ", "Industries, airports and PSUs", "उद्योग, हवाई अड्डे एवं सार्वजनिक उपक्रम", "1969"),
          ("Assam Rifles", "असम राइफल्स", "Indo-Myanmar border (oldest force)", "भारत-म्यांमार सीमा (सबसे पुराना बल)", "1835"),
          ("NSG", "एनएसजी", "Counter-terrorism ('Black Cats')", "आतंकवाद विरोधी ('ब्लैक कैट्स')", "1984")]

REGIMENTS = [("Garhwal Rifles", "गढ़वाल राइफल्स", "Lansdowne", "लैंसडौन"), ("Kumaon Regiment", "कुमाऊँ रेजिमेंट", "Ranikhet", "रानीखेत"),
             ("Rajputana Rifles", "राजपूताना राइफल्स", "Delhi Cantonment", "दिल्ली छावनी"), ("Sikh Regiment", "सिख रेजिमेंट", "Ramgarh", "रामगढ़"),
             ("Madras Regiment", "मद्रास रेजिमेंट", "Wellington", "वेलिंगटन"), ("Maratha Light Infantry", "मराठा लाइट इन्फ़ैंट्री", "Belagavi", "बेलगावी"),
             ("Jat Regiment", "जाट रेजिमेंट", "Bareilly", "बरेली"), ("Bihar Regiment", "बिहार रेजिमेंट", "Danapur", "दानापुर"),
             ("Grenadiers", "ग्रेनेडियर्स", "Jabalpur", "जबलपुर"), ("Assam Regiment", "असम रेजिमेंट", "Shillong", "शिलांग")]

AWARDS = [("Param Vir Chakra", "परमवीर चक्र", "Highest wartime gallantry award", "युद्धकाल का सर्वोच्च वीरता पुरस्कार"),
          ("Ashok Chakra", "अशोक चक्र", "Highest peacetime gallantry award", "शांतिकाल का सर्वोच्च वीरता पुरस्कार"),
          ("Maha Vir Chakra", "महावीर चक्र", "Second-highest wartime gallantry award", "युद्धकाल का दूसरा सर्वोच्च वीरता पुरस्कार"),
          ("Kirti Chakra", "कीर्ति चक्र", "Second-highest peacetime gallantry award", "शांतिकाल का दूसरा सर्वोच्च वीरता पुरस्कार"),
          ("Vir Chakra", "वीर चक्र", "Third-highest wartime gallantry award", "युद्धकाल का तीसरा सर्वोच्च वीरता पुरस्कार"),
          ("Shaurya Chakra", "शौर्य चक्र", "Third-highest peacetime gallantry award", "शांतिकाल का तीसरा सर्वोच्च वीरता पुरस्कार")]

DAYS = [("Army Day", "थल सेना दिवस", "15 January", "15 जनवरी"), ("Air Force Day", "वायु सेना दिवस", "8 October", "8 अक्टूबर"),
        ("Navy Day", "नौसेना दिवस", "4 December", "4 दिसंबर"), ("Kargil Vijay Diwas", "कारगिल विजय दिवस", "26 July", "26 जुलाई"),
        ("Vijay Diwas (1971 war)", "विजय दिवस (1971 युद्ध)", "16 December", "16 दिसंबर"), ("Armed Forces Flag Day", "सशस्त्र सेना झंडा दिवस", "7 December", "7 दिसंबर"),
        ("Infantry Day", "पैदल सेना दिवस", "27 October", "27 अक्टूबर")]

OPS = [("Operation Meghdoot", "ऑपरेशन मेघदूत", "Siachen Glacier, 1984", "सियाचिन हिमनद, 1984"), ("Operation Blue Star", "ऑपरेशन ब्लू स्टार", "Golden Temple, 1984", "स्वर्ण मंदिर, 1984"),
       ("Operation Vijay", "ऑपरेशन विजय", "Kargil war, 1999", "कारगिल युद्ध, 1999"), ("Operation Sindoor", "ऑपरेशन सिंदूर", "Strikes on terror camps after Pahalgam, 2025", "पहलगाम के बाद आतंकी ठिकानों पर प्रहार, 2025"),
       ("Surgical strikes", "सर्जिकल स्ट्राइक", "After the Uri attack, 2016", "उरी हमले के बाद, 2016"), ("Balakot air strike", "बालाकोट हवाई हमला", "After the Pulwama attack, 2019", "पुलवामा हमले के बाद, 2019")]

WEAPONS = [("Agni", "अग्नि", "Ballistic missile", "बैलिस्टिक मिसाइल"), ("BrahMos", "ब्रह्मोस", "Supersonic cruise missile (India–Russia)", "सुपरसोनिक क्रूज़ मिसाइल (भारत-रूस)"),
           ("Akash", "आकाश", "Surface-to-air missile", "सतह से हवा में मार करने वाली मिसाइल"), ("Nag", "नाग", "Anti-tank missile", "टैंक-रोधी मिसाइल"),
           ("Tejas", "तेजस", "Indigenous light combat aircraft", "स्वदेशी हल्का लड़ाकू विमान"), ("INS Vikrant", "आईएनएस विक्रांत", "First indigenous aircraft carrier", "पहला स्वदेशी विमानवाहक पोत")]

ACADEMIES = [("Indian Military Academy", "भारतीय सैन्य अकादमी", "Dehradun", "देहरादून"), ("National Defence Academy", "राष्ट्रीय रक्षा अकादमी", "Khadakwasla (Pune)", "खड़कवासला (पुणे)"),
             ("Officers Training Academy", "अधिकारी प्रशिक्षण अकादमी", "Chennai", "चेन्नई"), ("Indian Naval Academy", "भारतीय नौसेना अकादमी", "Ezhimala", "एझिमाला"),
             ("Air Force Academy", "वायु सेना अकादमी", "Dundigal (Hyderabad)", "डुंडीगल (हैदराबाद)")]

RANKS = [("Captain (Army)", "कैप्टन (थल सेना)", "Lieutenant (Navy) / Flight Lieutenant (Air Force)", "लेफ़्टिनेंट (नौसेना) / फ़्लाइट लेफ़्टिनेंट (वायु सेना)"),
         ("Major (Army)", "मेजर (थल सेना)", "Lieutenant Commander / Squadron Leader", "लेफ़्टिनेंट कमांडर / स्क्वाड्रन लीडर"),
         ("Colonel (Army)", "कर्नल (थल सेना)", "Captain (Navy) / Group Captain", "कैप्टन (नौसेना) / ग्रुप कैप्टन"),
         ("General (Army)", "जनरल (थल सेना)", "Admiral / Air Chief Marshal", "एडमिरल / एयर चीफ़ मार्शल")]


def build():
    rng = new_rng("defence")
    bank = Bank("defence", "gdef")
    roles = [(a, ah, b, bh) for a, ah, b, bh, _ in FORCES]
    years = [(a, ah, y, y) for a, ah, _, _, y in FORCES]
    bank.area = "d_forces"
    bank.pairs(rng, roles, "The {a} mainly guards / protects:", "{ah} मुख्यतः किसकी रक्षा करता है?")
    bank.area = "d_forces"
    bank.reverse_pairs(rng, roles, "Which force: {b}?", "कौन-सा बल: {bh}?")
    bank.area = "d_forces"
    bank.pairs(rng, years, "The {a} was raised in:", "{ah} का गठन कब हुआ?")
    bank.area = "d_regiments"
    bank.pairs(rng, REGIMENTS, "Where is the regimental centre of the {a}?", "{ah} का रेजिमेंटल केंद्र कहाँ है?")
    bank.area = "d_awards"
    bank.pairs(rng, AWARDS, "The {a} is the:", "{ah} क्या है?")
    bank.area = "d_awards"
    bank.reverse_pairs(rng, AWARDS, "Which award is the {b}?", "{bh} कौन-सा है?")
    bank.area = "d_days"
    bank.pairs(rng, DAYS, "{a} is observed on:", "{ah} कब मनाया जाता है?")
    bank.area = "d_days"
    bank.pairs(rng, OPS, "{a} is related to:", "{ah} किससे संबंधित है?")
    bank.area = "d_weapons"
    bank.pairs(rng, WEAPONS, "{a} is a/an:", "{ah} क्या है?")
    bank.area = "d_regiments"
    bank.pairs(rng, ACADEMIES, "Where is the {a}?", "{ah} कहाँ है?")
    bank.area = "d_weapons"
    bank.pairs(rng, RANKS, "Equivalent rank of {a}:", "{ah} का समकक्ष रैंक:")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("def_tables", "Fact file: forces, regiments, awards & operations", "तथ्य संग्रह: बल, रेजिमेंट, पुरस्कार एवं अभियान", [
        ("Central Armed Police Forces", "केंद्रीय सशस्त्र पुलिस बल", [H("Force", "बल"), H("Role", "भूमिका"), H("Raised", "गठन")], FORCES),
        ("Regimental centres", "रेजिमेंटल केंद्र", [H("Regiment", "रेजिमेंट"), H("Centre", "केंद्र")], REGIMENTS),
        ("Gallantry awards", "वीरता पुरस्कार", [H("Award", "पुरस्कार"), H("Rank", "स्थान")], AWARDS),
        ("Important days", "महत्वपूर्ण दिवस", [H("Day", "दिवस"), H("Date", "तिथि")], DAYS),
        ("Operations", "अभियान", [H("Operation", "अभियान"), H("About", "विषय")], OPS),
        ("Weapons and platforms", "हथियार एवं प्लेटफ़ॉर्म", [H("Name", "नाम"), H("Type", "प्रकार")], WEAPONS),
        ("Training academies", "प्रशिक्षण अकादमियाँ", [H("Academy", "अकादमी"), H("Location", "स्थान")], ACADEMIES),
        ("Equivalent ranks", "समकक्ष रैंक", [H("Army", "थल सेना"), H("Navy / Air Force", "नौसेना / वायु सेना")], RANKS),
    ])
    return bank
