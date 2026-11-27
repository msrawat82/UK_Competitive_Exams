"""Round 4 top-up so every paper reaches 20 fully separate mock sets."""
from .round3_ped_sci_comp import both, mcq

# ---------------------------------------------------------------- pedagogy --
DOMAINS = [
    ("Remembering", "स्मरण", "Cognitive", "संज्ञानात्मक"), ("Analysing", "विश्लेषण", "Cognitive", "संज्ञानात्मक"),
    ("Evaluating", "मूल्यांकन", "Cognitive", "संज्ञानात्मक"), ("Receiving", "ग्रहण करना", "Affective", "भावात्मक"),
    ("Responding", "अनुक्रिया करना", "Affective", "भावात्मक"), ("Valuing", "मूल्यांकन करना (मूल्य देना)", "Affective", "भावात्मक"),
    ("Organisation (of values)", "संगठन (मूल्यों का)", "Affective", "भावात्मक"), ("Characterisation", "चारित्रीकरण", "Affective", "भावात्मक"),
    ("Imitation", "अनुकरण", "Psychomotor", "मनोगत्यात्मक"), ("Manipulation", "हस्तकौशल", "Psychomotor", "मनोगत्यात्मक"),
    ("Precision", "परिशुद्धता", "Psychomotor", "मनोगत्यात्मक"), ("Articulation", "समन्वय", "Psychomotor", "मनोगत्यात्मक"),
    ("Naturalisation", "स्वाभाविकीकरण", "Psychomotor", "मनोगत्यात्मक"),
]
MASLOW = [
    ("Food, water and sleep", "भोजन, पानी एवं नींद", "Physiological needs", "शारीरिक आवश्यकताएँ"),
    ("Job security and a safe home", "नौकरी की सुरक्षा एवं सुरक्षित घर", "Safety needs", "सुरक्षा आवश्यकताएँ"),
    ("Friendship and family", "मित्रता एवं परिवार", "Love and belonging", "प्रेम एवं संबद्धता"),
    ("Respect and recognition", "सम्मान एवं मान्यता", "Esteem needs", "सम्मान आवश्यकताएँ"),
    ("Realising one's full potential", "अपनी पूर्ण क्षमता को प्राप्त करना", "Self-actualisation", "आत्म-सिद्धि"),
]
SCHOOLS = [
    ("Ivan Pavlov", "इवान पावलव", "Behaviourism", "व्यवहारवाद"), ("B.F. Skinner", "बी.एफ़. स्किनर", "Behaviourism", "व्यवहारवाद"),
    ("J.B. Watson", "जे.बी. वाटसन", "Behaviourism", "व्यवहारवाद"), ("E.L. Thorndike", "ई.एल. थॉर्नडाइक", "Behaviourism", "व्यवहारवाद"),
    ("Jean Piaget", "जीन पियाजे", "Cognitive constructivism", "संज्ञानात्मक रचनावाद"), ("Jerome Bruner", "जेरोम ब्रूनर", "Cognitive constructivism", "संज्ञानात्मक रचनावाद"),
    ("Lev Vygotsky", "लेव वाइगोत्स्की", "Social constructivism", "सामाजिक रचनावाद"), ("Wolfgang Kohler", "वोल्फ़गैंग कोहलर", "Gestalt psychology", "गेस्टाल्ट मनोविज्ञान"),
    ("Kurt Koffka", "कर्ट कोफ़्का", "Gestalt psychology", "गेस्टाल्ट मनोविज्ञान"), ("Max Wertheimer", "मैक्स वर्थाइमर", "Gestalt psychology", "गेस्टाल्ट मनोविज्ञान"),
    ("Abraham Maslow", "अब्राहम मास्लो", "Humanism", "मानवतावाद"), ("Carl Rogers", "कार्ल रोजर्स", "Humanism", "मानवतावाद"),
    ("Sigmund Freud", "सिगमंड फ्रायड", "Psychoanalysis", "मनोविश्लेषण"), ("Alfred Adler", "अल्फ्रेड एडलर", "Psychoanalysis", "मनोविश्लेषण"),
]
PED_TERMS3 = [
    ("Child-study movement", "बाल-अध्ययन आंदोलन", "Scientific study of children's growth (Stanley Hall)", "बच्चों की वृद्धि का वैज्ञानिक अध्ययन (स्टैनली हॉल)"),
    ("Longitudinal method", "अनुदैर्ध्य विधि", "Studying the same children over many years", "उन्हीं बच्चों का कई वर्षों तक अध्ययन"),
    ("Cross-sectional method", "प्रतिनिध्यात्मक (क्रॉस-सेक्शनल) विधि", "Studying children of different ages at one time", "एक समय पर विभिन्न आयु के बच्चों का अध्ययन"),
    ("Introspection", "अंतर्दर्शन", "Looking into one's own mental processes", "अपनी मानसिक प्रक्रियाओं का निरीक्षण"),
    ("Experimental method", "प्रयोगात्मक विधि", "Studying behaviour under controlled conditions", "नियंत्रित परिस्थितियों में व्यवहार का अध्ययन"),
    ("Gifted child", "प्रतिभाशाली बालक", "Child with very high ability (IQ about 130+)", "अत्यधिक उच्च योग्यता वाला बालक (बुद्धि लब्धि लगभग 130+)"),
    ("Slow learner", "मंद अधिगमकर्ता", "Learns more slowly than peers (IQ about 70–90)", "साथियों से धीमे सीखता है (बुद्धि लब्धि लगभग 70–90)"),
    ("Juvenile delinquency", "बाल अपराध", "Law-breaking behaviour by minors", "नाबालिगों द्वारा क़ानून तोड़ने का व्यवहार"),
    ("Gender role", "लैंगिक भूमिका", "Behaviour society expects from each gender", "प्रत्येक लिंग से समाज की अपेक्षित भूमिका"),
    ("Socio-emotional development", "सामाजिक-संवेगात्मक विकास", "Growth in feelings and social relations", "भावनाओं एवं सामाजिक संबंधों का विकास"),
    ("Formative years", "निर्माणकारी वर्ष", "Early childhood, when personality is shaped most", "प्रारंभिक बाल्यावस्था, जब व्यक्तित्व सबसे अधिक बनता है"),
    ("Positive reinforcer", "धनात्मक पुनर्बलक", "A reward added after a desired behaviour", "वांछित व्यवहार के बाद दिया गया पुरस्कार"),
    ("Continuous reinforcement", "सतत पुनर्बलन", "Reinforcing every correct response", "हर सही अनुक्रिया को पुनर्बलित करना"),
    ("Partial reinforcement", "आंशिक पुनर्बलन", "Reinforcing only some correct responses", "केवल कुछ सही अनुक्रियाओं को पुनर्बलित करना"),
    ("Cognitive map", "संज्ञानात्मक मानचित्र", "Mental picture of a place (Tolman)", "किसी स्थान का मानसिक चित्र (टॉलमैन)"),
    ("Latent learning", "अव्यक्त अधिगम", "Learning that shows only when needed (Tolman)", "आवश्यकता पड़ने पर ही प्रकट होने वाला अधिगम (टॉलमैन)"),
    ("Mastery learning", "निपुणता अधिगम", "Moving ahead only after mastering each unit (Bloom)", "प्रत्येक इकाई में निपुण होने पर ही आगे बढ़ना (ब्लूम)"),
    ("Programmed instruction", "अभिक्रमित अनुदेशन", "Self-paced learning in small steps with feedback (Skinner)", "प्रतिपुष्टि सहित छोटे चरणों में स्व-गति अधिगम (स्किनर)"),
    ("Grade system", "ग्रेड प्रणाली", "Reporting achievement in bands instead of marks", "अंकों के स्थान पर श्रेणियों में उपलब्धि बताना"),
    ("Holistic report card", "समग्र प्रगति पत्र", "Report covering all aspects of a learner's growth (NEP 2020)", "विद्यार्थी के विकास के सभी पक्षों का विवरण (एनईपी 2020)"),
]
PED_SCEN3 = [
    ("A child who is good at sports but weak in studies works hard at sports to feel successful. This is:", "खेल में अच्छा पर पढ़ाई में कमज़ोर बच्चा सफल महसूस करने के लिए खेल में अधिक मेहनत करता है। यह है:",
     ("Compensation", "क्षतिपूर्ति"), [("Projection", "प्रक्षेपण"), ("Repression", "दमन"), ("Regression", "प्रतिगमन")],
     "Making up for weakness in one area by doing well in another.", "एक क्षेत्र की कमी दूसरे में अच्छा करके पूरी करना।"),
    ("Which is the best way to deal with a child who often disturbs the class?", "कक्षा में बार-बार व्यवधान डालने वाले बच्चे से निपटने का सबसे अच्छा तरीका कौन-सा है?",
     ("Find the cause and give the child responsibility", "कारण जानकर बच्चे को कोई ज़िम्मेदारी देना"), [("Send the child out daily", "रोज़ कक्षा से बाहर भेजना"), ("Insult the child before others", "सबके सामने अपमानित करना"), ("Ignore the child completely", "बच्चे की पूरी तरह उपेक्षा करना")],
     "Understanding the cause and channelling energy works best.", "कारण समझकर ऊर्जा को सही दिशा देना सबसे प्रभावी है।"),
    ("Which is an example of a psychomotor objective?", "मनोगत्यात्मक उद्देश्य का उदाहरण कौन-सा है?",
     ("The learner draws a neat map", "विद्यार्थी साफ़ मानचित्र बनाता है"), [("The learner recalls a date", "विद्यार्थी तिथि याद करता है"), ("The learner values honesty", "विद्यार्थी ईमानदारी को महत्त्व देता है"), ("The learner compares two ideas", "विद्यार्थी दो विचारों की तुलना करता है")],
     "Psychomotor objectives involve physical skills.", "मनोगत्यात्मक उद्देश्य शारीरिक कौशलों से संबंधित होते हैं।"),
    ("Which is an example of an affective objective?", "भावात्मक उद्देश्य का उदाहरण कौन-सा है?",
     ("The learner shows respect for other cultures", "विद्यार्थी अन्य संस्कृतियों के प्रति सम्मान दिखाता है"), [("The learner solves an equation", "विद्यार्थी समीकरण हल करता है"), ("The learner types quickly", "विद्यार्थी तेज़ टाइप करता है"), ("The learner lists the planets", "विद्यार्थी ग्रहों के नाम लिखता है")],
     "Affective objectives deal with feelings, attitudes and values.", "भावात्मक उद्देश्य भावनाओं, अभिवृत्तियों एवं मूल्यों से संबंधित हैं।"),
    ("A teacher asks students to explain a concept in their own words. This mainly checks:", "शिक्षक विद्यार्थियों से किसी अवधारणा को अपने शब्दों में समझाने को कहता है। यह मुख्यतः जाँचता है:",
     ("Understanding", "समझ"), [("Rote memory", "रटंत स्मृति"), ("Handwriting", "लिखावट"), ("Speed", "गति")],
     "Explaining in one's own words shows understanding.", "अपने शब्दों में समझाना समझ को दर्शाता है।"),
    ("The best way to teach the concept of 'fraction' to young children is:", "छोटे बच्चों को 'भिन्न' की अवधारणा सिखाने का सबसे अच्छा तरीका है:",
     ("Cutting real objects like a roti into equal parts", "रोटी जैसी वास्तविक वस्तुओं को बराबर भागों में बाँटना"), [("Writing the definition five times", "परिभाषा पाँच बार लिखवाना"), ("Giving a formula to memorise", "याद करने हेतु सूत्र देना"), ("Reading the chapter aloud", "अध्याय पढ़कर सुनाना")],
     "Concrete experiences build mathematical concepts.", "मूर्त अनुभव गणितीय अवधारणाएँ बनाते हैं।"),
    ("Peer assessment in class mainly helps learners to:", "कक्षा में सहपाठी आकलन मुख्यतः विद्यार्थियों की सहायता करता है:",
     ("Reflect and learn from each other", "चिंतन करने एवं एक-दूसरे से सीखने में"), [("Compete harshly", "कठोर प्रतिस्पर्धा में"), ("Avoid the teacher", "शिक्षक से बचने में"), ("Copy answers", "उत्तरों की नकल में")],
     "Peer assessment builds reflection and collaboration.", "सहपाठी आकलन चिंतन एवं सहयोग बढ़ाता है।"),
    ("A child understands that 5 + 3 = 8 means 8 – 3 = 5. This ability is:", "बच्चा समझता है कि 5 + 3 = 8 का अर्थ 8 – 3 = 5 है। यह क्षमता है:",
     ("Reversibility", "उत्क्रमणीयता"), [("Animism", "जीववाद"), ("Centration", "केंद्रीकरण"), ("Egocentrism", "आत्मकेंद्रितता")],
     "Reversibility develops in the concrete operational stage.", "उत्क्रमणीयता मूर्त संक्रियात्मक अवस्था में विकसित होती है।"),
    ("Which of these best supports learners with hearing impairment?", "श्रवण बाधित विद्यार्थियों की सबसे अच्छी सहायता कौन-सी करती है?",
     ("Sign language and visual aids", "सांकेतिक भाषा एवं दृश्य सामग्री"), [("Braille books", "ब्रेल पुस्तकें"), ("Audio lectures only", "केवल ऑडियो व्याख्यान"), ("Loud reading only", "केवल ज़ोर से पढ़ना")],
     "Visual channels replace hearing.", "दृश्य माध्यम श्रवण का स्थान लेते हैं।"),
    ("Braille is used by learners with:", "ब्रेल का उपयोग किन विद्यार्थियों द्वारा किया जाता है?",
     ("Visual impairment", "दृष्टि बाधिता"), [("Hearing impairment", "श्रवण बाधिता"), ("Dyscalculia", "डिस्कैलकुलिया"), ("ADHD", "ADHD")],
     "Braille (Louis Braille) is a tactile script for the visually impaired.", "ब्रेल (लुई ब्रेल) दृष्टिबाधितों के लिए स्पर्श लिपि है।"),
    ("The main aim of education according to NEP 2020 is:", "एनईपी 2020 के अनुसार शिक्षा का मुख्य उद्देश्य है:",
     ("Holistic development of the learner", "विद्यार्थी का समग्र विकास"), [("Only exam scores", "केवल परीक्षा अंक"), ("Rote learning", "रटंत अधिगम"), ("Early specialisation", "जल्दी विशेषज्ञता")],
     "NEP 2020 focuses on holistic, multidisciplinary learning.", "एनईपी 2020 समग्र, बहुविषयक अधिगम पर केंद्रित है।"),
    ("A teacher praises effort, not just results. This builds:", "शिक्षक केवल परिणाम नहीं, प्रयास की प्रशंसा करता है। इससे विकसित होती है:",
     ("A growth mindset", "विकासशील मानसिकता"), [("Fear of failure", "असफलता का भय"), ("Rote learning", "रटंत अधिगम"), ("Unhealthy competition", "अस्वस्थ प्रतिस्पर्धा")],
     "Praising effort helps children believe ability can grow.", "प्रयास की प्रशंसा से बच्चे मानते हैं कि योग्यता बढ़ सकती है।"),
]

