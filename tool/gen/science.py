"""General science from fact tables."""
from . import more_geo_eco_sci
from . import round3_ped_sci_comp
from . import round4_topup
from .common import Bank, new_rng

UNITS = [("Force", "बल", "Newton", "न्यूटन"), ("Work / energy", "कार्य / ऊर्जा", "Joule", "जूल"), ("Power", "शक्ति", "Watt", "वाट"),
         ("Pressure", "दाब", "Pascal", "पास्कल"), ("Frequency", "आवृत्ति", "Hertz", "हर्ट्ज़"), ("Electric current", "विद्युत धारा", "Ampere", "एम्पियर"),
         ("Potential difference", "विभवांतर", "Volt", "वोल्ट"), ("Resistance", "प्रतिरोध", "Ohm", "ओम"), ("Electric charge", "विद्युत आवेश", "Coulomb", "कूलॉम"),
         ("Temperature (SI)", "ताप (SI)", "Kelvin", "केल्विन"), ("Luminous intensity", "ज्योति तीव्रता", "Candela", "कैंडेला"), ("Amount of substance", "पदार्थ की मात्रा", "Mole", "मोल")]

INSTRUMENTS = [("Thermometer", "थर्मामीटर", "Temperature", "तापमान"), ("Barometer", "बैरोमीटर", "Atmospheric pressure", "वायुमंडलीय दाब"),
               ("Hygrometer", "हाइग्रोमीटर", "Humidity", "आर्द्रता"), ("Anemometer", "एनीमोमीटर", "Wind speed", "पवन वेग"),
               ("Ammeter", "एमीटर", "Electric current", "विद्युत धारा"), ("Voltmeter", "वोल्टमीटर", "Potential difference", "विभवांतर"),
               ("Odometer", "ओडोमीटर", "Distance travelled by a vehicle", "वाहन द्वारा तय दूरी"), ("Seismograph", "सीस्मोग्राफ", "Earthquake waves", "भूकंपीय तरंगें"),
               ("Lactometer", "लैक्टोमीटर", "Purity of milk", "दूध की शुद्धता"), ("Hydrometer", "हाइड्रोमीटर", "Density of liquids", "द्रवों का घनत्व"),
               ("Sphygmomanometer", "स्फ़िग्मोमैनोमीटर", "Blood pressure", "रक्तचाप"), ("Altimeter", "अल्टीमीटर", "Altitude", "ऊँचाई")]

VITAMINS = [("Vitamin A", "विटामिन A", "Night blindness", "रतौंधी"), ("Vitamin B1", "विटामिन B1", "Beriberi", "बेरी-बेरी"),
            ("Vitamin B3 (niacin)", "विटामिन B3 (नियासिन)", "Pellagra", "पेलाग्रा"), ("Vitamin B12", "विटामिन B12", "Pernicious anaemia", "घातक रक्ताल्पता"),
            ("Vitamin C", "विटामिन C", "Scurvy", "स्कर्वी"), ("Vitamin D", "विटामिन D", "Rickets", "रिकेट्स"),
            ("Vitamin K", "विटामिन K", "Poor blood clotting", "रक्त का थक्का न बनना"), ("Iodine", "आयोडीन", "Goitre", "घेंघा"), ("Iron", "लोहा", "Anaemia", "रक्ताल्पता")]

DISEASES = [("Tuberculosis", "क्षय रोग", "Bacterium", "जीवाणु"), ("Typhoid", "टाइफ़ाइड", "Bacterium", "जीवाणु"), ("Cholera", "हैज़ा", "Bacterium", "जीवाणु"),
            ("Tetanus", "टिटनेस", "Bacterium", "जीवाणु"), ("Leprosy", "कुष्ठ", "Bacterium", "जीवाणु"), ("Polio", "पोलियो", "Virus", "विषाणु"),
            ("Measles", "खसरा", "Virus", "विषाणु"), ("Rabies", "रेबीज़", "Virus", "विषाणु"), ("Dengue", "डेंगू", "Virus", "विषाणु"),
            ("AIDS", "एड्स", "Virus", "विषाणु"), ("Malaria", "मलेरिया", "Protozoan", "प्रोटोज़ोआ"), ("Kala-azar", "काला-अज़ार", "Protozoan", "प्रोटोज़ोआ"),
            ("Ringworm", "दाद", "Fungus", "कवक")]

