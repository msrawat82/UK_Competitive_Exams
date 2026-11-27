"""Economy from fact tables."""
from . import more_geo_eco_sci
from . import round3_eco_geo
from . import round4_topup
from .common import Bank, new_rng

TERMS = [
    ("Repo rate", "रेपो दर", "Rate at which the RBI lends to banks", "दर जिस पर रिज़र्व बैंक बैंकों को ऋण देता है"),
    ("Reverse repo rate", "रिवर्स रेपो दर", "Rate the RBI pays banks for parking money", "बैंकों द्वारा रिज़र्व बैंक में धन रखने पर मिलने वाली दर"),
    ("CRR", "CRR", "Share of deposits banks keep as cash with the RBI", "जमा का भाग जो बैंक नकद रूप में रिज़र्व बैंक के पास रखते हैं"),
    ("SLR", "SLR", "Share of deposits banks keep in liquid assets", "जमा का भाग जो बैंक तरल परिसंपत्तियों में रखते हैं"),
    ("Inflation", "मुद्रास्फीति", "Sustained rise in the general price level", "सामान्य कीमत स्तर में निरंतर वृद्धि"),
    ("Deflation", "अपस्फीति", "Sustained fall in the general price level", "सामान्य कीमत स्तर में निरंतर गिरावट"),
    ("Stagflation", "मुद्रास्फीतिजनित मंदी", "High inflation with low growth", "ऊँची महँगाई के साथ कम वृद्धि"),
    ("Fiscal deficit", "राजकोषीय घाटा", "Total borrowing needed by the government in a year", "सरकार को एक वर्ष में आवश्यक कुल उधार"),
    ("Primary deficit", "प्राथमिक घाटा", "Fiscal deficit minus interest payments", "राजकोषीय घाटा घटा ब्याज भुगतान"),
    ("GDP", "GDP", "Value of final goods and services produced within the country", "देश के भीतर उत्पादित अंतिम वस्तुओं एवं सेवाओं का मूल्य"),
    ("Disinvestment", "विनिवेश", "Government selling its stake in public sector units", "सार्वजनिक उपक्रमों में सरकार की हिस्सेदारी बेचना"),
    ("Disguised unemployment", "प्रच्छन्न बेरोज़गारी", "More workers in a job than needed", "आवश्यकता से अधिक लोग एक काम में"),
]

INSTITUTIONS = [
    ("Reserve Bank of India", "भारतीय रिज़र्व बैंक", "1935", "1935"), ("NABARD", "नाबार्ड", "1982", "1982"), ("SIDBI", "सिडबी", "1990", "1990"),
    ("Planning Commission", "योजना आयोग", "1950", "1950"), ("NITI Aayog", "नीति आयोग", "2015", "2015"), ("GST rollout", "जीएसटी लागू", "2017", "2017"),
    ("Nationalisation of 14 banks", "14 बैंकों का राष्ट्रीयकरण", "1969", "1969"), ("State Bank of India", "भारतीय स्टेट बैंक", "1955", "1955"),
    ("Economic reforms (LPG)", "आर्थिक सुधार (एलपीजी)", "1991", "1991"), ("UPI launched", "UPI की शुरुआत", "2016", "2016"),
]

HQ = [
    ("Reserve Bank of India", "भारतीय रिज़र्व बैंक", "Mumbai", "मुंबई"), ("SIDBI", "सिडबी", "Lucknow", "लखनऊ"),
    ("World Bank", "विश्व बैंक", "Washington DC", "वॉशिंगटन डीसी"), ("WTO", "विश्व व्यापार संगठन", "Geneva", "जिनेवा"),
    ("Asian Development Bank", "एशियाई विकास बैंक", "Manila", "मनीला"), ("New Development Bank (BRICS)", "न्यू डेवलपमेंट बैंक (ब्रिक्स)", "Shanghai", "शंघाई"),
    ("AIIB", "AIIB", "Beijing", "बीजिंग"), ("United Nations", "संयुक्त राष्ट्र", "New York", "न्यूयॉर्क"),
]

SCHEMES = [
    ("MGNREGA", "मनरेगा", "100 days of guaranteed rural wage work", "100 दिन का गारंटीकृत ग्रामीण रोज़गार"),
    ("PM Jan Dhan Yojana", "प्रधानमंत्री जन धन योजना", "Bank account for every household", "हर परिवार का बैंक खाता"),
    ("PM Ujjwala Yojana", "प्रधानमंत्री उज्ज्वला योजना", "LPG connections for poor women", "गरीब महिलाओं को एलपीजी कनेक्शन"),
    ("Ayushman Bharat PM-JAY", "आयुष्मान भारत PM-JAY", "Health cover up to ₹5 lakh per family", "प्रति परिवार ₹5 लाख तक स्वास्थ्य सुरक्षा"),
    ("PM-KISAN", "पीएम-किसान", "₹6,000 a year to farmers", "किसानों को ₹6,000 वार्षिक"),
    ("PM Mudra Yojana", "प्रधानमंत्री मुद्रा योजना", "Loans for small businesses", "लघु व्यवसायों हेतु ऋण"),
    ("Jal Jeevan Mission", "जल जीवन मिशन", "Tap water to every rural home", "हर ग्रामीण घर में नल से जल"),
    ("PM Fasal Bima Yojana", "प्रधानमंत्री फ़सल बीमा योजना", "Crop insurance", "फ़सल बीमा"),
    ("Beti Bachao Beti Padhao", "बेटी बचाओ बेटी पढ़ाओ", "Welfare and education of the girl child", "बालिका कल्याण एवं शिक्षा"),
    ("Swachh Bharat Mission", "स्वच्छ भारत मिशन", "Sanitation and open-defecation-free India", "स्वच्छता एवं खुले में शौच मुक्त भारत"),
]

