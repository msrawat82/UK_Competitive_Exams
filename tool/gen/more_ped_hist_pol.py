"""Extra fact tables and scenario questions: pedagogy, history, polity."""

# ---------------------------------------------------------------- Pedagogy --
PED_CONCEPTS = [
    ("Scaffolding", "पाड़ (स्कैफ़ोल्डिंग)", "Temporary support given until the learner can work alone", "अस्थायी सहायता जो सीखने वाले के स्वयं कार्य करने तक दी जाती है"),
    ("Zone of Proximal Development", "समीपस्थ विकास का क्षेत्र", "Gap between what a child can do alone and with help", "बच्चा अकेले और सहायता से जो कर सकता है उसके बीच का अंतर"),
    ("Assimilation", "आत्मसातीकरण", "Fitting new information into an existing schema", "नई जानकारी को पहले से बने स्कीमा में समाहित करना"),
    ("Accommodation", "समायोजन", "Changing a schema to fit new information", "नई जानकारी के अनुसार स्कीमा में परिवर्तन करना"),
    ("Equilibration", "संतुलनीकरण", "Balance between assimilation and accommodation", "आत्मसातीकरण एवं समायोजन के बीच संतुलन"),
    ("Schema", "स्कीमा", "An organised unit of knowledge in the mind", "मस्तिष्क में ज्ञान की संगठित इकाई"),
    ("Object permanence", "वस्तु स्थायित्व", "Knowing an object exists even when out of sight", "दिखाई न देने पर भी वस्तु के अस्तित्व का ज्ञान"),
    ("Conservation", "संरक्षण", "Quantity stays the same when shape changes", "आकार बदलने पर भी मात्रा समान रहती है"),
    ("Egocentrism", "आत्मकेंद्रितता", "Inability to see a situation from another's view", "दूसरों के दृष्टिकोण से न देख पाना"),
    ("Animism", "जीववाद", "Believing lifeless objects are alive", "निर्जीव वस्तुओं को सजीव मानना"),
    ("Centration", "केंद्रीकरण", "Focusing on only one feature of a situation", "स्थिति की केवल एक विशेषता पर ध्यान देना"),
    ("Reversibility", "उत्क्रमणीयता", "Mentally undoing an action or operation", "किसी क्रिया को मन में उलटकर सोच पाना"),
    ("Private speech", "निजी वाक्", "A child talking to self to guide own actions", "अपनी क्रियाओं को दिशा देने हेतु बच्चे का स्वयं से बोलना"),
    ("Positive reinforcement", "धनात्मक पुनर्बलन", "Adding a pleasant reward to increase a behaviour", "व्यवहार बढ़ाने हेतु सुखद पुरस्कार देना"),
    ("Negative reinforcement", "ऋणात्मक पुनर्बलन", "Removing something unpleasant to increase a behaviour", "व्यवहार बढ़ाने हेतु अप्रिय चीज़ हटाना"),
    ("Extinction", "विलोपन", "A learned response fading when reinforcement stops", "पुनर्बलन रुकने पर सीखी अनुक्रिया का लुप्त होना"),
    ("Shaping", "आकारण", "Reinforcing steps that come closer to the target behaviour", "लक्ष्य व्यवहार के निकट आते चरणों को पुनर्बलित करना"),
    ("Insight", "अंतर्दृष्टि", "Sudden grasp of a solution ('aha' moment)", "समाधान की अचानक समझ ('अहा' क्षण)"),
    ("Metacognition", "अधिसंज्ञान", "Thinking about one's own thinking", "अपने चिंतन के बारे में सोचना"),
    ("Intrinsic motivation", "आंतरिक अभिप्रेरणा", "Doing a task for its own interest or joy", "कार्य को उसकी अपनी रुचि या आनंद हेतु करना"),
    ("Extrinsic motivation", "बाह्य अभिप्रेरणा", "Doing a task for an outside reward", "बाहरी पुरस्कार हेतु कार्य करना"),
    ("Transfer of learning", "अधिगम का स्थानांतरण", "Using what was learnt in a new situation", "सीखे हुए का नई स्थिति में उपयोग"),
    ("Proactive inhibition", "अग्रलक्षी अवरोध", "Old learning interfering with new learning", "पुराने अधिगम का नए अधिगम में बाधा बनना"),
    ("Retroactive inhibition", "पृष्ठोन्मुखी अवरोध", "New learning interfering with recall of old learning", "नए अधिगम का पुराने के स्मरण में बाधा बनना"),
    ("Divergent thinking", "अपसारी चिंतन", "Producing many different ideas – linked with creativity", "अनेक भिन्न विचार देना – सृजनात्मकता से संबंधित"),
    ("Convergent thinking", "अभिसारी चिंतन", "Arriving at one correct answer", "एक सही उत्तर तक पहुँचना"),
    ("Constructivism", "रचनावाद", "Learners actively build their own knowledge", "सीखने वाले स्वयं सक्रिय रूप से ज्ञान का निर्माण करते हैं"),
    ("Inclusive education", "समावेशी शिक्षा", "All children, including those with disabilities, learn together", "दिव्यांग सहित सभी बच्चे साथ-साथ सीखते हैं"),
    ("Cephalocaudal principle", "शिरःपुच्छीय सिद्धांत", "Development proceeds from head to toe", "विकास सिर से पैर की ओर होता है"),
    ("Proximodistal principle", "निकट-दूर सिद्धांत", "Development proceeds from the centre outwards", "विकास केंद्र से बाहर की ओर होता है"),
    ("Socialisation", "समाजीकरण", "Learning the norms and values of society", "समाज के मानदंड एवं मूल्य सीखना"),
    ("Rote learning", "रटंत अधिगम", "Memorising without understanding", "बिना समझे याद करना"),
    ("Peer tutoring", "सहपाठी शिक्षण", "Students teaching one another", "विद्यार्थियों का एक-दूसरे को पढ़ाना"),
    ("Cooperative learning", "सहयोगात्मक अधिगम", "Small groups working towards a shared goal", "साझा लक्ष्य हेतु छोटे समूहों में कार्य"),
    ("Remedial teaching", "उपचारात्मक शिक्षण", "Teaching that removes specific learning gaps", "विशिष्ट अधिगम कमियाँ दूर करने वाला शिक्षण"),
    ("Enrichment programme", "संवर्धन कार्यक्रम", "Extra challenge for gifted learners", "प्रतिभाशाली विद्यार्थियों हेतु अतिरिक्त चुनौती"),
    ("Portfolio", "पोर्टफ़ोलियो", "A collection of a learner's work over time", "समय के साथ विद्यार्थी के कार्यों का संग्रह"),
    ("Rubric", "रूब्रिक", "Scoring guide with criteria and levels of quality", "मानदंड एवं गुणवत्ता स्तरों वाली अंकन मार्गदर्शिका"),
    ("Anecdotal record", "उपाख्यानात्मक अभिलेख", "Short written notes on observed incidents", "देखी गई घटनाओं के संक्षिप्त लिखित नोट"),
    ("Reliability", "विश्वसनीयता", "Consistency of test scores on repetition", "दोहराने पर परीक्षण अंकों की संगति"),
    ("Validity", "वैधता", "A test measuring what it is meant to measure", "परीक्षण का वही मापना जिसके लिए वह बना है"),
    ("Norm-referenced test", "मानक-संदर्भित परीक्षण", "Compares a learner with other learners", "विद्यार्थी की तुलना अन्य विद्यार्थियों से"),
    ("Criterion-referenced test", "निकष-संदर्भित परीक्षण", "Compares a learner with a fixed standard", "विद्यार्थी की तुलना निश्चित मानक से"),
    ("Achievement test", "उपलब्धि परीक्षण", "Measures what has already been learnt", "जो सीखा जा चुका है उसे मापता है"),
    ("Aptitude test", "अभिक्षमता परीक्षण", "Predicts future ability in a field", "किसी क्षेत्र में भावी योग्यता का पूर्वानुमान"),
    ("Assessment as learning", "अधिगम के रूप में आकलन", "Learners assess and reflect on their own work", "विद्यार्थी स्वयं अपने कार्य का आकलन एवं चिंतन करते हैं"),
    ("Mnemonics", "स्मृति सहायक", "Memory aids such as rhymes or acronyms", "तुकबंदी या संक्षिप्ताक्षर जैसी स्मृति युक्तियाँ"),
    ("Chunking", "खंडीकरण", "Grouping information into meaningful units", "जानकारी को सार्थक इकाइयों में समूहित करना"),
    ("Child-centred education", "बाल-केंद्रित शिक्षा", "Teaching based on the child's needs and interests", "बच्चे की आवश्यकताओं एवं रुचियों पर आधारित शिक्षण"),
    ("Heredity", "वंशानुक्रम", "Traits passed from parents to children", "माता-पिता से बच्चों में आने वाले गुण"),
]