COMPOUNDS = [("Common salt", "साधारण नमक", "NaCl", "NaCl"), ("Baking soda", "खाने का सोडा", "NaHCO₃", "NaHCO₃"),
             ("Washing soda", "धोने का सोडा", "Na₂CO₃·10H₂O", "Na₂CO₃·10H₂O"), ("Bleaching powder", "ब्लीचिंग पाउडर", "CaOCl₂", "CaOCl₂"),
             ("Quicklime", "बिना बुझा चूना", "CaO", "CaO"), ("Slaked lime", "बुझा चूना", "Ca(OH)₂", "Ca(OH)₂"), ("Marble / limestone", "संगमरमर / चूना पत्थर", "CaCO₃", "CaCO₃"),
             ("Laughing gas", "हँसाने वाली गैस", "N₂O", "N₂O"), ("Heavy water", "भारी जल", "D₂O", "D₂O"), ("Blue vitriol", "नीला थोथा", "CuSO₄·5H₂O", "CuSO₄·5H₂O")]

ALLOYS = [("Brass", "पीतल", "Copper + zinc", "ताँबा + जस्ता"), ("Bronze", "कांसा", "Copper + tin", "ताँबा + टिन"), ("Steel", "इस्पात", "Iron + carbon", "लोहा + कार्बन"),
          ("Stainless steel", "स्टेनलेस स्टील", "Iron + chromium + nickel", "लोहा + क्रोमियम + निकेल"), ("Solder", "टाँका", "Lead + tin", "सीसा + टिन")]

ACIDS = [("Lemon", "नींबू", "Citric acid", "साइट्रिक अम्ल"), ("Curd", "दही", "Lactic acid", "लैक्टिक अम्ल"), ("Vinegar", "सिरका", "Acetic acid", "एसिटिक अम्ल"),
         ("Tamarind", "इमली", "Tartaric acid", "टार्टरिक अम्ल"), ("Ant sting", "चींटी का डंक", "Formic acid", "फ़ॉर्मिक अम्ल"), ("Stomach", "आमाशय", "Hydrochloric acid", "हाइड्रोक्लोरिक अम्ल"),
         ("Apple", "सेब", "Malic acid", "मैलिक अम्ल")]

GLANDS = [("Pituitary", "पीयूष ग्रंथि", "Growth hormone ('master gland')", "वृद्धि हार्मोन ('मास्टर ग्रंथि')"), ("Thyroid", "थायरॉयड", "Thyroxine", "थायरॉक्सिन"),
          ("Pancreas", "अग्न्याशय", "Insulin", "इंसुलिन"), ("Adrenal", "अधिवृक्क", "Adrenaline", "एड्रेनालिन")]

BODY = [("Largest gland", "सबसे बड़ी ग्रंथि", "Liver", "यकृत"), ("Largest organ", "सबसे बड़ा अंग", "Skin", "त्वचा"),
        ("Longest bone", "सबसे लंबी हड्डी", "Femur", "फ़ीमर"), ("Smallest bone", "सबसे छोटी हड्डी", "Stapes (ear)", "स्टेपीज़ (कान)"),
        ("Number of bones in an adult", "वयस्क में हड्डियाँ", "206", "206"), ("Number of heart chambers", "हृदय के कक्ष", "4", "4"),
        ("Life span of red blood cells", "लाल रक्त कणिकाओं का जीवनकाल", "About 120 days", "लगभग 120 दिन"), ("Universal blood donor", "सर्वदाता रक्त समूह", "O negative", "O निगेटिव"),
        ("Normal body temperature", "शरीर का सामान्य ताप", "37 °C", "37 °C"), ("Powerhouse of the cell", "कोशिका का ऊर्जा घर", "Mitochondria", "माइटोकॉन्ड्रिया")]

