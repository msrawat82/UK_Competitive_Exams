"""Round 3 fact tables: economy and geography."""
from .round3_ped_sci_comp import both, mcq

# ----------------------------------------------------------------- economy --
HQ = [
    ("NABARD", "नाबार्ड", "Mumbai", "मुंबई"), ("SEBI", "सेबी", "Mumbai", "मुंबई"), ("IRDAI", "आईआरडीएआई", "Hyderabad", "हैदराबाद"),
    ("SIDBI", "सिडबी", "Lucknow", "लखनऊ"), ("World Bank", "विश्व बैंक", "Washington, D.C.", "वॉशिंगटन डी.सी."),
    ("IMF", "आईएमएफ़", "Washington, D.C.", "वॉशिंगटन डी.सी."), ("WTO", "विश्व व्यापार संगठन", "Geneva", "जिनेवा"),
    ("Asian Development Bank", "एशियाई विकास बैंक", "Manila", "मनीला"), ("AIIB", "एआईआईबी", "Beijing", "बीजिंग"),
    ("New Development Bank (BRICS)", "न्यू डेवलपमेंट बैंक (ब्रिक्स)", "Shanghai", "शंघाई"), ("OPEC", "ओपेक", "Vienna", "वियना"),
    ("SAARC Secretariat", "सार्क सचिवालय", "Kathmandu", "काठमांडू"), ("ASEAN Secretariat", "आसियान सचिवालय", "Jakarta", "जकार्ता"),
    ("UNESCO", "यूनेस्को", "Paris", "पेरिस"), ("WHO", "विश्व स्वास्थ्य संगठन", "Geneva", "जिनेवा"), ("ILO", "अंतरराष्ट्रीय श्रम संगठन", "Geneva", "जिनेवा"),
    ("FAO", "खाद्य एवं कृषि संगठन", "Rome", "रोम"), ("UNICEF", "यूनिसेफ़", "New York", "न्यूयॉर्क"),
]
FOUNDED = [
    ("United Nations", "संयुक्त राष्ट्र", "1945", "1945"), ("World Trade Organization", "विश्व व्यापार संगठन", "1995", "1995"),
    ("Asian Development Bank", "एशियाई विकास बैंक", "1966", "1966"), ("OPEC", "ओपेक", "1960", "1960"), ("SAARC", "सार्क", "1985", "1985"),
    ("ASEAN", "आसियान", "1967", "1967"), ("G20", "जी20", "1999", "1999"), ("European Union (Maastricht Treaty)", "यूरोपीय संघ (मास्ट्रिक्ट संधि)", "1993", "1993"),
    ("Nationalisation of 14 banks in India", "भारत में 14 बैंकों का राष्ट्रीयकरण", "1969", "1969"),
    ("Nationalisation of 6 more banks", "6 और बैंकों का राष्ट्रीयकरण", "1980", "1980"),
    ("Regional Rural Banks set up", "क्षेत्रीय ग्रामीण बैंकों की स्थापना", "1975", "1975"),
    ("New Economic Policy (LPG reforms)", "नई आर्थिक नीति (एलपीजी सुधार)", "1991", "1991"),
    ("Demonetisation of ₹500 and ₹1000 notes", "₹500 एवं ₹1000 के नोटों का विमुद्रीकरण", "2016", "2016"),
    ("Insolvency and Bankruptcy Code", "दिवाला एवं शोधन अक्षमता संहिता", "2016", "2016"),
    ("UPI launched", "यूपीआई की शुरुआत", "2016", "2016"),
]
TERMS3 = [
    ("Bank rate", "बैंक दर", "Rate at which RBI lends long-term funds to commercial banks", "वह दर जिस पर आरबीआई वाणिज्यिक बैंकों को दीर्घकालिक ऋण देता है"),
    ("Marginal Standing Facility", "सीमांत स्थायी सुविधा", "Emergency overnight borrowing by banks from RBI", "बैंकों द्वारा आरबीआई से आपातकालीन एक-दिवसीय उधार"),
    ("Core inflation", "मूल मुद्रास्फीति", "Inflation excluding food and fuel", "खाद्य एवं ईंधन को छोड़कर मुद्रास्फीति"),
    ("Headline inflation", "शीर्ष मुद्रास्फीति", "Inflation of the whole basket including food and fuel", "खाद्य एवं ईंधन सहित पूरी टोकरी की मुद्रास्फीति"),
    ("Revenue deficit", "राजस्व घाटा", "Revenue expenditure minus revenue receipts", "राजस्व व्यय घटा राजस्व प्राप्तियाँ"),
    ("Crowding out", "क्राउडिंग आउट", "Government borrowing reducing private investment", "सरकारी उधार से निजी निवेश घटना"),
    ("Laffer curve", "लाफ़र वक्र", "Relation between tax rate and tax revenue", "कर दर एवं कर राजस्व का संबंध"),
    ("Phillips curve", "फ़िलिप्स वक्र", "Inverse relation between inflation and unemployment", "मुद्रास्फीति एवं बेरोज़गारी का व्युत्क्रम संबंध"),
    ("Lorenz curve", "लॉरेंज़ वक्र", "Graph showing inequality of income", "आय असमानता दर्शाने वाला वक्र"),
    ("Gini coefficient", "गिनी गुणांक", "Number measuring income inequality (0 to 1)", "आय असमानता की माप (0 से 1)"),
    ("Engel's law", "एंजेल का नियम", "As income rises, the share spent on food falls", "आय बढ़ने पर भोजन पर व्यय का अनुपात घटता है"),
    ("Gresham's law", "ग्रेशम का नियम", "Bad money drives good money out of circulation", "बुरी मुद्रा अच्छी मुद्रा को चलन से बाहर कर देती है"),
    ("Say's law", "से का नियम", "Supply creates its own demand", "आपूर्ति स्वयं अपनी माँग पैदा करती है"),
    ("Bull market", "तेज़ी का बाज़ार", "A market with rising share prices", "बढ़ते शेयर मूल्यों वाला बाज़ार"),
    ("Bear market", "मंदी का बाज़ार", "A market with falling share prices", "गिरते शेयर मूल्यों वाला बाज़ार"),
    ("Sensex", "सेंसेक्स", "Index of 30 companies on the BSE", "बीएसई की 30 कंपनियों का सूचकांक"),
    ("Nifty 50", "निफ़्टी 50", "Index of 50 companies on the NSE", "एनएसई की 50 कंपनियों का सूचकांक"),
    ("IPO", "आईपीओ", "A company's first sale of shares to the public", "कंपनी द्वारा जनता को पहली बार शेयर बिक्री"),
    ("FDI", "एफ़डीआई", "Foreign investment with lasting control in a business", "व्यवसाय में स्थायी नियंत्रण वाला विदेशी निवेश"),
    ("Balance of trade", "व्यापार संतुलन", "Exports of goods minus imports of goods", "वस्तुओं का निर्यात घटा आयात"),
    ("Hyperinflation", "अति-मुद्रास्फीति", "Extremely rapid rise in prices", "कीमतों में अत्यधिक तीव्र वृद्धि"),
    ("Fiat money", "आदेश मुद्रा", "Money declared legal tender by the government", "सरकार द्वारा वैध घोषित मुद्रा"),
    ("Moral hazard", "नैतिक जोखिम", "Taking more risk because someone else bears the cost", "अधिक जोखिम लेना क्योंकि लागत कोई और उठाएगा"),
    ("Liquidity trap", "तरलता जाल", "Low interest rates fail to boost spending", "कम ब्याज दरें भी व्यय नहीं बढ़ा पातीं"),
    ("Capital receipts", "पूँजीगत प्राप्तियाँ", "Government receipts that create liability or reduce assets", "देयता बनाने या परिसंपत्ति घटाने वाली सरकारी प्राप्तियाँ"),
    ("GDP deflator", "जीडीपी अपस्फीतिकारक", "Ratio of nominal GDP to real GDP", "नाममात्र जीडीपी एवं वास्तविक जीडीपी का अनुपात"),
    ("Demand-pull inflation", "माँग-जनित मुद्रास्फीति", "Prices rise because demand exceeds supply", "माँग आपूर्ति से अधिक होने पर कीमतें बढ़ना"),
    ("Cost-push inflation", "लागत-जनित मुद्रास्फीति", "Prices rise because production costs rise", "उत्पादन लागत बढ़ने से कीमतें बढ़ना"),
    ("Disinflation", "अवस्फीति", "A slowdown in the rate of inflation", "मुद्रास्फीति की दर में कमी"),
    ("Black money", "काला धन", "Income hidden from tax authorities", "कर अधिकारियों से छिपाई गई आय"),
]
PLANS = [
    ("First Five-Year Plan", "प्रथम पंचवर्षीय योजना", "1951–56", "1951–56"), ("Second Five-Year Plan", "द्वितीय पंचवर्षीय योजना", "1956–61", "1956–61"),
    ("Third Five-Year Plan", "तृतीय पंचवर्षीय योजना", "1961–66", "1961–66"), ("Plan holiday (annual plans)", "योजना अवकाश (वार्षिक योजनाएँ)", "1966–69", "1966–69"),
    ("Fourth Five-Year Plan", "चतुर्थ पंचवर्षीय योजना", "1969–74", "1969–74"), ("Sixth Five-Year Plan", "छठी पंचवर्षीय योजना", "1980–85", "1980–85"),
    ("Seventh Five-Year Plan", "सातवीं पंचवर्षीय योजना", "1985–90", "1985–90"), ("Eighth Five-Year Plan", "आठवीं पंचवर्षीय योजना", "1992–97", "1992–97"),
    ("Ninth Five-Year Plan", "नौवीं पंचवर्षीय योजना", "1997–2002", "1997–2002"), ("Tenth Five-Year Plan", "दसवीं पंचवर्षीय योजना", "2002–07", "2002–07"),
    ("Eleventh Five-Year Plan", "ग्यारहवीं पंचवर्षीय योजना", "2007–12", "2007–12"), ("Twelfth Five-Year Plan (last)", "बारहवीं पंचवर्षीय योजना (अंतिम)", "2012–17", "2012–17"),
]
PLAN_FOCUS = [
    ("First Five-Year Plan", "प्रथम पंचवर्षीय योजना", "Agriculture and irrigation (Harrod–Domar model)", "कृषि एवं सिंचाई (हैरॉड–डोमर मॉडल)"),
    ("Second Five-Year Plan", "द्वितीय पंचवर्षीय योजना", "Heavy industry (Mahalanobis model)", "भारी उद्योग (महालनोबिस मॉडल)"),
    ("Fifth Five-Year Plan", "पाँचवीं पंचवर्षीय योजना", "Removal of poverty (Garibi Hatao)", "ग़रीबी उन्मूलन (ग़रीबी हटाओ)"),
    ("Eighth Five-Year Plan", "आठवीं पंचवर्षीय योजना", "Human development after liberalisation", "उदारीकरण के बाद मानव विकास"),
    ("Eleventh Five-Year Plan", "ग्यारहवीं पंचवर्षीय योजना", "Faster and more inclusive growth", "तीव्र एवं अधिक समावेशी विकास"),
    ("Twelfth Five-Year Plan", "बारहवीं पंचवर्षीय योजना", "Faster, more inclusive and sustainable growth", "तीव्र, अधिक समावेशी एवं सतत विकास"),
]
REVOLUTIONS = [
    ("Green Revolution", "हरित क्रांति", "Food grains", "खाद्यान्न"), ("White Revolution", "श्वेत क्रांति", "Milk", "दूध"),
    ("Yellow Revolution", "पीली क्रांति", "Oilseeds", "तिलहन"), ("Blue Revolution", "नीली क्रांति", "Fish", "मछली"),
    ("Silver Revolution", "रजत क्रांति", "Eggs and poultry", "अंडे एवं मुर्गीपालन"), ("Golden Revolution", "स्वर्ण क्रांति", "Horticulture (fruits, honey)", "बागवानी (फल, शहद)"),
    ("Black Revolution", "काली क्रांति", "Petroleum production", "पेट्रोलियम उत्पादन"), ("Grey Revolution", "धूसर क्रांति", "Fertilisers", "उर्वरक"),
    ("Round Revolution", "गोल क्रांति", "Potato", "आलू"),
]
REPORTS = [
    ("Human Development Index", "मानव विकास सूचकांक", "UNDP", "यूएनडीपी"), ("World Development Report", "विश्व विकास रिपोर्ट", "World Bank", "विश्व बैंक"),
    ("World Economic Outlook", "विश्व आर्थिक परिदृश्य", "IMF", "आईएमएफ़"), ("Global Gender Gap Report", "वैश्विक लैंगिक अंतराल रिपोर्ट", "World Economic Forum", "विश्व आर्थिक मंच"),
    ("Global Innovation Index", "वैश्विक नवाचार सूचकांक", "WIPO", "डब्ल्यूआईपीओ"), ("World Happiness Report", "विश्व प्रसन्नता रिपोर्ट", "UN Sustainable Development Solutions Network", "संयुक्त राष्ट्र सतत विकास समाधान नेटवर्क"),
    ("Corruption Perceptions Index", "भ्रष्टाचार धारणा सूचकांक", "Transparency International", "ट्रांसपेरेंसी इंटरनेशनल"),
    ("World Investment Report", "विश्व निवेश रिपोर्ट", "UNCTAD", "अंकटाड"), ("Global Peace Index", "वैश्विक शांति सूचकांक", "Institute for Economics and Peace", "अर्थशास्त्र एवं शांति संस्थान"),
    ("Economic Survey of India", "भारत का आर्थिक सर्वेक्षण", "Ministry of Finance", "वित्त मंत्रालय"), ("Financial Stability Report", "वित्तीय स्थिरता रिपोर्ट", "Reserve Bank of India", "भारतीय रिज़र्व बैंक"),
]
ECO_MCQ = [
    ("Who chairs the GST Council?", "जीएसटी परिषद की अध्यक्षता कौन करता है?", ("Union Finance Minister", "केंद्रीय वित्त मंत्री"),
     [("Prime Minister", "प्रधानमंत्री"), ("RBI Governor", "आरबीआई गवर्नर"), ("President", "राष्ट्रपति")], "Article 279A: chaired by the Union Finance Minister.", "अनुच्छेद 279A: अध्यक्ष केंद्रीय वित्त मंत्री।"),
    ("Who is the chairperson of NITI Aayog?", "नीति आयोग का अध्यक्ष कौन होता है?", ("Prime Minister", "प्रधानमंत्री"),
     [("Finance Minister", "वित्त मंत्री"), ("President", "राष्ट्रपति"), ("Vice-President", "उपराष्ट्रपति")], "The Prime Minister chairs NITI Aayog.", "प्रधानमंत्री नीति आयोग के अध्यक्ष होते हैं।"),
    ("How many members does RBI's Monetary Policy Committee have?", "आरबीआई की मौद्रिक नीति समिति में कितने सदस्य होते हैं?", ("6", "6"),
     [("5", "5"), ("7", "7"), ("9", "9")], "Six members, chaired by the RBI Governor.", "छह सदस्य, अध्यक्ष आरबीआई गवर्नर।"),
    ("India's inflation target (CPI) set for the RBI is:", "आरबीआई के लिए भारत का मुद्रास्फीति लक्ष्य (सीपीआई) है:", ("4% ± 2%", "4% ± 2%"),
     [("2% ± 1%", "2% ± 1%"), ("6% ± 2%", "6% ± 2%"), ("5% ± 1%", "5% ± 1%")], "Flexible inflation target: 4% with a band of ±2%.", "लचीला मुद्रास्फीति लक्ष्य: 4%, ±2% के दायरे में।"),
    ("India's financial year runs from:", "भारत का वित्तीय वर्ष चलता है:", ("1 April to 31 March", "1 अप्रैल से 31 मार्च"),
     [("1 January to 31 December", "1 जनवरी से 31 दिसंबर"), ("1 July to 30 June", "1 जुलाई से 30 जून"), ("1 October to 30 September", "1 अक्टूबर से 30 सितंबर")],
     "Financial year: April–March.", "वित्तीय वर्ष: अप्रैल–मार्च।"),
    ("The Union Budget is called the 'Annual Financial Statement' under Article:", "केंद्रीय बजट को किस अनुच्छेद में 'वार्षिक वित्तीय विवरण' कहा गया है?", ("112", "112"),
     [("110", "110"), ("265", "265"), ("280", "280")], "Article 112.", "अनुच्छेद 112।"),
    ("Which body issues currency notes in India (except the ₹1 note)?", "भारत में करेंसी नोट (₹1 के नोट को छोड़कर) कौन जारी करता है?", ("Reserve Bank of India", "भारतीय रिज़र्व बैंक"),
     [("Ministry of Finance", "वित्त मंत्रालय"), ("State Bank of India", "भारतीय स्टेट बैंक"), ("SEBI", "सेबी")], "RBI issues notes; the ₹1 note and coins are issued by the Government.", "आरबीआई नोट जारी करता है; ₹1 का नोट एवं सिक्के सरकार जारी करती है।"),
    ("Which sector contributes the largest share of India's GDP?", "भारत की जीडीपी में सबसे अधिक योगदान किस क्षेत्र का है?", ("Services", "सेवा क्षेत्र"),
     [("Agriculture", "कृषि"), ("Mining", "खनन"), ("Manufacturing only", "केवल विनिर्माण")], "The services (tertiary) sector is the largest.", "सेवा (तृतीयक) क्षेत्र सबसे बड़ा है।"),
    ("GST was introduced in India on:", "भारत में जीएसटी कब लागू हुआ?", ("1 July 2017", "1 जुलाई 2017"),
     [("1 April 2017", "1 अप्रैल 2017"), ("1 January 2018", "1 जनवरी 2018"), ("8 November 2016", "8 नवंबर 2016")], "GST came into force on 1 July 2017 (101st Amendment).", "जीएसटी 1 जुलाई 2017 को लागू हुआ (101वाँ संशोधन)।"),
    ("Who presented independent India's first budget?", "स्वतंत्र भारत का पहला बजट किसने प्रस्तुत किया?", ("R.K. Shanmukham Chetty", "आर.के. षणमुखम चेट्टी"),
     [("John Mathai", "जॉन मथाई"), ("C.D. Deshmukh", "सी.डी. देशमुख"), ("Morarji Desai", "मोरारजी देसाई")], "On 26 November 1947.", "26 नवंबर 1947 को।"),
]

