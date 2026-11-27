"""Extra fact tables: geography, economy, environment, science, computer."""

# --------------------------------------------------------------- Geography --
TRIBUTARIES = [
    ("Chambal", "चंबल", "Yamuna", "यमुना"), ("Betwa", "बेतवा", "Yamuna", "यमुना"), ("Ken", "केन", "Yamuna", "यमुना"),
    ("Son", "सोन", "Ganga", "गंगा"), ("Gomti", "गोमती", "Ganga", "गंगा"), ("Ghaghara", "घाघरा", "Ganga", "गंगा"),
    ("Gandak", "गंडक", "Ganga", "गंगा"), ("Kosi", "कोसी", "Ganga", "गंगा"),
    ("Tungabhadra", "तुंगभद्रा", "Krishna", "कृष्णा"), ("Bhima", "भीमा", "Krishna", "कृष्णा"),
    ("Manjira", "मंजीरा", "Godavari", "गोदावरी"), ("Indravati", "इंद्रावती", "Godavari", "गोदावरी"),
    ("Kabini", "काबिनी", "Kaveri", "कावेरी"), ("Bhavani", "भवानी", "Kaveri", "कावेरी"),
    ("Jhelum", "झेलम", "Indus", "सिंधु"), ("Chenab", "चिनाब", "Indus", "सिंधु"), ("Sutlej", "सतलुज", "Indus", "सिंधु"),
    ("Subansiri", "सुबनसिरी", "Brahmaputra", "ब्रह्मपुत्र"), ("Teesta", "तीस्ता", "Brahmaputra", "ब्रह्मपुत्र"),
]
PASSES = [
    ("Zoji La", "ज़ोजी ला", "Ladakh", "लद्दाख"), ("Khardung La", "खारदुंग ला", "Ladakh", "लद्दाख"),
    ("Banihal Pass", "बनिहाल दर्रा", "Jammu and Kashmir", "जम्मू और कश्मीर"),
    ("Rohtang Pass", "रोहतांग दर्रा", "Himachal Pradesh", "हिमाचल प्रदेश"), ("Shipki La", "शिपकी ला", "Himachal Pradesh", "हिमाचल प्रदेश"),
    ("Lipulekh Pass", "लिपुलेख दर्रा", "Uttarakhand", "उत्तराखंड"), ("Mana Pass", "माणा दर्रा", "Uttarakhand", "उत्तराखंड"),
    ("Nathu La", "नाथू ला", "Sikkim", "सिक्किम"), ("Jelep La", "जेलेप ला", "Sikkim", "सिक्किम"),
    ("Bomdi La", "बोमडी ला", "Arunachal Pradesh", "अरुणाचल प्रदेश"), ("Palakkad Gap", "पालघाट दर्रा", "Kerala", "केरल"),
]
PEAKS = [
    ("Guru Shikhar (Aravalli)", "गुरु शिखर (अरावली)", "Rajasthan", "राजस्थान"),
    ("Anamudi (highest in South India)", "अनामुडी (दक्षिण भारत का सर्वोच्च)", "Kerala", "केरल"),
    ("Doddabetta (Nilgiris)", "डोडाबेट्टा (नीलगिरि)", "Tamil Nadu", "तमिलनाडु"),
    ("Dhupgarh (Satpura)", "धूपगढ़ (सतपुड़ा)", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Saramati", "सारामती", "Nagaland", "नागालैंड"),
    ("Kanchenjunga (highest in India)", "कंचनजंगा (भारत का सर्वोच्च)", "Sikkim", "सिक्किम"),
    ("Nanda Devi", "नंदा देवी", "Uttarakhand", "उत्तराखंड"),
]
LAKES = [
    ("Chilika Lake", "चिल्का झील", "Odisha", "ओडिशा"), ("Loktak Lake", "लोकटक झील", "Manipur", "मणिपुर"),
    ("Wular Lake", "वुलर झील", "Jammu and Kashmir", "जम्मू और कश्मीर"), ("Dal Lake", "डल झील", "Jammu and Kashmir", "जम्मू और कश्मीर"),
    ("Sambhar Lake", "सांभर झील", "Rajasthan", "राजस्थान"), ("Vembanad Lake", "वेम्बनाड झील", "Kerala", "केरल"),
    ("Kolleru Lake", "कोल्लेरु झील", "Andhra Pradesh", "आंध्र प्रदेश"), ("Pangong Tso", "पैंगोंग त्सो", "Ladakh", "लद्दाख"),
    ("Hussain Sagar", "हुसैन सागर", "Telangana", "तेलंगाना"), ("Tsomgo Lake", "त्सोमगो झील", "Sikkim", "सिक्किम"),
]
FALLS = [
    ("Jog Falls", "जोग जलप्रपात", "Karnataka", "कर्नाटक"), ("Dudhsagar Falls", "दूधसागर जलप्रपात", "Goa", "गोवा"),
    ("Athirappilly Falls", "अथिरापल्ली जलप्रपात", "Kerala", "केरल"), ("Hundru Falls", "हुंडरू जलप्रपात", "Jharkhand", "झारखंड"),
    ("Chitrakote Falls", "चित्रकोट जलप्रपात", "Chhattisgarh", "छत्तीसगढ़"), ("Nohkalikai Falls", "नोहकलिकाई जलप्रपात", "Meghalaya", "मेघालय"),
]
PORTS = [
    ("Deendayal Port (Kandla)", "दीनदयाल बंदरगाह (कांडला)", "Gujarat", "गुजरात"), ("Jawaharlal Nehru Port", "जवाहरलाल नेहरू बंदरगाह", "Maharashtra", "महाराष्ट्र"),
    ("Mormugao Port", "मोरमुगाओ बंदरगाह", "Goa", "गोवा"), ("New Mangalore Port", "न्यू मैंगलोर बंदरगाह", "Karnataka", "कर्नाटक"),
    ("Cochin Port", "कोचीन बंदरगाह", "Kerala", "केरल"), ("V.O. Chidambaranar Port (Tuticorin)", "वी.ओ. चिदंबरनार बंदरगाह (तूतीकोरिन)", "Tamil Nadu", "तमिलनाडु"),
    ("Visakhapatnam Port", "विशाखापत्तनम बंदरगाह", "Andhra Pradesh", "आंध्र प्रदेश"), ("Paradip Port", "पारादीप बंदरगाह", "Odisha", "ओडिशा"),
    ("Haldia Dock", "हल्दिया डॉक", "West Bengal", "पश्चिम बंगाल"),
]
WORLD_CAPITALS = [
    ("Japan", "जापान", "Tokyo", "टोक्यो"), ("China", "चीन", "Beijing", "बीजिंग"), ("Nepal", "नेपाल", "Kathmandu", "काठमांडू"),
    ("Bhutan", "भूटान", "Thimphu", "थिंपू"), ("Bangladesh", "बांग्लादेश", "Dhaka", "ढाका"), ("Myanmar", "म्यांमार", "Naypyidaw", "नेपीडॉ"),
    ("Pakistan", "पाकिस्तान", "Islamabad", "इस्लामाबाद"), ("Afghanistan", "अफ़ग़ानिस्तान", "Kabul", "काबुल"),
    ("Maldives", "मालदीव", "Malé", "माले"), ("Australia", "ऑस्ट्रेलिया", "Canberra", "कैनबरा"), ("Canada", "कनाडा", "Ottawa", "ओटावा"),
    ("Brazil", "ब्राज़ील", "Brasília", "ब्रासीलिया"), ("Russia", "रूस", "Moscow", "मॉस्को"), ("France", "फ़्रांस", "Paris", "पेरिस"),
    ("Germany", "जर्मनी", "Berlin", "बर्लिन"), ("United States", "संयुक्त राज्य अमेरिका", "Washington, D.C.", "वॉशिंगटन डी.सी."),
    ("United Kingdom", "यूनाइटेड किंगडम", "London", "लंदन"), ("Egypt", "मिस्र", "Cairo", "काहिरा"), ("Turkey", "तुर्की", "Ankara", "अंकारा"),
    ("Iran", "ईरान", "Tehran", "तेहरान"), ("Saudi Arabia", "सऊदी अरब", "Riyadh", "रियाद"), ("Kenya", "केन्या", "Nairobi", "नैरोबी"),
    ("Argentina", "अर्जेंटीना", "Buenos Aires", "ब्यूनस आयर्स"), ("Italy", "इटली", "Rome", "रोम"), ("Spain", "स्पेन", "Madrid", "मैड्रिड"),
    ("Switzerland", "स्विट्ज़रलैंड", "Bern", "बर्न"), ("New Zealand", "न्यूज़ीलैंड", "Wellington", "वेलिंगटन"),
]
CURRENCIES = [
    ("Japan", "जापान", "Yen", "येन"), ("China", "चीन", "Renminbi (Yuan)", "रेनमिनबी (युआन)"), ("United Kingdom", "यूनाइटेड किंगडम", "Pound sterling", "पाउंड स्टर्लिंग"),
    ("Russia", "रूस", "Rouble", "रूबल"), ("Bangladesh", "बांग्लादेश", "Taka", "टका"), ("Bhutan", "भूटान", "Ngultrum", "न्गुल्ट्रम"),
    ("Myanmar", "म्यांमार", "Kyat", "क्यात"), ("Thailand", "थाईलैंड", "Baht", "बाट"), ("Saudi Arabia", "सऊदी अरब", "Riyal", "रियाल"),
    ("South Africa", "दक्षिण अफ़्रीका", "Rand", "रैंड"), ("Brazil", "ब्राज़ील", "Real", "रियल"), ("Germany", "जर्मनी", "Euro", "यूरो"),
    ("Afghanistan", "अफ़ग़ानिस्तान", "Afghani", "अफ़ग़ानी"), ("Malaysia", "मलेशिया", "Ringgit", "रिंगित"), ("Indonesia", "इंडोनेशिया", "Rupiah", "रुपिया"),
    ("South Korea", "दक्षिण कोरिया", "Won", "वॉन"), ("Israel", "इज़राइल", "Shekel", "शेकेल"),
]
CANCER_YES = [("Gujarat", "गुजरात"), ("Rajasthan", "राजस्थान"), ("Madhya Pradesh", "मध्य प्रदेश"), ("Chhattisgarh", "छत्तीसगढ़"),
              ("Jharkhand", "झारखंड"), ("West Bengal", "पश्चिम बंगाल"), ("Tripura", "त्रिपुरा"), ("Mizoram", "मिज़ोरम")]
CANCER_NO = [("Odisha", "ओडिशा"), ("Bihar", "बिहार"), ("Uttar Pradesh", "उत्तर प्रदेश"), ("Assam", "असम"), ("Meghalaya", "मेघालय"),
             ("Maharashtra", "महाराष्ट्र"), ("Manipur", "मणिपुर"), ("Telangana", "तेलंगाना")]

# ----------------------------------------------------------------- Economy --
SCHEMES = [
    ("PM-KISAN", "पीएम-किसान", "₹6,000 a year income support to farmer families", "किसान परिवारों को ₹6,000 वार्षिक आय सहायता"),
    ("Ayushman Bharat PM-JAY", "आयुष्मान भारत पीएम-जय", "Health cover of ₹5 lakh per family per year", "प्रति परिवार प्रति वर्ष ₹5 लाख का स्वास्थ्य बीमा"),
    ("PM Ujjwala Yojana", "पीएम उज्ज्वला योजना", "Free LPG connections to women of poor households", "ग़रीब परिवारों की महिलाओं को निःशुल्क एलपीजी कनेक्शन"),
    ("PM Jan Dhan Yojana", "पीएम जन धन योजना", "Bank accounts for every household", "हर परिवार के लिए बैंक खाता"),
    ("PM MUDRA Yojana", "पीएम मुद्रा योजना", "Loans to micro and small enterprises", "सूक्ष्म एवं लघु उद्यमों को ऋण"),
    ("Stand-Up India", "स्टैंड-अप इंडिया", "Bank loans to SC/ST and women entrepreneurs", "अनुसूचित जाति/जनजाति एवं महिला उद्यमियों को बैंक ऋण"),
    ("Atal Pension Yojana", "अटल पेंशन योजना", "Pension for workers in the unorganised sector", "असंगठित क्षेत्र के कामगारों हेतु पेंशन"),
    ("PM Jeevan Jyoti Bima Yojana", "पीएम जीवन ज्योति बीमा योजना", "Life insurance of ₹2 lakh at a low premium", "कम प्रीमियम पर ₹2 लाख का जीवन बीमा"),
    ("PM Suraksha Bima Yojana", "पीएम सुरक्षा बीमा योजना", "Accident insurance at a very low premium", "बहुत कम प्रीमियम पर दुर्घटना बीमा"),
    ("Sukanya Samriddhi Yojana", "सुकन्या समृद्धि योजना", "Small savings scheme for the girl child", "बालिकाओं हेतु लघु बचत योजना"),
    ("PM Fasal Bima Yojana", "पीएम फ़सल बीमा योजना", "Crop insurance for farmers", "किसानों हेतु फ़सल बीमा"),
    ("MGNREGA", "मनरेगा", "100 days of guaranteed wage employment in rural areas", "ग्रामीण क्षेत्रों में 100 दिन का गारंटीकृत रोज़गार"),
    ("Jal Jeevan Mission", "जल जीवन मिशन", "Tap water connection to every rural home", "हर ग्रामीण घर में नल से जल"),
    ("PM SVANidhi", "पीएम स्वनिधि", "Working-capital loans to street vendors", "रेहड़ी-पटरी वालों को कार्यशील पूँजी ऋण"),
    ("PM Vishwakarma", "पीएम विश्वकर्मा", "Support to traditional artisans and craftspeople", "पारंपरिक कारीगरों एवं शिल्पकारों को सहायता"),
    ("Saubhagya", "सौभाग्य", "Electricity connection to every household", "हर परिवार को बिजली कनेक्शन"),
    ("Beti Bachao Beti Padhao", "बेटी बचाओ बेटी पढ़ाओ", "Improve child sex ratio and girls' education", "बाल लिंगानुपात एवं बालिका शिक्षा में सुधार"),
]
SCHEME_YEARS = [
    ("MGNREGA (Act passed)", "मनरेगा (अधिनियम पारित)", "2005", "2005"), ("PM Jan Dhan Yojana", "पीएम जन धन योजना", "2014", "2014"),
    ("Swachh Bharat Mission", "स्वच्छ भारत मिशन", "2014", "2014"), ("PM MUDRA Yojana", "पीएम मुद्रा योजना", "2015", "2015"),
    ("PM Ujjwala Yojana", "पीएम उज्ज्वला योजना", "2016", "2016"), ("GST came into force", "जीएसटी लागू हुआ", "2017", "2017"),
    ("Ayushman Bharat PM-JAY", "आयुष्मान भारत पीएम-जय", "2018", "2018"), ("PM-KISAN", "पीएम-किसान", "2019", "2019"),
    ("PM SVANidhi", "पीएम स्वनिधि", "2020", "2020"), ("PM Vishwakarma", "पीएम विश्वकर्मा", "2023", "2023"),
    ("NITI Aayog replaced the Planning Commission", "नीति आयोग ने योजना आयोग का स्थान लिया", "2015", "2015"),
]
ECO_TERMS = [
    ("Fiscal policy", "राजकोषीय नीति", "Government's use of taxes and spending", "सरकार द्वारा करों एवं व्यय का उपयोग"),
    ("Monetary policy", "मौद्रिक नीति", "RBI's control of money supply and interest rates", "आरबीआई द्वारा मुद्रा आपूर्ति एवं ब्याज दरों का नियंत्रण"),
    ("Per capita income", "प्रति व्यक्ति आय", "National income divided by population", "राष्ट्रीय आय को जनसंख्या से भाग"),
    ("Balance of payments", "भुगतान संतुलन", "Record of all transactions of a country with the rest of the world", "देश के शेष विश्व के साथ सभी लेन-देन का लेखा"),
    ("Devaluation", "अवमूल्यन", "Official lowering of a currency's value", "मुद्रा के मूल्य में आधिकारिक कमी"),
    ("Progressive tax", "प्रगतिशील कर", "Tax rate rises as income rises", "आय बढ़ने पर कर की दर बढ़ती है"),
    ("Regressive tax", "प्रतिगामी कर", "Takes a larger share from low incomes", "कम आय से अधिक हिस्सा लेता है"),
    ("Subsidy", "सब्सिडी", "Government support that lowers a price or cost", "मूल्य या लागत घटाने वाली सरकारी सहायता"),
    ("Non-performing asset", "गैर-निष्पादित परिसंपत्ति", "A loan on which repayment is overdue for 90 days or more", "ऋण जिसकी अदायगी 90 दिन या अधिक से बकाया हो"),
    ("Open market operations", "खुले बाज़ार की क्रियाएँ", "RBI buying and selling government securities", "आरबीआई द्वारा सरकारी प्रतिभूतियों की ख़रीद-बिक्री"),
    ("Recession", "मंदी", "A fall in economic activity for a sustained period", "लंबी अवधि तक आर्थिक गतिविधि में गिरावट"),
    ("Mixed economy", "मिश्रित अर्थव्यवस्था", "Public and private sectors work side by side", "सार्वजनिक एवं निजी क्षेत्र साथ-साथ कार्य करते हैं"),
    ("Microfinance", "सूक्ष्म वित्त", "Small loans to poor people without collateral", "बिना ज़मानत ग़रीबों को छोटे ऋण"),
    ("Priority sector lending", "प्राथमिकता क्षेत्र ऋण", "Bank lending reserved for areas such as farming and small business", "कृषि एवं लघु व्यवसाय जैसे क्षेत्रों हेतु आरक्षित बैंक ऋण"),
    ("Direct tax", "प्रत्यक्ष कर", "Tax paid by the person on whom it is levied – e.g. income tax", "जिस पर लगाया जाए वही चुकाए – जैसे आयकर"),
    ("Indirect tax", "अप्रत्यक्ष कर", "Tax passed on to the consumer – e.g. GST", "उपभोक्ता पर डाला जाने वाला कर – जैसे जीएसटी"),
]
ECO_BODIES = [
    ("Reserve Bank of India", "भारतीय रिज़र्व बैंक", "1935", "1935"), ("State Bank of India", "भारतीय स्टेट बैंक", "1955", "1955"),
    ("NABARD", "नाबार्ड", "1982", "1982"), ("SIDBI", "सिडबी", "1990", "1990"), ("SEBI (statutory status)", "सेबी (वैधानिक दर्जा)", "1992", "1992"),
    ("NITI Aayog", "नीति आयोग", "2015", "2015"), ("Planning Commission", "योजना आयोग", "1950", "1950"),
]

# ------------------------------------------------------------- Environment --
BIOSPHERE = [
    ("Nanda Devi Biosphere Reserve", "नंदा देवी जैवमंडल आरक्षित क्षेत्र", "Uttarakhand", "उत्तराखंड"),
    ("Gulf of Mannar Biosphere Reserve", "मन्नार की खाड़ी जैवमंडल आरक्षित क्षेत्र", "Tamil Nadu", "तमिलनाडु"),
    ("Sundarbans Biosphere Reserve", "सुंदरबन जैवमंडल आरक्षित क्षेत्र", "West Bengal", "पश्चिम बंगाल"),
    ("Great Nicobar Biosphere Reserve", "ग्रेट निकोबार जैवमंडल आरक्षित क्षेत्र", "Andaman and Nicobar Islands", "अंडमान एवं निकोबार द्वीपसमूह"),
    ("Pachmarhi Biosphere Reserve", "पचमढ़ी जैवमंडल आरक्षित क्षेत्र", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Simlipal Biosphere Reserve", "सिमलीपाल जैवमंडल आरक्षित क्षेत्र", "Odisha", "ओडिशा"),
    ("Khangchendzonga Biosphere Reserve", "कंचनजंगा जैवमंडल आरक्षित क्षेत्र", "Sikkim", "सिक्किम"),
    ("Cold Desert Biosphere Reserve", "शीत मरुस्थल जैवमंडल आरक्षित क्षेत्र", "Himachal Pradesh", "हिमाचल प्रदेश"),
    ("Great Rann of Kutch Biosphere Reserve", "ग्रेट रण ऑफ़ कच्छ जैवमंडल आरक्षित क्षेत्र", "Gujarat", "गुजरात"),
    ("Nokrek Biosphere Reserve", "नोकरेक जैवमंडल आरक्षित क्षेत्र", "Meghalaya", "मेघालय"),
    ("Manas Biosphere Reserve", "मानस जैवमंडल आरक्षित क्षेत्र", "Assam", "असम"),
    ("Panna Biosphere Reserve", "पन्ना जैवमंडल आरक्षित क्षेत्र", "Madhya Pradesh", "मध्य प्रदेश"),
]
RAMSAR = [
    ("Chilika Lake", "चिल्का झील", "Odisha", "ओडिशा"), ("Keoladeo National Park", "केवलादेव राष्ट्रीय उद्यान", "Rajasthan", "राजस्थान"),
    ("Asan Conservation Reserve", "आसन संरक्षण आरक्षित क्षेत्र", "Uttarakhand", "उत्तराखंड"), ("Harike Wetland", "हरिके आर्द्रभूमि", "Punjab", "पंजाब"),
    ("Tso Moriri", "त्सो मोरीरी", "Ladakh", "लद्दाख"), ("Bhitarkanika Mangroves", "भितरकनिका मैंग्रोव", "Odisha", "ओडिशा"),
    ("Ashtamudi Wetland", "अष्टमुडी आर्द्रभूमि", "Kerala", "केरल"), ("Pong Dam Lake", "पौंग बाँध झील", "Himachal Pradesh", "हिमाचल प्रदेश"),
    ("Renuka Wetland", "रेणुका आर्द्रभूमि", "Himachal Pradesh", "हिमाचल प्रदेश"), ("Deepor Beel", "दीपोर बील", "Assam", "असम"),
    ("Rudrasagar Lake", "रुद्रसागर झील", "Tripura", "त्रिपुरा"), ("Point Calimere", "प्वाइंट कैलिमेरे", "Tamil Nadu", "तमिलनाडु"),
    ("Bhoj Wetland", "भोज आर्द्रभूमि", "Madhya Pradesh", "मध्य प्रदेश"), ("Sur Sarovar", "सूर सरोवर", "Uttar Pradesh", "उत्तर प्रदेश"),
]
POLLUTANTS = [
    ("Ozone layer depletion", "ओज़ोन परत क्षरण", "Chlorofluorocarbons (CFCs)", "क्लोरोफ़्लोरोकार्बन (CFC)"),
    ("Acid rain", "अम्ल वर्षा", "Sulphur dioxide and nitrogen oxides", "सल्फ़र डाइऑक्साइड एवं नाइट्रोजन ऑक्साइड"),
    ("Minamata disease", "मिनामाता रोग", "Mercury", "पारा"), ("Itai-itai disease", "इटाई-इटाई रोग", "Cadmium", "कैडमियम"),
    ("Blue baby syndrome", "ब्लू बेबी सिंड्रोम", "Nitrate in drinking water", "पेयजल में नाइट्रेट"),
    ("Fluorosis", "फ़्लोरोसिस", "Excess fluoride in water", "जल में अधिक फ़्लोराइड"),
    ("Black foot disease", "ब्लैक फ़ुट रोग", "Arsenic", "आर्सेनिक"),
    ("Bhopal gas tragedy (1984)", "भोपाल गैस त्रासदी (1984)", "Methyl isocyanate (MIC)", "मिथाइल आइसोसायनेट (MIC)"),
    ("Eutrophication", "सुपोषण", "Excess nitrates and phosphates in water", "जल में अधिक नाइट्रेट एवं फ़ॉस्फ़ेट"),
    ("Main greenhouse gas from burning fuels", "ईंधन जलाने से मुख्य ग्रीनहाउस गैस", "Carbon dioxide", "कार्बन डाइऑक्साइड"),
]

# ----------------------------------------------------------------- Science --
SCI_NAMES = [
    ("Human", "मनुष्य", "Homo sapiens", "होमो सेपियन्स"), ("Rice", "धान", "Oryza sativa", "ओराइज़ा सटाइवा"),
    ("Wheat", "गेहूँ", "Triticum aestivum", "ट्रिटिकम एस्टिवम"), ("Mango", "आम", "Mangifera indica", "मैंजीफ़ेरा इंडिका"),
    ("Tiger", "बाघ", "Panthera tigris", "पैंथेरा टाइग्रिस"), ("Lion", "शेर", "Panthera leo", "पैंथेरा लियो"),
    ("Peacock", "मोर", "Pavo cristatus", "पावो क्रिस्टेटस"), ("Neem", "नीम", "Azadirachta indica", "एज़ाडिरैक्टा इंडिका"),
    ("Potato", "आलू", "Solanum tuberosum", "सोलेनम ट्यूबरोसम"), ("Banyan", "बरगद", "Ficus benghalensis", "फ़ाइकस बेंगालेंसिस"),
    ("Housefly", "घरेलू मक्खी", "Musca domestica", "मस्का डोमेस्टिका"), ("Frog", "मेंढक", "Rana tigrina", "राना टिग्रिना"),
]
SCI_LAWS = [
    ("Universal law of gravitation", "गुरुत्वाकर्षण का सार्वभौमिक नियम", "Isaac Newton", "आइज़क न्यूटन"),
    ("Laws of planetary motion", "ग्रहीय गति के नियम", "Johannes Kepler", "योहानेस केपलर"),
    ("Principle of buoyancy", "उत्प्लावन का सिद्धांत", "Archimedes", "आर्किमिडीज़"),
    ("Pressure in a fluid is transmitted equally in all directions", "तरल में दाब सभी दिशाओं में समान रूप से संचरित होता है", "Blaise Pascal", "ब्लेज़ पास्कल"),
    ("Current is proportional to voltage", "धारा विभवांतर के समानुपाती होती है", "Georg Ohm", "जॉर्ज ओम"),
    ("Volume of a gas is inversely proportional to pressure", "गैस का आयतन दाब के व्युत्क्रमानुपाती होता है", "Robert Boyle", "रॉबर्ट बॉयल"),
    ("Law of elasticity (stress ∝ strain)", "प्रत्यास्थता का नियम (प्रतिबल ∝ विकृति)", "Robert Hooke", "रॉबर्ट हुक"),
    ("Theory of relativity", "सापेक्षता का सिद्धांत", "Albert Einstein", "अल्बर्ट आइंस्टीन"),
    ("Raman effect (1928)", "रमन प्रभाव (1928)", "C.V. Raman", "सी.वी. रमन"),
    ("Electromagnetic induction", "विद्युत चुंबकीय प्रेरण", "Michael Faraday", "माइकल फ़ैराडे"),
    ("Quantum theory", "क्वांटम सिद्धांत", "Max Planck", "मैक्स प्लांक"),
    ("Discovery of radioactivity", "रेडियोधर्मिता की खोज", "Henri Becquerel", "हेनरी बेकरेल"),
    ("Discovery of the electron", "इलेक्ट्रॉन की खोज", "J.J. Thomson", "जे.जे. थॉमसन"),
    ("Discovery of the neutron", "न्यूट्रॉन की खोज", "James Chadwick", "जेम्स चैडविक"),
    ("Discovery of the atomic nucleus", "परमाणु नाभिक की खोज", "Ernest Rutherford", "अर्नेस्ट रदरफ़ोर्ड"),
    ("Discovery of penicillin", "पेनिसिलिन की खोज", "Alexander Fleming", "अलेक्ज़ेंडर फ़्लेमिंग"),
]
COMMON_CHEM = [
    ("Common salt", "साधारण नमक", "Sodium chloride", "सोडियम क्लोराइड"), ("Bleaching powder", "विरंजक चूर्ण", "Calcium oxychloride", "कैल्शियम ऑक्सीक्लोराइड"),
    ("Plaster of Paris", "प्लास्टर ऑफ़ पेरिस", "Calcium sulphate hemihydrate", "कैल्शियम सल्फ़ेट हेमीहाइड्रेट"),
    ("Gypsum", "जिप्सम", "Calcium sulphate dihydrate", "कैल्शियम सल्फ़ेट डाइहाइड्रेट"),
    ("Quicklime", "बिना बुझा चूना", "Calcium oxide", "कैल्शियम ऑक्साइड"), ("Slaked lime", "बुझा चूना", "Calcium hydroxide", "कैल्शियम हाइड्रॉक्साइड"),
    ("Limestone (marble, chalk)", "चूना पत्थर (संगमरमर, खड़िया)", "Calcium carbonate", "कैल्शियम कार्बोनेट"),
    ("Laughing gas", "हँसाने वाली गैस", "Nitrous oxide", "नाइट्रस ऑक्साइड"), ("Dry ice", "शुष्क बर्फ़", "Solid carbon dioxide", "ठोस कार्बन डाइऑक्साइड"),
    ("Blue vitriol", "नीला थोथा", "Copper sulphate", "कॉपर सल्फ़ेट"), ("Green vitriol", "हरा कसीस", "Ferrous sulphate", "फ़ेरस सल्फ़ेट"),
    ("Caustic soda", "कास्टिक सोडा", "Sodium hydroxide", "सोडियम हाइड्रॉक्साइड"), ("Marsh gas", "मार्श गैस", "Methane", "मीथेन"),
    ("Heavy water", "भारी जल", "Deuterium oxide", "ड्यूटेरियम ऑक्साइड"), ("Muriatic acid", "म्यूरिएटिक अम्ल", "Hydrochloric acid", "हाइड्रोक्लोरिक अम्ल"),
]
BODY_FACTS = [
    ("Largest organ of the human body", "मानव शरीर का सबसे बड़ा अंग", "Skin", "त्वचा"),
    ("Largest gland of the human body", "मानव शरीर की सबसे बड़ी ग्रंथि", "Liver", "यकृत"),
    ("Smallest bone of the human body", "मानव शरीर की सबसे छोटी हड्डी", "Stapes (in the ear)", "स्टेपीज़ (कान में)"),
    ("Longest bone of the human body", "मानव शरीर की सबसे लंबी हड्डी", "Femur (thigh bone)", "फ़ीमर (जाँघ की हड्डी)"),
    ("Number of bones in an adult human", "वयस्क मानव में हड्डियों की संख्या", "206", "206"),
    ("Life span of red blood cells", "लाल रक्त कोशिकाओं का जीवनकाल", "About 120 days", "लगभग 120 दिन"),
    ("Universal blood donor group", "सर्वदाता रक्त समूह", "O negative", "O ऋणात्मक"),
    ("Universal blood recipient group", "सर्वग्राही रक्त समूह", "AB positive", "AB धनात्मक"),
    ("Normal human body temperature", "मानव शरीर का सामान्य तापमान", "37 °C (98.6 °F)", "37 °C (98.6 °F)"),
    ("Normal blood pressure of an adult", "वयस्क का सामान्य रक्तचाप", "120/80 mm Hg", "120/80 मिमी पारा"),
    ("Functional unit of the kidney", "वृक्क की क्रियात्मक इकाई", "Nephron", "नेफ़्रॉन"),
    ("Structural and functional unit of the nervous system", "तंत्रिका तंत्र की संरचनात्मक एवं क्रियात्मक इकाई", "Neuron", "न्यूरॉन"),
]
SPACE = [
    ("Aryabhata (1975)", "आर्यभट (1975)", "India's first satellite", "भारत का पहला उपग्रह"),
    ("Chandrayaan-1 (2008)", "चंद्रयान-1 (2008)", "Found evidence of water molecules on the Moon", "चंद्रमा पर जल अणुओं के प्रमाण खोजे"),
    ("Mangalyaan – Mars Orbiter Mission (2013)", "मंगलयान – मार्स ऑर्बिटर मिशन (2013)", "Reached Mars orbit in its first attempt", "पहले प्रयास में मंगल की कक्षा में पहुँचा"),
    ("Chandrayaan-3 (2023)", "चंद्रयान-3 (2023)", "First soft landing near the Moon's south pole", "चंद्रमा के दक्षिणी ध्रुव के पास पहली सॉफ़्ट लैंडिंग"),
    ("Aditya-L1 (2023)", "आदित्य-L1 (2023)", "India's first mission to study the Sun", "सूर्य के अध्ययन हेतु भारत का पहला मिशन"),
    ("Gaganyaan", "गगनयान", "India's human spaceflight programme", "भारत का मानव अंतरिक्ष उड़ान कार्यक्रम"),
]

# ---------------------------------------------------------------- Computer --
COMP_TERMS = [
    ("RAM", "RAM", "Volatile main memory – data is lost when power goes off", "अस्थिर मुख्य मेमोरी – बिजली जाने पर डेटा मिट जाता है"),
    ("ROM", "ROM", "Non-volatile memory holding start-up instructions", "स्थायी मेमोरी जिसमें प्रारंभिक निर्देश रहते हैं"),
    ("Cache memory", "कैश मेमोरी", "Very fast memory between the CPU and RAM", "सीपीयू एवं RAM के बीच बहुत तेज़ मेमोरी"),
    ("Compiler", "कंपाइलर", "Translates a whole program into machine code at once", "पूरे प्रोग्राम को एक साथ मशीन कोड में बदलता है"),
    ("Interpreter", "इंटरप्रेटर", "Translates and runs a program line by line", "प्रोग्राम को पंक्ति-दर-पंक्ति अनुवाद कर चलाता है"),
    ("Assembler", "असेंबलर", "Converts assembly language into machine code", "असेंबली भाषा को मशीन कोड में बदलता है"),
    ("Operating system", "ऑपरेटिंग सिस्टम", "Software that manages hardware and runs other programs", "हार्डवेयर का प्रबंधन कर अन्य प्रोग्राम चलाने वाला सॉफ़्टवेयर"),
    ("Firewall", "फ़ायरवॉल", "Blocks unauthorised access to a network", "नेटवर्क में अनधिकृत प्रवेश रोकता है"),
    ("Phishing", "फ़िशिंग", "Fake messages that trick people into giving passwords", "पासवर्ड हड़पने हेतु धोखे वाले नक़ली संदेश"),
    ("Trojan horse", "ट्रोजन हॉर्स", "Malware disguised as useful software", "उपयोगी सॉफ़्टवेयर के रूप में छिपा मैलवेयर"),
    ("Worm", "वर्म", "Malware that copies itself across networks without a host file", "बिना होस्ट फ़ाइल के नेटवर्क में स्वयं फैलने वाला मैलवेयर"),
    ("Spam", "स्पैम", "Unwanted bulk e-mail", "अवांछित थोक ई-मेल"),
    ("Cookie", "कुकी", "Small file a website stores in your browser", "वेबसाइट द्वारा ब्राउज़र में रखी छोटी फ़ाइल"),
    ("IP address", "आईपी पता", "Numeric address of a device on a network", "नेटवर्क पर उपकरण का संख्यात्मक पता"),
    ("Router", "राउटर", "Forwards data packets between networks", "नेटवर्कों के बीच डेटा पैकेट भेजता है"),
    ("Modem", "मॉडेम", "Converts digital signals to analog and back", "डिजिटल संकेतों को एनालॉग में और वापस बदलता है"),
    ("Bandwidth", "बैंडविड्थ", "Amount of data a connection can carry per second", "प्रति सेकंड कनेक्शन द्वारा ले जाया जा सकने वाला डेटा"),
    ("Cloud computing", "क्लाउड कंप्यूटिंग", "Using storage and software over the internet", "इंटरनेट के माध्यम से भंडारण एवं सॉफ़्टवेयर का उपयोग"),
    ("Open-source software", "ओपन-सोर्स सॉफ़्टवेयर", "Software whose source code is freely available", "जिसका स्रोत कोड मुक्त रूप से उपलब्ध हो"),
    ("Booting", "बूटिंग", "Starting up a computer and loading the OS", "कंप्यूटर चालू कर ऑपरेटिंग सिस्टम लोड करना"),
    ("Algorithm", "एल्गोरिद्म", "Step-by-step procedure to solve a problem", "समस्या हल करने की चरणबद्ध विधि"),
    ("Bug", "बग", "An error in a program", "प्रोग्राम में त्रुटि"),
    ("Primary key", "प्राथमिक कुंजी", "Field that uniquely identifies each record in a table", "तालिका के प्रत्येक रिकॉर्ड को विशिष्ट रूप से पहचानने वाला क्षेत्र"),
    ("Cell (spreadsheet)", "सेल (स्प्रेडशीट)", "Meeting point of a row and a column", "पंक्ति एवं स्तंभ का मिलन बिंदु"),
]


def _binary_questions(bank, rng):
    """Decimal ↔ binary conversions with computed answers."""
    for n in rng.sample(range(5, 64), 16):
        ans = format(n, "b")
        wrong = set()
        for bit in range(len(ans)):
            w = format(n ^ (1 << bit), "b")
            if w != ans:
                wrong.add(w)
        wrong.add(format(n + 1, "b"))
        bank.add(rng, f"What is the binary form of the decimal number {n}?", f"दशमलव संख्या {n} का द्विआधारी रूप क्या है?",
                 (ans, ans), [(w, w) for w in sorted(wrong)][:6],
                 f"{n} = {ans} in binary (keep dividing by 2 and read the remainders upwards).",
                 f"{n} = {ans} द्विआधारी में (2 से भाग देते जाएँ और शेषफल नीचे से ऊपर पढ़ें)।")
    for n in rng.sample(range(5, 64), 12):
        b = format(n, "b")
        wrong = sorted({n + 1, n - 1, n + 2, n * 2, n + 8} - {n})
        bank.add(rng, f"What is the decimal value of the binary number {b}?", f"द्विआधारी संख्या {b} का दशमलव मान क्या है?",
                 (str(n), str(n)), [(str(w), str(w)) for w in wrong],
                 f"{b} in binary = {n} (add the place values 1, 2, 4, 8 … where the digit is 1).",
                 f"द्विआधारी {b} = {n} (जहाँ अंक 1 है वहाँ के स्थानीय मान 1, 2, 4, 8 … जोड़ें)।", difficulty=2)


def geography(bank, rng):
    bank.area = "g_rivers"
    bank.pairs(rng, TRIBUTARIES, "The {a} is a tributary of which river?", "{ah} किस नदी की सहायक नदी है?", "{a} → {b}.", "{ah} → {bh}।")
    bank.reverse_pairs(rng, TRIBUTARIES, "Which of these is a tributary of the {b}?", "इनमें से कौन {bh} की सहायक नदी है?", "{a} → {b}.", "{ah} → {bh}।")
    bank.pairs(rng, LAKES, "{a} is in:", "{ah} कहाँ है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, FALLS, "{a} is in which state?", "{ah} किस राज्य में है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "g_world"
    bank.pairs(rng, PASSES, "{a} is in:", "{ah} कहाँ स्थित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, PEAKS, "{a} is in which state?", "{ah} किस राज्य में है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, PORTS, "{a} is in which state?", "{ah} किस राज्य में है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "g_capitals"
    bank.pairs(rng, WORLD_CAPITALS, "What is the capital of {a}?", "{ah} की राजधानी क्या है?", "Capital of {a}: {b}.", "{ah} की राजधानी: {bh}।")
    bank.reverse_pairs(rng, WORLD_CAPITALS, "{b} is the capital of:", "{bh} किसकी राजधानी है?", "Capital of {a}: {b}.", "{ah} की राजधानी: {bh}।")
    bank.pairs(rng, CURRENCIES, "What is the currency of {a}?", "{ah} की मुद्रा क्या है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "g_atmos"
    for s in CANCER_YES:
        bank.add(rng, "The Tropic of Cancer passes through which of these states?", "कर्क रेखा इनमें से किस राज्य से गुज़रती है?",
                 s, CANCER_NO, "It passes through 8 states: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram.",
                 "यह 8 राज्यों से गुज़रती है: गुजरात, राजस्थान, मध्य प्रदेश, छत्तीसगढ़, झारखंड, पश्चिम बंगाल, त्रिपुरा एवं मिज़ोरम।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("geo_more", "Fact file: rivers, passes, lakes & world", "तथ्य संग्रह: नदियाँ, दर्रे, झीलें एवं विश्व", [
        ("Tributaries", "सहायक नदियाँ", [H("Tributary", "सहायक नदी"), H("Main river", "मुख्य नदी")], TRIBUTARIES),
        ("Mountain passes", "पर्वतीय दर्रे", [H("Pass", "दर्रा"), H("State / UT", "राज्य / संघ क्षेत्र")], PASSES),
        ("Peaks", "शिखर", [H("Peak", "शिखर"), H("State", "राज्य")], PEAKS),
        ("Lakes", "झीलें", [H("Lake", "झील"), H("State / UT", "राज्य / संघ क्षेत्र")], LAKES),
        ("Waterfalls", "जलप्रपात", [H("Waterfall", "जलप्रपात"), H("State", "राज्य")], FALLS),
        ("Major ports", "प्रमुख बंदरगाह", [H("Port", "बंदरगाह"), H("State", "राज्य")], PORTS),
        ("World capitals", "विश्व की राजधानियाँ", [H("Country", "देश"), H("Capital", "राजधानी")], WORLD_CAPITALS),
        ("Currencies", "मुद्राएँ", [H("Country", "देश"), H("Currency", "मुद्रा")], CURRENCIES),
    ])


def economy(bank, rng):
    bank.area = "e_schemes"
    bank.pairs(rng, SCHEMES, "{a} mainly provides:", "{ah} मुख्यतः क्या प्रदान करती है?", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, SCHEMES, "Which scheme provides: {b}?", "कौन-सी योजना यह प्रदान करती है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.pairs(rng, SCHEME_YEARS, "In which year: {a}?", "किस वर्ष: {ah}?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "e_terms"
    bank.pairs(rng, ECO_TERMS, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, ECO_TERMS, "Which term describes this: {b}?", "यह किस पद का वर्णन है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = "e_inst"
    bank.pairs(rng, ECO_BODIES, "In which year was the {a} set up?", "{ah} की स्थापना किस वर्ष हुई?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("eco_more", "Fact file: schemes, terms & institutions", "तथ्य संग्रह: योजनाएँ, पद एवं संस्थान", [
        ("Government schemes", "सरकारी योजनाएँ", [H("Scheme", "योजना"), H("Provides", "प्रावधान")], SCHEMES),
        ("Launch years", "आरंभ वर्ष", [H("Scheme / event", "योजना / घटना"), H("Year", "वर्ष")], SCHEME_YEARS),
        ("Economic terms", "आर्थिक पद", [H("Term", "पद"), H("Meaning", "अर्थ")], ECO_TERMS),
        ("Institutions", "संस्थान", [H("Institution", "संस्थान"), H("Year", "वर्ष")], ECO_BODIES),
    ])


def environment(bank, rng):
    bank.area = "v_projects"
    bank.pairs(rng, BIOSPHERE, "The {a} is in:", "{ah} कहाँ है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, BIOSPHERE, "Which biosphere reserve is in {b}?", "{bh} में कौन-सा जैवमंडल आरक्षित क्षेत्र है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, RAMSAR, "Ramsar site {a} is in:", "रामसर स्थल {ah} कहाँ है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "v_pollution"
    bank.pairs(rng, POLLUTANTS, "{a} is mainly linked with:", "{ah} मुख्यतः किससे संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, POLLUTANTS, "{b} is mainly linked with:", "{bh} मुख्यतः किससे संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("env_more", "Fact file: biosphere reserves, wetlands & pollutants", "तथ्य संग्रह: जैवमंडल आरक्षित क्षेत्र, आर्द्रभूमि एवं प्रदूषक", [
        ("Biosphere reserves", "जैवमंडल आरक्षित क्षेत्र", [H("Reserve", "आरक्षित क्षेत्र"), H("State / UT", "राज्य / संघ क्षेत्र")], BIOSPHERE),
        ("Ramsar wetlands", "रामसर आर्द्रभूमियाँ", [H("Site", "स्थल"), H("State / UT", "राज्य / संघ क्षेत्र")], RAMSAR),
        ("Pollution and causes", "प्रदूषण एवं कारण", [H("Problem", "समस्या"), H("Cause", "कारण")], POLLUTANTS),
    ])


def science(bank, rng):
    bank.area = "s_people"
    bank.pairs(rng, SCI_NAMES, "The scientific name of {a} is:", "{ah} का वैज्ञानिक नाम है:", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, SCI_LAWS, "{a} is associated with:", "{ah} किससे संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, SCI_LAWS, "Which is associated with {b}?", "{bh} से कौन-सा संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, SPACE, "{a} is known for:", "{ah} किसके लिए जाना जाता है?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = "s_chem"
    bank.pairs(rng, COMMON_CHEM, "{a} is chemically:", "{ah} रासायनिक रूप से है:", "{a} = {b}.", "{ah} = {bh}।")
    bank.reverse_pairs(rng, COMMON_CHEM, "What is the common name of {b}?", "{bh} का सामान्य नाम क्या है?", "{a} = {b}.", "{ah} = {bh}।")
    bank.area = "s_health"
    bank.pairs(rng, BODY_FACTS, "{a}:", "{ah}:", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("sci_more", "Fact file: laws, chemicals, body & space", "तथ्य संग्रह: नियम, रसायन, शरीर एवं अंतरिक्ष", [
        ("Laws and discoveries", "नियम एवं खोजें", [H("Law / discovery", "नियम / खोज"), H("Scientist", "वैज्ञानिक")], SCI_LAWS),
        ("Common names of chemicals", "रसायनों के सामान्य नाम", [H("Common name", "सामान्य नाम"), H("Chemical name", "रासायनिक नाम")], COMMON_CHEM),
        ("Human body facts", "मानव शरीर तथ्य", [H("Fact", "तथ्य"), H("Answer", "उत्तर")], BODY_FACTS),
        ("Scientific names", "वैज्ञानिक नाम", [H("Organism", "जीव"), H("Scientific name", "वैज्ञानिक नाम")], SCI_NAMES),
        ("Indian space missions", "भारतीय अंतरिक्ष मिशन", [H("Mission", "मिशन"), H("Known for", "प्रसिद्धि")], SPACE),
    ])


def computer(bank, rng):
    bank.area = "c_files"
    bank.pairs(rng, COMP_TERMS, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, COMP_TERMS, "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    _binary_questions(bank, rng)
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("comp_more", "Fact file: key computer terms", "तथ्य संग्रह: मुख्य कंप्यूटर पद", [
        ("Terms", "पद", [H("Term", "पद"), H("Meaning", "अर्थ")], COMP_TERMS),
    ])