# ----------------------------------------------------------------- science --
DIAG_TESTS = [
    ("Widal test", "विडाल परीक्षण", "Typhoid", "टाइफ़ाइड"), ("ELISA test", "एलिसा परीक्षण", "HIV/AIDS", "एचआईवी/एड्स"),
    ("Mantoux test", "मांटू परीक्षण", "Tuberculosis", "क्षय रोग"), ("Schick test", "शिक परीक्षण", "Diphtheria", "डिप्थीरिया"),
]
LEVERS = [
    ("See-saw", "सी-सॉ", "First-class lever", "प्रथम श्रेणी उत्तोलक"), ("Pair of scissors", "कैंची", "First-class lever", "प्रथम श्रेणी उत्तोलक"),
    ("Nutcracker", "सरौता", "Second-class lever", "द्वितीय श्रेणी उत्तोलक"), ("Wheelbarrow", "एक पहिया ठेला", "Second-class lever", "द्वितीय श्रेणी उत्तोलक"),
    ("Fire tongs", "चिमटा", "Third-class lever", "तृतीय श्रेणी उत्तोलक"), ("Fishing rod", "मछली पकड़ने की छड़", "Third-class lever", "तृतीय श्रेणी उत्तोलक"),
]
NEWTON = [
    ("Passengers jerk forward when a bus stops suddenly", "बस के अचानक रुकने पर यात्री आगे झुकते हैं", "First law (inertia)", "प्रथम नियम (जड़त्व)"),
    ("Dust comes out when a carpet is beaten", "दरी पीटने पर धूल निकलती है", "First law (inertia)", "प्रथम नियम (जड़त्व)"),
    ("A loaded cart needs more force to push", "भरी गाड़ी को धकेलने में अधिक बल लगता है", "Second law (F = ma)", "द्वितीय नियम (F = ma)"),
    ("A cricketer pulls hands back while catching", "कैच लेते समय खिलाड़ी हाथ पीछे खींचता है", "Second law (F = ma)", "द्वितीय नियम (F = ma)"),
    ("A gun recoils when fired", "गोली चलने पर बंदूक पीछे हटती है", "Third law (action–reaction)", "तृतीय नियम (क्रिया–प्रतिक्रिया)"),
    ("A rocket moves up by pushing gases down", "रॉकेट गैसों को नीचे धकेलकर ऊपर जाता है", "Third law (action–reaction)", "तृतीय नियम (क्रिया–प्रतिक्रिया)"),
    ("A swimmer pushes water backwards to move forward", "तैराक आगे बढ़ने हेतु पानी को पीछे धकेलता है", "Third law (action–reaction)", "तृतीय नियम (क्रिया–प्रतिक्रिया)"),
]
HEAT = [
    ("A metal spoon in hot tea gets hot", "गर्म चाय में धातु का चम्मच गर्म होता है", "Conduction", "चालन"),
    ("Sea breeze during the day", "दिन में समुद्री पवन", "Convection", "संवहन"),
    ("Currents in boiling water", "उबलते पानी में धाराएँ", "Convection", "संवहन"),
    ("Heat of the Sun reaching the Earth", "सूर्य की ऊष्मा का पृथ्वी तक पहुँचना", "Radiation", "विकिरण"),
    ("Warmth felt near a fire", "आग के पास गर्माहट", "Radiation", "विकिरण"),
    ("Heating of a pan's handle", "कड़ाही के हैंडल का गर्म होना", "Conduction", "चालन"),
]
PLANETS = [
    ("Largest planet", "सबसे बड़ा ग्रह", "Jupiter", "बृहस्पति"), ("Smallest planet", "सबसे छोटा ग्रह", "Mercury", "बुध"),
    ("Hottest planet", "सबसे गर्म ग्रह", "Venus", "शुक्र"), ("The Red Planet", "लाल ग्रह", "Mars", "मंगल"),
    ("Planet with the most prominent rings", "सबसे प्रमुख वलयों वाला ग्रह", "Saturn", "शनि"), ("Planet that rotates on its side", "अपने अक्ष पर लेटकर घूमने वाला ग्रह", "Uranus", "अरुण"),
    ("Farthest planet from the Sun", "सूर्य से सबसे दूर ग्रह", "Neptune", "वरुण"), ("Planet called the 'Morning/Evening Star'", "'भोर/सांध्य तारा' कहलाने वाला ग्रह", "Venus", "शुक्र"),
    ("Only planet known to support life", "जीवन वाला एकमात्र ज्ञात ग्रह", "Earth", "पृथ्वी"),
]
NUTRIENTS = [
    ("Carbohydrates", "कार्बोहाइड्रेट", "Main source of energy", "ऊर्जा का मुख्य स्रोत"), ("Proteins", "प्रोटीन", "Body building and repair", "शरीर निर्माण एवं मरम्मत"),
    ("Fats", "वसा", "Stored energy", "संचित ऊर्जा"), ("Vitamins and minerals", "विटामिन एवं खनिज", "Protection from diseases", "रोगों से सुरक्षा"),
    ("Roughage (dietary fibre)", "रेशा (आहारीय रेशा)", "Helps digestion and prevents constipation", "पाचन में सहायता एवं कब्ज़ से बचाव"),
]
SCI_MCQ = [
    ("A solution with pH 3 is:", "pH 3 वाला विलयन है:", ("Acidic", "अम्लीय"), [("Basic", "क्षारीय"), ("Neutral", "उदासीन"), ("Salt", "लवण")],
     "pH below 7 is acidic.", "pH 7 से कम अम्लीय होता है।"),
    ("A solution with pH 11 is:", "pH 11 वाला विलयन है:", ("Basic", "क्षारीय"), [("Acidic", "अम्लीय"), ("Neutral", "उदासीन"), ("Strongly acidic", "प्रबल अम्लीय")],
     "pH above 7 is basic.", "pH 7 से अधिक क्षारीय होता है।"),
    ("Blue litmus turns red in:", "नीला लिटमस किसमें लाल हो जाता है?", ("An acid", "अम्ल"), [("A base", "क्षार"), ("Pure water", "शुद्ध जल"), ("Salt solution", "लवण विलयन")],
     "Acids turn blue litmus red.", "अम्ल नीले लिटमस को लाल करते हैं।"),
    ("Phenolphthalein turns pink in:", "फ़िनॉल्फ़थेलिन किसमें गुलाबी हो जाता है?", ("A base", "क्षार"), [("An acid", "अम्ल"), ("Pure water", "शुद्ध जल"), ("Vinegar", "सिरका")],
     "Phenolphthalein is pink in basic solutions.", "फ़िनॉल्फ़थेलिन क्षारीय विलयन में गुलाबी होता है।"),
    ("Milk of magnesia, used for acidity, is:", "अम्लता हेतु प्रयुक्त मिल्क ऑफ़ मैग्नीशिया है:", ("Magnesium hydroxide (a base)", "मैग्नीशियम हाइड्रॉक्साइड (क्षार)"),
     [("Hydrochloric acid", "हाइड्रोक्लोरिक अम्ल"), ("Sodium chloride", "सोडियम क्लोराइड"), ("Acetic acid", "एसिटिक अम्ल")], "An antacid neutralises excess stomach acid.", "प्रतिअम्ल आमाशय के अतिरिक्त अम्ल को उदासीन करता है।"),
    ("Turmeric paper turns reddish-brown in:", "हल्दी पत्र किसमें लाल-भूरा हो जाता है?", ("A base like soap solution", "साबुन विलयन जैसा क्षार"),
     [("Lemon juice", "नींबू रस"), ("Vinegar", "सिरका"), ("Pure water", "शुद्ध जल")], "Turmeric is an indicator for bases.", "हल्दी क्षार का सूचक है।"),
    ("The pH of pure water at 25 °C is:", "25 °C पर शुद्ध जल का pH है:", ("7", "7"), [("0", "0"), ("14", "14"), ("5", "5")], "Pure water is neutral (pH 7).", "शुद्ध जल उदासीन है (pH 7)।"),
    ("A bee sting is acidic; it is treated with:", "मधुमक्खी का डंक अम्लीय होता है; इसका उपचार किससे होता है?", ("Baking soda", "बेकिंग सोडा"),
     [("Vinegar", "सिरका"), ("Lemon juice", "नींबू रस"), ("Tomato juice", "टमाटर रस")], "A mild base neutralises the acid.", "हल्का क्षार अम्ल को उदासीन करता है।"),
]

