"""Round 3 fact tables: pedagogy, science and computer."""


def both(bank, rng, area, rows, q, qh, rq=None, rqh=None, e="{a} – {b}.", eh="{ah} – {bh}।"):
    bank.area = area
    bank.pairs(rng, rows, q, qh, e, eh)
    if rq:
        bank.reverse_pairs(rng, rows, rq, rqh, e, eh)


def mcq(bank, rng, area, items, difficulty=1):
    bank.area = area
    for q_en, q_hi, ans, wrong, e_en, e_hi in items:
        bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi, difficulty=difficulty)


# ---------------------------------------------------------------- pedagogy --
PED_TERMS2 = [
    ("Readiness", "तत्परता", "The state of being prepared to learn", "सीखने के लिए तैयार होने की अवस्था"),
    ("Maturation", "परिपक्वता", "Natural unfolding of abilities with age", "आयु के साथ क्षमताओं का स्वाभाविक विकास"),
    ("Growth", "वृद्धि", "Quantitative increase in size and weight", "आकार एवं भार में मात्रात्मक बढ़ोतरी"),
    ("Development", "विकास", "Qualitative and quantitative change throughout life", "जीवनभर होने वाले गुणात्मक एवं मात्रात्मक परिवर्तन"),
    ("Attention", "अवधान", "Focusing consciousness on one object", "चेतना को एक वस्तु पर केंद्रित करना"),
    ("Perception", "प्रत्यक्षीकरण", "Giving meaning to what the senses receive", "इंद्रियों से प्राप्त संवेदनाओं को अर्थ देना"),
    ("Concept", "प्रत्यय", "A general idea formed from common features", "समान विशेषताओं से बना सामान्य विचार"),
    ("Creativity", "सृजनात्मकता", "Ability to produce new and original ideas", "नए एवं मौलिक विचार उत्पन्न करने की क्षमता"),
    ("Aptitude", "अभिक्षमता", "Potential to learn a skill in future", "भविष्य में कोई कौशल सीखने की संभावित क्षमता"),
    ("Attitude", "अभिवृत्ति", "A learned tendency to react for or against something", "किसी के पक्ष या विपक्ष में प्रतिक्रिया की अर्जित प्रवृत्ति"),
    ("Interest", "रुचि", "Tendency to attend to an activity with liking", "किसी गतिविधि की ओर पसंद से ध्यान देने की प्रवृत्ति"),
    ("Habit", "आदत", "Behaviour repeated until it becomes automatic", "बार-बार दोहराकर स्वचालित हो गया व्यवहार"),
    ("Imitation", "अनुकरण", "Learning by copying others", "दूसरों की नकल करके सीखना"),
    ("Reflective teaching", "चिंतनशील शिक्षण", "Teacher thinks critically about own teaching to improve it", "शिक्षक का अपने शिक्षण पर चिंतन कर उसे सुधारना"),
    ("Action research", "क्रियात्मक अनुसंधान", "Teacher studies a classroom problem to solve it", "कक्षा की समस्या हल करने हेतु शिक्षक द्वारा अध्ययन"),
    ("Micro-teaching", "सूक्ष्म शिक्षण", "Practising one teaching skill in a short, small-group lesson", "छोटे समूह में छोटे पाठ द्वारा एक शिक्षण कौशल का अभ्यास"),
    ("Team teaching", "दल शिक्षण", "Two or more teachers teach a class together", "दो या अधिक शिक्षक मिलकर कक्षा पढ़ाते हैं"),
    ("Individual differences", "वैयक्तिक भिन्नताएँ", "Variations among learners in abilities and traits", "विद्यार्थियों की योग्यताओं एवं गुणों में अंतर"),
    ("Stimulus", "उद्दीपक", "Anything that produces a response", "जो अनुक्रिया उत्पन्न करे"),
    ("Spontaneous recovery", "स्वतः पुनर्प्राप्ति", "Return of an extinguished response after rest", "विश्राम के बाद लुप्त अनुक्रिया का लौटना"),
    ("Stimulus generalisation", "उद्दीपक सामान्यीकरण", "Responding the same way to similar stimuli", "समान उद्दीपकों पर एक जैसी अनुक्रिया"),
    ("Discrimination (learning)", "विभेदन (अधिगम)", "Responding only to a specific stimulus", "केवल विशिष्ट उद्दीपक पर अनुक्रिया"),
    ("Positive transfer", "धनात्मक स्थानांतरण", "Earlier learning helps new learning", "पूर्व अधिगम नए अधिगम में सहायक होता है"),
    ("Negative transfer", "ऋणात्मक स्थानांतरण", "Earlier learning hinders new learning", "पूर्व अधिगम नए अधिगम में बाधक होता है"),
    ("Zero transfer", "शून्य स्थानांतरण", "Earlier learning has no effect on new learning", "पूर्व अधिगम का नए पर कोई प्रभाव नहीं"),
    ("Learning plateau", "अधिगम पठार", "A stage where progress in learning stops for a while", "वह अवस्था जब अधिगम की प्रगति कुछ समय रुक जाती है"),
    ("Projective technique", "प्रक्षेपी तकनीक", "Personality test using ambiguous pictures or inkblots", "अस्पष्ट चित्रों या स्याही धब्बों से व्यक्तित्व परीक्षण"),
    ("Sociometry", "समाजमिति", "Measures social relations within a group (J.L. Moreno)", "समूह में सामाजिक संबंधों का मापन (जे.एल. मोरेनो)"),
    ("Case study", "व्यक्ति अध्ययन", "In-depth study of one learner", "एक विद्यार्थी का गहन अध्ययन"),
    ("Blueprint (test)", "ब्लूप्रिंट (परीक्षण)", "Table of marks by content and objectives for a question paper", "प्रश्नपत्र हेतु विषयवस्तु एवं उद्देश्यों के अनुसार अंकों की तालिका"),
]
PED_BOOKS = [
    ("Thought and Language", "थॉट एंड लैंग्वेज", "Lev Vygotsky", "लेव वाइगोत्स्की"),
    ("The Language and Thought of the Child", "द लैंग्वेज एंड थॉट ऑफ़ द चाइल्ड", "Jean Piaget", "जीन पियाजे"),
    ("Democracy and Education", "डेमोक्रेसी एंड एजुकेशन", "John Dewey", "जॉन ड्यूई"),
    ("The Process of Education", "द प्रोसेस ऑफ़ एजुकेशन", "Jerome Bruner", "जेरोम ब्रूनर"),
    ("Frames of Mind", "फ़्रेम्स ऑफ़ माइंड", "Howard Gardner", "हावर्ड गार्डनर"),
    ("Emotional Intelligence", "इमोशनल इंटेलिजेंस", "Daniel Goleman", "डेनियल गोलमैन"),
    ("The Absorbent Mind", "द एब्ज़ॉर्बेंट माइंड", "Maria Montessori", "मारिया मॉन्टेसरी"),
    ("The Republic", "द रिपब्लिक", "Plato", "प्लेटो"),
    ("The Interpretation of Dreams", "द इंटरप्रिटेशन ऑफ़ ड्रीम्स", "Sigmund Freud", "सिगमंड फ्रायड"),
    ("Walden Two", "वॉल्डन टू", "B.F. Skinner", "बी.एफ़. स्किनर"),
]
METHODS2 = [
    ("Inductive method", "आगमन विधि", "From examples to a general rule", "उदाहरणों से सामान्य नियम की ओर"),
    ("Deductive method", "निगमन विधि", "From a general rule to examples", "सामान्य नियम से उदाहरणों की ओर"),
    ("Analytic method", "विश्लेषण विधि", "From the unknown to the known – breaking a problem down", "अज्ञात से ज्ञात की ओर – समस्या को तोड़ना"),
    ("Synthetic method", "संश्लेषण विधि", "From the known to the unknown – building up", "ज्ञात से अज्ञात की ओर – जोड़कर बनाना"),
    ("Demonstration method", "प्रदर्शन विधि", "Teacher shows how something is done", "शिक्षक करके दिखाता है"),
    ("Discussion method", "चर्चा विधि", "Learners exchange views on a topic", "विद्यार्थी किसी विषय पर विचार-विनिमय करते हैं"),
    ("Problem-solving method", "समस्या समाधान विधि", "Learners solve a real problem step by step", "विद्यार्थी चरणबद्ध रूप से वास्तविक समस्या हल करते हैं"),
    ("Play-way method", "खेल विधि", "Learning through play (Caldwell Cook)", "खेल द्वारा सीखना (काल्डवेल कुक)"),
    ("Socratic method", "सुकराती विधि", "Teaching through a chain of questions", "प्रश्नों की शृंखला द्वारा शिक्षण"),
    ("Brainstorming", "मस्तिष्क उद्वेलन", "Group freely generates many ideas", "समूह द्वारा मुक्त रूप से अनेक विचार देना"),
    ("Role play", "भूमिका निर्वाह", "Learners act out situations or characters", "विद्यार्थी स्थितियों या पात्रों का अभिनय करते हैं"),
    ("Field trip", "क्षेत्र भ्रमण", "Learning by visiting real places", "वास्तविक स्थानों की यात्रा से सीखना"),
    ("Lecture method", "व्याख्यान विधि", "Teacher-centred oral presentation", "शिक्षक-केंद्रित मौखिक प्रस्तुति"),
    ("Simulation", "अनुकरण (सिमुलेशन)", "Practice in a lifelike, imitated situation", "वास्तविक जैसी कृत्रिम स्थिति में अभ्यास"),
    ("Storytelling", "कहानी कथन", "Teaching through narratives – suits young children", "कहानियों द्वारा शिक्षण – छोटे बच्चों हेतु उपयुक्त"),
]
DEFENCE = [
    ("Repression", "दमन", "Pushing painful memories into the unconscious", "दुखद स्मृतियों को अचेतन में धकेलना"),
    ("Projection", "प्रक्षेपण", "Blaming others for one's own faults", "अपने दोष दूसरों पर डालना"),
    ("Rationalisation", "युक्तिकरण", "Giving false but logical-looking reasons", "तर्कसंगत दिखने वाले झूठे कारण देना"),
    ("Displacement", "विस्थापन", "Venting anger on a safer target", "क्रोध किसी सुरक्षित लक्ष्य पर निकालना"),
    ("Regression", "प्रतिगमन", "Returning to childish behaviour under stress", "तनाव में बचकाने व्यवहार पर लौटना"),
    ("Sublimation", "उदात्तीकरण", "Channelling urges into socially accepted activities", "आवेगों को समाज-स्वीकृत कार्यों में लगाना"),
    ("Denial", "अस्वीकरण", "Refusing to accept reality", "वास्तविकता को स्वीकार न करना"),
    ("Compensation", "क्षतिपूर्ति", "Making up for weakness in one area by excelling in another", "एक क्षेत्र की कमी को दूसरे में श्रेष्ठता से पूरा करना"),
    ("Reaction formation", "प्रतिक्रिया निर्माण", "Showing the opposite of one's real feeling", "वास्तविक भावना के विपरीत व्यवहार दिखाना"),
]
TESTS = [
    ("Rorschach inkblot test", "रोर्शा स्याही धब्बा परीक्षण", "Personality (projective)", "व्यक्तित्व (प्रक्षेपी)"),
    ("Thematic Apperception Test (TAT)", "प्रासंगिक अंतर्बोध परीक्षण (TAT)", "Personality – stories about pictures (Murray)", "व्यक्तित्व – चित्रों पर कहानियाँ (मरे)"),
    ("Stanford–Binet scale", "स्टैनफ़ोर्ड–बिने मापनी", "Intelligence (Terman's revision)", "बुद्धि (टरमन का संशोधन)"),
    ("Wechsler scales (WAIS/WISC)", "वेक्सलर मापनियाँ (WAIS/WISC)", "Intelligence – verbal and performance", "बुद्धि – शाब्दिक एवं क्रियात्मक"),
    ("Raven's Progressive Matrices", "रेवन प्रोग्रेसिव मैट्रिसेस", "Non-verbal intelligence", "अशाब्दिक बुद्धि"),
    ("Bhatia Battery", "भाटिया बैटरी", "Performance test of intelligence (India)", "बुद्धि का क्रियात्मक परीक्षण (भारत)"),
    ("Army Alpha test", "आर्मी अल्फ़ा परीक्षण", "Group verbal intelligence test", "सामूहिक शाब्दिक बुद्धि परीक्षण"),
    ("Army Beta test", "आर्मी बीटा परीक्षण", "Group non-verbal intelligence test", "सामूहिक अशाब्दिक बुद्धि परीक्षण"),
    ("16 PF questionnaire", "16 पीएफ़ प्रश्नावली", "Personality traits (Cattell)", "व्यक्तित्व शीलगुण (कैटेल)"),
    ("Sociogram", "सोशियोग्राम", "Social relations in a group", "समूह में सामाजिक संबंध"),
]
PED_POLICY2 = [
    ("NEP 2020 – medium of instruction till at least Class 5", "एनईपी 2020 – कम से कम कक्षा 5 तक शिक्षण माध्यम", "Mother tongue / home language", "मातृभाषा / घर की भाषा"),
    ("NEP 2020 – Foundational stage covers", "एनईपी 2020 – आधारभूत चरण में शामिल", "Ages 3 to 8 (3 years pre-school + Classes 1–2)", "आयु 3 से 8 (3 वर्ष पूर्व-विद्यालय + कक्षा 1–2)"),
    ("Kothari Commission period", "कोठारी आयोग की अवधि", "1964–66", "1964–66"),
    ("National Policy on Education", "राष्ट्रीय शिक्षा नीति", "1968 and 1986 (revised 1992)", "1968 एवं 1986 (संशोधित 1992)"),
    ("RTE Act came into force", "आरटीई अधिनियम लागू हुआ", "1 April 2010", "1 अप्रैल 2010"),
    ("Article for free and compulsory education (6–14)", "निःशुल्क एवं अनिवार्य शिक्षा (6–14) का अनुच्छेद", "Article 21A", "अनुच्छेद 21A"),
    ("Constitutional amendment that added Article 21A", "अनुच्छेद 21A जोड़ने वाला संशोधन", "86th Amendment (2002)", "86वाँ संशोधन (2002)"),
    ("Body that prepares the National Curriculum Framework", "राष्ट्रीय पाठ्यचर्या रूपरेखा बनाने वाली संस्था", "NCERT", "एनसीईआरटी"),
    ("Regulator of teacher education", "शिक्षक शिक्षा का नियामक", "NCTE", "एनसीटीई"),
    ("Scheme merging SSA, RMSA and teacher education (2018)", "एसएसए, आरएमएसए एवं शिक्षक शिक्षा को मिलाने वाली योजना (2018)", "Samagra Shiksha", "समग्र शिक्षा"),
    ("Mid-day meal scheme is now called", "मध्याह्न भोजन योजना का वर्तमान नाम", "PM POSHAN", "पीएम पोषण"),
    ("Act on rights of persons with disabilities", "दिव्यांगजनों के अधिकारों का अधिनियम", "RPwD Act 2016", "आरपीडब्ल्यूडी अधिनियम 2016"),
]
PED_SCEN2 = [
    ("A Class 3 child reverses 'b' and 'd' while reading. The child may have:", "कक्षा 3 का बच्चा पढ़ते समय 'b' और 'd' उलट देता है। बच्चे में हो सकता है:",
     ("Dyslexia", "डिस्लेक्सिया"), [("Dyscalculia", "डिस्कैलकुलिया"), ("Dyspraxia", "डिस्प्रैक्सिया"), ("ADHD", "ADHD")],
     "Letter reversals while reading are a common sign of dyslexia.", "पढ़ते समय अक्षर उलटना डिस्लेक्सिया का सामान्य लक्षण है।"),
    ("A teacher starts a lesson by linking it to what children already know. This applies:", "शिक्षक पाठ की शुरुआत बच्चों के पूर्व ज्ञान से जोड़कर करता है। यह लागू करता है:",
     ("From known to unknown", "ज्ञात से अज्ञात की ओर"), [("From abstract to concrete", "अमूर्त से मूर्त की ओर"), ("From complex to simple", "जटिल से सरल की ओर"), ("From whole to nothing", "पूर्ण से शून्य की ओर")],
     "Maxim of teaching: proceed from the known to the unknown.", "शिक्षण सूत्र: ज्ञात से अज्ञात की ओर।"),
    ("Which maxim suits teaching young children best?", "छोटे बच्चों को पढ़ाने के लिए कौन-सा सूत्र सबसे उपयुक्त है?",
     ("From concrete to abstract", "मूर्त से अमूर्त की ओर"), [("From abstract to concrete", "अमूर्त से मूर्त की ओर"), ("From complex to simple", "जटिल से सरल की ओर"), ("From unknown to known", "अज्ञात से ज्ञात की ओर")],
     "Children understand real objects before abstract ideas.", "बच्चे अमूर्त विचारों से पहले वास्तविक वस्तुएँ समझते हैं।"),
    ("A child learns to fear all white furry objects after being frightened by a white rabbit. This is:", "सफ़ेद खरगोश से डरने के बाद बच्चा सभी सफ़ेद रोएँदार वस्तुओं से डरने लगता है। यह है:",
     ("Stimulus generalisation", "उद्दीपक सामान्यीकरण"), [("Extinction", "विलोपन"), ("Insight", "अंतर्दृष्टि"), ("Sublimation", "उदात्तीकरण")],
     "Responding to similar stimuli the same way is generalisation (Watson's Little Albert).", "समान उद्दीपकों पर समान अनुक्रिया सामान्यीकरण है (वाटसन का लिटिल एल्बर्ट)।"),
    ("A student who fails says the paper was unfair rather than admitting poor preparation. This is:", "असफल विद्यार्थी कमज़ोर तैयारी मानने के बजाय कहता है कि प्रश्नपत्र अनुचित था। यह है:",
     ("Rationalisation", "युक्तिकरण"), [("Sublimation", "उदात्तीकरण"), ("Regression", "प्रतिगमन"), ("Compensation", "क्षतिपूर्ति")],
     "Giving acceptable-sounding excuses is rationalisation.", "स्वीकार्य लगने वाले बहाने देना युक्तिकरण है।"),
    ("Continuous and Comprehensive Evaluation mainly aims to:", "सतत एवं व्यापक मूल्यांकन का मुख्य उद्देश्य है:",
     ("Assess all aspects of a child's development regularly", "बच्चे के विकास के सभी पक्षों का नियमित आकलन"), [("Hold more examinations", "अधिक परीक्षाएँ लेना"), ("Rank children strictly", "बच्चों को कठोरता से श्रेणीबद्ध करना"), ("Reduce teaching time", "शिक्षण समय घटाना")],
     "CCE covers scholastic and co-scholastic areas throughout the year.", "सीसीई पूरे वर्ष शैक्षिक एवं सह-शैक्षिक क्षेत्रों को समेटता है।"),
    ("A teacher notices a child understands better through pictures and charts. The child is mainly a:", "शिक्षक देखता है कि बच्चा चित्रों एवं चार्ट से बेहतर समझता है। बच्चा मुख्यतः है:",
     ("Visual learner", "दृश्य अधिगमकर्ता"), [("Auditory learner", "श्रव्य अधिगमकर्ता"), ("Kinaesthetic learner", "गतिक अधिगमकर्ता"), ("Slow learner", "धीमा अधिगमकर्ता")],
     "Visual learners learn best from images and diagrams.", "दृश्य अधिगमकर्ता चित्रों एवं आरेखों से सबसे अच्छा सीखते हैं।"),
    ("Assessment is most useful when it:", "आकलन सबसे अधिक उपयोगी तब होता है जब वह:",
     ("Gives feedback to improve learning", "अधिगम सुधारने हेतु प्रतिपुष्टि दे"), [("Labels children as weak", "बच्चों को कमज़ोर घोषित करे"), ("Only produces ranks", "केवल रैंक बनाए"), ("Creates fear of exams", "परीक्षा का भय उत्पन्न करे")],
     "Assessment for learning guides the next step of teaching.", "अधिगम के लिए आकलन शिक्षण के अगले कदम को दिशा देता है।"),
    ("In an inclusive classroom, a child using a wheelchair needs first of all:", "समावेशी कक्षा में व्हीलचेयर उपयोग करने वाले बच्चे को सबसे पहले चाहिए:",
     ("Barrier-free access (ramps, space)", "बाधामुक्त पहुँच (रैंप, स्थान)"), [("A separate class", "अलग कक्षा"), ("Exemption from all activities", "सभी गतिविधियों से छूट"), ("Home schooling only", "केवल घर पर पढ़ाई")],
     "Inclusion starts with accessible infrastructure.", "समावेशन की शुरुआत सुगम्य बुनियादी ढाँचे से होती है।"),
    ("Mathematics anxiety in children is best reduced by:", "बच्चों में गणित की चिंता सबसे अच्छी तरह कम होती है:",
     ("Linking maths to daily life and allowing mistakes", "गणित को दैनिक जीवन से जोड़कर और त्रुटियाँ स्वीकार कर"), [("Giving more homework", "अधिक गृहकार्य देकर"), ("Timed tests every day", "रोज़ समयबद्ध परीक्षा लेकर"), ("Punishing wrong answers", "ग़लत उत्तरों पर दंड देकर")],
     "A safe, meaningful context reduces anxiety.", "सुरक्षित एवं सार्थक संदर्भ चिंता घटाता है।"),
    ("Language is best learnt by young children through:", "छोटे बच्चे भाषा सबसे अच्छी तरह सीखते हैं:",
     ("Meaningful use in real situations", "वास्तविक स्थितियों में सार्थक प्रयोग से"), [("Memorising grammar rules", "व्याकरण के नियम रटकर"), ("Copying words repeatedly", "शब्द बार-बार लिखकर"), ("Silent reading only", "केवल मौन पठन से")],
     "Children acquire language by using it for real purposes.", "बच्चे वास्तविक उद्देश्यों हेतु प्रयोग करके भाषा अर्जित करते हैं।"),
    ("Which is a projective technique of personality testing?", "व्यक्तित्व परीक्षण की प्रक्षेपी तकनीक कौन-सी है?",
     ("Rorschach inkblot test", "रोर्शा स्याही धब्बा परीक्षण"), [("Rating scale", "निर्धारण मापनी"), ("Questionnaire", "प्रश्नावली"), ("Interview", "साक्षात्कार")],
     "Ambiguous stimuli (inkblots, pictures) are projective tests.", "अस्पष्ट उद्दीपक (स्याही धब्बे, चित्र) प्रक्षेपी परीक्षण हैं।"),
    ("A child's ability to see things from another person's view develops mainly in the:", "दूसरे के दृष्टिकोण से देखने की क्षमता मुख्यतः किस अवस्था में विकसित होती है?",
     ("Concrete operational stage", "मूर्त संक्रियात्मक अवस्था"), [("Sensorimotor stage", "संवेदी-गामक अवस्था"), ("Pre-operational stage", "पूर्व-संक्रियात्मक अवस्था"), ("Before birth", "जन्म से पहले")],
     "Egocentrism declines in the concrete operational stage (7–11).", "मूर्त संक्रियात्मक अवस्था (7–11) में आत्मकेंद्रितता घटती है।"),
    ("Which is the best example of intrinsic motivation?", "आंतरिक अभिप्रेरणा का सबसे अच्छा उदाहरण कौन-सा है?",
     ("Reading a book because one enjoys it", "आनंद के लिए पुस्तक पढ़ना"), [("Studying for a prize", "पुरस्कार के लिए पढ़ना"), ("Working to avoid punishment", "दंड से बचने हेतु काम करना"), ("Studying for marks only", "केवल अंकों के लिए पढ़ना")],
     "Intrinsic motivation comes from interest in the task itself.", "आंतरिक अभिप्रेरणा कार्य में रुचि से आती है।"),
    ("A good question paper should mainly test:", "एक अच्छे प्रश्नपत्र को मुख्यतः जाँचना चाहिए:",
     ("Understanding and application", "समझ एवं अनुप्रयोग"), [("Only memory", "केवल स्मृति"), ("Handwriting", "लिखावट"), ("Speed of copying", "नकल करने की गति")],
     "Higher-order skills give a truer picture of learning.", "उच्च स्तरीय कौशल अधिगम की सच्ची तस्वीर देते हैं।"),
]