INVENTIONS = [("Telephone", "टेलीफ़ोन", "Alexander Graham Bell", "अलेक्ज़ेंडर ग्राहम बेल"), ("Electric bulb", "विद्युत बल्ब", "Thomas Edison", "थॉमस एडिसन"),
              ("Radio", "रेडियो", "Guglielmo Marconi", "गुग्लिल्मो मार्कोनी"), ("Penicillin", "पेनिसिलिन", "Alexander Fleming", "अलेक्ज़ेंडर फ़्लेमिंग"),
              ("Polio vaccine", "पोलियो का टीका", "Jonas Salk", "जोनास साल्क"), ("Smallpox vaccine", "चेचक का टीका", "Edward Jenner", "एडवर्ड जेनर"),
              ("Rabies vaccine", "रेबीज़ का टीका", "Louis Pasteur", "लुई पाश्चर"), ("Laws of motion", "गति के नियम", "Isaac Newton", "आइज़क न्यूटन"),
              ("Theory of relativity", "सापेक्षता सिद्धांत", "Albert Einstein", "अल्बर्ट आइंस्टीन"), ("Dynamite", "डायनामाइट", "Alfred Nobel", "अल्फ्रेड नोबेल"),
              ("X-rays", "एक्स-किरणें", "Wilhelm Röntgen", "विल्हेम रॉन्टजन"), ("Aeroplane", "हवाई जहाज़", "Wright brothers", "राइट बंधु"),
              ("Raman effect", "रमन प्रभाव", "C.V. Raman", "सी.वी. रमन"), ("Crescograph (plant growth)", "क्रेस्कोग्राफ (पादप वृद्धि)", "J.C. Bose", "जे.सी. बोस")]

SPACE = [("Aryabhata", "आर्यभट", "India's first satellite (1975)", "भारत का पहला उपग्रह (1975)"), ("Chandrayaan-1", "चंद्रयान-1", "Found water molecules on the Moon (2008)", "चंद्रमा पर जल अणुओं की खोज (2008)"),
         ("Mangalyaan", "मंगलयान", "Reached Mars orbit on the first attempt (2014)", "पहले प्रयास में मंगल कक्षा (2014)"), ("Chandrayaan-3", "चंद्रयान-3", "Landed near the lunar south pole (2023)", "चंद्र दक्षिणी ध्रुव के पास उतरा (2023)"),
         ("Aditya-L1", "आदित्य-L1", "India's first solar observatory mission (2023)", "भारत का पहला सौर वेधशाला मिशन (2023)")]

PEOPLE = [("Homi J. Bhabha", "होमी जे. भाभा", "Father of India's nuclear programme", "भारतीय परमाणु कार्यक्रम के जनक"), ("Vikram Sarabhai", "विक्रम साराभाई", "Father of India's space programme", "भारतीय अंतरिक्ष कार्यक्रम के जनक"),
          ("A.P.J. Abdul Kalam", "ए.पी.जे. अब्दुल कलाम", "Missile Man of India", "भारत के मिसाइल मैन"), ("Srinivasa Ramanujan", "श्रीनिवास रामानुजन", "Mathematician (number theory)", "गणितज्ञ (संख्या सिद्धांत)"),
          ("M.S. Swaminathan", "एम.एस. स्वामीनाथन", "Green Revolution in India", "भारत में हरित क्रांति"), ("Verghese Kurien", "वर्गीज़ कुरियन", "White Revolution (Operation Flood)", "श्वेत क्रांति (ऑपरेशन फ़्लड)")]