PED_IDEAS = [
    ("Enactive, iconic and symbolic modes of representation", "क्रियात्मक, प्रतिबिंबात्मक एवं प्रतीकात्मक निरूपण", "Jerome Bruner", "जेरोम ब्रूनर"),
    ("More Knowledgeable Other (MKO)", "अधिक जानकार अन्य (MKO)", "Lev Vygotsky", "लेव वाइगोत्स्की"),
    ("Heinz dilemma", "हाइंज़ दुविधा", "Lawrence Kohlberg", "लॉरेंस कोहलबर्ग"),
    ("Bobo doll experiment", "बोबो गुड़िया प्रयोग", "Albert Bandura", "अल्बर्ट बंडूरा"),
    ("Self-efficacy", "आत्म-प्रभावकारिता", "Albert Bandura", "अल्बर्ट बंडूरा"),
    ("Experiment with a dog, bell and food", "कुत्ते, घंटी एवं भोजन वाला प्रयोग", "Ivan Pavlov", "इवान पावलव"),
    ("Experiment with a rat and lever (box)", "चूहे एवं लीवर (बॉक्स) वाला प्रयोग", "B.F. Skinner", "बी.एफ़. स्किनर"),
    ("Puzzle-box experiment with a cat", "बिल्ली पर पहेली-बॉक्स प्रयोग", "E.L. Thorndike", "ई.एल. थॉर्नडाइक"),
    ("Law of effect, readiness and exercise", "प्रभाव, तत्परता एवं अभ्यास का नियम", "E.L. Thorndike", "ई.एल. थॉर्नडाइक"),
    ("Chimpanzee Sultan stacking boxes", "चिंपांज़ी सुल्तान का बक्से जमाना", "Wolfgang Kohler", "वोल्फ़गैंग कोहलर"),
    ("Little Albert experiment", "लिटिल एल्बर्ट प्रयोग", "J.B. Watson", "जे.बी. वाटसन"),
    ("IQ = mental age ÷ chronological age × 100", "बुद्धि लब्धि = मानसिक आयु ÷ वास्तविक आयु × 100", "William Stern", "विलियम स्टर्न"),
    ("Structure of Intellect model", "बौद्धिक संरचना मॉडल", "J.P. Guilford", "जे.पी. गिलफ़र्ड"),
    ("Primary mental abilities", "प्राथमिक मानसिक योग्यताएँ", "L.L. Thurstone", "एल.एल. थर्स्टन"),
    ("Fluid and crystallised intelligence", "तरल एवं ठोस बुद्धि", "Raymond Cattell", "रेमंड कैटेल"),
    ("First psychology laboratory (Leipzig, 1879)", "प्रथम मनोविज्ञान प्रयोगशाला (लाइपज़िग, 1879)", "Wilhelm Wundt", "विल्हेम वुंट"),
    ("Collective unconscious", "सामूहिक अचेतन", "Carl Jung", "कार्ल युंग"),
    ("Individual psychology; inferiority complex", "वैयक्तिक मनोविज्ञान; हीनता ग्रंथि", "Alfred Adler", "अल्फ्रेड एडलर"),
    ("Ecological systems theory", "पारिस्थितिक तंत्र सिद्धांत", "Urie Bronfenbrenner", "यूरी ब्रॉनफ़ेनब्रेनर"),
    ("Meaningful verbal learning; advance organisers", "सार्थक शाब्दिक अधिगम; अग्रिम संगठक", "David Ausubel", "डेविड ऑसुबेल"),
    ("Eight types of learning (conditions of learning)", "अधिगम के आठ प्रकार (अधिगम की दशाएँ)", "Robert Gagne", "रॉबर्ट गेने"),
    ("Field theory; life space", "क्षेत्र सिद्धांत; जीवन-दायरा", "Kurt Lewin", "कर्ट लेविन"),
    ("'Gifts' and 'occupations' for young children", "छोटे बच्चों हेतु 'उपहार' एवं 'व्यापार'", "Friedrich Froebel", "फ्रेडरिक फ्रोबेल"),
    ("Didactic apparatus; training of the senses", "उपदेशात्मक उपकरण; इंद्रिय प्रशिक्षण", "Maria Montessori", "मारिया मॉन्टेसरी"),
    ("'Emile' and negative education", "'एमिल' एवं निषेधात्मक शिक्षा", "Jean-Jacques Rousseau", "ज्याँ-जैक रूसो"),
    ("'Pedagogy of the Oppressed'", "'पेडागोजी ऑफ़ द ऑप्रेस्ड'", "Paulo Freire", "पाउलो फ़्रेरे"),
    ("'Deschooling Society'", "'डीस्कूलिंग सोसाइटी'", "Ivan Illich", "इवान इलिच"),
    ("Psychosexual stages: oral, anal, phallic, latency, genital", "मनोलैंगिक अवस्थाएँ: मुखीय, गुदीय, लैंगिक, अव्यक्त, जननांगीय", "Sigmund Freud", "सिगमंड फ्रायड"),
]

