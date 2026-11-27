"""Environment and forestry from fact tables."""
from . import more_geo_eco_sci
from . import round3_hist_pol_env
from . import round4_topup
from .common import Bank, new_rng

LAWS = [("Wildlife (Protection) Act", "वन्यजीव (संरक्षण) अधिनियम", "1972"), ("Water (Prevention and Control of Pollution) Act", "जल (प्रदूषण निवारण एवं नियंत्रण) अधिनियम", "1974"),
        ("Forest (Conservation) Act", "वन (संरक्षण) अधिनियम", "1980"), ("Air (Prevention and Control of Pollution) Act", "वायु (प्रदूषण निवारण एवं नियंत्रण) अधिनियम", "1981"),
        ("Environment (Protection) Act", "पर्यावरण (संरक्षण) अधिनियम", "1986"), ("Biological Diversity Act", "जैविक विविधता अधिनियम", "2002"),
        ("Disaster Management Act", "आपदा प्रबंधन अधिनियम", "2005"), ("Forest Rights Act", "वन अधिकार अधिनियम", "2006"), ("National Green Tribunal Act", "राष्ट्रीय हरित अधिकरण अधिनियम", "2010")]

DAYS = [("World Wetlands Day", "विश्व आर्द्रभूमि दिवस", "2 February", "2 फ़रवरी"), ("International Day of Forests", "अंतरराष्ट्रीय वन दिवस", "21 March", "21 मार्च"),
        ("World Water Day", "विश्व जल दिवस", "22 March", "22 मार्च"), ("Earth Day", "पृथ्वी दिवस", "22 April", "22 अप्रैल"),
        ("World Environment Day", "विश्व पर्यावरण दिवस", "5 June", "5 जून"), ("World Ozone Day", "विश्व ओज़ोन दिवस", "16 September", "16 सितंबर"),
        ("International Biodiversity Day", "अंतरराष्ट्रीय जैव विविधता दिवस", "22 May", "22 मई"), ("World Wildlife Day", "विश्व वन्यजीव दिवस", "3 March", "3 मार्च")]

TREATIES = [("Ramsar Convention", "रामसर सम्मेलन", "Wetlands", "आर्द्रभूमि"), ("Montreal Protocol", "मॉन्ट्रियल प्रोटोकॉल", "Ozone-depleting substances", "ओज़ोन क्षयकारी पदार्थ"),
            ("Kyoto Protocol", "क्योटो प्रोटोकॉल", "Greenhouse gas emission cuts", "हरितगृह गैस उत्सर्जन कटौती"), ("Paris Agreement", "पेरिस समझौता", "Limit warming well below 2 °C", "तापवृद्धि 2 °C से काफ़ी नीचे"),
            ("CITES", "CITES", "Trade in endangered species", "संकटग्रस्त प्रजातियों का व्यापार"), ("Convention on Biological Diversity", "जैव विविधता सम्मेलन", "Conservation of biodiversity", "जैव विविधता संरक्षण")]

PROJECTS = [("Project Tiger", "प्रोजेक्ट टाइगर", "1973"), ("Project Crocodile", "प्रोजेक्ट क्रोकोडाइल", "1975"),
            ("Project Elephant", "प्रोजेक्ट एलीफ़ेंट", "1992"), ("Project Snow Leopard", "प्रोजेक्ट स्नो लेपर्ड", "2009")]

POLLUTANTS = [("Minamata disease", "मिनामाता रोग", "Mercury", "पारा"), ("Itai-itai disease", "इटाई-इटाई रोग", "Cadmium", "कैडमियम"),
              ("Fluorosis", "फ़्लोरोसिस", "Fluoride", "फ़्लोराइड"), ("Blue baby syndrome", "ब्लू बेबी सिंड्रोम", "Nitrates in water", "जल में नाइट्रेट"),
              ("Bhopal gas tragedy", "भोपाल गैस त्रासदी", "Methyl isocyanate", "मिथाइल आइसोसाइनेट"), ("Ozone depletion", "ओज़ोन क्षरण", "CFCs", "CFC")]

TERMS = [("Producer", "उत्पादक", "Green plants that make food", "भोजन बनाने वाले हरे पौधे"), ("Decomposer", "अपघटक", "Bacteria and fungi that break down dead matter", "मृत पदार्थ को तोड़ने वाले जीवाणु एवं कवक"),
         ("Endemic species", "स्थानिक प्रजाति", "Found only in one region", "केवल एक क्षेत्र में पाई जाने वाली"), ("Biomagnification", "जैव आवर्धन", "Toxins increasing up the food chain", "खाद्य श्रृंखला में ऊपर बढ़ते विषैले पदार्थ"),
         ("Eutrophication", "सुपोषण", "Algal bloom from excess nutrients", "अधिक पोषक तत्वों से शैवाल प्रस्फुटन"), ("In-situ conservation", "स्व-स्थाने संरक्षण", "Protection in the natural home", "प्राकृतिक आवास में संरक्षण"),
         ("Ex-situ conservation", "बाह्य-स्थाने संरक्षण", "Protection outside the natural home (zoos, seed banks)", "प्राकृतिक आवास के बाहर संरक्षण (चिड़ियाघर, बीज बैंक)"),
         ("Bugyal", "बुग्याल", "High-altitude meadow in Uttarakhand", "उत्तराखंड के ऊँचाई वाले घास के मैदान")]