def build():
    rng = new_rng("science")
    bank = Bank("science", "gsci")
    bank.area = "s_units"
    bank.pairs(rng, UNITS, "What is the SI unit of {a}?", "{ah} का SI मात्रक क्या है?")
    bank.area = "s_units"
    bank.reverse_pairs(rng, UNITS, "The {b} is the unit of:", "{bh} किसका मात्रक है?")
    bank.area = "s_units"
    bank.pairs(rng, INSTRUMENTS, "A {a} measures:", "{ah} क्या मापता है?")
    bank.area = "s_units"
    bank.reverse_pairs(rng, INSTRUMENTS, "Which instrument measures {b}?", "{bh} मापने का यंत्र कौन-सा है?")
    bank.area = "s_health"
    bank.pairs(rng, VITAMINS, "Deficiency of {a} causes:", "{ah} की कमी से कौन-सा रोग होता है?")
    bank.area = "s_health"
    bank.reverse_pairs(rng, VITAMINS, "{b} is caused by a deficiency of:", "{bh} किसकी कमी से होता है?")
    for d, dh, c, ch in DISEASES:
        bank.area = "s_health"
        bank.add(rng, f"{d} is caused by a:", f"{dh} किसके कारण होता है?", (c, ch),
                 [("Bacterium", "जीवाणु"), ("Virus", "विषाणु"), ("Protozoan", "प्रोटोज़ोआ"), ("Fungus", "कवक"), ("Worm", "कृमि")],
                 f"{d} – {c.lower()}.", f"{dh} – {ch}।")
    bank.area = "s_chem"
    bank.pairs(rng, COMPOUNDS, "What is the chemical formula of {a}?", "{ah} का रासायनिक सूत्र क्या है?")
    bank.area = "s_chem"
    bank.reverse_pairs(rng, COMPOUNDS, "{b} is the formula of:", "{bh} किसका सूत्र है?")
    bank.area = "s_chem"
    bank.pairs(rng, ALLOYS, "{a} is an alloy of:", "{ah} किसकी मिश्रधातु है?")
    bank.area = "s_chem"
    bank.pairs(rng, ACIDS, "Which acid is found in {a}?", "{ah} में कौन-सा अम्ल पाया जाता है?")
    bank.area = "s_health"
    bank.pairs(rng, GLANDS, "Which hormone is made by the {a}?", "{ah} कौन-सा हार्मोन बनाती है?")
    bank.area = "s_health"
    bank.pairs(rng, BODY, "{a}:", "{ah}:")
    bank.area = "s_people"
    bank.pairs(rng, INVENTIONS, "Who is associated with the {a}?", "{ah} किससे संबंधित है?")
    bank.area = "s_people"
    bank.pairs(rng, SPACE, "What is {a} known for?", "{ah} किसलिए प्रसिद्ध है?")
    bank.area = "s_people"
    bank.pairs(rng, PEOPLE, "{a} is known as / for:", "{ah} किसके लिए प्रसिद्ध हैं?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("sci_tables", "Fact file: units, instruments & inventions", "तथ्य संग्रह: मात्रक, यंत्र एवं आविष्कार", [
        ("SI units", "SI मात्रक", [H("Quantity", "राशि"), H("Unit", "मात्रक")], UNITS),
        ("Instruments", "यंत्र", [H("Instrument", "यंत्र"), H("Measures", "मापता है")], INSTRUMENTS),
        ("Inventions and discoveries", "आविष्कार एवं खोज", [H("Invention", "आविष्कार"), H("By", "द्वारा")], INVENTIONS),
        ("Indian scientists", "भारतीय वैज्ञानिक", [H("Scientist", "वैज्ञानिक"), H("Known for", "प्रसिद्धि")], PEOPLE),
        ("Space missions", "अंतरिक्ष मिशन", [H("Mission", "मिशन"), H("Fact", "तथ्य")], SPACE),
    ])
    bank.topic("sci_chem_bio", "Fact file: chemistry & human body", "तथ्य संग्रह: रसायन एवं मानव शरीर", [
        ("Common compounds", "सामान्य यौगिक", [H("Name", "नाम"), H("Formula", "सूत्र")], COMPOUNDS),
        ("Alloys", "मिश्रधातुएँ", [H("Alloy", "मिश्रधातु"), H("Made of", "घटक")], ALLOYS),
        ("Natural acids", "प्राकृतिक अम्ल", [H("Source", "स्रोत"), H("Acid", "अम्ल")], ACIDS),
        ("Deficiency diseases", "कमी से होने वाले रोग", [H("Nutrient", "पोषक"), H("Disease", "रोग")], VITAMINS),
        ("Diseases and causes", "रोग एवं कारक", [H("Disease", "रोग"), H("Caused by", "कारक")], DISEASES),
        ("Glands and hormones", "ग्रंथियाँ एवं हार्मोन", [H("Gland", "ग्रंथि"), H("Hormone", "हार्मोन")], GLANDS),
        ("Human body facts", "मानव शरीर तथ्य", [H("Fact", "तथ्य"), H("Answer", "उत्तर")], BODY),
    ])
    more_geo_eco_sci.science(bank, rng)
    round3_ped_sci_comp.science(bank, rng)
    round4_topup.science(bank, rng)
    return bank