KOHLBERG = [
    ("Punishment and obedience orientation", "दंड एवं आज्ञापालन अभिविन्यास", "Stage 1 – pre-conventional", "अवस्था 1 – पूर्व-परंपरागत"),
    ("Self-interest (instrumental) orientation", "स्व-हित (साधनात्मक) अभिविन्यास", "Stage 2 – pre-conventional", "अवस्था 2 – पूर्व-परंपरागत"),
    ("'Good boy – good girl' orientation", "'अच्छा लड़का – अच्छी लड़की' अभिविन्यास", "Stage 3 – conventional", "अवस्था 3 – परंपरागत"),
    ("Law and order orientation", "क़ानून एवं व्यवस्था अभिविन्यास", "Stage 4 – conventional", "अवस्था 4 – परंपरागत"),
    ("Social contract orientation", "सामाजिक अनुबंध अभिविन्यास", "Stage 5 – post-conventional", "अवस्था 5 – उत्तर-परंपरागत"),
    ("Universal ethical principles", "सार्वभौमिक नैतिक सिद्धांत", "Stage 6 – post-conventional", "अवस्था 6 – उत्तर-परंपरागत"),
]

ERIKSON = [
    ("Trust vs mistrust", "विश्वास बनाम अविश्वास", "Infancy (0–1 year)", "शैशवावस्था (0–1 वर्ष)"),
    ("Autonomy vs shame and doubt", "स्वायत्तता बनाम लज्जा एवं संदेह", "Early childhood (1–3 years)", "प्रारंभिक बाल्यावस्था (1–3 वर्ष)"),
    ("Initiative vs guilt", "पहल बनाम अपराधबोध", "Pre-school (3–6 years)", "पूर्व-विद्यालय (3–6 वर्ष)"),
    ("Industry vs inferiority", "परिश्रम बनाम हीनता", "School age (6–12 years)", "विद्यालय आयु (6–12 वर्ष)"),
    ("Identity vs role confusion", "पहचान बनाम भूमिका भ्रम", "Adolescence", "किशोरावस्था"),
    ("Intimacy vs isolation", "आत्मीयता बनाम अलगाव", "Young adulthood", "युवा प्रौढ़ावस्था"),
    ("Generativity vs stagnation", "उत्पादकता बनाम स्थिरता", "Middle adulthood", "मध्य प्रौढ़ावस्था"),
    ("Integrity vs despair", "संपूर्णता बनाम निराशा", "Old age", "वृद्धावस्था"),
]

GARDNER = [
    ("A poet or writer", "कवि या लेखक", "Linguistic intelligence", "भाषाई बुद्धि"),
    ("A mathematician or scientist", "गणितज्ञ या वैज्ञानिक", "Logical-mathematical intelligence", "तार्किक-गणितीय बुद्धि"),
    ("An architect or painter", "वास्तुकार या चित्रकार", "Spatial intelligence", "स्थानिक बुद्धि"),
    ("A dancer or athlete", "नर्तक या खिलाड़ी", "Bodily-kinaesthetic intelligence", "शारीरिक-गतिक बुद्धि"),
    ("A musician or composer", "संगीतकार", "Musical intelligence", "संगीतात्मक बुद्धि"),
    ("A counsellor or leader", "परामर्शदाता या नेता", "Interpersonal intelligence", "अंतर्वैयक्तिक बुद्धि"),
    ("A person with deep self-understanding", "गहरी आत्म-समझ वाला व्यक्ति", "Intrapersonal intelligence", "अंतःवैयक्तिक बुद्धि"),
    ("A botanist or naturalist", "वनस्पतिशास्त्री या प्रकृतिवादी", "Naturalistic intelligence", "प्रकृतिवादी बुद्धि"),
]

