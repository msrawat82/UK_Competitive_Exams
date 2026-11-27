"""General English from word lists, fill-in sentences and original passages."""
from .common import Bank, new_rng

SYN = [("Abundant", "Plentiful"), ("Brave", "Courageous"), ("Candid", "Frank"), ("Diligent", "Hardworking"), ("Eminent", "Famous"),
       ("Obsolete", "Outdated"), ("Rapid", "Swift"), ("Vague", "Unclear"), ("Ancient", "Old"), ("Benevolent", "Kind"), ("Cordial", "Friendly"),
       ("Dubious", "Doubtful"), ("Enormous", "Huge"), ("Feeble", "Weak"), ("Gloomy", "Sad"), ("Hostile", "Unfriendly"), ("Immense", "Vast"),
       ("Jovial", "Cheerful"), ("Lethargic", "Sluggish"), ("Meagre", "Scanty"), ("Novice", "Beginner"), ("Obstinate", "Stubborn"),
       ("Prudent", "Wise"), ("Quarrel", "Dispute"), ("Reluctant", "Unwilling"), ("Scarce", "Rare"), ("Tranquil", "Calm"), ("Unique", "Matchless"),
       ("Valiant", "Bold"), ("Wealthy", "Rich"), ("Adequate", "Sufficient"), ("Brief", "Short"), ("Commence", "Begin"), ("Deceive", "Cheat"),
       ("Eradicate", "Remove"), ("Fragile", "Delicate"), ("Genuine", "Real"), ("Hazard", "Danger"), ("Imitate", "Copy"), ("Lucid", "Clear"),
       ("Merit", "Worth"), ("Notion", "Idea"), ("Opulent", "Luxurious"), ("Ponder", "Think"), ("Remedy", "Cure"), ("Sincere", "Honest"),
       ("Tedious", "Boring"), ("Vigilant", "Watchful"), ("Wrath", "Anger"), ("Zeal", "Enthusiasm")]

ANT = [("Ancient", "Modern"), ("Generous", "Stingy"), ("Expand", "Contract"), ("Victory", "Defeat"), ("Humble", "Arrogant"),
       ("Transparent", "Opaque"), ("Optimist", "Pessimist"), ("Artificial", "Natural"), ("Accept", "Reject"), ("Brave", "Cowardly"),
       ("Increase", "Decrease"), ("Expensive", "Cheap"), ("Fertile", "Barren"), ("Guilty", "Innocent"), ("Hope", "Despair"),
       ("Import", "Export"), ("Junior", "Senior"), ("Knowledge", "Ignorance"), ("Lazy", "Active"), ("Major", "Minor"), ("Narrow", "Wide"),
       ("Obey", "Disobey"), ("Permanent", "Temporary"), ("Quick", "Slow"), ("Rigid", "Flexible"), ("Superior", "Inferior"),
       ("Thick", "Thin"), ("Urban", "Rural"), ("Visible", "Invisible"), ("Wisdom", "Folly"), ("Ascend", "Descend"), ("Benefit", "Harm"),
       ("Create", "Destroy"), ("Dawn", "Dusk"), ("Encourage", "Discourage"), ("Famous", "Unknown"), ("Gather", "Scatter"), ("Hero", "Coward"),
       ("Include", "Exclude"), ("Joy", "Sorrow"), ("Loyal", "Disloyal"), ("Maximum", "Minimum"), ("Natural", "Artificial"), ("Profit", "Loss"),
       ("Rare", "Common"), ("Strong", "Weak"), ("Tame", "Wild"), ("Unity", "Discord"), ("Vacant", "Occupied"), ("Wealth", "Poverty")]

