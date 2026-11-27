"""Child development and pedagogy from fact tables."""
from . import more_ped_hist_pol
from . import round3_ped_sci_comp
from . import round4_topup
from .common import Bank, new_rng

THEORISTS = [
    ("Jean Piaget", "जीन पियाजे", "Stages of cognitive development", "संज्ञानात्मक विकास की अवस्थाएँ"),
    ("Lev Vygotsky", "लेव वाइगोत्स्की", "Zone of Proximal Development; social constructivism", "समीपस्थ विकास का क्षेत्र; सामाजिक रचनावाद"),
    ("Lawrence Kohlberg", "लॉरेंस कोहलबर्ग", "Stages of moral development", "नैतिक विकास की अवस्थाएँ"),
    ("Ivan Pavlov", "इवान पावलव", "Classical conditioning", "शास्त्रीय अनुबंधन"),
    ("B.F. Skinner", "बी.एफ़. स्किनर", "Operant conditioning; reinforcement", "क्रिया-प्रसूत अनुबंधन; पुनर्बलन"),
    ("E.L. Thorndike", "ई.एल. थॉर्नडाइक", "Trial-and-error learning; laws of learning", "प्रयास एवं त्रुटि अधिगम; अधिगम के नियम"),
    ("Wolfgang Kohler", "वोल्फ़गैंग कोहलर", "Insight learning (Gestalt)", "अंतर्दृष्टि अधिगम (गेस्टाल्ट)"),
    ("Albert Bandura", "अल्बर्ट बंडूरा", "Social / observational learning", "सामाजिक / अवलोकन अधिगम"),
    ("Jerome Bruner", "जेरोम ब्रूनर", "Discovery learning; spiral curriculum", "खोज अधिगम; सर्पिल पाठ्यक्रम"),
    ("Howard Gardner", "हावर्ड गार्डनर", "Multiple intelligences", "बहुबुद्धि सिद्धांत"),
    ("Charles Spearman", "चार्ल्स स्पीयरमैन", "Two-factor theory of intelligence", "बुद्धि का द्वि-कारक सिद्धांत"),
    ("Robert Sternberg", "रॉबर्ट स्टर्नबर्ग", "Triarchic theory of intelligence", "बुद्धि का त्रितंत्र सिद्धांत"),
    ("Daniel Goleman", "डेनियल गोलमैन", "Emotional intelligence", "संवेगात्मक बुद्धि"),
    ("Abraham Maslow", "अब्राहम मास्लो", "Hierarchy of needs", "आवश्यकता पदानुक्रम"),
    ("Erik Erikson", "एरिक एरिक्सन", "Psychosocial stages of development", "मनोसामाजिक विकास की अवस्थाएँ"),
    ("Sigmund Freud", "सिगमंड फ्रायड", "Id, ego and superego", "इड, ईगो एवं सुपर ईगो"),
    ("Noam Chomsky", "नोम चॉम्स्की", "Language Acquisition Device", "भाषा अर्जन उपकरण"),
    ("John Dewey", "जॉन ड्यूई", "Learning by doing", "करके सीखना"),
    ("Hermann Ebbinghaus", "हरमन एबिंगहॉस", "Forgetting curve", "विस्मरण वक्र"),
    ("Alfred Binet", "अल्फ्रेड बिने", "First intelligence test", "पहला बुद्धि परीक्षण"),
    ("Benjamin Bloom", "बेंजामिन ब्लूम", "Taxonomy of educational objectives", "शैक्षिक उद्देश्यों का वर्गीकरण"),
    ("Stanley Hall", "स्टैनली हॉल", "Adolescence as 'stress and storm'", "किशोरावस्था 'तूफ़ान एवं तनाव' की अवस्था"),
    ("Carl Jung", "कार्ल युंग", "Introvert and extrovert personality types", "अंतर्मुखी एवं बहिर्मुखी व्यक्तित्व"),
]

METHODS = [("Project method", "प्रोजेक्ट विधि", "W.H. Kilpatrick", "डब्ल्यू.एच. किलपैट्रिक"), ("Heuristic method", "ह्यूरिस्टिक विधि", "H.E. Armstrong", "एच.ई. आर्मस्ट्रांग"),
           ("Kindergarten", "किंडरगार्टन", "Friedrich Froebel", "फ्रेडरिक फ्रोबेल"), ("Montessori method", "मॉन्टेसरी पद्धति", "Maria Montessori", "मारिया मॉन्टेसरी"),
           ("Dalton plan", "डाल्टन योजना", "Helen Parkhurst", "हेलेन पार्कहर्स्ट"), ("Basic education (Nai Talim)", "बेसिक शिक्षा (नई तालीम)", "Mahatma Gandhi", "महात्मा गांधी")]

PIAGET = [("Sensorimotor", "संवेदी-गामक", "0–2 years; object permanence", "0–2 वर्ष; वस्तु स्थायित्व"),
          ("Pre-operational", "पूर्व-संक्रियात्मक", "2–7 years; egocentrism", "2–7 वर्ष; आत्मकेंद्रितता"),
          ("Concrete operational", "मूर्त संक्रियात्मक", "7–11 years; conservation", "7–11 वर्ष; संरक्षण"),
          ("Formal operational", "औपचारिक संक्रियात्मक", "11+ years; abstract thinking", "11+ वर्ष; अमूर्त चिंतन")]