# (question en, hi, answer, wrong, explanation en, hi) – classroom situations.
PED_SCENARIOS = [
    ("A child says the moon is following her as she walks. This shows:", "एक बच्ची कहती है कि चलते समय चाँद उसका पीछा कर रहा है। यह दर्शाता है:",
     ("Animism – pre-operational thinking", "जीववाद – पूर्व-संक्रियात्मक चिंतन"),
     [("Conservation", "संरक्षण"), ("Abstract reasoning", "अमूर्त तर्क"), ("Reversibility", "उत्क्रमणीयता")],
     "Giving life to lifeless things (animism) is typical of the pre-operational stage (2–7 years).", "निर्जीव वस्तुओं को सजीव मानना (जीववाद) पूर्व-संक्रियात्मक अवस्था (2–7 वर्ष) की विशेषता है।"),
    ("A child thinks a tall thin glass holds more water than a short wide glass with the same water. The child has not yet developed:", "बच्चा सोचता है कि लंबे पतले गिलास में छोटे चौड़े गिलास से अधिक पानी है, जबकि पानी बराबर है। बच्चे में अभी विकसित नहीं हुआ है:",
     ("Conservation", "संरक्षण"), [("Object permanence", "वस्तु स्थायित्व"), ("Animism", "जीववाद"), ("Egocentrism", "आत्मकेंद्रितता")],
     "Conservation develops in the concrete operational stage (7–11 years).", "संरक्षण मूर्त संक्रियात्मक अवस्था (7–11 वर्ष) में विकसित होता है।"),
    ("In a constructivist classroom, the teacher's main role is that of a:", "रचनावादी कक्षा में शिक्षक की मुख्य भूमिका होती है:",
     ("Facilitator", "सुविधाप्रदाता"), [("Dictator of facts", "तथ्यों का निर्देशक"), ("Only an examiner", "केवल परीक्षक"), ("Disciplinarian", "अनुशासनकर्ता")],
     "Children construct knowledge; the teacher creates situations and guides.", "बच्चे ज्ञान का निर्माण करते हैं; शिक्षक परिस्थितियाँ बनाकर मार्गदर्शन करता है।"),
    ("A teacher gives a star each time a child completes homework. This is:", "बच्चे के गृहकार्य पूरा करने पर हर बार शिक्षक सितारा देता है। यह है:",
     ("Positive reinforcement", "धनात्मक पुनर्बलन"), [("Negative reinforcement", "ऋणात्मक पुनर्बलन"), ("Punishment", "दंड"), ("Extinction", "विलोपन")],
     "Adding a reward to increase a behaviour is positive reinforcement.", "व्यवहार बढ़ाने हेतु पुरस्कार जोड़ना धनात्मक पुनर्बलन है।"),
    ("A child's errors in mathematics are best seen by the teacher as:", "गणित में बच्चे की त्रुटियों को शिक्षक को सबसे अच्छी तरह देखना चाहिए:",
     ("A window into the child's thinking", "बच्चे के चिंतन को समझने की खिड़की"), [("Signs of carelessness to be punished", "दंडनीय लापरवाही के संकेत"), ("Proof of low intelligence", "कम बुद्धि का प्रमाण"), ("Something to ignore", "उपेक्षा योग्य बात")],
     "Errors show how a child is reasoning and guide the next step of teaching.", "त्रुटियाँ दिखाती हैं कि बच्चा कैसे सोच रहा है और आगे के शिक्षण को दिशा देती हैं।"),
    ("Which of these is the best example of formative assessment?", "इनमें से रचनात्मक आकलन का सबसे अच्छा उदाहरण कौन-सा है?",
     ("Asking questions during a lesson to check understanding", "पाठ के दौरान समझ जाँचने हेतु प्रश्न पूछना"), [("Annual examination", "वार्षिक परीक्षा"), ("Board examination", "बोर्ड परीक्षा"), ("Entrance test", "प्रवेश परीक्षा")],
     "Formative assessment happens during learning and is used to improve it.", "रचनात्मक आकलन अधिगम के दौरान होता है और उसे सुधारने में प्रयुक्त होता है।"),
    ("A gifted child finishes work quickly and gets bored. The teacher should:", "प्रतिभाशाली बच्चा कार्य जल्दी पूरा कर ऊब जाता है। शिक्षक को चाहिए:",
     ("Give enrichment tasks that are more challenging", "अधिक चुनौतीपूर्ण संवर्धन कार्य दे"), [("Make the child repeat the same work", "वही कार्य दोहराने को कहे"), ("Send the child out of class", "कक्षा से बाहर भेज दे"), ("Ignore the child", "बच्चे की उपेक्षा करे")],
     "Gifted learners need enrichment and higher-level challenges.", "प्रतिभाशाली विद्यार्थियों को संवर्धन एवं उच्च स्तरीय चुनौतियाँ चाहिए।"),
    ("A child with dyslexia in a regular class should be helped by:", "सामान्य कक्षा में डिस्लेक्सिया वाले बच्चे की सहायता करनी चाहिए:",
     ("Multi-sensory teaching and extra time", "बहु-इंद्रिय शिक्षण एवं अतिरिक्त समय द्वारा"), [("Sending the child to a separate school", "अलग विद्यालय भेजकर"), ("Making the child repeat the class", "कक्षा दोहरवाकर"), ("Marking the child absent in reading", "पठन में अनुपस्थित दर्ज कर")],
     "Inclusive practice adapts teaching – multi-sensory methods help reading difficulties.", "समावेशी अभ्यास शिक्षण को अनुकूलित करता है – बहु-इंद्रिय विधियाँ पठन कठिनाई में सहायक हैं।"),
    ("According to Vygotsky, a teacher should pitch tasks:", "वाइगोत्स्की के अनुसार शिक्षक को कार्य देने चाहिए:",
     ("Slightly above what the child can do alone", "बच्चे की स्वतंत्र क्षमता से थोड़ा ऊपर"), [("Far beyond the child's ability", "बच्चे की क्षमता से बहुत आगे"), ("Only at what the child already knows", "केवल उतना जितना बच्चा पहले से जानता है"), ("Without any help", "बिना किसी सहायता के")],
     "Learning happens within the Zone of Proximal Development, with support.", "अधिगम समीपस्थ विकास के क्षेत्र में, सहायता के साथ होता है।"),
    ("If a child's mental age is 10 years and real age is 8 years, the IQ is:", "यदि बच्चे की मानसिक आयु 10 वर्ष और वास्तविक आयु 8 वर्ष है, तो बुद्धि लब्धि है:",
     ("125", "125"), [("80", "80"), ("100", "100"), ("120", "120")],
     "IQ = 10 ÷ 8 × 100 = 125.", "बुद्धि लब्धि = 10 ÷ 8 × 100 = 125।"),
    ("Children from different language backgrounds in a class should be seen as:", "कक्षा में विभिन्न भाषा पृष्ठभूमि के बच्चों को देखा जाना चाहिए:",
     ("A resource for learning", "अधिगम के संसाधन के रूप में"), [("A problem for the teacher", "शिक्षक के लिए समस्या के रूप में"), ("A reason to separate them", "उन्हें अलग करने के कारण के रूप में"), ("A barrier to discipline", "अनुशासन में बाधा के रूप में")],
     "Multilingualism is a resource (NCF 2005).", "बहुभाषिकता एक संसाधन है (एनसीएफ़ 2005)।"),
    ("NCF 2005 recommends that learning should be:", "एनसीएफ़ 2005 के अनुसार अधिगम होना चाहिए:",
     ("Connected to life outside the school", "विद्यालय के बाहर के जीवन से जुड़ा"), [("Based mainly on rote memory", "मुख्यतः रटने पर आधारित"), ("Limited to the textbook", "पाठ्यपुस्तक तक सीमित"), ("Judged only by examinations", "केवल परीक्षाओं से आँका गया")],
     "NCF 2005: connect knowledge to life outside school and move away from rote methods.", "एनसीएफ़ 2005: ज्ञान को विद्यालय के बाहर के जीवन से जोड़ें और रटने से दूर हटें।"),
    ("Development of a child is the result of:", "बच्चे का विकास परिणाम है:",
     ("Interaction of heredity and environment", "वंशानुक्रम एवं वातावरण की अंतःक्रिया का"), [("Heredity alone", "केवल वंशानुक्रम का"), ("Environment alone", "केवल वातावरण का"), ("Schooling alone", "केवल विद्यालयी शिक्षा का")],
     "Both nature and nurture work together.", "प्रकृति एवं पोषण दोनों साथ कार्य करते हैं।"),
    ("Which principle says development moves from general to specific responses?", "कौन-सा सिद्धांत कहता है कि विकास सामान्य से विशिष्ट अनुक्रियाओं की ओर होता है?",
     ("Principle of differentiation (general to specific)", "विभेदीकरण का सिद्धांत (सामान्य से विशिष्ट)"), [("Principle of reinforcement", "पुनर्बलन का सिद्धांत"), ("Law of exercise", "अभ्यास का नियम"), ("Principle of extinction", "विलोपन का सिद्धांत")],
     "A baby first moves the whole body, later only the needed part.", "शिशु पहले पूरा शरीर हिलाता है, बाद में केवल आवश्यक अंग।"),
    ("When a child writes a creative story with spelling mistakes, the teacher should first:", "जब बच्चा वर्तनी की त्रुटियों के साथ रचनात्मक कहानी लिखे, तो शिक्षक को पहले:",
     ("Appreciate the ideas, then help with spelling", "विचारों की सराहना करे, फिर वर्तनी में सहायता करे"), [("Mark every spelling error in red", "हर वर्तनी त्रुटि को लाल रंग से चिह्नित करे"), ("Make the child copy the story ten times", "कहानी दस बार लिखवाए"), ("Give zero marks", "शून्य अंक दे")],
     "Expression comes first; accuracy is built with feedback.", "पहले अभिव्यक्ति, फिर प्रतिपुष्टि से शुद्धता।"),
    ("Which type of question best promotes thinking?", "कौन-सा प्रश्न चिंतन को सबसे अधिक बढ़ावा देता है?",
     ("Open-ended questions", "मुक्त-उत्तरीय प्रश्न"), [("Yes/no questions", "हाँ/नहीं वाले प्रश्न"), ("Fill in the blanks from the book", "पुस्तक से रिक्त स्थान"), ("Questions that test only recall", "केवल स्मरण जाँचने वाले प्रश्न")],
     "Open-ended questions allow many answers and reasoning.", "मुक्त-उत्तरीय प्रश्न अनेक उत्तरों एवं तर्क का अवसर देते हैं।"),
    ("The primary agent of a child's socialisation is the:", "बच्चे के समाजीकरण का प्राथमिक अभिकरण है:",
     ("Family", "परिवार"), [("School", "विद्यालय"), ("Media", "मीडिया"), ("Government", "सरकार")],
     "The family is the first and primary agent; school is secondary.", "परिवार प्रथम एवं प्राथमिक अभिकरण है; विद्यालय द्वितीयक है।"),
    ("Learning environmental studies at primary level is most effective when:", "प्राथमिक स्तर पर पर्यावरण अध्ययन सबसे प्रभावी होता है जब:",
     ("It is linked to the child's surroundings and experiences", "उसे बच्चे के परिवेश एवं अनुभवों से जोड़ा जाए"), [("Definitions are memorised", "परिभाषाएँ याद कराई जाएँ"), ("Only the textbook is read aloud", "केवल पाठ्यपुस्तक पढ़कर सुनाई जाए"), ("Tests are given daily", "रोज़ परीक्षा ली जाए")],
     "EVS builds on the child's local environment and experience.", "पर्यावरण अध्ययन बच्चे के स्थानीय परिवेश एवं अनुभव पर आधारित होता है।"),
    ("A student uses 'VIBGYOR' to remember the colours of the rainbow. This is a:", "विद्यार्थी इंद्रधनुष के रंग याद करने हेतु 'VIBGYOR' का प्रयोग करता है। यह है:",
     ("Mnemonic", "स्मृति सहायक युक्ति"), [("Rubric", "रूब्रिक"), ("Portfolio", "पोर्टफ़ोलियो"), ("Anecdotal record", "उपाख्यानात्मक अभिलेख")],
     "Acronyms and rhymes are mnemonic devices.", "संक्षिप्ताक्षर एवं तुकबंदी स्मृति सहायक युक्तियाँ हैं।"),
    ("Physical punishment and mental harassment of children are prohibited under:", "बच्चों को शारीरिक दंड एवं मानसिक उत्पीड़न किसके अंतर्गत निषिद्ध है?",
     ("RTE Act 2009", "आरटीई अधिनियम 2009"), [("Juvenile Justice Act only", "केवल किशोर न्याय अधिनियम"), ("NCF 2005", "एनसीएफ़ 2005"), ("Indian Penal Code only", "केवल भारतीय दंड संहिता")],
     "Section 17 of the RTE Act, 2009.", "आरटीई अधिनियम, 2009 की धारा 17।"),
    ("Adolescence is best described as a period of:", "किशोरावस्था को सबसे अच्छी तरह किस अवधि के रूप में वर्णित किया जाता है?",
     ("Rapid physical change and search for identity", "तीव्र शारीरिक परिवर्तन एवं पहचान की खोज"), [("No emotional change", "कोई संवेगात्मक परिवर्तन नहीं"), ("Complete dependence on parents", "माता-पिता पर पूर्ण निर्भरता"), ("Slowest growth", "सबसे धीमी वृद्धि")],
     "Erikson: identity vs role confusion.", "एरिक्सन: पहचान बनाम भूमिका भ्रम।"),
    ("Group work in class mainly develops:", "कक्षा में समूह कार्य मुख्यतः विकसित करता है:",
     ("Cooperation and social skills", "सहयोग एवं सामाजिक कौशल"), [("Competition only", "केवल प्रतिस्पर्धा"), ("Rote memory", "रटंत स्मृति"), ("Dependence on the teacher", "शिक्षक पर निर्भरता")],
     "Cooperative learning builds communication and teamwork.", "सहयोगात्मक अधिगम संवाद एवं टीम भावना बढ़ाता है।"),
]