# --------------------------------------------------------------- geography --
BORDERS = {
    "Nepal": ("नेपाल", ["Uttarakhand", "Uttar Pradesh", "Bihar", "West Bengal", "Sikkim"]),
    "Bhutan": ("भूटान", ["Sikkim", "West Bengal", "Assam", "Arunachal Pradesh"]),
    "Myanmar": ("म्यांमार", ["Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram"]),
    "Bangladesh": ("बांग्लादेश", ["West Bengal", "Assam", "Meghalaya", "Tripura", "Mizoram"]),
    "Pakistan": ("पाकिस्तान", ["Gujarat", "Rajasthan", "Punjab"]),
}
STATE_HI = {"Uttarakhand": "उत्तराखंड", "Uttar Pradesh": "उत्तर प्रदेश", "Bihar": "बिहार", "West Bengal": "पश्चिम बंगाल", "Sikkim": "सिक्किम",
            "Assam": "असम", "Arunachal Pradesh": "अरुणाचल प्रदेश", "Nagaland": "नागालैंड", "Manipur": "मणिपुर", "Mizoram": "मिज़ोरम",
            "Meghalaya": "मेघालय", "Tripura": "त्रिपुरा", "Gujarat": "गुजरात", "Rajasthan": "राजस्थान", "Punjab": "पंजाब",
            "Haryana": "हरियाणा", "Madhya Pradesh": "मध्य प्रदेश", "Odisha": "ओडिशा", "Jharkhand": "झारखंड", "Chhattisgarh": "छत्तीसगढ़",
            "Kerala": "केरल", "Telangana": "तेलंगाना", "Maharashtra": "महाराष्ट्र", "Himachal Pradesh": "हिमाचल प्रदेश", "Goa": "गोवा"}
