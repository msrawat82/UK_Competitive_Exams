"""Indian history from fact tables."""
from . import more_ped_hist_pol
from . import round3_hist_pol_env
from .common import Bank, new_rng

EVENTS = [
    ("Muhammad bin Qasim conquers Sindh", "मुहम्मद बिन क़ासिम की सिंध विजय", "712"), ("Second Battle of Tarain", "तराइन का दूसरा युद्ध", "1192"),
    ("Start of the Delhi Sultanate", "दिल्ली सल्तनत की शुरुआत", "1206"), ("Founding of Vijayanagara", "विजयनगर की स्थापना", "1336"),
    ("Vasco da Gama reaches Calicut", "वास्को डी गामा कालीकट पहुँचा", "1498"), ("First Battle of Panipat", "पानीपत का प्रथम युद्ध", "1526"),
    ("Second Battle of Panipat", "पानीपत का द्वितीय युद्ध", "1556"), ("Battle of Talikota", "तालीकोटा का युद्ध", "1565"),
    ("Battle of Haldighati", "हल्दीघाटी का युद्ध", "1576"), ("English East India Company founded", "अंग्रेज़ी ईस्ट इंडिया कंपनी की स्थापना", "1600"),
    ("Shivaji's coronation", "शिवाजी का राज्याभिषेक", "1674"), ("Founding of the Khalsa", "खालसा की स्थापना", "1699"),
    ("Battle of Plassey", "प्लासी का युद्ध", "1757"), ("Third Battle of Panipat", "पानीपत का तृतीय युद्ध", "1761"),
    ("Battle of Buxar", "बक्सर का युद्ध", "1764"), ("Permanent Settlement", "स्थायी बंदोबस्त", "1793"),
    ("Abolition of Sati", "सती प्रथा का अंत", "1829"), ("First railway line (Bombay–Thane)", "पहली रेल लाइन (बंबई–ठाणे)", "1853"),
    ("Hindu Widow Remarriage Act", "हिंदू विधवा पुनर्विवाह अधिनियम", "1856"), ("Revolt begins at Meerut", "मेरठ से विद्रोह आरंभ", "1857"),
    ("Founding of the Indian National Congress", "भारतीय राष्ट्रीय कांग्रेस की स्थापना", "1885"), ("Partition of Bengal", "बंगाल विभाजन", "1905"),
    ("Founding of the Muslim League", "मुस्लिम लीग की स्थापना", "1906"), ("Surat split of the Congress", "कांग्रेस का सूरत विभाजन", "1907"),
    ("Capital shifted from Calcutta to Delhi", "राजधानी कलकत्ता से दिल्ली", "1911"), ("Lucknow Pact", "लखनऊ समझौता", "1916"),
    ("Champaran Satyagraha", "चंपारण सत्याग्रह", "1917"), ("Jallianwala Bagh massacre", "जलियाँवाला बाग हत्याकांड", "1919"),
    ("Non-Cooperation Movement begins", "असहयोग आंदोलन आरंभ", "1920"), ("Chauri Chaura incident", "चौरी चौरा कांड", "1922"),
    ("Simon Commission arrives", "साइमन कमीशन का आगमन", "1928"), ("Purna Swaraj resolution at Lahore", "लाहौर में पूर्ण स्वराज प्रस्ताव", "1929"),
    ("Dandi March", "दांडी यात्रा", "1930"), ("Gandhi–Irwin Pact", "गांधी–इरविन समझौता", "1931"),
    ("Poona Pact", "पूना समझौता", "1932"), ("Government of India Act (federal scheme)", "भारत शासन अधिनियम (संघीय योजना)", "1935"),
    ("Quit India Movement", "भारत छोड़ो आंदोलन", "1942"), ("Indian independence", "भारत की स्वतंत्रता", "1947"),
]