# ----------------------------------------------------------------- History --
BATTLE_YEARS = [
    ("First Battle of Tarain", "तराइन का प्रथम युद्ध", "1191", "1191"),
    ("Second Battle of Tarain", "तराइन का द्वितीय युद्ध", "1192", "1192"),
    ("First Battle of Panipat", "पानीपत का प्रथम युद्ध", "1526", "1526"),
    ("Battle of Khanwa", "खानवा का युद्ध", "1527", "1527"),
    ("Second Battle of Panipat", "पानीपत का द्वितीय युद्ध", "1556", "1556"),
    ("Battle of Talikota", "तालीकोटा का युद्ध", "1565", "1565"),
    ("Battle of Haldighati", "हल्दीघाटी का युद्ध", "1576", "1576"),
    ("Battle of Plassey", "प्लासी का युद्ध", "1757", "1757"),
    ("Battle of Wandiwash", "वांडीवाश का युद्ध", "1760", "1760"),
    ("Third Battle of Panipat", "पानीपत का तृतीय युद्ध", "1761", "1761"),
    ("Battle of Buxar", "बक्सर का युद्ध", "1764", "1764"),
]
BATTLE_SIDES = [
    ("First Battle of Tarain", "तराइन का प्रथम युद्ध", "Prithviraj Chauhan defeated Muhammad Ghori", "पृथ्वीराज चौहान ने मुहम्मद ग़ोरी को हराया"),
    ("Second Battle of Tarain", "तराइन का द्वितीय युद्ध", "Muhammad Ghori defeated Prithviraj Chauhan", "मुहम्मद ग़ोरी ने पृथ्वीराज चौहान को हराया"),
    ("First Battle of Panipat", "पानीपत का प्रथम युद्ध", "Babur defeated Ibrahim Lodi", "बाबर ने इब्राहिम लोदी को हराया"),
    ("Battle of Khanwa", "खानवा का युद्ध", "Babur defeated Rana Sanga", "बाबर ने राणा साँगा को हराया"),
    ("Second Battle of Panipat", "पानीपत का द्वितीय युद्ध", "Akbar's forces defeated Hemu", "अकबर की सेना ने हेमू को हराया"),
    ("Battle of Talikota", "तालीकोटा का युद्ध", "Deccan Sultanates defeated Vijayanagara", "दक्कन सल्तनतों ने विजयनगर को हराया"),
    ("Battle of Plassey", "प्लासी का युद्ध", "Robert Clive defeated Siraj-ud-Daulah", "रॉबर्ट क्लाइव ने सिराजुद्दौला को हराया"),
    ("Third Battle of Panipat", "पानीपत का तृतीय युद्ध", "Ahmad Shah Abdali defeated the Marathas", "अहमद शाह अब्दाली ने मराठों को हराया"),
    ("Battle of Buxar", "बक्सर का युद्ध", "British defeated Mir Qasim, Shuja-ud-Daula and Shah Alam II", "अंग्रेज़ों ने मीर क़ासिम, शुजाउद्दौला एवं शाह आलम द्वितीय को हराया"),
    ("Battle of Wandiwash", "वांडीवाश का युद्ध", "British defeated the French", "अंग्रेज़ों ने फ़्रांसीसियों को हराया"),
]
BOOKS = [
    ("Arthashastra", "अर्थशास्त्र", "Kautilya (Chanakya)", "कौटिल्य (चाणक्य)"),
    ("Indica", "इंडिका", "Megasthenes", "मेगस्थनीज़"),
    ("Harshacharita", "हर्षचरित", "Banabhatta", "बाणभट्ट"),
    ("Rajatarangini", "राजतरंगिणी", "Kalhana", "कल्हण"),
    ("Mudrarakshasa", "मुद्राराक्षस", "Vishakhadatta", "विशाखदत्त"),
    ("Ain-i-Akbari", "आइन-ए-अकबरी", "Abul Fazl", "अबुल फ़ज़ल"),
    ("Tuzuk-i-Baburi (Baburnama)", "तुज़ुक-ए-बाबरी (बाबरनामा)", "Babur", "बाबर"),
    ("Kitab-ul-Hind", "किताब-उल-हिंद", "Al-Biruni", "अल-बिरूनी"),
    ("Rihla", "रिहला", "Ibn Battuta", "इब्न बतूता"),
    ("Prithviraj Raso", "पृथ्वीराज रासो", "Chand Bardai", "चंदबरदाई"),
    ("Gitanjali", "गीतांजलि", "Rabindranath Tagore", "रवींद्रनाथ टैगोर"),
    ("The Discovery of India", "द डिस्कवरी ऑफ़ इंडिया", "Jawaharlal Nehru", "जवाहरलाल नेहरू"),
    ("Hind Swaraj", "हिंद स्वराज", "Mahatma Gandhi", "महात्मा गांधी"),
    ("Gita Rahasya", "गीता रहस्य", "Bal Gangadhar Tilak", "बाल गंगाधर तिलक"),
    ("Poverty and Un-British Rule in India", "पॉवर्टी एंड अन-ब्रिटिश रूल इन इंडिया", "Dadabhai Naoroji", "दादाभाई नौरोजी"),
    ("Anandamath", "आनंदमठ", "Bankim Chandra Chattopadhyay", "बंकिमचंद्र चट्टोपाध्याय"),
    ("Annihilation of Caste", "एनिहिलेशन ऑफ़ कास्ट", "B.R. Ambedkar", "बी.आर. आंबेडकर"),
]
PAPERS = [
    ("Kesari", "केसरी", "Bal Gangadhar Tilak", "बाल गंगाधर तिलक"),
    ("Young India", "यंग इंडिया", "Mahatma Gandhi", "महात्मा गांधी"),
    ("Al-Hilal", "अल-हिलाल", "Maulana Abul Kalam Azad", "मौलाना अबुल कलाम आज़ाद"),
    ("Bengal Gazette (first newspaper of India, 1780)", "बंगाल गज़ट (भारत का पहला समाचार पत्र, 1780)", "James Augustus Hicky", "जेम्स ऑगस्टस हिकी"),
    ("New India", "न्यू इंडिया", "Annie Besant", "एनी बेसेंट"),
    ("Comrade", "कॉमरेड", "Mohammad Ali", "मोहम्मद अली"),
    ("Mook Nayak", "मूकनायक", "B.R. Ambedkar", "बी.आर. आंबेडकर"),
]
GOVERNORS = [
    ("Warren Hastings", "वारेन हेस्टिंग्स", "First Governor-General of Bengal (1773)", "बंगाल के प्रथम गवर्नर-जनरल (1773)"),
    ("Lord Cornwallis", "लॉर्ड कॉर्नवालिस", "Permanent Settlement of Bengal (1793)", "बंगाल का स्थायी बंदोबस्त (1793)"),
    ("Lord Wellesley", "लॉर्ड वेलेज़ली", "Subsidiary Alliance", "सहायक संधि"),
    ("Lord William Bentinck", "लॉर्ड विलियम बेंटिंक", "Abolition of Sati (1829)", "सती प्रथा का उन्मूलन (1829)"),
    ("Lord Dalhousie", "लॉर्ड डलहौज़ी", "Doctrine of Lapse", "व्यपगत का सिद्धांत"),
    ("Lord Canning", "लॉर्ड कैनिंग", "Last Governor-General and first Viceroy (1858)", "अंतिम गवर्नर-जनरल एवं प्रथम वायसराय (1858)"),
    ("Lord Lytton", "लॉर्ड लिटन", "Vernacular Press Act (1878)", "वर्नाक्युलर प्रेस एक्ट (1878)"),
    ("Lord Ripon", "लॉर्ड रिपन", "Local self-government resolution (1882)", "स्थानीय स्वशासन प्रस्ताव (1882)"),
    ("Lord Curzon", "लॉर्ड कर्ज़न", "Partition of Bengal (1905)", "बंगाल विभाजन (1905)"),
    ("Lord Irwin", "लॉर्ड इरविन", "Gandhi–Irwin Pact (1931)", "गांधी–इरविन समझौता (1931)"),
    ("Lord Mountbatten", "लॉर्ड माउंटबेटन", "Last Viceroy; partition plan of 3 June 1947", "अंतिम वायसराय; 3 जून 1947 की विभाजन योजना"),
]
INC = [
    ("1885, Bombay", "1885, बंबई", "First session – president W.C. Bonnerjee", "प्रथम अधिवेशन – अध्यक्ष डब्ल्यू.सी. बनर्जी"),
    ("1907, Surat", "1907, सूरत", "Split between Moderates and Extremists", "नरमपंथियों एवं गरमपंथियों में विभाजन"),
    ("1916, Lucknow", "1916, लखनऊ", "Congress–League pact; Moderates and Extremists reunite", "कांग्रेस–लीग समझौता; नरम एवं गरम दल का पुनर्मिलन"),
    ("1917, Calcutta", "1917, कलकत्ता", "Annie Besant – first woman president", "एनी बेसेंट – प्रथम महिला अध्यक्ष"),
    ("1925, Kanpur", "1925, कानपुर", "Sarojini Naidu – first Indian woman president", "सरोजिनी नायडू – प्रथम भारतीय महिला अध्यक्ष"),
    ("1929, Lahore", "1929, लाहौर", "Purna Swaraj resolution under Nehru", "नेहरू के नेतृत्व में पूर्ण स्वराज प्रस्ताव"),
    ("1931, Karachi", "1931, कराची", "Resolution on Fundamental Rights – president Sardar Patel", "मौलिक अधिकारों पर प्रस्ताव – अध्यक्ष सरदार पटेल"),
]

