"""Round 3 fact tables: history (incl. art & culture), polity and environment."""
from .round3_ped_sci_comp import both, mcq

# ----------------------------------------------------------------- history --
CLASSICAL = [
    ("Bharatanatyam", "भरतनाट्यम", "Tamil Nadu", "तमिलनाडु"), ("Kathak", "कथक", "Uttar Pradesh", "उत्तर प्रदेश"),
    ("Kathakali", "कथकली", "Kerala", "केरल"), ("Kuchipudi", "कुचिपुड़ी", "Andhra Pradesh", "आंध्र प्रदेश"), ("Odissi", "ओडिसी", "Odisha", "ओडिशा"),
    ("Manipuri", "मणिपुरी", "Manipur", "मणिपुर"), ("Mohiniyattam", "मोहिनीअट्टम", "Kerala", "केरल"), ("Sattriya", "सत्रिया", "Assam", "असम"),
]
FOLK = [
    ("Bihu", "बिहू", "Assam", "असम"), ("Garba", "गरबा", "Gujarat", "गुजरात"), ("Bhangra", "भांगड़ा", "Punjab", "पंजाब"),
    ("Lavani", "लावणी", "Maharashtra", "महाराष्ट्र"), ("Ghoomar", "घूमर", "Rajasthan", "राजस्थान"), ("Yakshagana", "यक्षगान", "Karnataka", "कर्नाटक"),
    ("Nati", "नाटी", "Himachal Pradesh", "हिमाचल प्रदेश"), ("Rouf", "रौफ़", "Jammu and Kashmir", "जम्मू और कश्मीर"), ("Giddha", "गिद्धा", "Punjab", "पंजाब"),
    ("Cheraw (bamboo dance)", "चेराव (बाँस नृत्य)", "Mizoram", "मिज़ोरम"), ("Hojagiri", "होजागिरी", "Tripura", "त्रिपुरा"), ("Theyyam", "थेय्यम", "Kerala", "केरल"),
    ("Choliya", "छोलिया", "Uttarakhand", "उत्तराखंड"), ("Kalbelia", "कालबेलिया", "Rajasthan", "राजस्थान"), ("Dollu Kunitha", "डोलू कुनिथा", "Karnataka", "कर्नाटक"),
    ("Raut Nacha", "राउत नाचा", "Chhattisgarh", "छत्तीसगढ़"), ("Dumhal", "दुमहल", "Jammu and Kashmir", "जम्मू और कश्मीर"),
]
MONUMENT_BUILDER = [
    ("Konark Sun Temple", "कोणार्क सूर्य मंदिर", "Narasimhadeva I (Eastern Ganga)", "नरसिंहदेव प्रथम (पूर्वी गंग)"),
    ("Brihadeeswarar Temple, Thanjavur", "बृहदेश्वर मंदिर, तंजावुर", "Rajaraja Chola I", "राजराज चोल प्रथम"),
    ("Kailasa Temple, Ellora", "कैलाश मंदिर, एलोरा", "Krishna I (Rashtrakuta)", "कृष्ण प्रथम (राष्ट्रकूट)"),
    ("Khajuraho temples", "खजुराहो मंदिर", "Chandela rulers", "चंदेल शासक"),
    ("Qutub Minar (started)", "क़ुतुब मीनार (आरंभ)", "Qutbuddin Aibak", "क़ुतुबुद्दीन ऐबक"),
    ("Red Fort, Delhi", "लाल क़िला, दिल्ली", "Shah Jahan", "शाहजहाँ"), ("Buland Darwaza", "बुलंद दरवाज़ा", "Akbar", "अकबर"),
    ("Gol Gumbaz, Bijapur", "गोल गुंबज़, बीजापुर", "Muhammad Adil Shah", "मुहम्मद आदिल शाह"), ("Charminar, Hyderabad", "चारमीनार, हैदराबाद", "Muhammad Quli Qutb Shah", "मुहम्मद क़ुली क़ुतुब शाह"),
    ("Hawa Mahal, Jaipur", "हवा महल, जयपुर", "Sawai Pratap Singh", "सवाई प्रताप सिंह"), ("Jantar Mantar observatories", "जंतर मंतर वेधशालाएँ", "Sawai Jai Singh II", "सवाई जय सिंह द्वितीय"),
    ("Great Stupa, Sanchi (original)", "महान स्तूप, साँची (मूल)", "Ashoka", "अशोक"), ("Itmad-ud-Daulah's tomb", "एतमादुद्दौला का मक़बरा", "Nur Jahan", "नूरजहाँ"),
    ("Agra Fort (rebuilt)", "आगरा क़िला (पुनर्निर्माण)", "Akbar", "अकबर"), ("Humayun's Tomb", "हुमायूँ का मक़बरा", "Bega Begum (Humayun's widow)", "बेगा बेगम (हुमायूँ की विधवा)"),
    ("Shore Temple, Mahabalipuram", "तट मंदिर, महाबलीपुरम", "Narasimhavarman II (Pallava)", "नरसिंहवर्मन द्वितीय (पल्लव)"),
    ("Sun Temple, Modhera", "सूर्य मंदिर, मोढेरा", "Bhima I (Chaulukya/Solanki)", "भीम प्रथम (चालुक्य/सोलंकी)"),
    ("Vijaya Stambha, Chittorgarh", "विजय स्तंभ, चित्तौड़गढ़", "Rana Kumbha", "राणा कुंभा"),
]
MONUMENT_PLACE = [
    ("Ajanta caves", "अजंता गुफ़ाएँ", "Maharashtra", "महाराष्ट्र"), ("Ellora caves", "एलोरा गुफ़ाएँ", "Maharashtra", "महाराष्ट्र"),
    ("Konark Sun Temple", "कोणार्क सूर्य मंदिर", "Odisha", "ओडिशा"), ("Khajuraho temples", "खजुराहो मंदिर", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Hampi monuments", "हम्पी स्मारक", "Karnataka", "कर्नाटक"), ("Sanchi Stupa", "साँची स्तूप", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Mahabodhi Temple", "महाबोधि मंदिर", "Bihar", "बिहार"), ("Elephanta caves", "एलिफ़ेंटा गुफ़ाएँ", "Maharashtra", "महाराष्ट्र"),
    ("Rani ki Vav", "रानी की वाव", "Gujarat", "गुजरात"), ("Fatehpur Sikri", "फ़तेहपुर सीकरी", "Uttar Pradesh", "उत्तर प्रदेश"),
    ("Pattadakal temples", "पट्टदकल मंदिर", "Karnataka", "कर्नाटक"), ("Bhimbetka rock shelters", "भीमबेटका शैलाश्रय", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Victoria Memorial", "विक्टोरिया मेमोरियल", "West Bengal", "पश्चिम बंगाल"), ("Golden Temple (Harmandir Sahib)", "स्वर्ण मंदिर (हरमंदिर साहिब)", "Punjab", "पंजाब"),
    ("Meenakshi Temple", "मीनाक्षी मंदिर", "Tamil Nadu", "तमिलनाडु"), ("Dilwara temples", "दिलवाड़ा मंदिर", "Rajasthan", "राजस्थान"),
    ("Gol Gumbaz", "गोल गुंबज़", "Karnataka", "कर्नाटक"), ("Kamakhya Temple", "कामाख्या मंदिर", "Assam", "असम"),
]
DYNASTY = [
    ("Maurya dynasty", "मौर्य वंश", "Chandragupta Maurya", "चंद्रगुप्त मौर्य"), ("Slave (Mamluk) dynasty", "ग़ुलाम (मामलुक) वंश", "Qutbuddin Aibak", "क़ुतुबुद्दीन ऐबक"),
    ("Khalji dynasty", "ख़िलजी वंश", "Jalaluddin Khalji", "जलालुद्दीन ख़िलजी"), ("Tughlaq dynasty", "तुग़लक़ वंश", "Ghiyasuddin Tughlaq", "ग़ियासुद्दीन तुग़लक़"),
    ("Sayyid dynasty", "सैयद वंश", "Khizr Khan", "ख़िज़्र ख़ान"), ("Lodi dynasty", "लोदी वंश", "Bahlul Lodi", "बहलोल लोदी"),
    ("Mughal dynasty", "मुग़ल वंश", "Babur", "बाबर"), ("Vijayanagara empire", "विजयनगर साम्राज्य", "Harihara and Bukka", "हरिहर एवं बुक्का"),
    ("Bahmani kingdom", "बहमनी राज्य", "Alauddin Hasan Bahman Shah", "अलाउद्दीन हसन बहमन शाह"), ("Maratha kingdom", "मराठा राज्य", "Shivaji", "शिवाजी"),
    ("Sikh empire (Punjab)", "सिख साम्राज्य (पंजाब)", "Maharaja Ranjit Singh", "महाराजा रणजीत सिंह"), ("Pala dynasty", "पाल वंश", "Gopala", "गोपाल"),
    ("Rashtrakuta dynasty", "राष्ट्रकूट वंश", "Dantidurga", "दंतिदुर्ग"), ("Imperial Chola dynasty", "शाही चोल वंश", "Vijayalaya", "विजयालय"),
    ("Shunga dynasty", "शुंग वंश", "Pushyamitra Shunga", "पुष्यमित्र शुंग"), ("Satavahana dynasty", "सातवाहन वंश", "Simuka", "सिमुक"),
    ("Sur dynasty", "सूर वंश", "Sher Shah Suri", "शेरशाह सूरी"), ("Kushan empire (expansion)", "कुषाण साम्राज्य (विस्तार)", "Kujula Kadphises", "कुजुल कडफ़िसेस"),
]
SAINTS = [
    ("Moinuddin Chishti", "मोइनुद्दीन चिश्ती", "Ajmer (Sufi)", "अजमेर (सूफ़ी)"), ("Nizamuddin Auliya", "निज़ामुद्दीन औलिया", "Delhi (Sufi)", "दिल्ली (सूफ़ी)"),
    ("Salim Chishti", "सलीम चिश्ती", "Fatehpur Sikri (Sufi)", "फ़तेहपुर सीकरी (सूफ़ी)"), ("Chaitanya Mahaprabhu", "चैतन्य महाप्रभु", "Gaudiya Vaishnavism in Bengal", "बंगाल में गौड़ीय वैष्णववाद"),
    ("Basavanna", "बसवन्ना", "Lingayat (Virashaiva) movement", "लिंगायत (वीरशैव) आंदोलन"), ("Adi Shankaracharya", "आदि शंकराचार्य", "Advaita (non-dualism)", "अद्वैत (अद्वैतवाद)"),
    ("Ramanujacharya", "रामानुजाचार्य", "Vishishtadvaita (qualified non-dualism)", "विशिष्टाद्वैत"), ("Madhvacharya", "मध्वाचार्य", "Dvaita (dualism)", "द्वैत (द्वैतवाद)"),
    ("Guru Nanak", "गुरु नानक", "Founder of Sikhism", "सिख धर्म के संस्थापक"), ("Ramananda", "रामानंद", "Guru of Kabir; Rama bhakti in the north", "कबीर के गुरु; उत्तर में राम भक्ति"),
    ("Tukaram", "तुकाराम", "Varkari saint of Maharashtra (abhangas)", "महाराष्ट्र के वारकरी संत (अभंग)"), ("Mirabai", "मीराबाई", "Devotee of Krishna from Mewar", "मेवाड़ की कृष्ण भक्त"),
    ("Surdas", "सूरदास", "Sursagar – devotion to Krishna", "सूरसागर – कृष्ण भक्ति"), ("Namdev", "नामदेव", "Varkari saint; verses in the Guru Granth Sahib", "वारकरी संत; पद गुरु ग्रंथ साहिब में"),
]
SOCIETIES = [
    ("Brahmo Samaj (1828)", "ब्रह्म समाज (1828)", "Raja Ram Mohan Roy", "राजा राममोहन राय"), ("Arya Samaj (1875)", "आर्य समाज (1875)", "Swami Dayanand Saraswati", "स्वामी दयानंद सरस्वती"),
    ("Ramakrishna Mission (1897)", "रामकृष्ण मिशन (1897)", "Swami Vivekananda", "स्वामी विवेकानंद"), ("Prarthana Samaj (1867)", "प्रार्थना समाज (1867)", "Atmaram Pandurang", "आत्माराम पांडुरंग"),
    ("Satyashodhak Samaj (1873)", "सत्यशोधक समाज (1873)", "Jyotiba Phule", "ज्योतिबा फुले"), ("Servants of India Society (1905)", "सर्वेंट्स ऑफ़ इंडिया सोसाइटी (1905)", "Gopal Krishna Gokhale", "गोपाल कृष्ण गोखले"),
    ("Ghadar Party (1913)", "ग़दर पार्टी (1913)", "Lala Har Dayal", "लाला हरदयाल"), ("Swaraj Party (1923)", "स्वराज पार्टी (1923)", "C.R. Das and Motilal Nehru", "सी.आर. दास एवं मोतीलाल नेहरू"),
    ("Forward Bloc (1939)", "फ़ॉरवर्ड ब्लॉक (1939)", "Subhas Chandra Bose", "सुभाष चंद्र बोस"), ("Aligarh Movement", "अलीगढ़ आंदोलन", "Sir Syed Ahmad Khan", "सर सैयद अहमद ख़ान"),
    ("Self-Respect Movement", "आत्म-सम्मान आंदोलन", "E.V. Ramasamy (Periyar)", "ई.वी. रामासामी (पेरियार)"), ("Widow Remarriage Act campaign (1856)", "विधवा पुनर्विवाह अधिनियम अभियान (1856)", "Ishwar Chandra Vidyasagar", "ईश्वरचंद्र विद्यासागर"),
    ("Hindustan Socialist Republican Association (1928)", "हिंदुस्तान सोशलिस्ट रिपब्लिकन एसोसिएशन (1928)", "Chandrashekhar Azad and Bhagat Singh", "चंद्रशेखर आज़ाद एवं भगत सिंह"),
    ("All India Home Rule League (1916)", "अखिल भारतीय होम रूल लीग (1916)", "Annie Besant", "एनी बेसेंट"),
]

# ------------------------------------------------------------------ polity --
PARTS = [
    ("Part III", "भाग III", "Fundamental Rights", "मौलिक अधिकार"), ("Part IV", "भाग IV", "Directive Principles of State Policy", "राज्य के नीति निदेशक तत्व"),
    ("Part IVA", "भाग IVA", "Fundamental Duties", "मौलिक कर्तव्य"), ("Part V", "भाग V", "The Union", "संघ"), ("Part VI", "भाग VI", "The States", "राज्य"),
    ("Part IX", "भाग IX", "Panchayats", "पंचायतें"), ("Part IXA", "भाग IXA", "Municipalities", "नगरपालिकाएँ"), ("Part XI", "भाग XI", "Relations between the Union and the States", "संघ एवं राज्यों के संबंध"),
    ("Part XII", "भाग XII", "Finance, property and contracts", "वित्त, संपत्ति एवं संविदाएँ"), ("Part XIV", "भाग XIV", "Services under the Union and the States", "संघ एवं राज्यों के अधीन सेवाएँ"),
    ("Part XV", "भाग XV", "Elections", "निर्वाचन"), ("Part XVII", "भाग XVII", "Official language", "राजभाषा"), ("Part XVIII", "भाग XVIII", "Emergency provisions", "आपात उपबंध"),
    ("Part XX", "भाग XX", "Amendment of the Constitution", "संविधान का संशोधन"),
]
ARTICLES2 = [
    ("Article 1", "अनुच्छेद 1", "India, that is Bharat, shall be a Union of States", "भारत, अर्थात इंडिया, राज्यों का संघ होगा"),
    ("Article 3", "अनुच्छेद 3", "Formation of new states and change of boundaries", "नए राज्यों का निर्माण एवं सीमाओं में परिवर्तन"),
    ("Article 12", "अनुच्छेद 12", "Definition of 'the State'", "'राज्य' की परिभाषा"), ("Article 15", "अनुच्छेद 15", "No discrimination on grounds of religion, race, caste, sex or place of birth", "धर्म, मूलवंश, जाति, लिंग या जन्मस्थान के आधार पर भेदभाव का निषेध"),
    ("Article 16", "अनुच्छेद 16", "Equality of opportunity in public employment", "लोक नियोजन में अवसर की समानता"), ("Article 20", "अनुच्छेद 20", "Protection in respect of conviction for offences", "अपराधों के लिए दोषसिद्धि के संबंध में संरक्षण"),
    ("Article 22", "अनुच्छेद 22", "Protection against arrest and detention", "गिरफ़्तारी एवं निरोध से संरक्षण"), ("Article 23", "अनुच्छेद 23", "Prohibition of traffic in human beings and forced labour", "मानव तस्करी एवं बेगार का निषेध"),
    ("Article 25", "अनुच्छेद 25", "Freedom of religion", "धर्म की स्वतंत्रता"), ("Article 29", "अनुच्छेद 29", "Protection of interests of minorities (language, culture)", "अल्पसंख्यकों के हितों का संरक्षण (भाषा, संस्कृति)"),
    ("Article 39A", "अनुच्छेद 39A", "Equal justice and free legal aid", "समान न्याय एवं निःशुल्क विधिक सहायता"), ("Article 45", "अनुच्छेद 45", "Early childhood care and education below six years", "छह वर्ष से कम आयु के बच्चों की देखभाल एवं शिक्षा"),
    ("Article 47", "अनुच्छेद 47", "Raising nutrition and public health; prohibition of intoxicants", "पोषण एवं जन स्वास्थ्य सुधार; मादक पदार्थों का निषेध"),
    ("Article 48", "अनुच्छेद 48", "Organisation of agriculture and animal husbandry", "कृषि एवं पशुपालन का संगठन"), ("Article 49", "अनुच्छेद 49", "Protection of monuments of national importance", "राष्ट्रीय महत्त्व के स्मारकों का संरक्षण"),
    ("Article 51", "अनुच्छेद 51", "Promotion of international peace and security", "अंतरराष्ट्रीय शांति एवं सुरक्षा की अभिवृद्धि"), ("Article 53", "अनुच्छेद 53", "Executive power of the Union vested in the President", "संघ की कार्यपालिका शक्ति राष्ट्रपति में निहित"),
    ("Article 54", "अनुच्छेद 54", "Election of the President", "राष्ट्रपति का निर्वाचन"), ("Article 61", "अनुच्छेद 61", "Impeachment of the President", "राष्ट्रपति पर महाभियोग"),
    ("Article 63", "अनुच्छेद 63", "The Vice-President of India", "भारत का उपराष्ट्रपति"), ("Article 75", "अनुच्छेद 75", "Appointment of the Prime Minister and ministers", "प्रधानमंत्री एवं मंत्रियों की नियुक्ति"),
    ("Article 80", "अनुच्छेद 80", "Composition of the Rajya Sabha", "राज्य सभा की संरचना"), ("Article 81", "अनुच्छेद 81", "Composition of the Lok Sabha", "लोक सभा की संरचना"),
    ("Article 143", "अनुच्छेद 143", "President's power to consult the Supreme Court", "राष्ट्रपति की सर्वोच्च न्यायालय से परामर्श की शक्ति"), ("Article 153", "अनुच्छेद 153", "Governors of states", "राज्यों के राज्यपाल"),
    ("Article 164", "अनुच्छेद 164", "Appointment of the Chief Minister and ministers", "मुख्यमंत्री एवं मंत्रियों की नियुक्ति"), ("Article 169", "अनुच्छेद 169", "Creation or abolition of Legislative Councils", "विधान परिषदों का सृजन या उत्सादन"),
    ("Article 213", "अनुच्छेद 213", "Governor's power to issue ordinances", "राज्यपाल की अध्यादेश जारी करने की शक्ति"), ("Article 226", "अनुच्छेद 226", "Power of High Courts to issue writs", "उच्च न्यायालयों की रिट जारी करने की शक्ति"),
    ("Article 300A", "अनुच्छेद 300A", "Right to property (a legal right)", "संपत्ति का अधिकार (विधिक अधिकार)"), ("Article 312", "अनुच्छेद 312", "All India Services", "अखिल भारतीय सेवाएँ"),
    ("Article 326", "अनुच्छेद 326", "Elections on the basis of adult suffrage", "वयस्क मताधिकार के आधार पर निर्वाचन"), ("Article 343", "अनुच्छेद 343", "Hindi in Devanagari as the official language of the Union", "देवनागरी में हिंदी संघ की राजभाषा"),
    ("Article 350A", "अनुच्छेद 350A", "Primary education in the mother tongue", "मातृभाषा में प्राथमिक शिक्षा"),
]
AMEND2 = [
    ("1st Amendment (1951)", "पहला संशोधन (1951)", "Added the Ninth Schedule", "नौवीं अनुसूची जोड़ी"),
    ("7th Amendment (1956)", "सातवाँ संशोधन (1956)", "Reorganisation of states on linguistic lines", "भाषाई आधार पर राज्यों का पुनर्गठन"),
    ("36th Amendment (1975)", "36वाँ संशोधन (1975)", "Sikkim became a full state", "सिक्किम पूर्ण राज्य बना"),
    ("42nd Amendment (1976)", "42वाँ संशोधन (1976)", "Added 'socialist', 'secular' and 'integrity' to the Preamble", "उद्देशिका में 'समाजवादी', 'पंथनिरपेक्ष' एवं 'अखंडता' जोड़े"),
    ("44th Amendment (1978)", "44वाँ संशोधन (1978)", "Right to property removed from Fundamental Rights", "संपत्ति का अधिकार मौलिक अधिकारों से हटाया"),
    ("52nd Amendment (1985)", "52वाँ संशोधन (1985)", "Anti-defection law (Tenth Schedule)", "दल-बदल विरोधी क़ानून (दसवीं अनुसूची)"),
    ("61st Amendment (1988)", "61वाँ संशोधन (1988)", "Voting age lowered from 21 to 18", "मतदान आयु 21 से घटाकर 18"),
    ("69th Amendment (1991)", "69वाँ संशोधन (1991)", "Special status for Delhi as the National Capital Territory", "राष्ट्रीय राजधानी क्षेत्र के रूप में दिल्ली को विशेष दर्जा"),
    ("71st Amendment (1992)", "71वाँ संशोधन (1992)", "Konkani, Manipuri and Nepali added to the Eighth Schedule", "कोंकणी, मणिपुरी एवं नेपाली आठवीं अनुसूची में जोड़ी गईं"),
    ("91st Amendment (2003)", "91वाँ संशोधन (2003)", "Size of the Council of Ministers limited to 15% of the House", "मंत्रिपरिषद का आकार सदन के 15% तक सीमित"),
    ("92nd Amendment (2003)", "92वाँ संशोधन (2003)", "Bodo, Dogri, Maithili and Santhali added to the Eighth Schedule", "बोडो, डोगरी, मैथिली एवं संथाली आठवीं अनुसूची में जोड़ी गईं"),
    ("97th Amendment (2011)", "97वाँ संशोधन (2011)", "Constitutional status for cooperative societies", "सहकारी समितियों को संवैधानिक दर्जा"),
    ("101st Amendment (2016)", "101वाँ संशोधन (2016)", "Goods and Services Tax (GST)", "वस्तु एवं सेवा कर (जीएसटी)"),
    ("103rd Amendment (2019)", "103वाँ संशोधन (2019)", "10% reservation for economically weaker sections", "आर्थिक रूप से कमज़ोर वर्गों को 10% आरक्षण"),
    ("106th Amendment (2023)", "106वाँ संशोधन (2023)", "One-third of seats reserved for women in Lok Sabha and state assemblies", "लोक सभा एवं विधानसभाओं में महिलाओं हेतु एक-तिहाई सीटें आरक्षित"),
]
COMMITTEES = [
    ("Balwant Rai Mehta Committee (1957)", "बलवंत राय मेहता समिति (1957)", "Three-tier Panchayati Raj", "त्रिस्तरीय पंचायती राज"),
    ("Ashok Mehta Committee (1977)", "अशोक मेहता समिति (1977)", "Two-tier Panchayati Raj", "द्विस्तरीय पंचायती राज"),
    ("Sarkaria Commission (1983)", "सरकारिया आयोग (1983)", "Centre–State relations", "केंद्र–राज्य संबंध"),
    ("Swaran Singh Committee (1976)", "स्वर्ण सिंह समिति (1976)", "Fundamental Duties", "मौलिक कर्तव्य"),
    ("Kothari Commission (1964–66)", "कोठारी आयोग (1964–66)", "Education", "शिक्षा"),
    ("Mandal Commission (1979)", "मंडल आयोग (1979)", "Reservation for backward classes", "पिछड़े वर्गों के लिए आरक्षण"),
    ("L.M. Singhvi Committee (1986)", "एल.एम. सिंघवी समिति (1986)", "Constitutional status for local self-government", "स्थानीय स्वशासन को संवैधानिक दर्जा"),
    ("Dinesh Goswami Committee (1990)", "दिनेश गोस्वामी समिति (1990)", "Electoral reforms", "चुनाव सुधार"),
    ("Punchhi Commission (2007)", "पुंछी आयोग (2007)", "Centre–State relations (second commission)", "केंद्र–राज्य संबंध (द्वितीय आयोग)"),
    ("Narasimham Committee (1991)", "नरसिम्हम समिति (1991)", "Banking sector reforms", "बैंकिंग क्षेत्र सुधार"),
]
POL_MCQ = [
    ("What is the minimum age to become President of India?", "भारत का राष्ट्रपति बनने की न्यूनतम आयु क्या है?", ("35 years", "35 वर्ष"),
     [("25 years", "25 वर्ष"), ("30 years", "30 वर्ष"), ("40 years", "40 वर्ष")], "Article 58: 35 years.", "अनुच्छेद 58: 35 वर्ष।"),
    ("What is the term of a Rajya Sabha member?", "राज्य सभा सदस्य का कार्यकाल कितना होता है?", ("6 years", "6 वर्ष"),
     [("5 years", "5 वर्ष"), ("4 years", "4 वर्ष"), ("Life", "आजीवन")], "Six years; one-third retire every two years.", "छह वर्ष; हर दो वर्ष में एक-तिहाई सेवानिवृत्त।"),
    ("At what age do Supreme Court judges retire?", "सर्वोच्च न्यायालय के न्यायाधीश किस आयु में सेवानिवृत्त होते हैं?", ("65 years", "65 वर्ष"),
     [("62 years", "62 वर्ष"), ("60 years", "60 वर्ष"), ("70 years", "70 वर्ष")], "65 (High Court judges: 62).", "65 (उच्च न्यायालय न्यायाधीश: 62)।"),
    ("At what age do High Court judges retire?", "उच्च न्यायालय के न्यायाधीश किस आयु में सेवानिवृत्त होते हैं?", ("62 years", "62 वर्ष"),
     [("65 years", "65 वर्ष"), ("60 years", "60 वर्ष"), ("58 years", "58 वर्ष")], "62 years.", "62 वर्ष।"),
    ("To whom does the President of India address his resignation?", "भारत के राष्ट्रपति अपना त्यागपत्र किसे सौंपते हैं?", ("Vice-President", "उपराष्ट्रपति"),
     [("Prime Minister", "प्रधानमंत्री"), ("Chief Justice of India", "भारत के मुख्य न्यायाधीश"), ("Speaker of the Lok Sabha", "लोक सभा अध्यक्ष")], "Article 56.", "अनुच्छेद 56।"),
    ("Who presides over a joint sitting of Parliament?", "संसद की संयुक्त बैठक की अध्यक्षता कौन करता है?", ("Speaker of the Lok Sabha", "लोक सभा अध्यक्ष"),
     [("President", "राष्ट्रपति"), ("Vice-President", "उपराष्ट्रपति"), ("Prime Minister", "प्रधानमंत्री")], "Article 118(4): the Speaker presides.", "अनुच्छेद 118(4): अध्यक्ष (स्पीकर) अध्यक्षता करते हैं।"),
    ("A Money Bill can be introduced only in:", "धन विधेयक केवल कहाँ प्रस्तुत किया जा सकता है?", ("Lok Sabha", "लोक सभा"),
     [("Rajya Sabha", "राज्य सभा"), ("Either House", "किसी भी सदन में"), ("Joint sitting", "संयुक्त बैठक")], "Article 109: only in the Lok Sabha.", "अनुच्छेद 109: केवल लोक सभा में।"),
    ("For how many days can the Rajya Sabha hold a Money Bill?", "राज्य सभा धन विधेयक को अधिकतम कितने दिन रोक सकती है?", ("14 days", "14 दिन"),
     [("30 days", "30 दिन"), ("6 months", "6 महीने"), ("7 days", "7 दिन")], "14 days.", "14 दिन।"),
    ("Who elects the Vice-President of India?", "भारत के उपराष्ट्रपति का निर्वाचन कौन करता है?", ("Members of both Houses of Parliament", "संसद के दोनों सदनों के सदस्य"),
     [("Members of Parliament and state assemblies", "संसद एवं राज्य विधानसभाओं के सदस्य"), ("Lok Sabha only", "केवल लोक सभा"), ("The people directly", "जनता प्रत्यक्ष रूप से")],
     "Article 66: an electoral college of both Houses.", "अनुच्छेद 66: दोनों सदनों का निर्वाचक मंडल।"),
    ("The quorum of either House of Parliament is:", "संसद के किसी भी सदन की गणपूर्ति (कोरम) है:", ("One-tenth of the total members", "कुल सदस्यों का दसवाँ भाग"),
     [("One-third", "एक-तिहाई"), ("One-half", "आधा"), ("One-fourth", "एक-चौथाई")], "Article 100: one-tenth.", "अनुच्छेद 100: दसवाँ भाग।"),
    ("Who administers the oath to the President of India?", "भारत के राष्ट्रपति को शपथ कौन दिलाता है?", ("Chief Justice of India", "भारत के मुख्य न्यायाधीश"),
     [("Vice-President", "उपराष्ट्रपति"), ("Speaker", "लोक सभा अध्यक्ष"), ("Prime Minister", "प्रधानमंत्री")], "Article 60.", "अनुच्छेद 60।"),
    ("What is the maximum strength of the Lok Sabha laid down in the Constitution?", "संविधान में लोक सभा की अधिकतम सदस्य संख्या कितनी निर्धारित है?", ("552", "552"),
     [("545", "545"), ("543", "543"), ("550", "550")], "Article 81: up to 552 (543 elected at present).", "अनुच्छेद 81: अधिकतम 552 (वर्तमान में 543 निर्वाचित)।"),
]

# ------------------------------------------------------------- environment --
TIGER = [
    ("Rajaji Tiger Reserve", "राजाजी बाघ अभयारण्य", "Uttarakhand", "उत्तराखंड"), ("Kanha Tiger Reserve", "कान्हा बाघ अभयारण्य", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Panna Tiger Reserve", "पन्ना बाघ अभयारण्य", "Madhya Pradesh", "मध्य प्रदेश"), ("Ranthambore Tiger Reserve", "रणथंभौर बाघ अभयारण्य", "Rajasthan", "राजस्थान"),
    ("Mukundra Hills Tiger Reserve", "मुकुंदरा हिल्स बाघ अभयारण्य", "Rajasthan", "राजस्थान"), ("Tadoba-Andhari Tiger Reserve", "ताडोबा-अंधारी बाघ अभयारण्य", "Maharashtra", "महाराष्ट्र"),
    ("Melghat Tiger Reserve", "मेलघाट बाघ अभयारण्य", "Maharashtra", "महाराष्ट्र"), ("Periyar Tiger Reserve", "पेरियार बाघ अभयारण्य", "Kerala", "केरल"),
    ("Nagarjunsagar-Srisailam Tiger Reserve", "नागार्जुनसागर-श्रीशैलम बाघ अभयारण्य", "Andhra Pradesh", "आंध्र प्रदेश"), ("Buxa Tiger Reserve", "बक्सा बाघ अभयारण्य", "West Bengal", "पश्चिम बंगाल"),
    ("Nameri Tiger Reserve", "नामेरी बाघ अभयारण्य", "Assam", "असम"), ("Dampa Tiger Reserve", "डम्पा बाघ अभयारण्य", "Mizoram", "मिज़ोरम"),
    ("Palamau Tiger Reserve", "पलामू बाघ अभयारण्य", "Jharkhand", "झारखंड"), ("Satkosia Tiger Reserve", "सतकोसिया बाघ अभयारण्य", "Odisha", "ओडिशा"),
    ("Amrabad Tiger Reserve", "अमराबाद बाघ अभयारण्य", "Telangana", "तेलंगाना"), ("Kali Tiger Reserve", "काली बाघ अभयारण्य", "Karnataka", "कर्नाटक"),
    ("Anamalai Tiger Reserve", "अनामलाई बाघ अभयारण्य", "Tamil Nadu", "तमिलनाडु"), ("Achanakmar Tiger Reserve", "अचानकमार बाघ अभयारण्य", "Chhattisgarh", "छत्तीसगढ़"),
    ("Pilibhit Tiger Reserve", "पीलीभीत बाघ अभयारण्य", "Uttar Pradesh", "उत्तर प्रदेश"), ("Valmiki Tiger Reserve", "वाल्मीकि बाघ अभयारण्य", "Bihar", "बिहार"),
]
SPECIES = [
    ("Asiatic lion", "एशियाई शेर", "Gir forest, Gujarat", "गिर वन, गुजरात"), ("One-horned rhinoceros", "एक सींग वाला गैंडा", "Kaziranga, Assam", "काज़ीरंगा, असम"),
    ("Hangul (Kashmir stag)", "हंगुल (कश्मीरी बारहसिंगा)", "Dachigam, Jammu and Kashmir", "दाचीगाम, जम्मू और कश्मीर"),
    ("Sangai (brow-antlered deer)", "संगाई (भौंह-सींग हिरण)", "Keibul Lamjao, Manipur", "केबुल लामजाओ, मणिपुर"),
    ("Nilgiri tahr", "नीलगिरि तहर", "Eravikulam, Kerala", "एराविकुलम, केरल"), ("Olive Ridley turtle (mass nesting)", "ओलिव रिडले कछुआ (सामूहिक घोंसला)", "Gahirmatha, Odisha", "गहिरमाथा, ओडिशा"),
    ("Indian wild ass", "भारतीय जंगली गधा", "Little Rann of Kutch, Gujarat", "लिटिल रण ऑफ़ कच्छ, गुजरात"), ("Great Indian Bustard", "सोन चिरैया (ग्रेट इंडियन बस्टर्ड)", "Desert National Park, Rajasthan", "मरु राष्ट्रीय उद्यान, राजस्थान"),
    ("Lion-tailed macaque", "शेर-पूँछ मकाक", "Silent Valley, Kerala (Western Ghats)", "साइलेंट वैली, केरल (पश्चिमी घाट)"), ("Gharial", "घड़ियाल", "National Chambal Sanctuary", "राष्ट्रीय चंबल अभयारण्य"),
    ("Snow leopard", "हिम तेंदुआ", "Hemis, Ladakh", "हेमिस, लद्दाख"), ("Red panda", "लाल पांडा", "Sikkim (state animal)", "सिक्किम (राज्य पशु)"),
]
ENV_TERMS2 = [
    ("Carbon footprint", "कार्बन फ़ुटप्रिंट", "Total greenhouse gases caused by a person or activity", "किसी व्यक्ति या गतिविधि से उत्पन्न कुल ग्रीनहाउस गैसें"),
    ("Carbon credit", "कार्बन क्रेडिट", "Tradable permit for one tonne of CO₂ reduced", "एक टन CO₂ कमी का व्यापार योग्य प्रमाणपत्र"),
    ("Biomagnification", "जैव आवर्धन", "Increase of a toxin's concentration up the food chain", "खाद्य शृंखला में ऊपर जाते हुए विष की सांद्रता बढ़ना"),
    ("Bioremediation", "जैव उपचार", "Using microbes to clean pollution", "प्रदूषण साफ़ करने हेतु सूक्ष्मजीवों का उपयोग"),
    ("Keystone species", "कीस्टोन प्रजाति", "Species whose removal greatly changes the ecosystem", "जिसे हटाने से पारितंत्र बहुत बदल जाए"),
    ("Endemic species", "स्थानिक प्रजाति", "Species found naturally only in one region", "केवल एक क्षेत्र में प्राकृतिक रूप से पाई जाने वाली प्रजाति"),
    ("Flagship species", "फ़्लैगशिप प्रजाति", "Popular species chosen to raise support for conservation", "संरक्षण हेतु समर्थन जुटाने के लिए चुनी गई लोकप्रिय प्रजाति"),
    ("Ecotone", "इकोटोन", "Transition zone between two ecosystems", "दो पारितंत्रों के बीच का संक्रमण क्षेत्र"),
    ("Ecological niche", "पारिस्थितिक निकेत", "The role and position of a species in its habitat", "आवास में किसी प्रजाति की भूमिका एवं स्थान"),
    ("Ecological succession", "पारिस्थितिक अनुक्रमण", "Gradual change of communities in an area over time", "समय के साथ किसी क्षेत्र में समुदायों का क्रमिक परिवर्तन"),
    ("Biodiversity hotspot", "जैव विविधता हॉटस्पॉट", "Region very rich in endemic species and under threat", "स्थानिक प्रजातियों में अत्यंत समृद्ध एवं संकटग्रस्त क्षेत्र"),
    ("Ex-situ conservation", "बाह्य-स्थाने संरक्षण", "Protecting species outside their habitat – zoos, seed banks", "आवास के बाहर संरक्षण – चिड़ियाघर, बीज बैंक"),
    ("In-situ conservation", "स्व-स्थाने संरक्षण", "Protecting species in their natural habitat – national parks", "प्राकृतिक आवास में संरक्षण – राष्ट्रीय उद्यान"),
    ("Sacred grove", "पवित्र उपवन", "Forest patch protected by local communities for religious reasons", "धार्मिक कारणों से स्थानीय समुदायों द्वारा संरक्षित वन खंड"),
    ("Desertification", "मरुस्थलीकरण", "Fertile land turning into desert", "उपजाऊ भूमि का मरुस्थल में बदलना"),
    ("PM2.5", "पीएम 2.5", "Fine particles of 2.5 micrometres or less", "2.5 माइक्रोमीटर या उससे छोटे सूक्ष्म कण"),
    ("Fly ash", "फ़्लाई ऐश", "Fine ash from burning coal in power plants", "बिजलीघरों में कोयला जलने से बनी महीन राख"),
    ("Leachate", "निक्षालित द्रव", "Polluted liquid draining from a landfill", "लैंडफ़िल से रिसने वाला प्रदूषित द्रव"),
    ("Vermicomposting", "वर्मीकंपोस्टिंग", "Making compost with earthworms", "केंचुओं की सहायता से खाद बनाना"),
    ("E-waste", "ई-कचरा", "Discarded electronic and electrical goods", "फेंके गए इलेक्ट्रॉनिक एवं विद्युत उपकरण"),
    ("Greenhouse effect", "ग्रीनहाउस प्रभाव", "Trapping of Earth's heat by certain gases", "कुछ गैसों द्वारा पृथ्वी की ऊष्मा को रोकना"),
    ("Afforestation", "वनरोपण", "Planting trees where there was no forest", "जहाँ वन नहीं था वहाँ पेड़ लगाना"),
    ("Trophic level", "पोषी स्तर", "Position of an organism in a food chain", "खाद्य शृंखला में किसी जीव का स्थान"),
    ("Carrying capacity", "धारण क्षमता", "Largest population an environment can support", "पर्यावरण द्वारा सँभाली जा सकने वाली अधिकतम जनसंख्या"),
]
CONVENTIONS = [
    ("Stockholm Conference (UNEP set up)", "स्टॉकहोम सम्मेलन (यूएनईपी की स्थापना)", "1972", "1972"), ("Rio Earth Summit", "रियो पृथ्वी सम्मेलन", "1992", "1992"),
    ("Kyoto Protocol (adopted)", "क्योटो प्रोटोकॉल (स्वीकृत)", "1997", "1997"), ("Paris Agreement (adopted)", "पेरिस समझौता (स्वीकृत)", "2015", "2015"),
    ("Montreal Protocol", "मॉन्ट्रियल प्रोटोकॉल", "1987", "1987"), ("Kigali Amendment (HFCs)", "किगाली संशोधन (एचएफ़सी)", "2016", "2016"),
    ("Ramsar Convention", "रामसर अभिसमय", "1971", "1971"), ("CITES", "साइट्स (CITES)", "1973", "1973"), ("Basel Convention", "बेसल अभिसमय", "1989", "1989"),
    ("Stockholm Convention (POPs)", "स्टॉकहोम अभिसमय (पीओपी)", "2001", "2001"), ("Nagoya Protocol", "नागोया प्रोटोकॉल", "2010", "2010"),
    ("Cartagena Protocol", "कार्टाजेना प्रोटोकॉल", "2000", "2000"), ("Minamata Convention", "मिनामाता अभिसमय", "2013", "2013"),
    ("Bonn Convention (CMS)", "बॉन अभिसमय (सीएमएस)", "1979", "1979"), ("Vienna Convention (ozone)", "वियना अभिसमय (ओज़ोन)", "1985", "1985"),
]
CONV_TOPIC = [
    ("Ramsar Convention", "रामसर अभिसमय", "Wetlands", "आर्द्रभूमि"), ("CITES", "साइट्स (CITES)", "Trade in endangered wild species", "संकटग्रस्त वन्य प्रजातियों का व्यापार"),
    ("Basel Convention", "बेसल अभिसमय", "Movement of hazardous waste", "ख़तरनाक अपशिष्ट का आवागमन"), ("Stockholm Convention", "स्टॉकहोम अभिसमय", "Persistent organic pollutants", "स्थायी कार्बनिक प्रदूषक"),
    ("Rotterdam Convention", "रॉटरडैम अभिसमय", "Prior informed consent for hazardous chemicals", "ख़तरनाक रसायनों हेतु पूर्व सूचित सहमति"),
    ("Nagoya Protocol", "नागोया प्रोटोकॉल", "Access to genetic resources and benefit sharing", "आनुवंशिक संसाधनों तक पहुँच एवं लाभ साझेदारी"),
    ("Cartagena Protocol", "कार्टाजेना प्रोटोकॉल", "Biosafety of living modified organisms", "जीवित संशोधित जीवों की जैव सुरक्षा"),
    ("Minamata Convention", "मिनामाता अभिसमय", "Mercury", "पारा"), ("Bonn Convention (CMS)", "बॉन अभिसमय (सीएमएस)", "Migratory species", "प्रवासी प्रजातियाँ"),
    ("Montreal Protocol", "मॉन्ट्रियल प्रोटोकॉल", "Ozone-depleting substances", "ओज़ोन क्षयकारी पदार्थ"), ("Kyoto Protocol", "क्योटो प्रोटोकॉल", "Binding greenhouse gas cuts for developed countries", "विकसित देशों हेतु ग्रीनहाउस गैस कटौती की बाध्यता"),
    ("UNCCD", "यूएनसीसीडी", "Desertification", "मरुस्थलीकरण"),
]


def history(bank, rng):
    both(bank, rng, "h_ancient", CLASSICAL, "The classical dance {a} belongs to:", "शास्त्रीय नृत्य {ah} किस राज्य का है?", "Which classical dance belongs to {b}?", "{bh} का शास्त्रीय नृत्य कौन-सा है?")
    both(bank, rng, "h_ancient", FOLK, "The folk dance {a} belongs to:", "लोक नृत्य {ah} किस राज्य का है?", "Which folk dance belongs to {b}?", "{bh} का लोक नृत्य कौन-सा है?")
    both(bank, rng, "h_people", MONUMENT_BUILDER, "Who built the {a}?", "{ah} किसने बनवाया?", "Which monument is linked with {b}?", "{bh} से कौन-सा स्मारक जुड़ा है?")
    both(bank, rng, "h_ancient", MONUMENT_PLACE, "The {a} is in which state?", "{ah} किस राज्य में है?", "Which of these is in {b}?", "इनमें से कौन-सा {bh} में है?")
    both(bank, rng, "h_people", DYNASTY, "Who founded the {a}?", "{ah} की स्थापना किसने की?", "{b} founded:", "{bh} ने किसकी स्थापना की?")
    both(bank, rng, "h_people", SAINTS, "{a} is associated with:", "{ah} किससे संबंधित हैं?", "Who is associated with: {b}?", "कौन संबंधित है: {bh}?")
    both(bank, rng, "h_people", SOCIETIES, "Who founded / led the {a}?", "{ah} की स्थापना / नेतृत्व किसने किया?", "{b} founded / led:", "{bh} ने किसकी स्थापना / नेतृत्व किया?")
    bank.area = None


def polity(bank, rng):
    both(bank, rng, "p_articles", PARTS, "{a} of the Constitution deals with:", "संविधान का {ah} किससे संबंधित है?", "Which Part of the Constitution deals with {b}?", "संविधान का कौन-सा भाग {bh} से संबंधित है?")
    both(bank, rng, "p_articles", ARTICLES2, "{a} of the Constitution provides for:", "संविधान का {ah} किसका प्रावधान करता है?", "Which Article provides for: {b}?", "किस अनुच्छेद में प्रावधान है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "p_amend", AMEND2, "The {a}:", "{ah}:", "Which amendment did this: {b}?", "किस संशोधन ने यह किया: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "p_bodies", COMMITTEES, "The {a} dealt with:", "{ah} किससे संबंधित थी?", "Which committee dealt with: {b}?", "कौन-सी समिति संबंधित थी: {bh}?")
    mcq(bank, rng, "p_facts", POL_MCQ)
    bank.area = None


def environment(bank, rng):
    both(bank, rng, "v_projects", TIGER, "The {a} is in:", "{ah} कहाँ है?", "Which tiger reserve is in {b}?", "{bh} में कौन-सा बाघ अभयारण्य है?")
    both(bank, rng, "v_projects", SPECIES, "The {a} is best protected at:", "{ah} का सबसे प्रमुख संरक्षित आवास:", "Which animal is protected at {b}?", "{bh} में कौन-सा जीव संरक्षित है?")
    both(bank, rng, "v_pollution", ENV_TERMS2, "'{a}' means:", "'{ah}' का अर्थ है:", "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "v_treaties", CONVENTIONS, "In which year: {a}?", "किस वर्ष: {ah}?", None, None)
    both(bank, rng, "v_treaties", CONV_TOPIC, "The {a} deals with:", "{ah} किससे संबंधित है?", "Which agreement deals with: {b}?", "कौन-सा समझौता संबंधित है: {bh}?")
    bank.area = None