UTTARAKHAND = [("Chipko movement", "चिपको आंदोलन", "Gaura Devi, Chandi Prasad Bhatt, Sunderlal Bahuguna", "गौरा देवी, चंडी प्रसाद भट्ट, सुंदरलाल बहुगुणा"),
      ("Maiti movement", "मैती आंदोलन", "Kalyan Singh Rawat", "कल्याण सिंह रावत"), ("Beej Bachao Andolan", "बीज बचाओ आंदोलन", "Jardhar village, Tehri", "जड़धार गाँव, टिहरी"),
      ("Paani Rakho Andolan", "पानी राखो आंदोलन", "Ufrainkhal, Pauri", "उफरैंखाल, पौड़ी")]

DISASTERS = [("Uttarkashi earthquake", "उत्तरकाशी भूकंप", "1991"), ("Chamoli earthquake", "चमोली भूकंप", "1999"), ("Kedarnath disaster", "केदारनाथ आपदा", "2013"),
             ("Chamoli (Rishiganga) flood", "चमोली (ऋषिगंगा) बाढ़", "2021"), ("Joshimath land subsidence", "जोशीमठ भू-धँसाव", "2023")]


def build():
    rng = new_rng("environment")
    bank = Bank("environment", "genv")
    year = lambda rows: [(a, ah, y, y) for a, ah, y in rows]  # noqa: E731
    bank.area = "v_laws"
    bank.pairs(rng, year(LAWS), "The {a} was passed in:", "{ah} किस वर्ष पारित हुआ?")
    bank.area = "v_laws"
    bank.reverse_pairs(rng, year(LAWS), "Which law was passed in {b}?", "{b} में कौन-सा कानून पारित हुआ?")
    bank.area = "v_days"
    bank.pairs(rng, DAYS, "{a} is observed on:", "{ah} कब मनाया जाता है?")
    bank.area = "v_treaties"
    bank.pairs(rng, TREATIES, "The {a} deals with:", "{ah} किससे संबंधित है?")
    bank.area = "v_treaties"
    bank.reverse_pairs(rng, TREATIES, "Which agreement deals with {b}?", "{bh} से संबंधित समझौता कौन-सा है?")
    bank.area = "v_projects"
    bank.pairs(rng, year(PROJECTS), "{a} was launched in:", "{ah} कब शुरू हुआ?")
    bank.area = "v_pollution"
    bank.pairs(rng, POLLUTANTS, "{a} is linked with:", "{ah} किससे संबंधित है?")
    bank.area = "v_pollution"
    bank.pairs(rng, TERMS, "'{a}' means:", "'{ah}' का अर्थ है:")
    bank.area = "v_pollution"
    bank.reverse_pairs(rng, TERMS, "Which term means: {b}?", "किसका अर्थ है: {bh}?")
    bank.area = "v_uk"
    bank.pairs(rng, UTTARAKHAND, "The {a} is associated with:", "{ah} किससे संबंधित है?")
    bank.area = "v_disasters"
    bank.pairs(rng, year(DISASTERS), "When did this happen: {a}?", "यह कब हुआ: {ah}?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("env_tables", "Fact file: laws, days, treaties & projects", "तथ्य संग्रह: कानून, दिवस, संधियाँ एवं परियोजनाएँ", [
        ("Environmental laws", "पर्यावरण कानून", [H("Law", "कानून"), H("Year", "वर्ष")], LAWS),
        ("Important days", "महत्वपूर्ण दिवस", [H("Day", "दिवस"), H("Date", "तिथि")], DAYS),
        ("Global agreements", "वैश्विक समझौते", [H("Agreement", "समझौता"), H("About", "विषय")], TREATIES),
        ("Wildlife projects", "वन्यजीव परियोजनाएँ", [H("Project", "परियोजना"), H("Year", "वर्ष")], PROJECTS),
        ("Pollutants and effects", "प्रदूषक एवं प्रभाव", [H("Effect", "प्रभाव"), H("Cause", "कारक")], POLLUTANTS),
        ("Key terms", "प्रमुख शब्द", [H("Term", "शब्द"), H("Meaning", "अर्थ")], TERMS),
        ("Uttarakhand movements", "उत्तराखंड के आंदोलन", [H("Movement", "आंदोलन"), H("Associated with", "संबंधित")], UTTARAKHAND),
        ("Disasters in Uttarakhand", "उत्तराखंड की आपदाएँ", [H("Disaster", "आपदा"), H("Year", "वर्ष")], DISASTERS),
    ])
    more_geo_eco_sci.environment(bank, rng)
    round3_hist_pol_env.environment(bank, rng)
    round4_topup.environment(bank, rng)
    return bank