# ------------------------------------------------------------------ Polity --
BODY_ARTICLES = [
    ("Election Commission", "निर्वाचन आयोग", "Article 324", "अनुच्छेद 324"),
    ("Union Public Service Commission", "संघ लोक सेवा आयोग", "Article 315", "अनुच्छेद 315"),
    ("Comptroller and Auditor General", "नियंत्रक एवं महालेखा परीक्षक", "Article 148", "अनुच्छेद 148"),
    ("Attorney General of India", "भारत के महान्यायवादी", "Article 76", "अनुच्छेद 76"),
    ("Finance Commission", "वित्त आयोग", "Article 280", "अनुच्छेद 280"),
    ("GST Council", "जीएसटी परिषद", "Article 279A", "अनुच्छेद 279A"),
    ("National Commission for Scheduled Castes", "राष्ट्रीय अनुसूचित जाति आयोग", "Article 338", "अनुच्छेद 338"),
    ("National Commission for Scheduled Tribes", "राष्ट्रीय अनुसूचित जनजाति आयोग", "Article 338A", "अनुच्छेद 338A"),
    ("Advocate General of a state", "राज्य के महाधिवक्ता", "Article 165", "अनुच्छेद 165"),
    ("Inter-State Council", "अंतर-राज्य परिषद", "Article 263", "अनुच्छेद 263"),
    ("State Public Service Commission", "राज्य लोक सेवा आयोग", "Article 315", "अनुच्छेद 315"),
    ("Money Bill definition", "धन विधेयक की परिभाषा", "Article 110", "अनुच्छेद 110"),
    ("Joint sitting of Parliament", "संसद की संयुक्त बैठक", "Article 108", "अनुच्छेद 108"),
    ("President's power to grant pardon", "राष्ट्रपति की क्षमादान शक्ति", "Article 72", "अनुच्छेद 72"),
    ("Ordinance by the President", "राष्ट्रपति द्वारा अध्यादेश", "Article 123", "अनुच्छेद 123"),
    ("National emergency", "राष्ट्रीय आपातकाल", "Article 352", "अनुच्छेद 352"),
    ("President's rule in a state", "राज्य में राष्ट्रपति शासन", "Article 356", "अनुच्छेद 356"),
    ("Financial emergency", "वित्तीय आपातकाल", "Article 360", "अनुच्छेद 360"),
    ("Amendment of the Constitution", "संविधान संशोधन", "Article 368", "अनुच्छेद 368"),
]
WRITS = [
    ("Habeas corpus", "बंदी प्रत्यक्षीकरण", "Produce a detained person before the court", "हिरासत में लिए व्यक्ति को न्यायालय के समक्ष प्रस्तुत करना"),
    ("Mandamus", "परमादेश", "Order a public official to perform a duty", "सार्वजनिक अधिकारी को कर्तव्य निभाने का आदेश"),
    ("Prohibition", "प्रतिषेध", "Stop a lower court from going beyond its jurisdiction", "निचली अदालत को अधिकार क्षेत्र से बाहर जाने से रोकना"),
    ("Certiorari", "उत्प्रेषण", "Quash an order already passed by a lower court", "निचली अदालत द्वारा पारित आदेश को रद्द करना"),
    ("Quo warranto", "अधिकार पृच्छा", "Ask by what authority a person holds a public office", "पूछना कि व्यक्ति किस अधिकार से सार्वजनिक पद पर है"),
]
FIRSTS = [
    ("First President of India", "भारत के प्रथम राष्ट्रपति", "Dr. Rajendra Prasad", "डॉ. राजेंद्र प्रसाद"),
    ("First Vice-President of India", "भारत के प्रथम उपराष्ट्रपति", "Dr. S. Radhakrishnan", "डॉ. एस. राधाकृष्णन"),
    ("First Prime Minister of India", "भारत के प्रथम प्रधानमंत्री", "Jawaharlal Nehru", "जवाहरलाल नेहरू"),
    ("First Chief Justice of India", "भारत के प्रथम मुख्य न्यायाधीश", "H.J. Kania", "एच.जे. कानिया"),
    ("First Chief Election Commissioner", "प्रथम मुख्य निर्वाचन आयुक्त", "Sukumar Sen", "सुकुमार सेन"),
    ("First Speaker of the Lok Sabha", "लोक सभा के प्रथम अध्यक्ष", "G.V. Mavalankar", "जी.वी. मावलंकर"),
    ("First woman President of India", "भारत की प्रथम महिला राष्ट्रपति", "Pratibha Patil", "प्रतिभा पाटिल"),
    ("First woman Prime Minister of India", "भारत की प्रथम महिला प्रधानमंत्री", "Indira Gandhi", "इंदिरा गांधी"),
    ("Chairman of the Drafting Committee", "प्रारूप समिति के अध्यक्ष", "Dr. B.R. Ambedkar", "डॉ. बी.आर. आंबेडकर"),
    ("Temporary president of the Constituent Assembly", "संविधान सभा के अस्थायी अध्यक्ष", "Dr. Sachchidananda Sinha", "डॉ. सच्चिदानंद सिन्हा"),
    ("First Governor of Uttarakhand", "उत्तराखंड के प्रथम राज्यपाल", "Surjit Singh Barnala", "सुरजीत सिंह बरनाला"),
    ("First Chief Minister of Uttarakhand", "उत्तराखंड के प्रथम मुख्यमंत्री", "Nityanand Swami", "नित्यानंद स्वामी"),
]