PLANS = [("First Five-Year Plan", "प्रथम पंचवर्षीय योजना", "Agriculture", "कृषि"), ("Second Five-Year Plan", "द्वितीय पंचवर्षीय योजना", "Heavy industry (Mahalanobis model)", "भारी उद्योग (महालनोबिस मॉडल)"),
         ("Fifth Five-Year Plan", "पाँचवीं पंचवर्षीय योजना", "Garibi Hatao (remove poverty)", "गरीबी हटाओ"), ("Twelfth Five-Year Plan", "बारहवीं पंचवर्षीय योजना", "Faster, more inclusive and sustainable growth", "तीव्र, अधिक समावेशी एवं सतत विकास")]

TAXES = [("Income tax", "आयकर", "Direct tax", "प्रत्यक्ष कर"), ("Corporation tax", "निगम कर", "Direct tax", "प्रत्यक्ष कर"),
         ("GST", "जीएसटी", "Indirect tax", "अप्रत्यक्ष कर"), ("Customs duty", "सीमा शुल्क", "Indirect tax", "अप्रत्यक्ष कर")]

REVOLUTIONS = [("Green Revolution", "हरित क्रांति", "Food grains (wheat, rice)", "खाद्यान्न (गेहूँ, धान)"), ("White Revolution", "श्वेत क्रांति", "Milk", "दूध"),
               ("Blue Revolution", "नीली क्रांति", "Fish", "मछली"), ("Yellow Revolution", "पीली क्रांति", "Oilseeds", "तिलहन"),
               ("Silver Revolution", "रजत क्रांति", "Eggs", "अंडे"), ("Golden Revolution", "सुनहरी क्रांति", "Horticulture and honey", "बागवानी एवं शहद")]


def build():
    rng = new_rng("gs_economy")
    bank = Bank("gs_economy", "geco")
    bank.area = "e_terms"
    bank.pairs(rng, TERMS, "'{a}' means:", "'{ah}' का अर्थ है:")
    bank.area = "e_terms"
    bank.reverse_pairs(rng, TERMS, "Which term means: {b}?", "किस शब्द का अर्थ है: {bh}?")
    bank.area = "e_inst"
    bank.pairs(rng, INSTITUTIONS, "In which year: {a}?", "किस वर्ष: {ah}?")
    bank.area = "e_inst"
    bank.pairs(rng, HQ, "Where is the headquarters of the {a}?", "{ah} का मुख्यालय कहाँ है?")
    bank.area = "e_schemes"
    bank.pairs(rng, SCHEMES, "What is the aim of {a}?", "{ah} का उद्देश्य क्या है?")
    bank.area = "e_schemes"
    bank.reverse_pairs(rng, SCHEMES, "Which scheme provides: {b}?", "कौन-सी योजना: {bh}?")
    bank.area = "e_plans"
    bank.pairs(rng, PLANS, "The main focus of the {a} was:", "{ah} का मुख्य केंद्र क्या था?")
    rows = [(a, ah, b, bh) for a, ah, b, bh in TAXES]
    for a, ah, b, bh in rows:
        other = [(x, xh) for x, xh, y, _ in rows if y != b] + [("Excise duty", "उत्पाद शुल्क") if b == "Direct tax" else ("Wealth tax", "संपत्ति कर")]
        bank.area = "e_terms"
        bank.add(rng, f"Which of these is an example of a {b.lower()}?", f"इनमें से कौन-सा {bh} का उदाहरण है?", (a, ah),
                 other + [("Property tax", "गृह कर") if b == "Indirect tax" else ("Service tax", "सेवा कर")], f"{a} is a {b.lower()}.", f"{ah} {bh} है।")
    bank.area = "e_plans"
    bank.pairs(rng, REVOLUTIONS, "The {a} is linked with:", "{ah} किससे संबंधित है?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("eco_terms", "Fact file: terms, schemes & institutions", "तथ्य संग्रह: शब्दावली, योजनाएँ एवं संस्थाएँ", [
        ("Key terms", "प्रमुख शब्द", [H("Term", "शब्द"), H("Meaning", "अर्थ")], TERMS),
        ("Government schemes", "सरकारी योजनाएँ", [H("Scheme", "योजना"), H("Purpose", "उद्देश्य")], SCHEMES),
        ("Important years", "महत्वपूर्ण वर्ष", [H("Item", "विषय"), H("Year", "वर्ष")], INSTITUTIONS),
        ("Headquarters", "मुख्यालय", [H("Body", "संस्था"), H("Headquarters", "मुख्यालय")], HQ),
        ("Five-Year Plans", "पंचवर्षीय योजनाएँ", [H("Plan", "योजना"), H("Focus", "केंद्र")], PLANS),
        ("Revolutions", "क्रांतियाँ", [H("Revolution", "क्रांति"), H("Area", "क्षेत्र")], REVOLUTIONS),
    ])
    more_geo_eco_sci.economy(bank, rng)
    round3_eco_geo.economy(bank, rng)
    round4_topup.economy(bank, rng)
    return bank