ONE_WORD = [("A lover of books", "Bibliophile"), ("One who speaks many languages", "Polyglot"), ("A place where birds are kept", "Aviary"),
            ("A place where bees are kept", "Apiary"), ("One who does not believe in God", "Atheist"), ("A medicine that counters poison", "Antidote"),
            ("Fear of heights", "Acrophobia"), ("Fear of closed spaces", "Claustrophobia"), ("Government by the people", "Democracy"),
            ("Rule by a king or queen", "Monarchy"), ("One who loves mankind", "Philanthropist"), ("One who hates mankind", "Misanthrope"),
            ("A life history written by oneself", "Autobiography"), ("A life history written by someone else", "Biography"),
            ("Something that cannot be read", "Illegible"), ("Something that cannot be seen", "Invisible"), ("A person who eats too much", "Glutton"),
            ("One who knows everything", "Omniscient"), ("One who is present everywhere", "Omnipresent"), ("A word with the same meaning", "Synonym"),
            ("A word with the opposite meaning", "Antonym"), ("A study of the stars and planets", "Astronomy"), ("A study of plants", "Botany"),
            ("A study of birds", "Ornithology"), ("A person who cannot read or write", "Illiterate"), ("A place where coins are made", "Mint"),
            ("A place where dead bodies are kept", "Mortuary"), ("A child whose parents are dead", "Orphan"), ("A speech made without preparation", "Extempore"),
            ("One who walks on foot", "Pedestrian"), ("A list of books", "Catalogue"), ("Killing of a king", "Regicide"),
            ("Animals that eat only plants", "Herbivores"), ("Animals that eat flesh", "Carnivores"), ("A period of ten years", "Decade"),
            ("A period of a hundred years", "Century"), ("A person who works without pay", "Volunteer"), ("Something that can be eaten", "Edible")]

IDIOMS = [("A piece of cake", "Very easy"), ("Once in a blue moon", "Very rarely"), ("Break the ice", "Start a conversation in an awkward situation"),
          ("Burn the midnight oil", "Work or study late at night"), ("Hit the nail on the head", "Say exactly the right thing"),
          ("Under the weather", "Slightly ill"), ("Cry over spilt milk", "Regret what cannot be changed"), ("Bite the bullet", "Face a difficult situation bravely"),
          ("Spill the beans", "Reveal a secret"), ("A blessing in disguise", "Something good that seemed bad at first"),
          ("Beat around the bush", "Avoid the main point"), ("Call it a day", "Stop working for the day"), ("Cost an arm and a leg", "Be very expensive"),
          ("Hit the sack", "Go to bed"), ("Let the cat out of the bag", "Reveal a secret by mistake"), ("Miss the boat", "Lose an opportunity"),
          ("On cloud nine", "Extremely happy"), ("Pull someone's leg", "Joke with someone"), ("The ball is in your court", "It is your decision now"),
          ("Throw in the towel", "Give up"), ("At the eleventh hour", "At the last moment"), ("A white elephant", "A costly but useless possession"),
          ("Bury the hatchet", "Make peace"), ("In hot water", "In trouble"), ("Keep one's fingers crossed", "Hope for success"),
          ("Turn a deaf ear", "Ignore"), ("By leaps and bounds", "Very fast"), ("Make both ends meet", "Manage with one's income"),
          ("A fish out of water", "Uncomfortable in a new place"), ("Blow one's own trumpet", "Praise oneself")]

PREP = [("He is fond ___ music.", "of"), ("She is good ___ mathematics.", "at"), ("I prefer tea ___ coffee.", "to"), ("He is senior ___ me.", "to"),
        ("She is married ___ a doctor.", "to"), ("He is interested ___ history.", "in"), ("The book is ___ the table.", "on"),
        ("We will meet ___ 5 pm.", "at"), ("She was born ___ 2004.", "in"), ("He has lived here ___ 2015.", "since"),
        ("He has lived here ___ five years.", "for"), ("Divide the sweets ___ the two brothers.", "between"), ("Divide the sweets ___ all the children.", "among"),
        ("I congratulate you ___ your success.", "on"), ("He died ___ cholera.", "of"), ("She is afraid ___ dogs.", "of"),
        ("The train arrived ___ time.", "on"), ("He jumped ___ the river.", "into"), ("The cat is hiding ___ the bed.", "under"),
        ("He is accused ___ theft.", "of"), ("This is different ___ that.", "from"), ("She is proud ___ her son.", "of"),
        ("He insisted ___ paying the bill.", "on"), ("I am tired ___ waiting.", "of"), ("He is good ___ heart.", "at"), ("We reached Dehradun ___ night.", "at")]