CROPS = [
    ("Rice", "धान", "Kharif"), ("Maize", "मक्का", "Kharif"), ("Cotton", "कपास", "Kharif"), ("Jute", "जूट", "Kharif"),
    ("Groundnut", "मूँगफली", "Kharif"), ("Soybean", "सोयाबीन", "Kharif"), ("Bajra", "बाजरा", "Kharif"),
    ("Wheat", "गेहूँ", "Rabi"), ("Barley", "जौ", "Rabi"), ("Mustard", "सरसों", "Rabi"), ("Gram", "चना", "Rabi"), ("Peas", "मटर", "Rabi"),
    ("Watermelon", "तरबूज़", "Zaid"), ("Cucumber", "खीरा", "Zaid"), ("Muskmelon", "ख़रबूज़ा", "Zaid"),
]
SEASON_HI = {"Kharif": "ख़रीफ़", "Rabi": "रबी", "Zaid": "ज़ायद"}
WORLD = [
    ("Longest river in the world", "विश्व की सबसे लंबी नदी", "Nile", "नील"), ("Largest river by volume of water", "जल की मात्रा में सबसे बड़ी नदी", "Amazon", "अमेज़न"),
    ("Largest ocean", "सबसे बड़ा महासागर", "Pacific Ocean", "प्रशांत महासागर"), ("Deepest point of the oceans", "महासागरों का सबसे गहरा बिंदु", "Mariana Trench", "मारियाना गर्त"),
    ("Largest hot desert", "सबसे बड़ा गर्म मरुस्थल", "Sahara", "सहारा"), ("Largest island", "सबसे बड़ा द्वीप", "Greenland", "ग्रीनलैंड"),
    ("Longest mountain range", "सबसे लंबी पर्वत श्रेणी", "Andes", "एंडीज़"), ("Largest lake (by area)", "सबसे बड़ी झील (क्षेत्रफल)", "Caspian Sea", "कैस्पियन सागर"),
    ("Deepest lake", "सबसे गहरी झील", "Lake Baikal", "बैकाल झील"), ("Highest waterfall", "सबसे ऊँचा जलप्रपात", "Angel Falls", "एंजेल जलप्रपात"),
    ("Largest country by area", "क्षेत्रफल में सबसे बड़ा देश", "Russia", "रूस"), ("Smallest country", "सबसे छोटा देश", "Vatican City", "वेटिकन सिटी"),
    ("Largest continent", "सबसे बड़ा महाद्वीप", "Asia", "एशिया"), ("Smallest continent", "सबसे छोटा महाद्वीप", "Australia", "ऑस्ट्रेलिया"),
    ("Most populous country (UN, 2023)", "सर्वाधिक जनसंख्या वाला देश (संयुक्त राष्ट्र, 2023)", "India", "भारत"),
    ("Largest freshwater lake by area", "क्षेत्रफल में सबसे बड़ी मीठे पानी की झील", "Lake Superior", "सुपीरियर झील"),
    ("Largest coral reef system", "सबसे बड़ी प्रवाल भित्ति प्रणाली", "Great Barrier Reef", "ग्रेट बैरियर रीफ़"),
]
STRAITS = [
    ("Palk Strait", "पाक जलडमरूमध्य", "India and Sri Lanka", "भारत एवं श्रीलंका"), ("Strait of Gibraltar", "जिब्राल्टर जलडमरूमध्य", "Spain and Morocco", "स्पेन एवं मोरक्को"),
    ("Bering Strait", "बेरिंग जलडमरूमध्य", "Asia (Russia) and North America (Alaska)", "एशिया (रूस) एवं उत्तरी अमेरिका (अलास्का)"),
    ("Strait of Malacca", "मलक्का जलडमरूमध्य", "Malay Peninsula and Sumatra", "मलय प्रायद्वीप एवं सुमात्रा"), ("Strait of Hormuz", "होर्मुज़ जलडमरूमध्य", "Iran and Oman", "ईरान एवं ओमान"),
    ("Bosphorus", "बोस्फ़ोरस", "European and Asian parts of Turkey", "तुर्की के यूरोपीय एवं एशियाई भाग"), ("Strait of Dover", "डोवर जलडमरूमध्य", "England and France", "इंग्लैंड एवं फ़्रांस"),
    ("Cook Strait", "कुक जलडमरूमध्य", "North and South Islands of New Zealand", "न्यूज़ीलैंड के उत्तरी एवं दक्षिणी द्वीप"),
    ("Bass Strait", "बास जलडमरूमध्य", "Australia mainland and Tasmania", "ऑस्ट्रेलिया मुख्यभूमि एवं तस्मानिया"), ("Florida Strait", "फ़्लोरिडा जलडमरूमध्य", "USA and Cuba", "अमेरिका एवं क्यूबा"),
]
LINES = [
    ("Durand Line", "डूरंड रेखा", "Pakistan and Afghanistan", "पाकिस्तान एवं अफ़ग़ानिस्तान"), ("McMahon Line", "मैकमोहन रेखा", "India and China (east)", "भारत एवं चीन (पूर्व)"),
    ("Radcliffe Line", "रैडक्लिफ़ रेखा", "India and Pakistan", "भारत एवं पाकिस्तान"), ("38th Parallel", "38वीं समानांतर रेखा", "North and South Korea", "उत्तर एवं दक्षिण कोरिया"),
    ("49th Parallel", "49वीं समानांतर रेखा", "USA and Canada", "अमेरिका एवं कनाडा"),
]
WINDS = [
    ("Loo", "लू", "Hot, dry summer wind of the northern plains of India", "उत्तर भारत के मैदानों की गर्म, शुष्क ग्रीष्म पवन"),
    ("Mango showers", "आम्र वर्षा", "Pre-monsoon showers in Kerala and Karnataka", "केरल एवं कर्नाटक में मानसून-पूर्व वर्षा"),
    ("Kal Baisakhi (Nor'westers)", "काल बैसाखी (नॉर्वेस्टर)", "Evening thunderstorms in West Bengal and Assam", "पश्चिम बंगाल एवं असम में सायंकालीन तूफ़ान"),
    ("Western disturbances", "पश्चिमी विक्षोभ", "Winter rain and snow in north-west India", "उत्तर-पश्चिम भारत में शीतकालीन वर्षा एवं हिमपात"),
    ("El Niño", "एल नीनो", "Warming of the eastern Pacific that often weakens the Indian monsoon", "पूर्वी प्रशांत का गर्म होना जो प्रायः भारतीय मानसून को कमज़ोर करता है"),
    ("Chinook", "चिनूक", "Warm dry wind on the eastern slopes of the Rockies", "रॉकी के पूर्वी ढलानों की गर्म शुष्क पवन"),
    ("Foehn", "फ़ॉन", "Warm dry wind of the Alps", "आल्प्स की गर्म शुष्क पवन"),
    ("Sirocco", "सिरोको", "Hot wind from the Sahara towards the Mediterranean", "सहारा से भूमध्य सागर की ओर गर्म पवन"),
    ("Mistral", "मिस्ट्रल", "Cold wind blowing through southern France", "दक्षिणी फ़्रांस से बहने वाली ठंडी पवन"),
    ("Harmattan", "हरमट्टन", "Dry, dusty wind of West Africa (called 'the doctor')", "पश्चिम अफ़्रीका की शुष्क, धूल भरी पवन ('डॉक्टर')"),
]
NPARKS = [
    ("Dachigam National Park", "दाचीगाम राष्ट्रीय उद्यान", "Jammu and Kashmir", "जम्मू और कश्मीर"), ("Sariska Tiger Reserve", "सरिस्का बाघ अभयारण्य", "Rajasthan", "राजस्थान"),
    ("Bandhavgarh National Park", "बांधवगढ़ राष्ट्रीय उद्यान", "Madhya Pradesh", "मध्य प्रदेश"), ("Tadoba National Park", "ताडोबा राष्ट्रीय उद्यान", "Maharashtra", "महाराष्ट्र"),
    ("Nagarhole National Park", "नागरहोल राष्ट्रीय उद्यान", "Karnataka", "कर्नाटक"), ("Silent Valley National Park", "साइलेंट वैली राष्ट्रीय उद्यान", "Kerala", "केरल"),
    ("Manas National Park", "मानस राष्ट्रीय उद्यान", "Assam", "असम"), ("Dudhwa National Park", "दुधवा राष्ट्रीय उद्यान", "Uttar Pradesh", "उत्तर प्रदेश"),
    ("Valmiki National Park", "वाल्मीकि राष्ट्रीय उद्यान", "Bihar", "बिहार"), ("Namdapha National Park", "नामदाफा राष्ट्रीय उद्यान", "Arunachal Pradesh", "अरुणाचल प्रदेश"),
    ("Great Himalayan National Park", "ग्रेट हिमालयन राष्ट्रीय उद्यान", "Himachal Pradesh", "हिमाचल प्रदेश"), ("Desert National Park", "मरु राष्ट्रीय उद्यान", "Rajasthan", "राजस्थान"),
    ("Sanjay Gandhi National Park", "संजय गांधी राष्ट्रीय उद्यान", "Maharashtra", "महाराष्ट्र"), ("Mudumalai National Park", "मुदुमलाई राष्ट्रीय उद्यान", "Tamil Nadu", "तमिलनाडु"),
    ("Eravikulam National Park", "एराविकुलम राष्ट्रीय उद्यान", "Kerala", "केरल"), ("Bhitarkanika National Park", "भितरकनिका राष्ट्रीय उद्यान", "Odisha", "ओडिशा"),
    ("Kanger Valley National Park", "कांगेर घाटी राष्ट्रीय उद्यान", "Chhattisgarh", "छत्तीसगढ़"), ("Betla National Park", "बेतला राष्ट्रीय उद्यान", "Jharkhand", "झारखंड"),
]
DAMS = [
    ("Indira Sagar Dam", "इंदिरा सागर बाँध", "Narmada", "नर्मदा"), ("Mettur Dam", "मेट्टूर बाँध", "Kaveri", "कावेरी"), ("Rihand Dam", "रिहंद बाँध", "Rihand", "रिहंद"),
    ("Ukai Dam", "उकाई बाँध", "Tapi", "ताप्ती"), ("Srisailam Dam", "श्रीशैलम बाँध", "Krishna", "कृष्णा"), ("Idukki Dam", "इडुक्की बाँध", "Periyar", "पेरियार"),
    ("Gandhi Sagar Dam", "गांधी सागर बाँध", "Chambal", "चंबल"), ("Pong Dam", "पौंग बाँध", "Beas", "ब्यास"), ("Salal Dam", "सलाल बाँध", "Chenab", "चिनाब"),
    ("Farakka Barrage", "फ़रक्का बैराज", "Ganga", "गंगा"), ("Almatti Dam", "अलमट्टी बाँध", "Krishna", "कृष्णा"), ("Koyna Dam", "कोयना बाँध", "Koyna", "कोयना"),
    ("Tungabhadra Dam", "तुंगभद्रा बाँध", "Tungabhadra", "तुंगभद्रा"), ("Maithon Dam", "मैथन बाँध", "Barakar", "बराकर"),
]
INDIA_FACTS = [
    ("Largest state by area", "क्षेत्रफल में सबसे बड़ा राज्य", "Rajasthan", "राजस्थान"), ("Smallest state by area", "क्षेत्रफल में सबसे छोटा राज्य", "Goa", "गोवा"),
    ("Most populous state (Census 2011)", "सर्वाधिक जनसंख्या वाला राज्य (जनगणना 2011)", "Uttar Pradesh", "उत्तर प्रदेश"),
    ("State with the longest coastline", "सबसे लंबी तटरेखा वाला राज्य", "Gujarat", "गुजरात"), ("Southernmost point of India", "भारत का सबसे दक्षिणी बिंदु", "Indira Point", "इंदिरा पॉइंट"),
    ("Longest river of India", "भारत की सबसे लंबी नदी", "Ganga", "गंगा"), ("Longest river of peninsular India", "प्रायद्वीपीय भारत की सबसे लंबी नदी", "Godavari", "गोदावरी"),
    ("Largest freshwater lake of India", "भारत की सबसे बड़ी मीठे पानी की झील", "Wular Lake", "वुलर झील"), ("Largest delta in the world", "विश्व का सबसे बड़ा डेल्टा", "Sundarbans (Ganga–Brahmaputra)", "सुंदरबन (गंगा–ब्रह्मपुत्र)"),
    ("Indian Standard Time meridian", "भारतीय मानक समय याम्योत्तर", "82°30′ E", "82°30′ पूर्व"), ("Highest peak lying entirely within India", "पूर्णतः भारत में स्थित सबसे ऊँची चोटी", "Nanda Devi", "नंदा देवी"),
    ("Largest saline lake of India", "भारत की सबसे बड़ी खारे पानी की झील", "Sambhar Lake", "सांभर झील"),
]
WEST_RIVERS = [("Narmada", "नर्मदा"), ("Tapi", "ताप्ती"), ("Mahi", "माही"), ("Sabarmati", "साबरमती"), ("Luni", "लूनी")]
EAST_RIVERS = [("Godavari", "गोदावरी"), ("Krishna", "कृष्णा"), ("Kaveri", "कावेरी"), ("Mahanadi", "महानदी"), ("Damodar", "दामोदर")]
CURRENTS_WARM = [("Gulf Stream", "गल्फ़ स्ट्रीम"), ("Kuroshio", "कुरोशियो"), ("Agulhas", "अगुलहास"), ("Brazil Current", "ब्राज़ील धारा")]
CURRENTS_COLD = [("Labrador", "लैब्राडोर"), ("Humboldt (Peru)", "हम्बोल्ट (पेरू)"), ("Benguela", "बेंगुएला"), ("Canaries", "कैनरी"), ("Oyashio", "ओयाशियो")]