# ----------------------------------------------------------------- economy --
TERMS4 = [
    ("Inflation", "मुद्रास्फीति", "General rise in prices over time", "समय के साथ कीमतों में सामान्य वृद्धि"),
    ("Per capita income", "प्रति व्यक्ति आय", "Average income of a person in a country", "देश में व्यक्ति की औसत आय"),
    ("Tariff", "प्रशुल्क", "Tax on imported goods", "आयातित वस्तुओं पर कर"),
    ("Quota (trade)", "कोटा (व्यापार)", "Limit on the quantity of imports", "आयात की मात्रा पर सीमा"),
    ("Dumping", "डंपिंग", "Selling goods abroad below cost", "विदेश में लागत से कम कीमत पर माल बेचना"),
    ("Monopoly", "एकाधिकार", "Market with a single seller", "एक ही विक्रेता वाला बाज़ार"),
    ("Oligopoly", "अल्पाधिकार", "Market with a few large sellers", "कुछ बड़े विक्रेताओं वाला बाज़ार"),
    ("Monopsony", "क्रेता एकाधिकार", "Market with a single buyer", "एक ही क्रेता वाला बाज़ार"),
    ("Opportunity cost", "अवसर लागत", "Value of the next best alternative given up", "छोड़े गए अगले सर्वोत्तम विकल्प का मूल्य"),
    ("Elasticity of demand", "माँग की लोच", "How much demand changes when price changes", "कीमत बदलने पर माँग में परिवर्तन की मात्रा"),
    ("Disguised unemployment", "प्रच्छन्न बेरोज़गारी", "More workers than needed, common in farming", "आवश्यकता से अधिक श्रमिक, खेती में सामान्य"),
    ("Seasonal unemployment", "मौसमी बेरोज़गारी", "Work available only in some months", "केवल कुछ महीनों में काम उपलब्ध"),
    ("Microfinance institution", "सूक्ष्म वित्त संस्था", "Gives small loans to the poor without collateral", "ग़रीबों को बिना ज़मानत छोटे ऋण"),
    ("Self Help Group (SHG)", "स्वयं सहायता समूह", "Small group of people saving and lending together", "साथ में बचत एवं ऋण देने वाला छोटा समूह"),
    ("Cooperative bank", "सहकारी बैंक", "Bank owned by its members", "सदस्यों के स्वामित्व वाला बैंक"),
    ("Kisan Credit Card", "किसान क्रेडिट कार्ड", "Short-term credit for farmers' needs", "किसानों की ज़रूरतों हेतु अल्पकालिक ऋण"),
    ("Minimum Support Price", "न्यूनतम समर्थन मूल्य", "Price at which the government buys crops to protect farmers", "किसानों की सुरक्षा हेतु सरकार द्वारा फ़सल ख़रीद मूल्य"),
    ("Buffer stock", "बफ़र स्टॉक", "Food grains stored by the government for shortages", "कमी के समय हेतु सरकार द्वारा संग्रहित अनाज"),
    ("Public Distribution System", "सार्वजनिक वितरण प्रणाली", "Supply of subsidised grains through ration shops", "राशन दुकानों से सस्ते अनाज की आपूर्ति"),
    ("Gross Domestic Product", "सकल घरेलू उत्पाद", "Value of all final goods and services produced in a country in a year", "एक वर्ष में देश में उत्पादित सभी अंतिम वस्तुओं एवं सेवाओं का मूल्य"),
]
DIRECT = [("Income tax", "आयकर"), ("Corporation tax", "निगम कर"), ("Capital gains tax", "पूँजीगत लाभ कर"), ("Property tax", "संपत्ति कर")]
INDIRECT = [("GST", "जीएसटी"), ("Customs duty", "सीमा शुल्क"), ("Excise duty", "उत्पाद शुल्क"), ("Value Added Tax (VAT)", "मूल्य वर्धित कर (वैट)")]
ECO_MCQ2 = [
    ("Which is the central bank of India?", "भारत का केंद्रीय बैंक कौन-सा है?", ("Reserve Bank of India", "भारतीय रिज़र्व बैंक"),
     [("State Bank of India", "भारतीय स्टेट बैंक"), ("NABARD", "नाबार्ड"), ("Punjab National Bank", "पंजाब नेशनल बैंक")], "RBI, set up in 1935.", "आरबीआई, स्थापना 1935।"),
    ("RBI was nationalised in:", "आरबीआई का राष्ट्रीयकरण कब हुआ?", ("1949", "1949"), [("1935", "1935"), ("1955", "1955"), ("1969", "1969")],
     "RBI was set up in 1935 and nationalised on 1 January 1949.", "आरबीआई 1935 में बना और 1 जनवरी 1949 को राष्ट्रीयकृत हुआ।"),
    ("Who signs the ₹1 currency note?", "₹1 के नोट पर किसके हस्ताक्षर होते हैं?", ("Finance Secretary", "वित्त सचिव"),
     [("RBI Governor", "आरबीआई गवर्नर"), ("Finance Minister", "वित्त मंत्री"), ("President", "राष्ट्रपति")], "The ₹1 note is issued by the Government of India.", "₹1 का नोट भारत सरकार जारी करती है।"),
    ("Which organisation estimates India's GDP?", "भारत की जीडीपी का अनुमान कौन लगाता है?", ("National Statistics Office (NSO)", "राष्ट्रीय सांख्यिकी कार्यालय (एनएसओ)"),
     [("RBI", "आरबीआई"), ("NITI Aayog", "नीति आयोग"), ("SEBI", "सेबी")], "NSO under the Ministry of Statistics.", "सांख्यिकी मंत्रालय के अंतर्गत एनएसओ।"),
    ("India's first Five-Year Plan was based on the:", "भारत की पहली पंचवर्षीय योजना किस मॉडल पर आधारित थी?", ("Harrod–Domar model", "हैरॉड–डोमर मॉडल"),
     [("Mahalanobis model", "महालनोबिस मॉडल"), ("Gandhian model", "गांधीवादी मॉडल"), ("Rao–Manmohan model", "राव–मनमोहन मॉडल")], "Focus on agriculture.", "कृषि पर ध्यान।"),
    ("Which is the oldest stock exchange in Asia?", "एशिया का सबसे पुराना शेयर बाज़ार कौन-सा है?", ("Bombay Stock Exchange", "बॉम्बे स्टॉक एक्सचेंज"),
     [("National Stock Exchange", "नेशनल स्टॉक एक्सचेंज"), ("Tokyo Stock Exchange", "टोक्यो स्टॉक एक्सचेंज"), ("Calcutta Stock Exchange", "कलकत्ता स्टॉक एक्सचेंज")], "BSE, founded in 1875.", "बीएसई, स्थापना 1875।"),
    ("The 'Make in India' initiative was launched in:", "'मेक इन इंडिया' पहल कब शुरू हुई?", ("2014", "2014"), [("2010", "2010"), ("2016", "2016"), ("2019", "2019")],
     "Launched on 25 September 2014.", "25 सितंबर 2014 को आरंभ।"),
]