PEOPLE = [
    ("Babur", "बाबर", "Founded the Mughal empire after Panipat (1526)", "पानीपत (1526) के बाद मुगल साम्राज्य की स्थापना"),
    ("Akbar", "अकबर", "Started Din-i-Ilahi and the mansabdari system", "दीन-ए-इलाही एवं मनसबदारी प्रथा"),
    ("Shah Jahan", "शाहजहाँ", "Built the Taj Mahal and the Red Fort", "ताजमहल एवं लाल किले का निर्माण"),
    ("Aurangzeb", "औरंगज़ेब", "Re-imposed jizya in 1679", "1679 में जज़िया पुनः लगाया"),
    ("Sher Shah Suri", "शेरशाह सूरी", "Issued the silver rupiya; built the Grand Trunk Road", "चाँदी का रुपया; ग्रैंड ट्रंक रोड"),
    ("Ashoka", "अशोक", "Fought the Kalinga war and spread Dhamma", "कलिंग युद्ध एवं धम्म प्रचार"),
    ("Chandragupta Maurya", "चंद्रगुप्त मौर्य", "Founded the Maurya empire", "मौर्य साम्राज्य की स्थापना"),
    ("Kautilya", "कौटिल्य", "Wrote the Arthashastra", "अर्थशास्त्र की रचना"),
    ("Megasthenes", "मेगस्थनीज़", "Wrote Indica", "इंडिका की रचना"),
    ("Kalidasa", "कालिदास", "Wrote Abhijnanashakuntalam", "अभिज्ञानशाकुंतलम् की रचना"),
    ("Aryabhata", "आर्यभट", "Wrote the Aryabhatiya on mathematics and astronomy", "गणित एवं खगोल पर आर्यभटीय"),
    ("Samudragupta", "समुद्रगुप्त", "Called the 'Napoleon of India'", "'भारत का नेपोलियन'"),
    ("Kanishka", "कनिष्क", "Started the Saka era (78 CE)", "शक संवत् (78 ई.) की शुरुआत"),
    ("Harshavardhana", "हर्षवर्धन", "Ruled from Kannauj; visited by Hiuen Tsang", "कन्नौज से शासन; ह्वेनसांग आया"),
    ("Rajaraja Chola I", "राजराज चोल प्रथम", "Built the Brihadeeswara temple, Thanjavur", "बृहदेश्वर मंदिर, तंजावुर"),
    ("Krishnadevaraya", "कृष्णदेव राय", "Greatest ruler of Vijayanagara", "विजयनगर का महानतम शासक"),
    ("Alauddin Khalji", "अलाउद्दीन खिलजी", "Introduced market control", "बाज़ार नियंत्रण नीति"),
    ("Muhammad bin Tughlaq", "मुहम्मद बिन तुगलक", "Introduced token currency; moved capital to Daulatabad", "सांकेतिक मुद्रा; राजधानी दौलताबाद"),
    ("Razia Sultan", "रज़िया सुल्तान", "First woman ruler of the Delhi Sultanate", "दिल्ली सल्तनत की पहली महिला शासक"),
    ("Iltutmish", "इल्तुतमिश", "Introduced the iqta system and silver tanka", "इक्ता प्रणाली एवं चाँदी का टंका"),
    ("Shivaji", "शिवाजी", "Founded the Maratha kingdom; council of Ashtapradhan", "मराठा राज्य; अष्टप्रधान परिषद"),
    ("Guru Gobind Singh", "गुरु गोबिंद सिंह", "Founded the Khalsa (1699)", "खालसा की स्थापना (1699)"),
    ("Guru Nanak", "गुरु नानक", "Founder of Sikhism", "सिख धर्म के संस्थापक"),
    ("Raja Ram Mohan Roy", "राजा राममोहन राय", "Founded the Brahmo Samaj", "ब्रह्म समाज की स्थापना"),
    ("Dayanand Saraswati", "दयानंद सरस्वती", "Founded the Arya Samaj", "आर्य समाज की स्थापना"),
    ("Swami Vivekananda", "स्वामी विवेकानंद", "Founded the Ramakrishna Mission", "रामकृष्ण मिशन की स्थापना"),
    ("Jyotiba Phule", "ज्योतिबा फुले", "Founded the Satyashodhak Samaj", "सत्यशोधक समाज की स्थापना"),
    ("Ishwar Chandra Vidyasagar", "ईश्वरचंद्र विद्यासागर", "Campaigned for widow remarriage", "विधवा पुनर्विवाह हेतु अभियान"),
    ("Sir Syed Ahmad Khan", "सर सैयद अहमद ख़ाँ", "Founded the Aligarh college (1875)", "अलीगढ़ कॉलेज (1875)"),
    ("Bal Gangadhar Tilak", "बाल गंगाधर तिलक", "'Swaraj is my birthright'", "'स्वराज मेरा जन्मसिद्ध अधिकार है'"),
    ("Subhas Chandra Bose", "सुभाष चंद्र बोस", "Formed the Azad Hind government; led the INA", "आज़ाद हिंद सरकार; आईएनए का नेतृत्व"),
    ("Lord Dalhousie", "लॉर्ड डलहौज़ी", "Doctrine of Lapse", "व्यपगत का सिद्धांत"),
    ("Lord Cornwallis", "लॉर्ड कॉर्नवालिस", "Permanent Settlement of Bengal", "बंगाल का स्थायी बंदोबस्त"),
    ("Lord Wellesley", "लॉर्ड वेलेज़ली", "Subsidiary Alliance", "सहायक संधि"),
    ("Lord William Bentinck", "लॉर्ड विलियम बेंटिंक", "Abolished Sati", "सती प्रथा का अंत"),
    ("Lord Curzon", "लॉर्ड कर्ज़न", "Partition of Bengal (1905)", "बंगाल विभाजन (1905)"),
    ("Robert Clive", "रॉबर्ट क्लाइव", "Won the Battle of Plassey", "प्लासी का युद्ध जीता"),
    ("A.O. Hume", "ए.ओ. ह्यूम", "Founder of the Indian National Congress", "भारतीय राष्ट्रीय कांग्रेस के संस्थापक"),
    ("Rani Lakshmibai", "रानी लक्ष्मीबाई", "Led the 1857 revolt at Jhansi", "झाँसी में 1857 के विद्रोह का नेतृत्व"),
    ("Begum Hazrat Mahal", "बेगम हज़रत महल", "Led the 1857 revolt at Lucknow", "लखनऊ में 1857 के विद्रोह का नेतृत्व"),
    ("Kunwar Singh", "कुँवर सिंह", "Led the 1857 revolt in Bihar", "बिहार में 1857 के विद्रोह का नेतृत्व"),
    ("Ram Prasad Bismil", "राम प्रसाद बिस्मिल", "Wrote 'Sarfaroshi ki tamanna'; Kakori case", "'सरफ़रोशी की तमन्ना'; काकोरी कांड"),
]