def pedagogy(bank, rng):
    bank.area = "pe_theorists"
    bank.pairs(rng, PED_CONCEPTS, "'{a}' means:", "'{ah}' का अर्थ है:", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, PED_CONCEPTS, "Which term means: {b}?", "किस पद का अर्थ है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.pairs(rng, PED_IDEAS, "{a} – this is associated with:", "{ah} – यह किससे संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, PED_IDEAS, "Which of these is associated with {b}?", "इनमें से कौन {bh} से संबंधित है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, KOHLBERG, "In Kohlberg's theory, '{a}' is:", "कोहलबर्ग के सिद्धांत में '{ah}' है:", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, KOHLBERG, "Which Kohlberg orientation is {b}?", "कोहलबर्ग का कौन-सा अभिविन्यास {bh} है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, ERIKSON, "Erikson's crisis '{a}' belongs to:", "एरिक्सन का संकट '{ah}' किस अवस्था का है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, ERIKSON, "According to Erikson, the crisis of {b} is:", "एरिक्सन के अनुसार {bh} का संकट है:", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, GARDNER, "In Gardner's theory, {a} is likely to be strong in:", "गार्डनर के सिद्धांत में {ah} में प्रबल होने की संभावना है:", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "pe_methods"
    for q_en, q_hi, ans, wrong, e_en, e_hi in PED_SCENARIOS:
        bank.add(rng, q_en, q_hi, ans, wrong, e_en, e_hi, difficulty=2)
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("ped_more", "Fact file: key terms, stages & thinkers", "तथ्य संग्रह: मुख्य पद, अवस्थाएँ एवं विचारक", [
        ("Key terms", "मुख्य पद", [H("Term", "पद"), H("Meaning", "अर्थ")], PED_CONCEPTS),
        ("Ideas and thinkers", "विचार एवं विचारक", [H("Idea / experiment", "विचार / प्रयोग"), H("Thinker", "विचारक")], PED_IDEAS),
        ("Kohlberg's moral stages", "कोहलबर्ग की नैतिक अवस्थाएँ", [H("Orientation", "अभिविन्यास"), H("Stage", "अवस्था")], KOHLBERG),
        ("Erikson's stages", "एरिक्सन की अवस्थाएँ", [H("Crisis", "संकट"), H("Age", "आयु")], ERIKSON),
        ("Gardner's multiple intelligences", "गार्डनर की बहुबुद्धि", [H("Example", "उदाहरण"), H("Intelligence", "बुद्धि")], GARDNER),
    ])


def history(bank, rng):
    bank.area = "h_events"
    bank.pairs(rng, BATTLE_YEARS, "In which year was the {a} fought?", "{ah} किस वर्ष लड़ा गया?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, BATTLE_YEARS, "Which battle was fought in {b}?", "{bh} में कौन-सा युद्ध लड़ा गया?", "{a} – {b}.", "{ah} – {bh}।")
    bank.pairs(rng, BATTLE_SIDES, "What was the result of the {a}?", "{ah} का परिणाम क्या रहा?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = "h_people"
    bank.pairs(rng, BOOKS, "Who wrote '{a}'?", "'{ah}' किसने लिखी?", "'{a}' – {b}.", "'{ah}' – {bh}।")
    bank.reverse_pairs(rng, BOOKS, "Which book was written by {b}?", "{bh} ने कौन-सी पुस्तक लिखी?", "'{a}' – {b}.", "'{ah}' – {bh}।")
    bank.pairs(rng, PAPERS, "Who started the newspaper/journal '{a}'?", "समाचार पत्र/पत्रिका '{ah}' किसने शुरू की?", "'{a}' – {b}.", "'{ah}' – {bh}।")
    bank.pairs(rng, GOVERNORS, "{a} is associated with:", "{ah} किससे संबंधित हैं?", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, GOVERNORS, "Who was in office for this: {b}?", "यह किसके कार्यकाल में हुआ: {bh}?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "h_events"
    bank.pairs(rng, INC, "The Congress session of {a} is known for:", "{ah} का कांग्रेस अधिवेशन किसके लिए प्रसिद्ध है?", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, INC, "Which Congress session is known for: {b}?", "कौन-सा कांग्रेस अधिवेशन इसके लिए प्रसिद्ध है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("history_more", "Fact file: battles, books & governors", "तथ्य संग्रह: युद्ध, पुस्तकें एवं गवर्नर", [
        ("Battles and years", "युद्ध एवं वर्ष", [H("Battle", "युद्ध"), H("Year", "वर्ष")], BATTLE_YEARS),
        ("Who won", "किसने जीता", [H("Battle", "युद्ध"), H("Result", "परिणाम")], BATTLE_SIDES),
        ("Books and authors", "पुस्तकें एवं लेखक", [H("Book", "पुस्तक"), H("Author", "लेखक")], BOOKS),
        ("Newspapers and founders", "समाचार पत्र एवं संस्थापक", [H("Paper", "पत्र"), H("Founder", "संस्थापक")], PAPERS),
        ("Governors-General and Viceroys", "गवर्नर-जनरल एवं वायसराय", [H("Name", "नाम"), H("Known for", "प्रसिद्धि")], GOVERNORS),
        ("Congress sessions", "कांग्रेस अधिवेशन", [H("Session", "अधिवेशन"), H("Importance", "महत्त्व")], INC),
    ])


def polity(bank, rng):
    bank.area = "p_articles"
    bank.pairs(rng, BODY_ARTICLES, "Which Article provides for the {a}?", "{ah} का प्रावधान किस अनुच्छेद में है?", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = "p_facts"
    bank.pairs(rng, WRITS, "The writ of '{a}' is issued to:", "'{ah}' रिट किसलिए जारी की जाती है?", "{a}: {b}.", "{ah}: {bh}।")
    bank.reverse_pairs(rng, WRITS, "Which writ is issued to {b}?", "कौन-सी रिट इसके लिए जारी की जाती है: {bh}?", "{a}: {b}.", "{ah}: {bh}।")
    bank.area = "p_bodies"
    bank.pairs(rng, FIRSTS, "{a}:", "{ah}:", "{a} – {b}.", "{ah} – {bh}।")
    bank.reverse_pairs(rng, FIRSTS, "{b} was the:", "{bh} थे/थीं:", "{a} – {b}.", "{ah} – {bh}।")
    bank.area = None
    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("polity_more", "Fact file: bodies, writs & firsts", "तथ्य संग्रह: निकाय, रिट एवं प्रथम", [
        ("Bodies and Articles", "निकाय एवं अनुच्छेद", [H("Body / provision", "निकाय / प्रावधान"), H("Article", "अनुच्छेद")], BODY_ARTICLES),
        ("Writs (Articles 32 and 226)", "रिट (अनुच्छेद 32 एवं 226)", [H("Writ", "रिट"), H("Purpose", "उद्देश्य")], WRITS),
        ("Firsts", "प्रथम", [H("Office", "पद"), H("Person", "व्यक्ति")], FIRSTS),
    ])