PREP_POOL = ["of", "at", "to", "in", "on", "since", "for", "between", "among", "into", "under", "from", "with", "by", "over"]

FILL = [  # sentence, correct, wrong options
    ("She ___ to school every day.", "goes", ["go", "going", "gone"]), ("If I ___ a bird, I would fly.", "were", ["am", "is", "be"]),
    ("Neither the teacher nor the students ___ late.", "were", ["was", "is", "has"]), ("Each of the boys ___ given a prize.", "was", ["were", "are", "have"]),
    ("The train had left before we ___ the station.", "reached", ["reach", "had reached", "reaching"]), ("He ___ here since morning.", "has been", ["is", "was", "be"]),
    ("Look! The baby ___.", "is sleeping", ["sleeps", "slept", "sleep"]), ("I ___ my homework yesterday.", "did", ["do", "have done", "doing"]),
    ("The news ___ good.", "is", ["are", "were", "have been"]), ("A number of students ___ absent today.", "are", ["is", "was", "has"]),
    ("The number of students ___ fifty.", "is", ["are", "were", "have"]), ("She sings ___ than her sister.", "better", ["good", "best", "more good"]),
    ("This is the ___ book I have read.", "best", ["good", "better", "most good"]), ("He is ___ honest man.", "an", ["a", "the", "no article"]),
    ("She is ___ university student.", "a", ["an", "the", "no article"]), ("___ Ganga is a holy river.", "The", ["A", "An", "No article"]),
    ("He ___ tea every morning.", "drinks", ["drink", "drinking", "drunk"]), ("They ___ football when it started raining.", "were playing", ["played", "are playing", "play"]),
    ("By next year, she ___ her degree.", "will have completed", ["completes", "completed", "has completed"]), ("He did not ___ the answer.", "know", ["knew", "knows", "known"]),
    ("One of my friends ___ a doctor.", "is", ["are", "were", "have"]), ("The furniture ___ new.", "is", ["are", "were", "have"]),
    ("He asked me where I ___.", "lived", ["live", "lives", "living"]), ("Let the door ___ shut.", "be", ["is", "been", "was"]),
    ("She told me ___ down.", "to sit", ["sit", "sitting", "sat"]), ("Hardly ___ he arrived when the bus left.", "had", ["has", "did", "was"])]

SPELL = [("Accommodation", ["Acommodation", "Accomodation", "Acomodation"]), ("Necessary", ["Neccessary", "Necesary", "Neccesary"]),
         ("Definitely", ["Definately", "Defenitely", "Definitly"]), ("Occurrence", ["Occurence", "Ocurrence", "Occurrance"]),
         ("Committee", ["Commitee", "Comittee", "Committe"]), ("Separate", ["Seperate", "Separete", "Seprate"]), ("Embarrass", ["Embarass", "Embaras", "Emberrass"]),
         ("Millennium", ["Millenium", "Milennium", "Millenniam"]), ("Government", ["Goverment", "Governmant", "Govermant"]), ("Environment", ["Enviroment", "Envirnment", "Environmant"]),
         ("Beginning", ["Begining", "Beggining", "Beginnig"]), ("Restaurant", ["Restaurent", "Resturant", "Restraunt"]), ("Tomorrow", ["Tommorow", "Tomorow", "Tommorrow"]),
         ("Believe", ["Beleive", "Belive", "Beleve"]), ("Receive", ["Recieve", "Receeve", "Receve"]), ("Achievement", ["Acheivement", "Achivement", "Achievment"]),
         ("Knowledge", ["Knowlege", "Knowledege", "Knowladge"]), ("Pronunciation", ["Pronounciation", "Pronunciasion", "Pronuncation"]),
         ("Maintenance", ["Maintainance", "Maintenence", "Maintanance"]), ("Questionnaire", ["Questionaire", "Questionnair", "Questionaire"]),
         ("Conscience", ["Concience", "Consience", "Conscence"]), ("Exaggerate", ["Exagerate", "Exaggarate", "Exagerrate"])]