def economy(bank, rng):
    both(bank, rng, "e_inst", HQ, "Where are the headquarters of {a}?", "{ah} का मुख्यालय कहाँ है?", None, None)
    both(bank, rng, "e_inst", FOUNDED, "In which year: {a}?", "किस वर्ष: {ah}?", None, None)
    both(bank, rng, "e_terms", TERMS3, "'{a}' means:", "'{ah}' का अर्थ है:", "Which economic term means: {b}?", "किस आर्थिक पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "e_plans", PLANS, "The period of the {a}:", "{ah} की अवधि:", "Which plan covered {b}?", "{bh} में कौन-सी योजना थी?")
    both(bank, rng, "e_plans", PLAN_FOCUS, "The main focus of the {a}:", "{ah} का मुख्य फ़ोकस:", "Which plan focused on: {b}?", "किस योजना का फ़ोकस था: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "e_plans", REVOLUTIONS, "The {a} is linked with:", "{ah} किससे संबंधित है?", "Which revolution is linked with {b}?", "{bh} से कौन-सी क्रांति संबंधित है?")
    both(bank, rng, "e_inst", REPORTS, "Who publishes the {a}?", "{ah} कौन प्रकाशित करता है?", "Which report is published by {b}?", "{bh} कौन-सी रिपोर्ट प्रकाशित करता है?")
    mcq(bank, rng, "e_terms", ECO_MCQ)
    bank.area = None


def geography(bank, rng):
    bank.area = "g_world"
    all_states = sorted(STATE_HI)
    for country, (chi, states) in BORDERS.items():
        others = [s for s in all_states if s not in states]
        for st in states:
            rng.shuffle(others)
            bank.add(rng, f"Which of these Indian states shares a border with {country}?", f"इनमें से कौन-सा भारतीय राज्य {chi} से सीमा साझा करता है?",
                     (st, STATE_HI[st]), [(o, STATE_HI[o]) for o in others[:8]],
                     f"States bordering {country}: " + ", ".join(states) + ".",
                     f"{chi} से लगे राज्य: " + ", ".join(STATE_HI[s] for s in states) + "।")
    bank.area = "g_agri"
    seasons = ["Kharif", "Rabi", "Zaid"]
    for crop, chi, season in CROPS:
        wrong = [(s, SEASON_HI[s]) for s in seasons if s != season] + [("Plantation crop", "बागानी फ़सल")]
        bank.add(rng, f"{crop} is mainly a ___ crop in India.", f"भारत में {chi} मुख्यतः ___ फ़सल है।", (season, SEASON_HI[season]), wrong,
                 f"{crop} – {season} crop.", f"{chi} – {SEASON_HI[season]} फ़सल।")
    bank.area = "g_rivers"
    for r, rh in WEST_RIVERS:
        bank.add(rng, "Which of these rivers flows westward into the Arabian Sea?", "इनमें से कौन-सी नदी पश्चिम की ओर बहकर अरब सागर में गिरती है?",
                 (r, rh), EAST_RIVERS, "Narmada, Tapi, Mahi, Sabarmati and Luni flow west; Godavari, Krishna, Kaveri and Mahanadi flow east.",
                 "नर्मदा, ताप्ती, माही, साबरमती एवं लूनी पश्चिम की ओर बहती हैं; गोदावरी, कृष्णा, कावेरी एवं महानदी पूर्व की ओर।")
    bank.area = "g_atmos"
    for c, ch in CURRENTS_COLD:
        bank.add(rng, "Which of these is a cold ocean current?", "इनमें से कौन-सी ठंडी महासागरीय धारा है?", (c, ch), CURRENTS_WARM,
                 f"{c} is a cold current.", f"{ch} ठंडी धारा है।")
    for c, ch in CURRENTS_WARM:
        bank.add(rng, "Which of these is a warm ocean current?", "इनमें से कौन-सी गर्म महासागरीय धारा है?", (c, ch), CURRENTS_COLD,
                 f"{c} is a warm current.", f"{ch} गर्म धारा है।")
    both(bank, rng, "g_world", WORLD, "{a}:", "{ah}:", None, None)
    both(bank, rng, "g_world", STRAITS, "The {a} separates / joins:", "{ah} किन्हें अलग / जोड़ता है?", "Which strait lies between {b}?", "{bh} के बीच कौन-सा जलडमरूमध्य है?")
    both(bank, rng, "g_world", LINES, "The {a} is a boundary between:", "{ah} किनके बीच की सीमा है?", "Which line separates {b}?", "{bh} को कौन-सी रेखा अलग करती है?")
    both(bank, rng, "g_atmos", WINDS, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "Which wind / weather is this: {b}?", "यह कौन-सी पवन / मौसमी घटना है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "g_parks", NPARKS, "{a} is in:", "{ah} कहाँ है?", None, None)
    both(bank, rng, "g_rivers", DAMS, "The {a} is on which river?", "{ah} किस नदी पर है?", None, None)
    both(bank, rng, "g_world", INDIA_FACTS, "{a}:", "{ah}:", None, None)
    bank.area = None