DIFFICULTIES = [("Dyslexia", "डिस्लेक्सिया", "Reading", "पढ़ना"), ("Dysgraphia", "डिस्ग्राफ़िया", "Writing", "लिखना"),
                ("Dyscalculia", "डिस्कैलकुलिया", "Mathematics", "गणित"), ("Dyspraxia", "डिस्प्रैक्सिया", "Movement and coordination", "गति एवं समन्वय"),
                ("ADHD", "ADHD", "Attention and hyperactivity", "ध्यान एवं अति-सक्रियता")]

POLICY = [("RTE Act – age group", "आरटीई अधिनियम – आयु वर्ग", "6–14 years", "6–14 वर्ष"),
          ("RTE – seats for disadvantaged children in private schools", "आरटीई – निजी विद्यालयों में वंचित बच्चों हेतु सीटें", "25%", "25%"),
          ("RTE section banning physical punishment", "शारीरिक दंड निषेध की आरटीई धारा", "Section 17", "धारा 17"),
          ("Pupil-teacher ratio at primary level (RTE)", "प्राथमिक स्तर पर छात्र-शिक्षक अनुपात (आरटीई)", "30 : 1", "30 : 1"),
          ("Pupil-teacher ratio at upper-primary level (RTE)", "उच्च प्राथमिक स्तर पर छात्र-शिक्षक अनुपात (आरटीई)", "35 : 1", "35 : 1"),
          ("School structure under NEP 2020", "राष्ट्रीय शिक्षा नीति 2020 का विद्यालयी ढाँचा", "5 + 3 + 3 + 4", "5 + 3 + 3 + 4"),
          ("Disabilities recognised by the RPwD Act 2016", "दिव्यांगजन अधिकार अधिनियम 2016 में मान्य दिव्यांगताएँ", "21", "21"),
          ("Highest level of revised Bloom's taxonomy", "संशोधित ब्लूम वर्गीकरण का सर्वोच्च स्तर", "Creating", "सृजन"),
          ("Top of Maslow's hierarchy", "मास्लो पदानुक्रम का शीर्ष", "Self-actualisation", "आत्म-सिद्धि"),
          ("Mission for foundational literacy and numeracy (2021)", "आधारभूत साक्षरता एवं संख्या ज्ञान मिशन (2021)", "NIPUN Bharat", "निपुण भारत")]

ASSESS = [("Formative assessment", "रचनात्मक आकलन", "During learning, to improve teaching", "अधिगम के दौरान, शिक्षण सुधार हेतु"),
          ("Summative assessment", "योगात्मक आकलन", "At the end of a unit or term", "इकाई या सत्र के अंत में"),
          ("Diagnostic assessment", "नैदानिक आकलन", "Finds the cause of a learning difficulty", "अधिगम कठिनाई का कारण खोजना"),
          ("CCE", "CCE", "Continuous and Comprehensive Evaluation", "सतत एवं व्यापक मूल्यांकन")]


def build():
    rng = new_rng("pedagogy")
    bank = Bank("pedagogy", "gped")
    bank.area = "pe_theorists"
    bank.pairs(rng, THEORISTS, "{a} is associated with:", "{ah} किससे संबंधित हैं?")
    bank.area = "pe_theorists"
    bank.reverse_pairs(rng, THEORISTS, "Who gave this idea: {b}?", "यह विचार किसने दिया: {bh}?")
    bank.area = "pe_methods"
    bank.pairs(rng, METHODS, "The {a} is associated with:", "{ah} किससे संबंधित है?")
    bank.area = "pe_theorists"
    bank.pairs(rng, PIAGET, "Piaget's {a} stage is:", "पियाजे की {ah} अवस्था:")
    bank.area = "pe_theorists"
    bank.reverse_pairs(rng, PIAGET, "Which Piaget stage: {b}?", "पियाजे की कौन-सी अवस्था: {bh}?")
    bank.area = "pe_diff"
    bank.pairs(rng, DIFFICULTIES, "{a} is a difficulty related to:", "{ah} किससे संबंधित कठिनाई है?")
    bank.area = "pe_policy"
    bank.pairs(rng, POLICY, "{a}:", "{ah}:")
    bank.area = "pe_policy"
    bank.pairs(rng, ASSESS, "{a} is:", "{ah} क्या है?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("ped_tables", "Fact file: thinkers, methods & policies", "तथ्य संग्रह: विचारक, विधियाँ एवं नीतियाँ", [
        ("Thinkers and their ideas", "विचारक एवं उनके विचार", [H("Thinker", "विचारक"), H("Idea", "विचार")], THEORISTS),
        ("Teaching methods", "शिक्षण विधियाँ", [H("Method", "विधि"), H("Associated with", "संबंधित")], METHODS),
        ("Piaget's stages", "पियाजे की अवस्थाएँ", [H("Stage", "अवस्था"), H("Age and key feature", "आयु एवं मुख्य विशेषता")], PIAGET),
        ("Learning difficulties", "अधिगम कठिनाइयाँ", [H("Difficulty", "कठिनाई"), H("Area", "क्षेत्र")], DIFFICULTIES),
        ("Laws, policies and numbers", "कानून, नीतियाँ एवं संख्याएँ", [H("Item", "विषय"), H("Answer", "उत्तर")], POLICY),
        ("Types of assessment", "आकलन के प्रकार", [H("Type", "प्रकार"), H("Meaning", "अर्थ")], ASSESS),
    ])
    more_ped_hist_pol.pedagogy(bank, rng)
    round3_ped_sci_comp.pedagogy(bank, rng)
    round4_topup.pedagogy(bank, rng)
    return bank