PASSAGES = [
    ("The Chipko movement began in the 1970s in the hills of Uttarakhand. Villagers, many of them women, hugged trees to stop contractors from cutting them. "
     "For the women, forests were not just timber; they gave fodder, fuel, water and medicine. The movement spread across the Himalaya and pushed the government "
     "to ban commercial felling in some areas. It showed the world that ordinary people could protect their environment through peaceful action.",
     [("What did the villagers do to stop the cutting of trees?", "They hugged the trees", ["They filed court cases", "They planted new trees", "They burnt the forests"]),
      ("Why were forests important to the women?", "They gave fodder, fuel, water and medicine", ["They were a source of timber money", "They were used for tourism", "They were sacred only"]),
      ("What was one result of the movement?", "A ban on commercial felling in some areas", ["New factories in the hills", "More contractors in the forests", "Migration of villagers"]),
      ("What lesson did the movement teach the world?", "Ordinary people can protect the environment peacefully", ["Only governments can protect forests", "Violence is necessary for change", "Forests are useless"]),
      ("The word 'felling' in the passage means:", "Cutting down", ["Planting", "Selling", "Burning"])]),
    ("Regular exercise keeps both the body and the mind healthy. A brisk walk of thirty minutes a day strengthens the heart and helps control weight. "
     "Exercise also releases chemicals in the brain that reduce stress and improve mood. Students who exercise often find it easier to concentrate. "
     "However, exercise works best when it is combined with a balanced diet and enough sleep.",
     [("According to the passage, a daily brisk walk helps to:", "Strengthen the heart and control weight", ["Cure every disease", "Replace sleep", "Improve eyesight only"]),
      ("How does exercise affect the mind?", "It reduces stress and improves mood", ["It makes people sleepy", "It increases anger", "It has no effect"]),
      ("What benefit do students get from exercise?", "Better concentration", ["Higher marks without study", "Longer holidays", "Less homework"]),
      ("Exercise works best when combined with:", "A balanced diet and enough sleep", ["Fast food", "Late nights", "Long hours of television"]),
      ("The word 'brisk' means:", "Quick and energetic", ["Slow and lazy", "Long and boring", "Short and painful"])]),
    ("India's railways are among the largest networks in the world. The first passenger train ran between Bombay and Thane in 1853. "
     "Today trains carry millions of people every day and move goods such as coal, food grains and cement. Railways are cheaper than road transport "
     "for long distances and produce less pollution per passenger. Modern projects aim to make journeys faster and safer.",
     [("When did the first passenger train run in India?", "1853", ["1857", "1947", "1835"]),
      ("Between which places did the first train run?", "Bombay and Thane", ["Delhi and Agra", "Calcutta and Howrah", "Madras and Arcot"]),
      ("Which goods are mentioned in the passage?", "Coal, food grains and cement", ["Gold, silver and diamonds", "Cars and bikes", "Clothes and shoes"]),
      ("Why are railways better for long distances?", "They are cheaper and pollute less per passenger", ["They are always faster than planes", "They need no fuel", "They have no accidents"]),
      ("What do modern projects aim to do?", "Make journeys faster and safer", ["Close old lines", "Increase fares", "Stop goods trains"])]),
    ("Water is becoming scarce in many Himalayan villages. Springs that once flowed all year now dry up in summer because of deforestation and changing rainfall. "
     "Some villages are reviving springs by digging small ponds and trenches on the hillside to catch rainwater. This water seeps into the ground and recharges "
     "the springs below. Such simple, local solutions can secure water for future generations.",
     [("Why are springs drying up?", "Deforestation and changing rainfall", ["Too many tourists", "Earthquakes", "Overuse by factories"]),
      ("How are villages reviving springs?", "Digging small ponds and trenches to catch rainwater", ["Building large dams", "Buying bottled water", "Moving to cities"]),
      ("What happens to the rainwater that is caught?", "It seeps into the ground and recharges springs", ["It evaporates immediately", "It is sold", "It floods the village"]),
      ("The passage suggests that solutions should be:", "Simple and local", ["Expensive and imported", "Only government-run", "Temporary"]),
      ("The word 'scarce' means:", "Not enough", ["Plenty", "Dirty", "Cold"])]),
    ("Digital payments have changed the way Indians buy and sell. With the Unified Payments Interface, money can be sent instantly using a mobile phone. "
     "Small shopkeepers now display QR codes and receive payments without handling cash. However, users must stay alert: fraudsters send fake messages "
     "to steal one-time passwords. A good rule is never to share an OTP or PIN with anyone.",
     [("What has changed the way Indians buy and sell?", "Digital payments", ["Gold coins", "Barter", "Cheques only"]),
      ("How do small shopkeepers receive payments?", "Through QR codes", ["Only in cash", "By post", "Through cheques"]),
      ("What do fraudsters try to steal?", "One-time passwords", ["Mobile phones", "Shop goods", "QR codes"]),
      ("What rule does the passage give?", "Never share an OTP or PIN", ["Always carry cash", "Avoid mobile phones", "Share passwords with friends"]),
      ("The word 'instantly' means:", "Immediately", ["Slowly", "Weekly", "Rarely"])]),
    ("Soldiers from Uttarakhand have a long tradition of service. The Garhwal Rifles and the Kumaon Regiment are among the most decorated units of the Indian Army. "
     "Many families in the hills have sent sons, and now daughters, to the forces for generations. Their courage in difficult terrain is well known. "
     "The state honours them through memorials and support for ex-servicemen.",
     [("Which units are mentioned in the passage?", "The Garhwal Rifles and the Kumaon Regiment", ["The Sikh Regiment and the Jat Regiment", "The Navy and the Air Force", "The BSF and the CRPF"]),
      ("What does the passage say about families in the hills?", "They have served in the forces for generations", ["They avoid the army", "They only farm", "They moved abroad"]),
      ("What is the soldiers' courage known for?", "Service in difficult terrain", ["Sports", "Business", "Politics"]),
      ("How does the state honour soldiers?", "Through memorials and support for ex-servicemen", ["By ignoring them", "Through taxes", "Through new borders"]),
      ("The word 'decorated' here means:", "Awarded honours", ["Painted", "Decorated with flowers", "Retired"])]),
]