# ----------------------------------------------------------------- science --
PLANT_HORMONES = [
    ("Auxin", "ऑक्सिन", "Cell elongation and bending towards light", "कोशिका दीर्घीकरण एवं प्रकाश की ओर झुकाव"),
    ("Gibberellin", "जिबरेलिन", "Stem elongation and seed germination", "तने का दीर्घीकरण एवं बीज अंकुरण"),
    ("Cytokinin", "साइटोकाइनिन", "Cell division", "कोशिका विभाजन"),
    ("Abscisic acid", "एब्सिसिक अम्ल", "Dormancy and closing of stomata", "प्रसुप्ति एवं रंध्रों का बंद होना"),
    ("Ethylene", "एथिलीन", "Ripening of fruits", "फलों का पकना"),
]
BLOOD = [
    ("Red blood cells", "लाल रक्त कोशिकाएँ", "Carry oxygen (haemoglobin)", "ऑक्सीजन का परिवहन (हीमोग्लोबिन)"),
    ("White blood cells", "श्वेत रक्त कोशिकाएँ", "Fight infection", "संक्रमण से रक्षा"),
    ("Platelets", "प्लेटलेट्स", "Help blood to clot", "रक्त का थक्का बनाने में सहायक"),
    ("Plasma", "प्लाज़्मा", "Liquid part that carries nutrients and hormones", "पोषक तत्व एवं हार्मोन ले जाने वाला द्रव भाग"),
]
ORGAN_DISEASE = [
    ("Hepatitis", "हेपेटाइटिस", "Liver", "यकृत"), ("Tuberculosis", "क्षय रोग", "Lungs", "फेफड़े"), ("Glaucoma", "ग्लूकोमा", "Eyes", "आँखें"),
    ("Pyorrhoea", "पायरिया", "Gums and teeth", "मसूड़े एवं दाँत"), ("Arthritis", "गठिया", "Joints", "जोड़"), ("Meningitis", "मेनिनजाइटिस", "Membranes of the brain", "मस्तिष्क की झिल्लियाँ"),
    ("Pneumonia", "निमोनिया", "Lungs", "फेफड़े"), ("Goitre", "घेंघा", "Thyroid gland", "थायरॉयड ग्रंथि"), ("Jaundice", "पीलिया", "Liver", "यकृत"),
    ("Conjunctivitis", "नेत्रश्लेष्मलाशोथ", "Eyes", "आँखें"), ("Eczema", "एक्ज़िमा", "Skin", "त्वचा"), ("Typhoid", "टाइफ़ाइड", "Intestine", "आँत"),
    ("Polio", "पोलियो", "Nervous system", "तंत्रिका तंत्र"), ("Cataract", "मोतियाबिंद", "Eye lens", "आँख का लेंस"), ("Asthma", "दमा", "Respiratory tract", "श्वसन मार्ग"),
]
PHENOMENA = [
    ("Blue colour of the sky", "आकाश का नीला रंग", "Scattering of light", "प्रकाश का प्रकीर्णन"),
    ("Formation of a rainbow", "इंद्रधनुष का बनना", "Dispersion and internal reflection of light", "प्रकाश का विक्षेपण एवं आंतरिक परावर्तन"),
    ("Mirage in a desert", "मरुस्थल में मृगमरीचिका", "Total internal reflection", "पूर्ण आंतरिक परावर्तन"),
    ("Twinkling of stars", "तारों का टिमटिमाना", "Atmospheric refraction", "वायुमंडलीय अपवर्तन"),
    ("Echo", "प्रतिध्वनि", "Reflection of sound", "ध्वनि का परावर्तन"),
    ("Working of an optical fibre", "ऑप्टिकल फ़ाइबर की कार्यप्रणाली", "Total internal reflection", "पूर्ण आंतरिक परावर्तन"),
    ("Floating of a ship", "जहाज़ का तैरना", "Buoyancy (Archimedes' principle)", "उत्प्लावन (आर्किमिडीज़ का सिद्धांत)"),
    ("Ice floating on water", "बर्फ़ का पानी पर तैरना", "Ice is less dense than water", "बर्फ़ का घनत्व पानी से कम"),
    ("Faster cooking in a pressure cooker", "प्रेशर कुकर में जल्दी पकना", "Higher pressure raises the boiling point", "अधिक दाब से क्वथनांक बढ़ता है"),
    ("Cooling by sweating", "पसीने से ठंडक", "Evaporation absorbs heat", "वाष्पीकरण ऊष्मा अवशोषित करता है"),
    ("Red colour of the sun at sunrise", "सूर्योदय पर सूर्य का लाल रंग", "Scattering of shorter wavelengths", "छोटी तरंगदैर्ध्य का प्रकीर्णन"),
    ("A straw looks bent in water", "पानी में तिनका मुड़ा दिखना", "Refraction of light", "प्रकाश का अपवर्तन"),
]
MIRRORS = [
    ("Rear-view mirror of vehicles", "वाहनों का पश्च-दृश्य दर्पण", "Convex mirror", "उत्तल दर्पण"),
    ("Shaving mirror", "दाढ़ी बनाने का दर्पण", "Concave mirror", "अवतल दर्पण"),
    ("Headlights of vehicles", "वाहनों की हेडलाइट", "Concave mirror", "अवतल दर्पण"),
    ("Correcting short-sightedness (myopia)", "निकट दृष्टि दोष सुधारना", "Concave lens", "अवतल लेंस"),
    ("Correcting long-sightedness (hypermetropia)", "दूर दृष्टि दोष सुधारना", "Convex lens", "उत्तल लेंस"),
    ("Magnifying glass", "आवर्धक लेंस", "Convex lens", "उत्तल लेंस"),
    ("Street-light reflectors", "स्ट्रीट लाइट के परावर्तक", "Convex mirror", "उत्तल दर्पण"),
]
SYMBOLS = [
    ("Sodium", "सोडियम", "Na", "Na"), ("Potassium", "पोटैशियम", "K", "K"), ("Iron", "लोहा", "Fe", "Fe"), ("Silver", "चाँदी", "Ag", "Ag"),
    ("Gold", "सोना", "Au", "Au"), ("Lead", "सीसा", "Pb", "Pb"), ("Mercury", "पारा", "Hg", "Hg"), ("Tin", "टिन", "Sn", "Sn"),
    ("Copper", "ताँबा", "Cu", "Cu"), ("Tungsten", "टंगस्टन", "W", "W"), ("Antimony", "एंटीमनी", "Sb", "Sb"), ("Phosphorus", "फ़ॉस्फ़ोरस", "P", "P"),
    ("Calcium", "कैल्शियम", "Ca", "Ca"), ("Chlorine", "क्लोरीन", "Cl", "Cl"), ("Zinc", "जस्ता", "Zn", "Zn"),
]
GASES = [
    ("Lightest gas", "सबसे हल्की गैस", "Hydrogen", "हाइड्रोजन"), ("Most abundant gas in air (about 78%)", "वायु में सबसे अधिक गैस (लगभग 78%)", "Nitrogen", "नाइट्रोजन"),
    ("Gas used in fire extinguishers", "अग्निशामक में प्रयुक्त गैस", "Carbon dioxide", "कार्बन डाइऑक्साइड"), ("Non-flammable light gas used in balloons and airships", "गुब्बारों एवं वायुपोतों में प्रयुक्त अज्वलनशील हल्की गैस", "Helium", "हीलियम"),
    ("Gas in glowing advertisement signs", "चमकने वाले विज्ञापन बोर्ड की गैस", "Neon", "निऑन"), ("Gas filled in electric bulbs", "बिजली के बल्ब में भरी गैस", "Argon", "आर्गन"),
    ("Gas used to purify drinking water", "पेयजल शुद्ध करने में प्रयुक्त गैस", "Chlorine", "क्लोरीन"), ("Main gas in LPG", "एलपीजी की मुख्य गैस", "Butane", "ब्यूटेन"),
    ("Main gas in CNG and biogas", "सीएनजी एवं बायोगैस की मुख्य गैस", "Methane", "मीथेन"), ("Gas that protects us from UV rays", "पराबैंगनी किरणों से रक्षा करने वाली गैस", "Ozone", "ओज़ोन"),
]
METALS = [
    ("Best conductor of electricity", "विद्युत का सबसे अच्छा चालक", "Silver", "चाँदी"), ("Most malleable metal", "सबसे अधिक आघातवर्धनीय धातु", "Gold", "सोना"),
    ("Metal that is liquid at room temperature", "कमरे के ताप पर द्रव धातु", "Mercury", "पारा"), ("Lightest metal", "सबसे हल्की धातु", "Lithium", "लिथियम"),
    ("Hardest natural substance", "सबसे कठोर प्राकृतिक पदार्थ", "Diamond", "हीरा"), ("Metal present in haemoglobin", "हीमोग्लोबिन में उपस्थित धातु", "Iron", "लोहा"),
    ("Metal present in chlorophyll", "पर्णहरित में उपस्थित धातु", "Magnesium", "मैग्नीशियम"), ("Metal present in vitamin B12", "विटामिन B12 में उपस्थित धातु", "Cobalt", "कोबाल्ट"),
    ("Metal coated on iron in galvanisation", "यशदलेपन में लोहे पर चढ़ाई जाने वाली धातु", "Zinc", "जस्ता"), ("Ore bauxite gives", "बॉक्साइट अयस्क से मिलती है", "Aluminium", "एल्युमिनियम"),
    ("Ore haematite gives", "हेमेटाइट अयस्क से मिलता है", "Iron", "लोहा"), ("Ore galena gives", "गैलेना अयस्क से मिलता है", "Lead", "सीसा"),
    ("Ore cinnabar gives", "सिनेबार अयस्क से मिलता है", "Mercury", "पारा"), ("Element needed for thyroxine", "थायरॉक्सिन हेतु आवश्यक तत्व", "Iodine", "आयोडीन"),
]
CELL = [
    ("Mitochondria", "माइटोकॉन्ड्रिया", "Powerhouse of the cell", "कोशिका का ऊर्जा घर"), ("Ribosome", "राइबोसोम", "Protein synthesis", "प्रोटीन संश्लेषण"),
    ("Nucleus", "केंद्रक", "Control centre of the cell", "कोशिका का नियंत्रण केंद्र"), ("Chloroplast", "हरितलवक", "Photosynthesis", "प्रकाश संश्लेषण"),
    ("Lysosome", "लाइसोसोम", "Suicide bag of the cell", "कोशिका की आत्मघाती थैली"), ("Golgi body", "गॉल्जी काय", "Packaging and secretion", "पैकेजिंग एवं स्रावण"),
    ("Cell wall (plants)", "कोशिका भित्ति (पौधे)", "Made mainly of cellulose", "मुख्यतः सेल्युलोज़ से बनी"), ("Vacuole", "रिक्तिका", "Storage of water and wastes", "जल एवं अपशिष्ट का भंडारण"),
]
ENZYMES = [
    ("Ptyalin (salivary amylase)", "टायलिन (लार एमाइलेज)", "Digests starch in the mouth", "मुँह में स्टार्च का पाचन"),
    ("Pepsin", "पेप्सिन", "Digests proteins in the stomach", "आमाशय में प्रोटीन का पाचन"),
    ("Trypsin", "ट्रिप्सिन", "Digests proteins (from the pancreas)", "प्रोटीन का पाचन (अग्न्याशय से)"),
    ("Lipase", "लाइपेज़", "Digests fats", "वसा का पाचन"),
    ("Bile", "पित्त", "Emulsifies fats (made by the liver)", "वसा का इमल्सीकरण (यकृत द्वारा निर्मित)"),
    ("Hydrochloric acid in the stomach", "आमाशय में हाइड्रोक्लोरिक अम्ल", "Kills germs and activates pepsin", "रोगाणु नष्ट करता है एवं पेप्सिन सक्रिय करता है"),
]
SCIENTISTS = [
    ("Homi J. Bhabha", "होमी जे. भाभा", "Father of India's nuclear programme", "भारत के परमाणु कार्यक्रम के जनक"),
    ("Vikram Sarabhai", "विक्रम साराभाई", "Father of India's space programme", "भारत के अंतरिक्ष कार्यक्रम के जनक"),
    ("A.P.J. Abdul Kalam", "ए.पी.जे. अब्दुल कलाम", "Missile Man of India", "भारत के मिसाइल मैन"),
    ("Jagadish Chandra Bose", "जगदीश चंद्र बसु", "Crescograph – response of plants", "क्रेस्कोग्राफ़ – पौधों की अनुक्रिया"),
    ("Srinivasa Ramanujan", "श्रीनिवास रामानुजन", "Number theory; 1729 number", "संख्या सिद्धांत; 1729 संख्या"),
    ("Meghnad Saha", "मेघनाद साहा", "Thermal ionisation equation", "ऊष्मीय आयनीकरण समीकरण"),
    ("Satyendra Nath Bose", "सत्येंद्र नाथ बोस", "Bose–Einstein statistics (bosons)", "बोस–आइंस्टीन सांख्यिकी (बोसॉन)"),
    ("Har Gobind Khorana", "हरगोविंद खुराना", "Genetic code – Nobel Prize 1968", "आनुवंशिक कूट – नोबेल पुरस्कार 1968"),
    ("Venkatraman Ramakrishnan", "वेंकटरमण रामकृष्णन", "Structure of the ribosome – Nobel Prize 2009", "राइबोसोम की संरचना – नोबेल पुरस्कार 2009"),
    ("Salim Ali", "सालिम अली", "Birdman of India", "भारत के पक्षी पुरुष"),
    ("M.S. Swaminathan", "एम.एस. स्वामीनाथन", "Green Revolution in India", "भारत में हरित क्रांति"),
    ("Verghese Kurien", "वर्गीज़ कुरियन", "White Revolution (Operation Flood)", "श्वेत क्रांति (ऑपरेशन फ़्लड)"),
]
PHYS_FACTS = [
    ("Speed of light in vacuum", "निर्वात में प्रकाश की चाल", "About 3 × 10⁸ m/s", "लगभग 3 × 10⁸ मी/से"),
    ("Speed of sound in air (about 20 °C)", "वायु में ध्वनि की चाल (लगभग 20 °C)", "About 343 m/s", "लगभग 343 मी/से"),
    ("Acceleration due to gravity on Earth", "पृथ्वी पर गुरुत्वीय त्वरण", "About 9.8 m/s²", "लगभग 9.8 मी/से²"),
    ("Absolute zero", "परम शून्य", "−273.15 °C", "−273.15 °C"),
    ("1 horsepower", "1 अश्वशक्ति", "746 watts", "746 वाट"),
    ("1 kilowatt-hour", "1 किलोवाट-घंटा", "3.6 × 10⁶ joules", "3.6 × 10⁶ जूल"),
    ("Range of human hearing", "मानव श्रवण सीमा", "20 Hz to 20,000 Hz", "20 हर्ट्ज़ से 20,000 हर्ट्ज़"),
    ("Sound above 20,000 Hz", "20,000 हर्ट्ज़ से ऊपर की ध्वनि", "Ultrasound", "पराश्रव्य"),
    ("Sound below 20 Hz", "20 हर्ट्ज़ से नीचे की ध्वनि", "Infrasound", "अवश्रव्य"),
    ("Density of water", "पानी का घनत्व", "1000 kg/m³", "1000 किग्रा/मी³"),
]