# --------------------------------------------------------------- geography --
HILLS = [
    ("Ooty", "ऊटी", "Tamil Nadu", "तमिलनाडु"), ("Kodaikanal", "कोडाइकनाल", "Tamil Nadu", "तमिलनाडु"), ("Munnar", "मुन्नार", "Kerala", "केरल"),
    ("Darjeeling", "दार्जिलिंग", "West Bengal", "पश्चिम बंगाल"), ("Shimla", "शिमला", "Himachal Pradesh", "हिमाचल प्रदेश"), ("Manali", "मनाली", "Himachal Pradesh", "हिमाचल प्रदेश"),
    ("Gulmarg", "गुलमर्ग", "Jammu and Kashmir", "जम्मू और कश्मीर"), ("Mount Abu", "माउंट आबू", "Rajasthan", "राजस्थान"), ("Pachmarhi", "पचमढ़ी", "Madhya Pradesh", "मध्य प्रदेश"),
    ("Mahabaleshwar", "महाबलेश्वर", "Maharashtra", "महाराष्ट्र"), ("Coorg (Kodagu)", "कूर्ग (कोडगु)", "Karnataka", "कर्नाटक"), ("Shillong", "शिलांग", "Meghalaya", "मेघालय"),
    ("Gangtok", "गंगटोक", "Sikkim", "सिक्किम"), ("Tawang", "तवांग", "Arunachal Pradesh", "अरुणाचल प्रदेश"), ("Araku Valley", "अराकू घाटी", "Andhra Pradesh", "आंध्र प्रदेश"),
    ("Matheran", "माथेरान", "Maharashtra", "महाराष्ट्र"),
]
CITY_RIVER = [
    ("Delhi", "दिल्ली", "Yamuna", "यमुना"), ("Agra", "आगरा", "Yamuna", "यमुना"), ("Varanasi", "वाराणसी", "Ganga", "गंगा"), ("Patna", "पटना", "Ganga", "गंगा"),
    ("Kolkata", "कोलकाता", "Hooghly", "हुगली"), ("Ahmedabad", "अहमदाबाद", "Sabarmati", "साबरमती"), ("Surat", "सूरत", "Tapi", "ताप्ती"),
    ("Jabalpur", "जबलपुर", "Narmada", "नर्मदा"), ("Hyderabad", "हैदराबाद", "Musi", "मूसी"), ("Lucknow", "लखनऊ", "Gomti", "गोमती"),
    ("Srinagar", "श्रीनगर", "Jhelum", "झेलम"), ("Guwahati", "गुवाहाटी", "Brahmaputra", "ब्रह्मपुत्र"), ("Cuttack", "कटक", "Mahanadi", "महानदी"),
    ("Ayodhya", "अयोध्या", "Saryu", "सरयू"), ("Nashik", "नासिक", "Godavari", "गोदावरी"), ("Ujjain", "उज्जैन", "Shipra", "शिप्रा"),
    ("Kota", "कोटा", "Chambal", "चंबल"), ("Vijayawada", "विजयवाड़ा", "Krishna", "कृष्णा"), ("Tiruchirappalli", "तिरुचिरापल्ली", "Kaveri", "कावेरी"),
    ("Ludhiana", "लुधियाना", "Sutlej", "सतलुज"), ("Dibrugarh", "डिब्रूगढ़", "Brahmaputra", "ब्रह्मपुत्र"),
]
WORLD_CITY_RIVER = [
    ("London", "लंदन", "Thames", "टेम्स"), ("Paris", "पेरिस", "Seine", "सीन"), ("Baghdad", "बग़दाद", "Tigris", "टाइग्रिस"), ("Cairo", "काहिरा", "Nile", "नील"),
    ("Vienna", "वियना", "Danube", "डेन्यूब"), ("New York", "न्यूयॉर्क", "Hudson", "हडसन"), ("Moscow", "मॉस्को", "Moskva", "मोस्कवा"), ("Rome", "रोम", "Tiber", "टाइबर"),
    ("Berlin", "बर्लिन", "Spree", "स्प्री"), ("Dhaka", "ढाका", "Buriganga", "बूढ़ीगंगा"), ("Lahore", "लाहौर", "Ravi", "रावी"), ("Washington, D.C.", "वॉशिंगटन डी.सी.", "Potomac", "पोटोमैक"),
    ("Bangkok", "बैंकॉक", "Chao Phraya", "चाओ फ्राया"),
]