def build():
    rng = new_rng("english")
    bank = Bank("english", "geng")
    srows = [(a, a, b, b) for a, b in SYN]
    bank.area = "en_vocab"
    bank.pairs(rng, srows, "Choose the synonym of '{a}'.", "'{a}' का समानार्थी चुनिए।", "{a} = {b}.", "{a} = {b}।")
    arows = [(a, a, b, b) for a, b in ANT]
    bank.area = "en_vocab"
    bank.pairs(rng, arows, "Choose the antonym of '{a}'.", "'{a}' का विलोम चुनिए।", "{a} ↔ {b}.", "{a} ↔ {b}।")
    orows = [(a, a, b, b) for a, b in ONE_WORD]
    bank.area = "en_vocab"
    bank.pairs(rng, orows, "One word for '{a}':", "'{a}' के लिए एक शब्द (अंग्रेज़ी में):", "{a} – {b}.", "{a} – {b}।")
    irows = [(a, a, b, b) for a, b in IDIOMS]
    bank.area = "en_vocab"
    bank.pairs(rng, irows, "What does the idiom '{a}' mean?", "मुहावरे '{a}' का अर्थ क्या है?", "'{a}' – {b}.", "'{a}' – {b}।")
    for s, p in PREP:
        bank.area = "en_grammar"
        bank.add(rng, f"Fill in the blank: {s}", f"रिक्त स्थान भरिए: {s}", p, PREP_POOL, f"Correct: {s.replace('___', p)}", f"सही: {s.replace('___', p)}")
    for s, ok, wrong in FILL:
        bank.area = "en_grammar"
        bank.add(rng, f"Fill in the blank: {s}", f"रिक्त स्थान भरिए: {s}", ok, wrong, f"Correct: {s.replace('___', ok)}", f"सही: {s.replace('___', ok)}")
    for word, wrong in SPELL:
        bank.area = "en_grammar"
        bank.add(rng, "Choose the correctly spelt word.", "सही वर्तनी वाला शब्द चुनिए।", word, wrong, f"Correct spelling: {word}.", f"सही वर्तनी: {word}।")
    for i, (text, qs) in enumerate(PASSAGES, start=1):
        for q, ok, wrong in qs:
            bank.area = "en_comp"
            bank.add(rng, f"Read the passage and answer.\n\n{text}\n\n{q}", f"गद्यांश पढ़कर उत्तर दीजिए।\n\n{text}\n\n{q}", ok, wrong,
                     f"See passage {i}: {ok}.", f"गद्यांश {i} देखें: {ok}।")

    from .english_more import ERRORS, NARRATION, VOICE, build_more  # noqa: PLC0415
    srows, arows, orows, irows = build_more(bank, rng)

    from .english_bulk import build_bulk  # noqa: PLC0415
    s3, a3, o3, i3 = build_bulk(bank, rng)
    srows, arows, orows, irows = srows + s3, arows + a3, orows + o3, irows + i3

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("eng_grammar", "Voice, narration & common errors", "वाच्य, कथन एवं सामान्य त्रुटियाँ", [
        ("Active → passive", "कर्तृवाच्य → कर्मवाच्य", [H("Active", "कर्तृवाच्य"), H("Passive", "कर्मवाच्य")], [(a, a, p, p) for a, p in VOICE]),
        ("Direct → indirect speech", "प्रत्यक्ष → अप्रत्यक्ष कथन", [H("Direct", "प्रत्यक्ष"), H("Indirect", "अप्रत्यक्ष")], [(d, d, i, i) for d, i in NARRATION]),
        ("Common errors corrected", "सामान्य त्रुटियाँ सुधारकर", [H("Wrong", "ग़लत"), H("Correct", "सही")],
         [(f"{a} {b} {c}", f"{a} {b} {c}", f, f) for a, b, c, bad, f in ERRORS if bad != 3]),
    ])
    bank.topic("eng_vocab", "Word bank: synonyms, antonyms & one-word", "शब्द भंडार: समानार्थी, विलोम एवं एक शब्द", [
        ("Synonyms", "समानार्थी", [H("Word", "शब्द"), H("Synonym", "समानार्थी")], srows),
        ("Antonyms", "विलोम", [H("Word", "शब्द"), H("Antonym", "विलोम")], arows),
        ("One-word substitution", "एक शब्द", [H("Meaning", "अर्थ"), H("Word", "शब्द")], orows),
    ])
    bank.topic("eng_usage", "Word bank: idioms, prepositions & spellings", "शब्द भंडार: मुहावरे, प्रीपोज़िशन एवं वर्तनी", [
        ("Idioms", "मुहावरे", [H("Idiom", "मुहावरा"), H("Meaning", "अर्थ")], irows),
        ("Prepositions in use", "प्रीपोज़िशन का प्रयोग", [H("Sentence", "वाक्य"), H("Answer", "उत्तर")], [(s, s, p, p) for s, p in PREP]),
        ("Tricky spellings", "कठिन वर्तनी", [H("Correct", "सही"), H("Common mistakes", "आम ग़लतियाँ")], [(w, w, ", ".join(x), ", ".join(x)) for w, x in SPELL]),
    ])
    return bank