def pedagogy(bank, rng):
    both(bank, rng, "pe_theorists", PED_TERMS2, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "pe_theorists", PED_BOOKS, "Who wrote '{a}'?", "'{ah}' किसने लिखी?", "Which book was written by {b}?", "{bh} ने कौन-सी पुस्तक लिखी?", "'{a}' – {b}.", "'{ah}' – {bh}।")
    both(bank, rng, "pe_methods", METHODS2, "The {a} works:", "{ah} कैसे कार्य करती है?", "Which method works this way: {b}?", "कौन-सी विधि इस प्रकार कार्य करती है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "pe_theorists", DEFENCE, "The defence mechanism '{a}' means:", "रक्षा युक्ति '{ah}' का अर्थ है:", "Which defence mechanism is this: {b}?", "यह कौन-सी रक्षा युक्ति है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "pe_policy", TESTS, "The {a} measures:", "{ah} किसका मापन करता है?", "Which test measures: {b}?", "कौन-सा परीक्षण मापता है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "pe_policy", PED_POLICY2, "{a}:", "{ah}:", None, None, "{a}: {b}.", "{ah}: {bh}।")
    mcq(bank, rng, "pe_methods", PED_SCEN2, difficulty=2)
    bank.area = None


def science(bank, rng):
    both(bank, rng, "s_health", PLANT_HORMONES, "The plant hormone {a} mainly controls:", "पादप हार्मोन {ah} मुख्यतः नियंत्रित करता है:", "Which plant hormone controls: {b}?", "कौन-सा पादप हार्मोन नियंत्रित करता है: {bh}?")
    both(bank, rng, "s_health", BLOOD, "The main job of {a} is to:", "{ah} का मुख्य कार्य है:", "Which part of blood does this: {b}?", "रक्त का कौन-सा भाग यह करता है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "s_health", ORGAN_DISEASE, "{a} mainly affects the:", "{ah} मुख्यतः किस अंग को प्रभावित करता है?", "Which disease affects the {b}?", "कौन-सा रोग {bh} को प्रभावित करता है?")
    both(bank, rng, "s_units", PHENOMENA, "{a} is due to:", "{ah} का कारण है:", "Which happens due to {b}?", "{bh} के कारण क्या होता है?")
    both(bank, rng, "s_units", MIRRORS, "Which is used for {a}?", "{ah} के लिए किसका उपयोग होता है?", None, None)
    both(bank, rng, "s_chem", SYMBOLS, "The chemical symbol of {a} is:", "{ah} का रासायनिक प्रतीक है:", "'{b}' is the symbol of:", "'{bh}' किसका प्रतीक है?")
    both(bank, rng, "s_chem", GASES, "{a}:", "{ah}:", None, None)
    both(bank, rng, "s_chem", METALS, "{a}:", "{ah}:", None, None)
    both(bank, rng, "s_health", CELL, "The {a} is known as / for:", "{ah} किसके रूप में / लिए जाना जाता है?", "Which cell part is this: {b}?", "कोशिका का कौन-सा भाग: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "s_health", ENZYMES, "What does {a} do?", "{ah} क्या करता है?", "Which digestive juice/enzyme does this: {b}?", "कौन-सा पाचक रस/एंज़ाइम यह करता है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "s_people", SCIENTISTS, "{a} is known for:", "{ah} किसके लिए जाने जाते हैं?", "Who is known for: {b}?", "कौन जाने जाते हैं: {bh}?")
    both(bank, rng, "s_units", PHYS_FACTS, "{a}:", "{ah}:", None, None)
    bank.area = None


# ---------------------------------------------------------------- computer --
CREATORS = [
    ("C language", "सी भाषा", "Dennis Ritchie", "डेनिस रिची"), ("C++", "सी++", "Bjarne Stroustrup", "ब्यार्ने स्ट्रॉस्ट्रप"),
    ("Java", "जावा", "James Gosling", "जेम्स गॉसलिंग"), ("Python", "पायथन", "Guido van Rossum", "गुइडो वैन रॉसम"),
    ("Linux kernel", "लिनक्स कर्नेल", "Linus Torvalds", "लिनस टॉरवाल्ड्स"), ("World Wide Web", "वर्ल्ड वाइड वेब", "Tim Berners-Lee", "टिम बर्नर्स-ली"),
    ("First e-mail using '@'", "'@' वाला पहला ई-मेल", "Ray Tomlinson", "रे टॉमलिंसन"), ("Computer mouse", "कंप्यूटर माउस", "Douglas Engelbart", "डगलस एंगेलबार्ट"),
    ("First computer programme (Analytical Engine notes)", "पहला कंप्यूटर प्रोग्राम (एनालिटिकल इंजन नोट्स)", "Ada Lovelace", "एडा लवलेस"),
    ("PARAM supercomputer (India)", "परम सुपरकंप्यूटर (भारत)", "Vijay Bhatkar", "विजय भटकर"),
]
NET = [
    ("HTTP", "HTTP", "Transfers web pages", "वेब पेज का स्थानांतरण"), ("HTTPS", "HTTPS", "Secure (encrypted) web browsing", "सुरक्षित (एन्क्रिप्टेड) वेब ब्राउज़िंग"),
    ("FTP", "FTP", "Transfers files between computers", "कंप्यूटरों के बीच फ़ाइल स्थानांतरण"), ("SMTP", "SMTP", "Sends e-mail", "ई-मेल भेजना"),
    ("POP3 / IMAP", "POP3 / IMAP", "Receives e-mail", "ई-मेल प्राप्त करना"), ("DNS", "DNS", "Converts domain names into IP addresses", "डोमेन नाम को आईपी पते में बदलना"),
    ("DHCP", "DHCP", "Gives IP addresses to devices automatically", "उपकरणों को स्वतः आईपी पता देना"), ("VPN", "VPN", "Private, encrypted connection over the internet", "इंटरनेट पर निजी, एन्क्रिप्टेड कनेक्शन"),
    ("LAN", "LAN", "Network within a building or campus", "भवन या परिसर के भीतर नेटवर्क"), ("WAN", "WAN", "Network over a very large area, e.g. the internet", "बहुत बड़े क्षेत्र का नेटवर्क, जैसे इंटरनेट"),
    ("MAN", "MAN", "Network across a city", "शहर भर का नेटवर्क"), ("PAN", "PAN", "Network around one person, e.g. Bluetooth", "एक व्यक्ति के आसपास का नेटवर्क, जैसे ब्लूटूथ"),
    ("Star topology", "स्टार टोपोलॉजी", "All devices connect to a central hub", "सभी उपकरण केंद्रीय हब से जुड़े"), ("Bus topology", "बस टोपोलॉजी", "All devices share one main cable", "सभी उपकरण एक मुख्य केबल साझा करते हैं"),
    ("Ring topology", "रिंग टोपोलॉजी", "Devices connected in a closed loop", "उपकरण एक बंद लूप में जुड़े"), ("Mesh topology", "मेश टोपोलॉजी", "Every device connects to every other", "हर उपकरण हर दूसरे से जुड़ा"),
]
EXCEL = [
    ("SUM", "SUM", "Adds numbers", "संख्याएँ जोड़ता है"), ("AVERAGE", "AVERAGE", "Finds the mean", "माध्य निकालता है"),
    ("COUNT", "COUNT", "Counts cells with numbers", "संख्या वाले सेल गिनता है"), ("MAX", "MAX", "Finds the largest value", "सबसे बड़ा मान देता है"),
    ("MIN", "MIN", "Finds the smallest value", "सबसे छोटा मान देता है"), ("IF", "IF", "Returns a value based on a condition", "शर्त के आधार पर मान देता है"),
    ("VLOOKUP", "VLOOKUP", "Looks up a value in the first column of a table", "तालिका के पहले स्तंभ में मान खोजता है"),
    ("CONCATENATE", "CONCATENATE", "Joins text from cells", "सेलों का पाठ जोड़ता है"), ("ROUND", "ROUND", "Rounds a number to given digits", "संख्या को दिए अंकों तक पूर्णांकित करता है"),
    ("TODAY", "TODAY", "Shows the current date", "वर्तमान तिथि दिखाता है"),
]
CYBER = [
    ("Ransomware", "रैनसमवेयर", "Locks files and demands payment", "फ़ाइलें लॉक कर भुगतान माँगता है"), ("Spyware", "स्पाईवेयर", "Secretly collects user information", "गुप्त रूप से उपयोगकर्ता की जानकारी लेता है"),
    ("Adware", "एडवेयर", "Shows unwanted advertisements", "अवांछित विज्ञापन दिखाता है"), ("Keylogger", "कीलॉगर", "Records keystrokes to steal passwords", "पासवर्ड चुराने हेतु कीस्ट्रोक रिकॉर्ड करता है"),
    ("Botnet", "बॉटनेट", "Network of infected computers controlled remotely", "दूर से नियंत्रित संक्रमित कंप्यूटरों का नेटवर्क"),
    ("DDoS attack", "डीडीओएस हमला", "Floods a server with traffic to shut it down", "सर्वर को ट्रैफ़िक से भरकर बंद करना"),
    ("Two-factor authentication", "द्वि-कारक प्रमाणीकरण", "Login needing two proofs, e.g. password + OTP", "दो प्रमाण वाला लॉगिन, जैसे पासवर्ड + ओटीपी"),
    ("Encryption", "एन्क्रिप्शन", "Converting data into a secret code", "डेटा को गुप्त कोड में बदलना"),
    ("CAPTCHA", "कैप्चा", "Test to tell humans from bots", "मनुष्य और बॉट में अंतर करने वाला परीक्षण"),
    ("Phishing link", "फ़िशिंग लिंक", "Fake link that steals login details", "लॉगिन विवरण चुराने वाला नकली लिंक"),
]
OS = [
    ("Android", "एंड्रॉइड", "Mobile OS by Google, based on Linux", "गूगल का मोबाइल ओएस, लिनक्स आधारित"),
    ("iOS", "आईओएस", "Mobile OS of Apple iPhones", "एप्पल आईफ़ोन का मोबाइल ओएस"),
    ("MS-DOS", "एमएस-डॉस", "Command-line OS by Microsoft", "माइक्रोसॉफ़्ट का कमांड-लाइन ओएस"),
    ("Linux", "लिनक्स", "Free, open-source OS", "मुक्त, ओपन-सोर्स ओएस"),
    ("Unix", "यूनिक्स", "Multi-user OS developed at Bell Labs", "बेल लैब्स में विकसित बहु-उपयोगकर्ता ओएस"),
    ("Windows", "विंडोज़", "Graphical OS by Microsoft", "माइक्रोसॉफ़्ट का ग्राफ़िकल ओएस"),
]


def computer(bank, rng):
    both(bank, rng, "c_people", CREATORS, "Who created / is linked with {a}?", "{ah} किसने बनाया / किससे जुड़ा है?", "{b} is linked with:", "{bh} किससे जुड़े हैं?")
    both(bank, rng, "c_abbrev", NET, "What does {a} do / mean?", "{ah} क्या करता है / अर्थ?", "Which is this: {b}?", "यह कौन-सा है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "c_shortcuts", EXCEL, "In MS Excel, the {a} function:", "एमएस एक्सेल में {ah} फ़ंक्शन:", "Which Excel function: {b}?", "कौन-सा एक्सेल फ़ंक्शन: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "c_files", CYBER, "'{a}' refers to:", "'{ah}' से तात्पर्य है:", "Which cyber term means: {b}?", "किस साइबर पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    both(bank, rng, "c_files", OS, "{a} is:", "{ah} है:", "Which operating system is this: {b}?", "यह कौन-सा ऑपरेटिंग सिस्टम है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = None