# ------------------------------------------------------------------ polity --
APPOINTS = [
    ("Governor of a state", "राज्य का राज्यपाल", "President", "राष्ट्रपति"), ("Chief Election Commissioner", "मुख्य निर्वाचन आयुक्त", "President", "राष्ट्रपति"),
    ("Comptroller and Auditor General", "नियंत्रक एवं महालेखा परीक्षक", "President", "राष्ट्रपति"), ("Attorney General", "महान्यायवादी", "President", "राष्ट्रपति"),
    ("Advocate General of a state", "राज्य का महाधिवक्ता", "Governor", "राज्यपाल"), ("State Election Commissioner", "राज्य निर्वाचन आयुक्त", "Governor", "राज्यपाल"),
    ("Chief Minister", "मुख्यमंत्री", "Governor", "राज्यपाल"), ("Prime Minister", "प्रधानमंत्री", "President", "राष्ट्रपति"),
    ("Chairman of a State Public Service Commission", "राज्य लोक सेवा आयोग के अध्यक्ष", "Governor", "राज्यपाल"),
    ("Speaker of the Lok Sabha", "लोक सभा अध्यक्ष", "Elected by members of the Lok Sabha", "लोक सभा के सदस्यों द्वारा निर्वाचित"),
    ("Deputy Chairman of the Rajya Sabha", "राज्य सभा के उपसभापति", "Elected by members of the Rajya Sabha", "राज्य सभा के सदस्यों द्वारा निर्वाचित"),
    ("Speaker of a state assembly", "राज्य विधानसभा अध्यक्ष", "Elected by members of the assembly", "विधानसभा के सदस्यों द्वारा निर्वाचित"),
]
FR_ARTICLES = [
    ("Article 14", "अनुच्छेद 14", "Right to equality", "समता का अधिकार"), ("Article 17", "अनुच्छेद 17", "Right to equality", "समता का अधिकार"),
    ("Article 19", "अनुच्छेद 19", "Right to freedom", "स्वतंत्रता का अधिकार"), ("Article 21", "अनुच्छेद 21", "Right to freedom", "स्वतंत्रता का अधिकार"),
    ("Article 23", "अनुच्छेद 23", "Right against exploitation", "शोषण के विरुद्ध अधिकार"), ("Article 24", "अनुच्छेद 24", "Right against exploitation", "शोषण के विरुद्ध अधिकार"),
    ("Article 25", "अनुच्छेद 25", "Right to freedom of religion", "धार्मिक स्वतंत्रता का अधिकार"), ("Article 30", "अनुच्छेद 30", "Cultural and educational rights", "सांस्कृतिक एवं शैक्षिक अधिकार"),
    ("Article 32", "अनुच्छेद 32", "Right to constitutional remedies", "संवैधानिक उपचारों का अधिकार"),
]
DUTIES_YES = [
    ("To respect the National Flag and the National Anthem", "राष्ट्रीय ध्वज एवं राष्ट्रगान का आदर करना"),
    ("To protect and improve the natural environment", "प्राकृतिक पर्यावरण की रक्षा एवं संवर्धन करना"),
    ("To develop the scientific temper", "वैज्ञानिक दृष्टिकोण विकसित करना"),
    ("To safeguard public property and abjure violence", "सार्वजनिक संपत्ति की रक्षा करना एवं हिंसा से दूर रहना"),
    ("To provide opportunities for education to one's child (6–14 years)", "अपने बच्चे (6–14 वर्ष) को शिक्षा के अवसर देना"),
    ("To value and preserve the rich heritage of our culture", "हमारी समृद्ध सांस्कृतिक विरासत का महत्त्व समझना एवं परिरक्षण करना"),
]
DUTIES_NO = [
    ("To provide free legal aid", "निःशुल्क विधिक सहायता देना"), ("To organise village panchayats", "ग्राम पंचायतों का संगठन करना"),
    ("To secure a uniform civil code", "समान नागरिक संहिता सुनिश्चित करना"), ("To separate the judiciary from the executive", "न्यायपालिका को कार्यपालिका से पृथक करना"),
    ("To pay income tax", "आयकर देना"), ("To vote in every election", "हर चुनाव में मतदान करना"),
]