SITES = [("Lothal", "लोथल", "Dockyard", "गोदीबाड़ा"), ("Mohenjo-daro", "मोहनजोदड़ो", "Great Bath", "विशाल स्नानागार"),
         ("Kalibangan", "कालीबंगा", "Ploughed field", "जुता हुआ खेत"), ("Dholavira", "धोलावीरा", "Water reservoirs", "जलाशय"),
         ("Chanhudaro", "चन्हूदड़ो", "Bead-making", "मनके बनाना"), ("Harappa", "हड़प्पा", "First Harappan site to be discovered", "पहला खोजा गया हड़प्पा स्थल")]

BUDDHA = [("Lumbini", "लुंबिनी", "Birth of Buddha", "बुद्ध का जन्म"), ("Bodh Gaya", "बोधगया", "Enlightenment", "ज्ञान प्राप्ति"),
          ("Sarnath", "सारनाथ", "First sermon", "प्रथम उपदेश"), ("Kushinagar", "कुशीनगर", "Mahaparinirvana (death)", "महापरिनिर्वाण")]

VEDAS = [("Rigveda", "ऋग्वेद", "Oldest Veda; hymns", "सबसे प्राचीन वेद; ऋचाएँ"), ("Samaveda", "सामवेद", "Melodies – origin of Indian music", "गायन – भारतीय संगीत का मूल"),
         ("Yajurveda", "यजुर्वेद", "Rituals of sacrifice", "यज्ञ विधि"), ("Atharvaveda", "अथर्ववेद", "Charms and medicine", "तंत्र-मंत्र एवं औषधि")]


def build():
    rng = new_rng("gs_history")
    bank = Bank("gs_history", "ghis")
    rows = [(a, ah, y, y) for a, ah, y in EVENTS]
    bank.area = "h_events"
    bank.pairs(rng, rows, "In which year did this happen: {a}?", "यह किस वर्ष हुआ: {ah}?")
    bank.area = "h_events"
    bank.reverse_pairs(rng, rows, "Which event took place in {b}?", "{b} में कौन-सी घटना हुई?")
    bank.area = "h_people"
    bank.pairs(rng, PEOPLE, "{a} is best known for:", "{ah} किसके लिए प्रसिद्ध हैं?")
    bank.area = "h_people"
    bank.reverse_pairs(rng, PEOPLE, "Who is associated with this: {b}?", "इससे कौन संबंधित है: {bh}?")
    bank.area = "h_ancient"
    bank.pairs(rng, SITES, "The Harappan site {a} is known for:", "हड़प्पा स्थल {ah} किसके लिए प्रसिद्ध है?")
    bank.area = "h_ancient"
    bank.reverse_pairs(rng, SITES, "Which Harappan site is known for: {b}?", "कौन-सा हड़प्पा स्थल प्रसिद्ध है: {bh}?")
    bank.area = "h_ancient"
    bank.pairs(rng, BUDDHA, "What happened at {a} in the life of the Buddha?", "बुद्ध के जीवन में {ah} में क्या हुआ?")
    bank.area = "h_ancient"
    bank.reverse_pairs(rng, BUDDHA, "Where did this happen in the Buddha's life: {b}?", "बुद्ध के जीवन में यह कहाँ हुआ: {bh}?")
    bank.area = "h_ancient"
    bank.pairs(rng, VEDAS, "The {a} mainly contains:", "{ah} में मुख्यतः क्या है?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("history_timeline", "Fact file: timeline of Indian history", "तथ्य संग्रह: भारतीय इतिहास की समयरेखा", [
        ("Important dates", "महत्वपूर्ण तिथियाँ", [H("Year", "वर्ष"), H("Event", "घटना")],
         [(y, y, e, eh) for e, eh, y in sorted(EVENTS, key=lambda r: int(r[2]))]),
    ])
    bank.topic("history_people", "Fact file: rulers, reformers & leaders", "तथ्य संग्रह: शासक, सुधारक एवं नेता", [
        ("Who is known for what", "कौन किसके लिए प्रसिद्ध", [H("Person", "व्यक्ति"), H("Known for", "प्रसिद्धि")], PEOPLE),
        ("Harappan sites", "हड़प्पा स्थल", [H("Site", "स्थल"), H("Known for", "विशेषता")], SITES),
        ("Places in the Buddha's life", "बुद्ध के जीवन से जुड़े स्थान", [H("Place", "स्थान"), H("Event", "घटना")], BUDDHA),
        ("The four Vedas", "चार वेद", [H("Veda", "वेद"), H("Content", "विषय")], VEDAS),
    ])
    more_ped_hist_pol.history(bank, rng)
    round3_hist_pol_env.history(bank, rng)
    return bank