# ------------------------------------------------------------- environment --
ENV_TERMS3 = [
    ("Ozone hole", "ओज़ोन छिद्र", "Thinning of the ozone layer, mostly over Antarctica", "ओज़ोन परत का पतला होना, मुख्यतः अंटार्कटिका के ऊपर"),
    ("Smog", "धूम-कोहरा", "Mixture of smoke and fog", "धुएँ एवं कोहरे का मिश्रण"), ("Biodegradable", "जैव-निम्नीकरणीय", "Broken down naturally by microbes", "सूक्ष्मजीवों द्वारा प्राकृतिक रूप से अपघटित"),
    ("Non-biodegradable", "जैव-अनिम्नीकरणीय", "Not broken down by microbes, e.g. plastic", "सूक्ष्मजीवों द्वारा अपघटित न होने वाला, जैसे प्लास्टिक"),
    ("Food web", "खाद्य जाल", "Network of interlinked food chains", "आपस में जुड़ी खाद्य शृंखलाओं का जाल"),
    ("Biome", "बायोम", "Large region with a distinct climate and life, e.g. desert", "विशिष्ट जलवायु एवं जीवन वाला बड़ा क्षेत्र, जैसे मरुस्थल"),
    ("Decomposers", "अपघटक", "Organisms that break down dead matter, e.g. fungi", "मृत पदार्थों को अपघटित करने वाले जीव, जैसे कवक"),
    ("Producers", "उत्पादक", "Green plants that make food by photosynthesis", "प्रकाश संश्लेषण से भोजन बनाने वाले हरे पौधे"),
    ("Composting", "कंपोस्टिंग", "Turning organic waste into manure", "जैविक कचरे को खाद में बदलना"),
    ("Rainwater harvesting", "वर्षा जल संचयन", "Collecting and storing rainwater for use", "उपयोग हेतु वर्षा जल का संग्रह एवं भंडारण"),
]


def pedagogy(bank, rng):
    bank.area = "pe_policy"
    dom = [("Cognitive", "संज्ञानात्मक"), ("Affective", "भावात्मक"), ("Psychomotor", "मनोगत्यात्मक"), ("None of these", "इनमें से कोई नहीं")]
    for a, ah, b, bh in DOMAINS:
        bank.add(rng, f"'{a}' belongs to which domain of educational objectives?", f"'{ah}' शैक्षिक उद्देश्यों के किस पक्ष से संबंधित है?",
                 (b, bh), [d for d in dom if d[0] != b], f"{a} – {b} domain.", f"{ah} – {bh} पक्ष।")
    both(bank, rng, "pe_theorists", MASLOW, "In Maslow's hierarchy, '{a}' is a:", "मास्लो के पदानुक्रम में '{ah}' है:", "Which is an example of {b}?", "{bh} का उदाहरण कौन-सा है?")
    both(bank, rng, "pe_theorists", SCHOOLS, "{a} belongs to which school of thought?", "{ah} किस विचारधारा से संबंधित हैं?", "Which thinker belongs to {b}?", "कौन-सा विचारक {bh} से संबंधित है?")
    both(bank, rng, "pe_theorists", PED_TERMS3, "'{a}' means:", "'{ah}' का अर्थ है:", "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    mcq(bank, rng, "pe_methods", PED_SCEN3, difficulty=2)
    bank.area = None


def science(bank, rng):
    both(bank, rng, "s_health", DIAG_TESTS, "The {a} is used to diagnose:", "{ah} से किस रोग का निदान होता है?", "Which test diagnoses {b}?", "{bh} का निदान किस परीक्षण से होता है?")
    lever_types = sorted({t for _, _, t, _ in LEVERS} | {"Inclined plane"})
    bank.area = "s_units"
    for a, ah, b, bh in LEVERS:
        hi = {x: y for _, _, x, y in LEVERS}
        hi["Inclined plane"] = "आनत तल"
        bank.add(rng, f"A {a.lower()} is an example of a:", f"{ah} किसका उदाहरण है?", (b, bh), [(t, hi[t]) for t in lever_types if t != b],
                 f"{a} – {b}.", f"{ah} – {bh}।")
    laws = ["First law (inertia)", "Second law (F = ma)", "Third law (action–reaction)", "Law of gravitation"]
    lhi = {"First law (inertia)": "प्रथम नियम (जड़त्व)", "Second law (F = ma)": "द्वितीय नियम (F = ma)",
           "Third law (action–reaction)": "तृतीय नियम (क्रिया–प्रतिक्रिया)", "Law of gravitation": "गुरुत्वाकर्षण का नियम"}
    for a, ah, b, bh in NEWTON:
        bank.add(rng, f"Which of Newton's laws explains this: {a}?", f"न्यूटन का कौन-सा नियम इसे समझाता है: {ah}?", (b, bh),
                 [(x, lhi[x]) for x in laws if x != b], f"{a} – {b}.", f"{ah} – {bh}।")
    modes = {"Conduction": "चालन", "Convection": "संवहन", "Radiation": "विकिरण", "Evaporation": "वाष्पीकरण"}
    for a, ah, b, bh in HEAT:
        bank.add(rng, f"'{a}' is an example of:", f"'{ah}' किसका उदाहरण है?", (b, bh), [(x, y) for x, y in modes.items() if x != b],
                 f"{a} – {b}.", f"{ah} – {bh}।")
    both(bank, rng, "s_people", PLANETS, "{a}:", "{ah}:", None, None)
    both(bank, rng, "s_health", NUTRIENTS, "The main function of {a} is:", "{ah} का मुख्य कार्य है:", "Which nutrient: {b}?", "कौन-सा पोषक तत्व: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    mcq(bank, rng, "s_chem", SCI_MCQ)
    bank.area = None


def economy(bank, rng):
    both(bank, rng, "e_terms", TERMS4, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "Which term refers to: {b}?", "किस पद से तात्पर्य है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = "e_terms"
    for t in DIRECT:
        bank.add(rng, "Which of these is a direct tax?", "इनमें से कौन-सा प्रत्यक्ष कर है?", t, INDIRECT,
                 f"{t[0]} is paid directly by the person taxed.", f"{t[1]} सीधे करदाता द्वारा चुकाया जाता है।")
    for t in INDIRECT:
        bank.add(rng, "Which of these is an indirect tax?", "इनमें से कौन-सा अप्रत्यक्ष कर है?", t, DIRECT,
                 f"{t[0]} is passed on to the consumer.", f"{t[1]} उपभोक्ता पर डाला जाता है।")
    mcq(bank, rng, "e_inst", ECO_MCQ2)
    bank.area = None


def geography(bank, rng):
    both(bank, rng, "g_world", HILLS, "The hill station {a} is in:", "पर्वतीय स्थल {ah} कहाँ है?", None, None)
    both(bank, rng, "g_rivers", CITY_RIVER, "{a} stands on the banks of which river?", "{ah} किस नदी के तट पर है?", "Which city stands on the {b}?", "{bh} के तट पर कौन-सा नगर है?")
    both(bank, rng, "g_world", WORLD_CITY_RIVER, "{a} stands on which river?", "{ah} किस नदी पर स्थित है?", "Which city stands on the {b}?", "{bh} नदी पर कौन-सा नगर है?")
    bank.area = None


def polity(bank, rng):
    both(bank, rng, "p_bodies", APPOINTS, "Who appoints / elects the {a}?", "{ah} की नियुक्ति / निर्वाचन कौन करता है?", None, None)
    both(bank, rng, "p_articles", FR_ARTICLES, "{a} falls under which Fundamental Right?", "{ah} किस मौलिक अधिकार के अंतर्गत आता है?", None, None)
    bank.area = "p_facts"
    for d in DUTIES_YES:
        bank.add(rng, "Which of these is a Fundamental Duty (Article 51A)?", "इनमें से कौन-सा मौलिक कर्तव्य (अनुच्छेद 51A) है?", d, DUTIES_NO,
                 f"Fundamental Duty: {d[0]}.", f"मौलिक कर्तव्य: {d[1]}।")
    bank.area = None


def environment(bank, rng):
    both(bank, rng, "v_pollution", ENV_TERMS3, "'{a}' means:", "'{ah}' का अर्थ है:", "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = None
