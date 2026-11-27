"""Large English bank: grammar from sentence patterns (answers computed) and
extra word lists. Every pattern is built so that exactly one option is right."""

# ------------------------------------------------------------------ verbs --
# base, 3rd-person present, past, past participle, -ing, object
VERBS = [
    ("play", "plays", "played", "played", "playing", "cricket"),
    ("write", "writes", "wrote", "written", "writing", "a letter"),
    ("read", "reads", "read", "read", "reading", "the newspaper"),
    ("cook", "cooks", "cooked", "cooked", "cooking", "dinner"),
    ("watch", "watches", "watched", "watched", "watching", "the news"),
    ("clean", "cleans", "cleaned", "cleaned", "cleaning", "the room"),
    ("visit", "visits", "visited", "visited", "visiting", "the temple"),
    ("paint", "paints", "painted", "painted", "painting", "the wall"),
    ("water", "waters", "watered", "watered", "watering", "the plants"),
    ("wash", "washes", "washed", "washed", "washing", "the clothes"),
    ("finish", "finishes", "finished", "finished", "finishing", "the work"),
    ("help", "helps", "helped", "helped", "helping", "the old man"),
    ("eat", "eats", "ate", "eaten", "eating", "lunch"),
    ("drink", "drinks", "drank", "drunk", "drinking", "tea"),
    ("take", "takes", "took", "taken", "taking", "the bus"),
    ("sing", "sings", "sang", "sung", "singing", "a song"),
    ("buy", "buys", "bought", "bought", "buying", "vegetables"),
    ("catch", "catches", "caught", "caught", "catching", "the train"),
    ("draw", "draws", "drew", "drawn", "drawing", "a picture"),
    ("throw", "throws", "threw", "thrown", "throwing", "the ball"),
    ("fly", "flies", "flew", "flown", "flying", "a kite"),
    ("bring", "brings", "brought", "brought", "bringing", "water"),
    ("send", "sends", "sent", "sent", "sending", "an e-mail"),
    ("make", "makes", "made", "made", "making", "tea"),
    ("ride", "rides", "rode", "ridden", "riding", "a bicycle"),
    ("choose", "chooses", "chose", "chosen", "choosing", "a book"),
    ("plant", "plants", "planted", "planted", "planting", "a tree"),
    ("open", "opens", "opened", "opened", "opening", "the window"),
    ("climb", "climbs", "climbed", "climbed", "climbing", "the hill"),
    ("feed", "feeds", "fed", "fed", "feeding", "the cows"),
]

# subject, kind: 's' = he/she/it, 'p' = plural/you, 'i' = I
SUBJECTS = [("Ravi", "s"), ("My sister", "s"), ("Our neighbour", "s"), ("They", "p"), ("We", "p"),
            ("The children", "p"), ("I", "i"), ("You", "p")]


def _be(kind, past=False):
    if past:
        return "was" if kind in ("s", "i") else "were"
    return {"s": "is", "p": "are", "i": "am"}[kind]


def _has(kind):
    return "has" if kind == "s" else "have"


def _present(kind, v):
    return v[1] if kind == "s" else v[0]


def tense_questions(bank, rng):
    """Fill-in-the-blank tense questions with clear time markers."""
    patterns = [
        ("these_days", "These days, {S} ___ {O} every morning.", "हाल के दिनों में ... every morning",
         lambda k, v: _present(k, v),
         lambda k, v: [v[2], f"will {v[0]}", f"{_has(k)} {v[3]}"],
         "'These days … every morning' shows a present habit → simple present."),
        ("yesterday", "{S} ___ {O} yesterday.", "",
         lambda k, v: v[2],
         lambda k, v: [_present(k, v), f"{_has(k)} {v[3]}", f"will {v[0]}"],
         "'Yesterday' is a finished past time → simple past."),
        ("tomorrow", "{S} ___ {O} tomorrow.", "",
         lambda k, v: f"will {v[0]}",
         lambda k, v: [v[2], f"{_has(k)} {v[3]}", f"had {v[3]}"],
         "'Tomorrow' → simple future (will + base form)."),
        ("now", "Look! {S} ___ {O} right now.", "",
         lambda k, v: f"{_be(k)} {v[4]}",
         lambda k, v: [_present(k, v), v[2], f"{_has(k)} {v[3]}"],
         "'Look! … right now' → present continuous (am/is/are + -ing)."),
        ("so_far", "So far this week, {S} ___ {O} twice.", "",
         lambda k, v: f"{_has(k)} {v[3]}",
         lambda k, v: [f"had {v[3]}", _present(k, v), f"will {v[0]}"],
         "'So far this week' joins the past to the present → present perfect."),
        ("by_time", "By the time we arrived, {S} ___ {O}.", "",
         lambda k, v: f"had {v[3]}",
         lambda k, v: [f"{_has(k)} {v[3]}", _present(k, v), f"will {v[0]}"],
         "'By the time we arrived' (past) → the earlier action takes the past perfect (had + V3)."),
        ("by_next", "By next Sunday, {S} ___ {O}.", "",
         lambda k, v: f"will have {v[3]}",
         lambda k, v: [f"had {v[3]}", v[2], f"{_has(k)} {v[3]}"],
         "'By next Sunday' (a point in the future) → future perfect (will have + V3)."),
        ("if2", "If {S2} had more time, {S} ___ {O}.", "",
         lambda k, v: f"would {v[0]}",
         lambda k, v: [f"will {v[0]}", f"would have {v[3]}", f"had {v[3]}"],
         "Second conditional: If + past, … would + base form."),
        ("if3", "If it had not rained, {S} ___ {O}.", "",
         lambda k, v: f"would have {v[3]}",
         lambda k, v: [f"would {v[0]}", f"will {v[0]}", f"had {v[3]}"],
         "Third conditional: If + had + V3, … would have + V3."),
        ("if1", "If it does not rain tomorrow, {S} ___ {O}.", "",
         lambda k, v: f"will {v[0]}",
         lambda k, v: [f"would have {v[3]}", v[2], f"would {v[0]}"],
         "First conditional: If + present, … will + base form."),
    ]
    pron2 = {"Ravi": "he", "My sister": "she", "Our neighbour": "he", "They": "they", "We": "we",
             "The children": "they", "I": "I", "You": "you"}
    combos = [(p, s, v) for p in patterns for s in SUBJECTS for v in VERBS]
    rng.shuffle(combos)
    per_pattern = {}
    for (pid, tmpl, _, ok, wrong, why), (subj, kind), v in combos:
        if per_pattern.get(pid, 0) >= 75:
            continue
        mid = subj if subj in ("I", "Ravi") else subj[0].lower() + subj[1:]
        shown = subj if tmpl.startswith("{S}") else mid
        sent = tmpl.replace("{S2}", pron2[subj]).replace("{S}", shown).replace("{O}", v[5])
        answer = ok(kind, v)
        opts = [w for w in wrong(kind, v) if w != answer]
        full = sent.replace("___", answer)
        if bank.add(rng, f"Fill in the blank with the correct verb form:\n{sent}",
                    f"रिक्त स्थान में सही क्रिया रूप भरिए:\n{sent}", answer, opts,
                    f"{why} Correct: {full}", f"{why} सही: {full}", difficulty=2):
            per_pattern[pid] = per_pattern.get(pid, 0) + 1


# --------------------------------------------------------- agreement ---------
PEOPLE_PRED = [
    ("___ to school every day.", "goes", "go", ["going", "to go"]),
    ("___ cricket on Sundays.", "plays", "play", ["playing", "to play"]),
    ("___ in Dehradun.", "lives", "live", ["living", "to live"]),
    ("___ hard for the exam.", "works", "work", ["working", "to work"]),
    ("___ a new bicycle.", "has", "have", ["having", "to have"]),
    ("___ ready for the trip.", "is", "are", ["be", "being"]),
    ("___ fond of music.", "is", "are", ["be", "being"]),
    ("___ English very well.", "speaks", "speak", ["speaking", "to speak"]),
    ("___ up early every morning.", "gets", "get", ["getting", "to get"]),
    ("___ to help the poor.", "wants", "want", ["wanting", "to want"]),
]
# subject, number, rule
PEOPLE_SUBJ = [
    ("Each of the students", "s", "'Each of' takes a singular verb."),
    ("Every boy and every girl", "s", "'Every … and every …' takes a singular verb."),
    ("One of my friends", "s", "'One of' + plural noun takes a singular verb."),
    ("Neither of the boys", "s", "'Neither of' takes a singular verb."),
    ("Either of the sisters", "s", "'Either of' takes a singular verb."),
    ("Many a student", "s", "'Many a' + singular noun takes a singular verb."),
    ("The teacher, along with the students,", "s", "With 'along with', the verb agrees with the first subject (teacher)."),
    ("The captain, as well as the players,", "s", "With 'as well as', the verb agrees with the first subject (captain)."),
    ("Neither the players nor the coach", "s", "With 'neither … nor', the verb agrees with the nearer subject (coach)."),
    ("Either the students or the teacher", "s", "With 'either … or', the verb agrees with the nearer subject (teacher)."),
    ("Everyone in my family", "s", "'Everyone' takes a singular verb."),
    ("Nobody in our class", "s", "'Nobody' takes a singular verb."),
    ("My friend and guide", "s", "One person (friend and guide are the same person) → singular verb."),
    ("A number of students", "p", "'A number of' means 'many' → plural verb."),
    ("The students, along with their teacher,", "p", "With 'along with', the verb agrees with the first subject (students)."),
    ("Neither the coach nor the players", "p", "With 'neither … nor', the verb agrees with the nearer subject (players)."),
    ("Either the teacher or the students", "p", "With 'either … or', the verb agrees with the nearer subject (students)."),
    ("Ravi and his sister", "p", "Two subjects joined by 'and' → plural verb."),
    ("Both my brothers", "p", "'Both' → plural verb."),
    ("Several of my classmates", "p", "'Several' → plural verb."),
    ("Most of the villagers", "p", "'Most of' + plural noun → plural verb."),
    ("Few of the boys", "p", "'Few' → plural verb."),
]
THING_SUBJ = [
    ("The news", "s", "'News' is singular.", ["___ good today.", "___ very surprising."]),
    ("Mathematics", "s", "Subjects like 'mathematics' are singular.", ["___ my favourite subject.", "___ easy if you practise."]),
    ("Physics", "s", "Subjects like 'physics' are singular.", ["___ an interesting subject."]),
    ("Economics", "s", "Subjects like 'economics' are singular.", ["___ a useful subject."]),
    ("The scissors", "p", "'Scissors' is plural.", ["___ on the table.", "___ very sharp."]),
    ("A pair of scissors", "s", "'A pair of' is singular.", ["___ in the drawer."]),
    ("My trousers", "p", "'Trousers' is plural.", ["___ too long."]),
    ("A pair of shoes", "s", "'A pair of' is singular.", ["___ under the bed."]),
    ("The furniture in this room", "s", "'Furniture' is uncountable → singular.", ["___ new."]),
    ("The information you gave", "s", "'Information' is uncountable → singular.", ["___ correct."]),
    ("Bread and butter", "s", "'Bread and butter' is one dish → singular.", ["___ my usual breakfast."]),
    ("Ten kilometres", "s", "A distance taken as one amount → singular.", ["___ a long distance to walk."]),
    ("Five hundred rupees", "s", "A sum of money taken as one amount → singular.", ["___ too much for this pen."]),
    ("The cattle", "p", "'Cattle' is always plural.", ["___ grazing in the field."]),
    ("The police", "p", "'Police' takes a plural verb.", ["___ looking into the matter."]),
    ("The committee", "s", "A collective noun acting as one body → singular.", ["___ meeting today."]),
    ("The number of cars on the road", "s", "'The number of' → singular verb.", ["___ increasing."]),
    ("A number of cars", "p", "'A number of' means 'many' → plural verb.", ["___ parked outside."]),
    ("The quality of these mangoes", "s", "The subject is 'quality' (singular).", ["___ good."]),
    ("One of the windows", "s", "'One of' → singular verb.", ["___ broken."]),
    ("Each of these books", "s", "'Each of' → singular verb.", ["___ worth reading."]),
    ("All the books on the shelf", "p", "'All the books' → plural verb.", ["___ new."]),
    ("Gold, as well as silver,", "s", "With 'as well as', the verb agrees with the first subject (gold).", ["___ costly these days."]),
    ("Politics", "s", "'Politics' as a field takes a singular verb.", ["___ a difficult career."]),
    ("The jeans", "p", "'Jeans' is plural.", ["___ blue."]),
]


def agreement_questions(bank, rng):
    rows = []
    for subj, num, rule in PEOPLE_SUBJ:
        for pred, sg, pl, extra in PEOPLE_PRED:
            rows.append((subj, num, rule, pred, sg, pl, extra))
    for subj, num, rule, preds in THING_SUBJ:
        for pred in preds:
            rows.append((subj, num, rule, pred, "is", "are", ["be", "being"]))
    rng.shuffle(rows)
    errors = []
    for subj, num, rule, pred, sg, pl, extra in rows:
        ans, other = (sg, pl) if num == "s" else (pl, sg)
        sent = f"{subj} {pred}"
        full = sent.replace("___", ans)
        if bank.add(rng, f"Fill in the blank:\n{sent}", f"रिक्त स्थान भरिए:\n{sent}", ans, [other] + extra,
                    f"{rule} Correct: {full}", f"{rule} सही: {full}", difficulty=2):
            errors.append((subj, pred, ans, other, rule))
    return errors


def error_spotting(bank, rng, rows):
    """'Spot the error' built from agreement sentences with a wrong verb."""
    for i, (subj, pred, ans, other, rule) in enumerate(rows[:220]):
        rest = pred.replace("___ ", "").rstrip(".")
        words = rest.split()
        if len(words) < 2:
            continue
        half = (len(words) + 1) // 2
        part_c = " ".join(words[half:]) + "."
        has_error = i % 5 != 0
        verb = other if has_error else ans
        part_b = f"{verb} " + " ".join(words[:half])
        parts = [f"(A) {subj}", f"(B) {part_b}", f"(C) {part_c}", "(D) No error"]
        correct = parts[1] if has_error else parts[3]
        fixed = f"{subj} {ans} {rest}."
        q = f"Spot the error:\n{subj} / {part_b} / {part_c} / No error"
        bank.add(rng, q, f"त्रुटि वाला भाग पहचानिए:\n{subj} / {part_b} / {part_c} / No error", correct,
                 [p for p in parts if p != correct],
                 (f"{rule} Correct: {fixed}" if has_error else f"The sentence is correct: {fixed}"),
                 (f"{rule} सही: {fixed}" if has_error else f"वाक्य सही है: {fixed}"), difficulty=2)


# ------------------------------------------------------------- tags --------
TAG_ROWS = [  # statement, tag, rule
    ("I am right", "aren't I", "'I am' takes 'aren't I'."),
    ("I am not late", "am I", "Negative 'I am not' takes 'am I'."),
    ("Let's go for a walk", "shall we", "'Let's' takes 'shall we'."),
    ("Please open the door", "will you", "A request/command takes 'will you'."),
    ("Don't make a noise", "will you", "A negative command takes 'will you'."),
    ("Nobody called me", "did they", "'Nobody' is negative and takes 'they' → 'did they'."),
    ("Everyone is here", "aren't they", "'Everyone' takes 'they' in the tag."),
    ("There is a problem", "isn't there", "'There is' takes 'isn't there'."),
    ("Nothing happened", "did it", "'Nothing' is negative → positive tag with 'it'."),
    ("He never tells lies", "does he", "'Never' makes the sentence negative → positive tag."),
    ("She hardly works", "does she", "'Hardly' makes the sentence negative → positive tag."),
    ("Few people came", "did they", "'Few' is negative in meaning → positive tag."),
    ("This is your bag", "isn't it", "'This' takes 'it' in the tag."),
    ("Those are your books", "aren't they", "'Those' takes 'they' in the tag."),
]
TAG_BASE = [  # aux family, remainder (for he/she), remainder (for they/we/you)
    ("be", "ready for the test", "ready for the test"), ("be", "from Almora", "from Almora"),
    ("be_past", "at home yesterday", "at home yesterday"),
    ("have", "finished the work", "finished the work"),
    ("can", "swim well", "swim well"), ("will", "come tomorrow", "come tomorrow"),
    ("should", "help them", "help them"), ("could", "solve the sum", "solve the sum"),
    ("main", "plays the sitar", "play the sitar"), ("main", "lives nearby", "live nearby"),
    ("past", "won the match", "won the match"), ("past", "called the doctor", "called the doctor"),
]
NEG_MAIN = {"plays the sitar": "play the sitar", "lives nearby": "live nearby", "won the match": "win the match",
            "called the doctor": "call the doctor"}


def tag_questions(bank, rng):
    pool = ["isn't he", "is he", "doesn't he", "didn't he", "aren't they", "don't they", "won't she", "can't we",
            "hasn't she", "isn't it", "shall we", "will you", "does she", "did they", "aren't I", "am I"]
    for stmt, tag, rule in TAG_ROWS:
        bank.add(rng, f"Choose the correct question tag:\n{stmt}, ___?", f"सही प्रश्न टैग (question tag) चुनिए:\n{stmt}, ___?",
                 tag, [p for p in pool if p != tag], f"{rule} → {stmt}, {tag}?", f"{rule} → {stmt}, {tag}?", difficulty=2)
    for pron in ["He", "She", "They", "We", "You"]:
        sg = pron in ("He", "She")
        low = pron.lower()
        for fam, rem_s, rem_p in TAG_BASE:
            rem = rem_s if sg else rem_p
            if fam == "be":
                aux = "is" if sg else "are"
                pos, neg = f"{pron} {aux} {rem}", f"{pron} {aux}n't {rem}"
                t_pos, t_neg = f"{aux}n't {low}", f"{aux} {low}"
            elif fam == "be_past":
                aux = "was" if sg else "were"
                pos, neg = f"{pron} {aux} {rem}", f"{pron} {aux}n't {rem}"
                t_pos, t_neg = f"{aux}n't {low}", f"{aux} {low}"
            elif fam == "have":
                aux = "has" if sg else "have"
                pos, neg = f"{pron} {aux} {rem}", f"{pron} {aux}n't {rem}"
                t_pos, t_neg = f"{aux}n't {low}", f"{aux} {low}"
            elif fam in ("can", "will", "should", "could"):
                negf = {"can": "can't", "will": "won't", "should": "shouldn't", "could": "couldn't"}[fam]
                pos, neg = f"{pron} {fam} {rem}", f"{pron} {negf} {rem}"
                t_pos, t_neg = f"{negf} {low}", f"{fam} {low}"
            elif fam == "main":
                do = "does" if sg else "do"
                pos, neg = f"{pron} {rem}", f"{pron} {do}n't {NEG_MAIN[rem_s]}"
                t_pos, t_neg = f"{do}n't {low}", f"{do} {low}"
            else:  # past
                pos, neg = f"{pron} {rem}", f"{pron} didn't {NEG_MAIN[rem_s]}"
                t_pos, t_neg = f"didn't {low}", f"did {low}"
            for stmt, tag in ((pos, t_pos), (neg, t_neg)):
                wrong = {t_pos, t_neg, f"isn't {low}", f"doesn't {low}", f"didn't {low}", f"won't {low}",
                         f"don't {low}", f"aren't {low}", f"wasn't {low}"} - {tag}
                rule = ("A positive statement takes a negative tag" if tag.split()[0].endswith("n't")
                        else "A negative statement takes a positive tag") + " with the same helping verb."
                bank.add(rng, f"Choose the correct question tag:\n{stmt}, ___?", f"सही प्रश्न टैग (question tag) चुनिए:\n{stmt}, ___?",
                         tag, sorted(wrong), f"{rule} → {stmt}, {tag}?", f"{rule} → {stmt}, {tag}?")


# ----------------------------------------------------------- articles ------
ARTICLE_WORDS = [  # word, article, reason
    ("hour", "an", "the 'h' is silent – starts with a vowel sound"), ("honest man", "an", "the 'h' is silent"),
    ("honour", "an", "the 'h' is silent"), ("heir", "an", "the 'h' is silent"), ("honourable judge", "an", "the 'h' is silent"),
    ("MLA", "an", "'M' is read 'em' – a vowel sound"), ("MBA degree", "an", "'M' is read 'em'"),
    ("FIR", "an", "'F' is read 'ef'"), ("SP", "an", "'S' is read 'es'"), ("X-ray", "an", "'X' is read 'eks'"),
    ("NCC cadet", "an", "'N' is read 'en'"), ("LLB degree", "an", "'L' is read 'el'"), ("MP", "an", "'M' is read 'em'"),
    ("umbrella", "an", "starts with a vowel sound"), ("orange", "an", "starts with a vowel sound"),
    ("engineer", "an", "starts with a vowel sound"), ("owl", "an", "starts with a vowel sound"),
    ("umpire", "an", "starts with a vowel sound"), ("ugly duckling", "an", "starts with a vowel sound"),
    ("onion", "an", "starts with a vowel sound"), ("idea", "an", "starts with a vowel sound"),
    ("university", "a", "'u' is read 'yu' – a consonant sound"), ("unique idea", "a", "'u' is read 'yu'"),
    ("European", "a", "'Eu' is read 'yu' – a consonant sound"), ("one-rupee coin", "a", "'one' starts with a 'w' sound"),
    ("useful book", "a", "'u' is read 'yu'"), ("uniform", "a", "'u' is read 'yu'"), ("union", "a", "'u' is read 'yu'"),
    ("one-way street", "a", "'one' starts with a 'w' sound"), ("U-turn", "a", "'U' is read 'yu'"),
    ("unicorn", "a", "'u' is read 'yu'"), ("usual practice", "a", "'u' is read 'yu'"), ("unit", "a", "'u' is read 'yu'"),
    ("horse", "a", "the 'h' is pronounced"), ("hospital", "a", "the 'h' is pronounced"), ("year", "a", "'y' is a consonant sound"),
    ("BA student", "a", "'B' is read 'bee' – a consonant sound"), ("doctor", "a", "starts with a consonant sound"),
]
ARTICLE_FILL = [  # sentence, answer, reason
    ("___ Ganga is a holy river.", "The", "names of rivers take 'the'"),
    ("___ Himalayas are the highest mountains in the world.", "The", "mountain ranges take 'the'"),
    ("___ sun rises in the east.", "The", "unique things take 'the'"),
    ("He is ___ best student in the class.", "the", "superlatives take 'the'"),
    ("___ Mount Everest is the highest peak.", "No article", "single mountain peaks take no article"),
    ("She plays ___ sitar beautifully.", "the", "musical instruments take 'the'"),
    ("They play ___ cricket every evening.", "No article", "games take no article"),
    ("___ Ramayana is a great epic.", "The", "holy books and epics take 'the'"),
    ("___ Indian Ocean lies to the south of India.", "The", "oceans and seas take 'the'"),
    ("___ Taj Mahal is in Agra.", "The", "famous buildings take 'the'"),
    ("I go to ___ bed at ten o'clock.", "No article", "'go to bed' (for its purpose) takes no article"),
    ("We travelled by ___ bus.", "No article", "'by + means of transport' takes no article"),
    ("___ honesty is the best policy.", "No article", "abstract nouns used generally take no article"),
    ("He visits his village once ___ week.", "a", "'once a week' – 'a' means 'per'"),
    ("Apples are sold at sixty rupees ___ kilo.", "a", "'a' means 'per'"),
    ("___ Rajdhani Express is late today.", "The", "names of trains take 'the'"),
    ("He is ___ only son of his parents.", "the", "'only' before a noun takes 'the'"),
    ("___ Sahara is the largest hot desert.", "The", "deserts take 'the'"),
    ("___ Nainital is a beautiful hill station.", "No article", "names of towns take no article"),
    ("She is ___ European.", "a", "'European' begins with a 'yu' sound"),
    ("___ English is spoken in many countries.", "No article", "names of languages take no article"),
    ("___ Netherlands is famous for tulips.", "The", "country names with a plural form take 'the'"),
    ("___ Gita teaches us to do our duty.", "The", "holy books take 'the'"),
]


def article_questions(bank, rng):
    for word, art, reason in ARTICLE_WORDS:
        bank.add(rng, f"Which article is used before '{word}'?", f"'{word}' से पहले कौन-सा आर्टिकल (article) लगेगा?",
                 art, ["a" if art == "an" else "an", "Either a or an", "No article"],
                 f"'{art} {word}' – {reason}.", f"'{art} {word}' – {reason}.")
    for sent, ans, reason in ARTICLE_FILL:
        opts = ["a", "an", "the", "No article"]
        if sent.startswith("___"):
            opts = ["A", "An", "The", "No article"]
        full = sent.replace("___ ", "" if ans == "No article" else f"{ans} ")
        bank.add(rng, f"Fill in the blank with the correct article:\n{sent}", f"सही आर्टिकल से रिक्त स्थान भरिए:\n{sent}",
                 ans, [o for o in opts if o != ans], f"{reason[0].upper() + reason[1:]}. Correct: {full}",
                 f"{reason}. सही: {full}", difficulty=2)


# -------------------------------------------------------- prepositions -----
PREPS = [
    ("She is afraid ___ dogs.", "of"), ("He is interested ___ painting.", "in"), ("Who is responsible ___ this mess?", "for"),
    ("He is capable ___ doing this job.", "of"), ("Are you aware ___ the new rule?", "of"), ("We are proud ___ our soldiers.", "of"),
    ("She is jealous ___ her cousin's success.", "of"), ("She is married ___ a doctor.", "to"), ("My bag is similar ___ yours.", "to"),
    ("This book is different ___ that one.", "from"), ("He was accused ___ theft.", "of"), ("He insisted ___ paying the bill.", "on"),
    ("Children depend ___ their parents.", "on"), ("Everyone must comply ___ the rules.", "with"),
    ("The rain prevented us ___ going out.", "from"), ("We must abide ___ the law.", "by"),
    ("I agree ___ you on this point.", "with"), ("Water consists ___ hydrogen and oxygen.", "of"),
    ("She succeeded ___ passing the exam.", "in"), ("This cloth is superior ___ that one.", "to"),
    ("His work is inferior ___ hers.", "to"), ("He died ___ malaria.", "of"), ("She is suffering ___ fever.", "from"),
    ("The room was devoid ___ furniture.", "of"), ("You can rely ___ him.", "on"), ("Please refrain ___ smoking.", "from"),
    ("I congratulate you ___ your success.", "on"), ("He apologised ___ coming late.", "for"),
    ("This land belongs ___ the government.", "to"), ("The police dealt ___ the crowd firmly.", "with"),
    ("I object ___ your remarks.", "to"), ("Please look ___ my plants while I am away.", "after"),
    ("We waited ___ the bus for an hour.", "for"), ("He has been ill ___ Monday.", "since"),
    ("She has lived here ___ ten years.", "for"), ("Divide the sweets ___ the two brothers.", "between"),
    ("Distribute the books ___ all the students.", "among"), ("The cat jumped ___ the well.", "into"),
    ("He is good ___ drawing.", "at"), ("She is kind ___ animals.", "to"), ("He is blind ___ one eye.", "of"),
    ("The train arrived ___ time.", "on"), ("We reached the station ___ time to catch the train.", "in"),
    ("He is senior ___ me in service.", "to"), ("I prefer walking ___ running.", "to"),
    ("He was angry ___ his brother.", "with"), ("She was angry ___ the delay.", "at"),
    ("The ship is ___ sea.", "at"), ("He is fond ___ sweets.", "of"), ("He was born ___ 1998.", "in"),
    ("The meeting is ___ Monday.", "on"), ("We met ___ midnight.", "at"), ("He is ___ the habit of reading at night.", "in"),
    ("The thief was charged ___ murder.", "with"), ("Translate this passage ___ Hindi.", "into"),
    ("She is addicted ___ her phone.", "to"), ("He was absent ___ school yesterday.", "from"),
    ("We should be loyal ___ our country.", "to"), ("The house is ___ fire!", "on"),
    ("I am sure ___ his honesty.", "of"), ("He is ignorant ___ the facts.", "of"), ("She is eager ___ learn.", "to"),
    ("Do not laugh ___ the poor.", "at"), ("He was sentenced ___ death.", "to"), ("The child was full ___ joy.", "of"),
    ("They live ___ Ranikhet.", "in"), ("The book is ___ the table.", "on"), ("He hid ___ the bed.", "under"),
    ("The bird flew ___ the river.", "over"), ("He walked ___ the road carefully.", "across"),
    ("She is keen ___ joining the army.", "on"), ("He is weak ___ mathematics.", "in"), ("They are talking ___ the exam.", "about"),
    ("He is famous ___ his honesty.", "for"), ("The boy was punished ___ lying.", "for"), ("I am tired ___ waiting.", "of"),
    ("He is short ___ money this month.", "of"), ("She is allergic ___ dust.", "to"), ("The teacher was pleased ___ the result.", "with"),
    ("He is shocked ___ the news.", "at"), ("Mount Kailash is ___ Tibet.", "in"), ("He was ashamed ___ his behaviour.", "of"),
]
PREP_POOL = ["of", "in", "for", "to", "from", "with", "on", "by", "at", "into", "since", "between", "among", "after",
             "under", "over", "across"]


def preposition_questions(bank, rng):
    for sent, p in PREPS:
        full = sent.replace("___", p)
        bank.add(rng, f"Choose the correct preposition:\n{sent}", f"सही प्रीपोज़िशन (preposition) चुनिए:\n{sent}",
                 p, [x for x in PREP_POOL if x != p], f"Correct: {full}", f"सही: {full}")


# --------------------------------------------------------- comparison -------
ADJ = [
    ("tall", "taller", "tallest"), ("big", "bigger", "biggest"), ("happy", "happier", "happiest"), ("good", "better", "best"),
    ("bad", "worse", "worst"), ("little", "less", "least"), ("many", "more", "most"), ("far", "farther", "farthest"),
    ("beautiful", "more beautiful", "most beautiful"), ("intelligent", "more intelligent", "most intelligent"),
    ("hot", "hotter", "hottest"), ("thin", "thinner", "thinnest"), ("easy", "easier", "easiest"), ("busy", "busier", "busiest"),
    ("large", "larger", "largest"), ("wise", "wiser", "wisest"), ("strong", "stronger", "strongest"),
    ("careful", "more careful", "most careful"), ("useful", "more useful", "most useful"), ("old", "older", "oldest"),
    ("young", "younger", "youngest"), ("cold", "colder", "coldest"), ("heavy", "heavier", "heaviest"),
    ("difficult", "more difficult", "most difficult"), ("famous", "more famous", "most famous"), ("rich", "richer", "richest"),
    ("clever", "cleverer", "cleverest"), ("narrow", "narrower", "narrowest"), ("brave", "braver", "bravest"),
    ("fast", "faster", "fastest"), ("high", "higher", "highest"), ("long", "longer", "longest"), ("wide", "wider", "widest"),
    ("dangerous", "more dangerous", "most dangerous"), ("honest", "more honest", "most honest"),
]
NOUNS_FOR_ADJ = {"tall": "boy", "big": "city", "happy": "child", "good": "player", "bad": "road", "far": "village",
                 "beautiful": "lake", "intelligent": "student", "hot": "month", "thin": "book", "easy": "question",
                 "busy": "market", "large": "state", "wise": "man", "strong": "wrestler", "careful": "driver",
                 "useful": "tool", "old": "temple", "young": "player", "cold": "place", "heavy": "box",
                 "difficult": "paper", "famous": "singer", "rich": "merchant", "clever": "fox", "narrow": "lane",
                 "brave": "soldier", "fast": "runner", "high": "peak", "long": "river", "wide": "road",
                 "dangerous": "animal", "honest": "officer"}


def comparison_questions(bank, rng):
    for pos, comp, sup in ADJ:
        noun = NOUNS_FOR_ADJ.get(pos)
        if not noun:
            continue
        double = f"more {comp}" if not comp.startswith("more") else f"more {pos}er"
        bank.add(rng, f"Fill in the blank:\nThis {noun} is ___ than that one.", f"रिक्त स्थान भरिए:\nThis {noun} is ___ than that one.",
                 comp, [pos, sup, double], f"'than' needs the comparative degree: {comp}.", f"'than' के साथ तुलनात्मक रूप: {comp}।")
        bank.add(rng, f"Fill in the blank:\nIt is the ___ {noun} in the district.", f"रिक्त स्थान भरिए:\nIt is the ___ {noun} in the district.",
                 sup, [pos, comp, f"most {sup}" if not sup.startswith("most") else f"{pos}est"],
                 f"'the … in the district' needs the superlative degree: {sup}.", f"'the … in the district' के साथ उत्तमावस्था: {sup}।")


# ----------------------------------------- plurals, gender, verb forms -------
PLURALS = [
    ("child", "children"), ("ox", "oxen"), ("mouse", "mice"), ("criterion", "criteria"), ("phenomenon", "phenomena"),
    ("analysis", "analyses"), ("crisis", "crises"), ("thesis", "theses"), ("sheep", "sheep"), ("deer", "deer"),
    ("knife", "knives"), ("wife", "wives"), ("hero", "heroes"), ("potato", "potatoes"), ("piano", "pianos"),
    ("radio", "radios"), ("tooth", "teeth"), ("goose", "geese"), ("louse", "lice"), ("cactus", "cacti"),
    ("fungus", "fungi"), ("alumnus", "alumni"), ("medium", "media"), ("bacterium", "bacteria"),
    ("son-in-law", "sons-in-law"), ("passer-by", "passers-by"), ("commander-in-chief", "commanders-in-chief"),
    ("leaf", "leaves"), ("thief", "thieves"), ("roof", "roofs"), ("chief", "chiefs"), ("belief", "beliefs"),
    ("woman", "women"), ("foot", "feet"), ("man-servant", "men-servants"), ("datum", "data"), ("index", "indices"),
    ("axis", "axes"), ("oasis", "oases"), ("half", "halves"), ("loaf", "loaves"), ("calf", "calves"), ("echo", "echoes"),
    ("photo", "photos"), ("lady", "ladies"), ("day", "days"), ("city", "cities"), ("valley", "valleys"),
]


def _plural_wrong(s, p):
    out = {s + "s", s + "es", s[:-1] + "ies" if s.endswith("y") else s + "ies", p + "s", s + "en"}
    if s.endswith("f"):
        out.add(s[:-1] + "ves")
    if s.endswith("fe"):
        out.add(s + "s")
    return sorted(w for w in out if w != p)


GENDER = [
    ("lion", "lioness"), ("tiger", "tigress"), ("actor", "actress"), ("host", "hostess"), ("hero", "heroine"),
    ("emperor", "empress"), ("duke", "duchess"), ("nephew", "niece"), ("horse", "mare"), ("bull", "cow"),
    ("cock", "hen"), ("drake", "duck"), ("gander", "goose"), ("monk", "nun"), ("wizard", "witch"), ("lord", "lady"),
    ("fox", "vixen"), ("stag", "hind"), ("colt", "filly"), ("peacock", "peahen"), ("landlord", "landlady"),
    ("widower", "widow"), ("god", "goddess"), ("headmaster", "headmistress"), ("husband", "wife"), ("king", "queen"),
    ("prince", "princess"), ("uncle", "aunt"), ("son", "daughter"), ("bachelor", "spinster"), ("bridegroom", "bride"),
    ("murderer", "murderess"), ("waiter", "waitress"), ("he-goat", "she-goat"),
]
VERB_FORMS = [
    ("swim", "swam", "swum"), ("begin", "began", "begun"), ("drink", "drank", "drunk"), ("ring", "rang", "rung"),
    ("sing", "sang", "sung"), ("write", "wrote", "written"), ("ride", "rode", "ridden"), ("choose", "chose", "chosen"),
    ("freeze", "froze", "frozen"), ("speak", "spoke", "spoken"), ("break", "broke", "broken"), ("steal", "stole", "stolen"),
    ("wear", "wore", "worn"), ("tear", "tore", "torn"), ("fly", "flew", "flown"), ("grow", "grew", "grown"),
    ("throw", "threw", "thrown"), ("draw", "drew", "drawn"), ("lie (rest)", "lay", "lain"), ("lay", "laid", "laid"),
    ("rise", "rose", "risen"), ("forbid", "forbade", "forbidden"), ("forgive", "forgave", "forgiven"), ("go", "went", "gone"),
    ("eat", "ate", "eaten"), ("shake", "shook", "shaken"), ("sink", "sank", "sunk"), ("shrink", "shrank", "shrunk"),
    ("strike", "struck", "struck"), ("swear", "swore", "sworn"), ("bite", "bit", "bitten"), ("hide", "hid", "hidden"),
    ("seek", "sought", "sought"), ("teach", "taught", "taught"), ("catch", "caught", "caught"), ("bring", "brought", "brought"),
    ("think", "thought", "thought"), ("fight", "fought", "fought"), ("lead", "led", "led"), ("flee", "fled", "fled"),
    ("cling", "clung", "clung"), ("sting", "stung", "stung"), ("swing", "swung", "swung"), ("dig", "dug", "dug"),
    ("beat", "beat", "beaten"), ("bear", "bore", "borne"), ("blow", "blew", "blown"), ("drive", "drove", "driven"),
    ("fall", "fell", "fallen"), ("forget", "forgot", "forgotten"), ("give", "gave", "given"), ("know", "knew", "known"),
    ("see", "saw", "seen"), ("take", "took", "taken"), ("weave", "wove", "woven"), ("arise", "arose", "arisen"),
]


def word_form_questions(bank, rng):
    for s, p in PLURALS:
        bank.add(rng, f"What is the plural of '{s}'?", f"'{s}' का बहुवचन (plural) क्या है?", p, _plural_wrong(s, p),
                 f"{s} → {p}.", f"{s} → {p}।")
    fem = [f for _, f in GENDER]
    for m, f in GENDER:
        bank.add(rng, f"What is the feminine of '{m}'?", f"'{m}' का स्त्रीलिंग (feminine) क्या है?", f,
                 [x for x in fem if x != f], f"{m} → {f}.", f"{m} → {f}।")
    pasts = [v[1] for v in VERB_FORMS]
    pps = [v[2] for v in VERB_FORMS]
    for base, past, pp in VERB_FORMS:
        b = base.split(" ")[0]
        reg = b + "d" if b.endswith("e") else b + "ed"
        w1 = sorted({pp, reg} - {past}) + [x for x in rng.sample(pasts, 4) if x != past]
        bank.add(rng, f"What is the past tense (V2) of '{base}'?", f"'{base}' का भूतकाल रूप (V2) क्या है?", past, w1,
                 f"{base} – {past} – {pp}.", f"{base} – {past} – {pp}।")
        if pp != past:
            w2 = sorted({past, reg} - {pp}) + [x for x in rng.sample(pps, 4) if x != pp]
            bank.add(rng, f"What is the past participle (V3) of '{base}'?", f"'{base}' का तृतीय रूप (V3) क्या है?", pp, w2,
                     f"{base} – {past} – {pp}.", f"{base} – {past} – {pp}।")


# -------------------------------------------------------------- voice ------
VOICE_SUBJ = [("Ravi", "s"), ("The teacher", "s"), ("My mother", "s"), ("The workers", "p"), ("The farmers", "p")]
VOICE_VERBS = [  # base, s-form, past, pp, -ing, object, object number
    ("write", "writes", "wrote", "written", "writing", "a letter", "s"),
    ("clean", "cleans", "cleaned", "cleaned", "cleaning", "the rooms", "p"),
    ("paint", "paints", "painted", "painted", "painting", "the house", "s"),
    ("water", "waters", "watered", "watered", "watering", "the plants", "p"),
    ("wash", "washes", "washed", "washed", "washing", "the clothes", "p"),
    ("cook", "cooks", "cooked", "cooked", "cooking", "the food", "s"),
    ("repair", "repairs", "repaired", "repaired", "repairing", "the road", "s"),
    ("plant", "plants", "planted", "planted", "planting", "trees", "p"),
    ("build", "builds", "built", "built", "building", "a wall", "s"),
    ("sell", "sells", "sold", "sold", "selling", "vegetables", "p"),
    ("make", "makes", "made", "made", "making", "a cake", "s"),
    ("check", "checks", "checked", "checked", "checking", "the answer sheets", "p"),
    ("feed", "feeds", "fed", "fed", "feeding", "the animals", "p"),
    ("open", "opens", "opened", "opened", "opening", "the gate", "s"),
    ("deliver", "delivers", "delivered", "delivered", "delivering", "the parcels", "p"),
    ("prepare", "prepares", "prepared", "prepared", "preparing", "the report", "s"),
    ("grow", "grows", "grew", "grown", "growing", "rice", "s"),
    ("teach", "teaches", "taught", "taught", "teaching", "the students", "p"),
]


def _cap(s):
    return s[0].upper() + s[1:]


def _by(subj):
    return subj if subj[0].isupper() and subj.split()[0] not in ("The", "My") else subj[0].lower() + subj[1:]


def voice_questions(bank, rng):
    combos = [(s, v) for s in VOICE_SUBJ for v in VOICE_VERBS]
    rng.shuffle(combos)
    count = {}
    for (subj, sk), v in combos:
        base, s3, past, pp, ing, obj, on = v
        be_now = "is" if on == "s" else "are"
        be_past = "was" if on == "s" else "were"
        has = "has" if on == "s" else "have"
        agent = _by(subj)
        o = _cap(obj)
        forms = {
            "present": (f"{subj} {s3 if sk == 's' else base} {obj}.", f"{o} {be_now} {pp} by {agent}."),
            "past": (f"{subj} {past} {obj}.", f"{o} {be_past} {pp} by {agent}."),
            "future": (f"{subj} will {base} {obj}.", f"{o} will be {pp} by {agent}."),
            "pres_cont": (f"{subj} {'is' if sk == 's' else 'are'} {ing} {obj}.", f"{o} {be_now} being {pp} by {agent}."),
            "past_cont": (f"{subj} {'was' if sk == 's' else 'were'} {ing} {obj}.", f"{o} {be_past} being {pp} by {agent}."),
            "pres_perf": (f"{subj} {'has' if sk == 's' else 'have'} {pp} {obj}.", f"{o} {has} been {pp} by {agent}."),
            "past_perf": (f"{subj} had {pp} {obj}.", f"{o} had been {pp} by {agent}."),
            "modal": (f"{subj} can {base} {obj}.", f"{o} can be {pp} by {agent}."),
        }
        rules = {
            "present": "Simple present → is/are/am + V3", "past": "Simple past → was/were + V3",
            "future": "Future → will be + V3", "pres_cont": "Present continuous → is/are being + V3",
            "past_cont": "Past continuous → was/were being + V3", "pres_perf": "Present perfect → has/have been + V3",
            "past_perf": "Past perfect → had been + V3", "modal": "Modal → can be + V3",
        }
        for key, (active, passive) in forms.items():
            if count.get(key, 0) >= 32:
                continue
            wrong = [p for k, (_, p) in forms.items() if k != key]
            rng.shuffle(wrong)
            if bank.add(rng, f"Choose the passive voice of:\n{active}", f"निम्न वाक्य का कर्मवाच्य (passive voice) चुनिए:\n{active}",
                        passive, wrong[:5], f"{rules[key]}. Passive: {passive}", f"{rules[key]}. कर्मवाच्य: {passive}", difficulty=2):
                count[key] = count.get(key, 0) + 1


# -------------------------------------------------------- confusables -------
CONFUSABLE = [  # sentence, answer, wrong
    ("The ___ of our school is very strict.", "principal", ["principle"]),
    ("Honesty is a good ___ to follow.", "principle", ["principal"]),
    ("The bus was ___ at the signal.", "stationary", ["stationery"]),
    ("He bought pens and other ___.", "stationery", ["stationary"]),
    ("The new rule will ___ all students.", "affect", ["effect"]),
    ("The medicine had a quick ___.", "effect", ["affect"]),
    ("She paid me a ___ on my work.", "compliment", ["complement"]),
    ("Please ___ me on the right course.", "advise", ["advice"]),
    ("He gave me good ___.", "advice", ["advise"]),
    ("Don't ___ your ticket.", "lose", ["loose"]),
    ("This shirt is too ___.", "loose", ["lose"]),
    ("The dog wagged ___ tail.", "its", ["it's"]),
    ("___ raining heavily.", "It's", ["Its"]),
    ("Everyone came ___ Mohan.", "except", ["accept"]),
    ("Please ___ my apology.", "accept", ["except"]),
    ("We had ice cream for ___.", "dessert", ["desert"]),
    ("The Thar is a hot ___.", "desert", ["dessert"]),
    ("Take a deep ___.", "breath", ["breathe"]),
    ("It is hard to ___ in smoke.", "breathe", ["breath"]),
    ("He is an ___ scientist.", "eminent", ["imminent"]),
    ("A storm is ___; stay indoors.", "imminent", ["eminent"]),
    ("The ___ of the soldiers was high.", "morale", ["moral"]),
    ("The ___ of the story is 'never give up'.", "moral", ["morale"]),
    ("The town ___ met on Monday.", "council", ["counsel"]),
    ("I could not ___ the book in the library.", "find", ["found"]),
    ("Divide the money ___ the two of them.", "between", ["among"]),
    ("We will meet ___ week.", "next", ["nearest"]),
    ("She is ___ than her sister.", "older", ["elder"]),
    ("My ___ brother lives in Haldwani.", "elder", ["older"]),
    ("There are ___ people here than yesterday.", "fewer", ["less"]),
    ("There is ___ water in the tank today.", "less", ["fewer"]),
    ("The letter was ___ by post.", "sent", ["send"]),
    ("I have ___ my homework.", "done", ["did"]),
    ("Please ___ the book on the table.", "lay", ["lie"]),
    ("I want to ___ down for a while.", "lie", ["lay"]),
]


def confusable_questions(bank, rng):
    for sent, ans, wrong in CONFUSABLE:
        # Fillers are misspellings of the answer, so only one option can fit.
        opts = wrong + [m for m in _misspell(ans, rng) if m not in wrong][: 3 - len(wrong)]
        full = sent.replace("___", ans)
        bank.add(rng, f"Choose the correct word:\n{sent}", f"सही शब्द चुनिए:\n{sent}", ans, opts,
                 f"Correct: {full}", f"सही: {full}", difficulty=2)


# ----------------------------------------------------------- spelling ------
SPELL_WORDS = [
    "accidentally", "acquaintance", "address", "aggressive", "apparent", "appearance", "argument", "assassination",
    "attendance", "awkward", "bureaucracy", "business", "calendar", "category", "cemetery", "colleague", "commitment",
    "competition", "conscious", "consensus", "convenience", "correspondence", "curiosity", "deceive",
    "definite", "dependent", "desperate", "dilemma", "disappear", "disappoint", "discipline", "efficient", "eighth",
    "eligible", "embarrassment", "entrepreneur", "equipment", "especially", "existence", "experience", "familiar",
    "fascinate", "February", "foreign", "forty", "gauge", "grammar", "guarantee", "harass", "height",
    "hierarchy", "humorous", "hygiene", "immediately", "independent", "intelligence", "interrupt", "irrelevant",
    "leisure", "liaison", "library", "licence", "lightning", "maintenance", "manoeuvre",
    "mischievous", "misspell", "noticeable", "occasion", "occasionally", "occurred", "omission", "opportunity",
    "parallel", "parliament", "perseverance", "persistent", "personnel", "possession", "preferred", "privilege",
    "professor", "publicly", "receipt", "recommend", "reference", "relevant", "religious", "rhythm", "schedule",
    "secretary", "siege", "succeed", "successful", "surprise", "temperature", "threshold", "tomorrow", "tongue",
    "truly", "until", "vacuum", "vegetable", "Wednesday", "weird", "writing",
]


def _misspell(word, rng):
    w = word
    out = set()
    import re
    m = re.search(r"([bcdfglmnprst])\1", w)
    if m:
        out.add(w[:m.start()] + w[m.start() + 1:])  # undouble
    for i, ch in enumerate(w[1:-1], start=1):
        if ch in "bcdfglmnprst" and w[i - 1] != ch and w[i + 1] != ch and w[i - 1] in "aeiou":
            out.add(w[:i] + ch + w[i:])  # double
            break
    if "ie" in w:
        out.add(w.replace("ie", "ei", 1))
    if "ei" in w:
        out.add(w.replace("ei", "ie", 1))
    for a, b in (("ance", "ence"), ("ence", "ance"), ("ant", "ent"), ("ent", "ant"), ("ible", "able"), ("able", "ible"),
                 ("our", "or"), ("ary", "ery"), ("ery", "ary"), ("tion", "sion"), ("sc", "s"), ("ph", "f")):
        if a in w:
            out.add(w.replace(a, b, 1))
    vowels = [i for i, c in enumerate(w) if c in "aeiou" and 0 < i < len(w) - 1]
    for i in vowels[:3]:
        for v in "aeiou":
            if v != w[i]:
                out.add(w[:i] + v + w[i + 1:])
                break
    out.discard(w)
    out = sorted(out)
    rng.shuffle(out)
    return out[:6]


def spelling_questions(bank, rng):
    for word in SPELL_WORDS:
        wrong = _misspell(word, rng)
        if len(wrong) < 3:
            continue
        bank.add(rng, "Choose the correctly spelt word.", "सही वर्तनी वाला शब्द चुनिए।",
                 word, wrong, f"Correct spelling: {word}.", f"सही वर्तनी: {word}।")


# -------------------------------------------------------------- words -------
SYN3 = [
    ("Abhor", "Hate"), ("Absurd", "Ridiculous"), ("Accord", "Agreement"), ("Acumen", "Shrewdness"), ("Adamant", "Unyielding"),
    ("Adept", "Skilful"), ("Admonish", "Warn"), ("Adversary", "Opponent"), ("Affable", "Friendly"), ("Aggravate", "Worsen"),
    ("Alacrity", "Eagerness"), ("Allay", "Calm"), ("Allure", "Attract"), ("Amend", "Correct"), ("Ample", "Plenty"),
    ("Animosity", "Hostility"), ("Annihilate", "Destroy"), ("Apprehend", "Arrest"), ("Aptitude", "Talent"), ("Ardent", "Passionate"),
    ("Ascend", "Climb"), ("Assent", "Approval"), ("Astute", "Clever"), ("Atrocious", "Wicked"), ("Augment", "Increase"),
    ("Authentic", "Real"), ("Avarice", "Greed"), ("Banal", "Commonplace"), ("Barren", "Infertile"), ("Bashful", "Shy"),
    ("Berate", "Scold"), ("Blatant", "Obvious"), ("Bleak", "Dismal"), ("Blunder", "Mistake"), ("Bolster", "Support"),
    ("Brittle", "Breakable"), ("Brusque", "Abrupt"), ("Calamity", "Disaster"), ("Capricious", "Fickle"), ("Captivate", "Charm"),
    ("Cease", "Stop"), ("Censure", "Criticise"), ("Clandestine", "Secret"), ("Coerce", "Force"), ("Cogent", "Convincing"),
    ("Colossal", "Huge"), ("Compassion", "Sympathy"), ("Competent", "Capable"), ("Complacent", "Self-satisfied"), ("Comply", "Obey"),
    ("Consent", "Permission"), ("Contemplate", "Consider"), ("Copious", "Abundant"), ("Courteous", "Polite"), ("Cryptic", "Mysterious"),
    ("Dainty", "Delicate"), ("Dearth", "Shortage"), ("Debacle", "Fiasco"), ("Decipher", "Decode"), ("Defiant", "Rebellious"),
    ("Deft", "Nimble"), ("Delineate", "Describe"), ("Demolish", "Destroy"), ("Denounce", "Condemn"), ("Deride", "Mock"),
    ("Despondent", "Hopeless"), ("Destitute", "Poor"), ("Deter", "Discourage"), ("Devout", "Religious"), ("Diffident", "Shy"),
    ("Disdain", "Scorn"), ("Dismal", "Gloomy"), ("Disparity", "Difference"), ("Divulge", "Reveal"), ("Dormant", "Inactive"),
    ("Drowsy", "Sleepy"), ("Durable", "Lasting"), ("Ecstasy", "Delight"), ("Elated", "Overjoyed"), ("Elude", "Escape"),
    ("Embellish", "Decorate"), ("Emulate", "Imitate"), ("Endorse", "Approve"), ("Enhance", "Improve"), ("Enmity", "Hatred"),
    ("Ensue", "Follow"), ("Entice", "Tempt"), ("Ephemeral", "Short-lived"), ("Equivocal", "Ambiguous"), ("Erroneous", "Wrong"),
    ("Esteem", "Respect"), ("Exasperate", "Annoy"), ("Exonerate", "Acquit"), ("Exorbitant", "Excessive"), ("Expedite", "Hasten"),
    ("Explicit", "Clear"), ("Exquisite", "Beautiful"), ("Extol", "Praise"), ("Fabricate", "Invent"), ("Facile", "Easy"),
    ("Fatigue", "Tiredness"), ("Feasible", "Possible"), ("Ferocious", "Fierce"), ("Fickle", "Changeable"), ("Fidelity", "Loyalty"),
    ("Flagrant", "Glaring"), ("Flourish", "Thrive"), ("Forlorn", "Lonely"), ("Fortitude", "Courage"), ("Frail", "Weak"),
    ("Frantic", "Frenzied"), ("Furtive", "Sly"), ("Gallant", "Brave"), ("Garrulous", "Talkative"), ("Gigantic", "Huge"),
    ("Glee", "Joy"), ("Grief", "Sorrow"), ("Grim", "Stern"), ("Gullible", "Naive"), ("Hackneyed", "Overused"),
    ("Harbinger", "Forerunner"), ("Heinous", "Atrocious"), ("Hilarious", "Funny"), ("Hinder", "Obstruct"), ("Homage", "Tribute"),
    ("Hypocrisy", "Pretence"), ("Idle", "Inactive"), ("Illustrious", "Famous"), ("Immaculate", "Spotless"), ("Impede", "Hinder"),
    ("Impetuous", "Rash"), ("Implore", "Beg"), ("Impudent", "Rude"), ("Inane", "Silly"), ("Incite", "Provoke"),
    ("Indigent", "Needy"), ("Infamous", "Notorious"), ("Ingenious", "Clever"), ("Inquisitive", "Curious"), ("Insolent", "Disrespectful"),
    ("Intrepid", "Fearless"), ("Irate", "Angry"), ("Jubilant", "Rejoicing"), ("Kindle", "Ignite"), ("Lament", "Mourn"),
    ("Lavish", "Extravagant"), ("Lenient", "Tolerant"), ("Loathe", "Detest"), ("Lofty", "High"), ("Lustre", "Shine"),
    ("Magnanimous", "Generous"), ("Malevolent", "Evil"), ("Mammoth", "Enormous"), ("Melancholy", "Sadness"), ("Menace", "Threat"),
    ("Meticulous", "Careful"), ("Mimic", "Copy"), ("Morose", "Sullen"), ("Naive", "Innocent"), ("Nimble", "Quick"),
    ("Nocturnal", "Nightly"), ("Nomad", "Wanderer"), ("Nuisance", "Annoyance"), ("Obedient", "Dutiful"), ("Oblivious", "Unaware"),
    ("Obscure", "Unclear"), ("Odious", "Hateful"), ("Opaque", "Cloudy"), ("Ostracise", "Exclude"), ("Pacify", "Calm"),
    ("Paramount", "Supreme"), ("Paucity", "Scarcity"), ("Peculiar", "Strange"), ("Penury", "Poverty"), ("Perilous", "Dangerous"),
    ("Placid", "Calm"), ("Plausible", "Believable"), ("Plight", "Predicament"), ("Precise", "Exact"), ("Proficient", "Expert"),
    ("Prohibit", "Forbid"), ("Prompt", "Quick"), ("Prosperous", "Thriving"), ("Provoke", "Incite"), ("Quaint", "Old-fashioned"),
    ("Rebuke", "Reprimand"), ("Recede", "Retreat"), ("Reckless", "Careless"), ("Remorse", "Regret"), ("Renounce", "Give up"),
    ("Repel", "Drive back"), ("Replenish", "Refill"), ("Rigorous", "Strict"), ("Robust", "Strong"), ("Rustic", "Rural"),
    ("Sagacious", "Wise"), ("Scanty", "Insufficient"), ("Serene", "Peaceful"), ("Shrewd", "Astute"), ("Slender", "Slim"),
    ("Solace", "Comfort"), ("Sombre", "Dark"), ("Spurious", "Fake"), ("Stagnant", "Still"), ("Stringent", "Strict"),
    ("Subdue", "Overpower"), ("Succinct", "Brief"), ("Superficial", "Shallow"), ("Swift", "Fast"), ("Taciturn", "Reserved"),
    ("Tangible", "Concrete"), ("Tardy", "Late"), ("Terse", "Concise"), ("Timid", "Fearful"), ("Toil", "Labour"),
    ("Trivial", "Unimportant"), ("Turmoil", "Chaos"), ("Ubiquitous", "Everywhere"), ("Usurp", "Seize"), ("Vacillate", "Waver"),
    ("Venerate", "Worship"), ("Verbose", "Wordy"), ("Vex", "Annoy"), ("Vicious", "Cruel"), ("Vivid", "Bright"),
    ("Wane", "Decline"), ("Wary", "Cautious"), ("Weary", "Tired"), ("Wholesome", "Healthy"), ("Yearn", "Long for"),
]
ANT3 = [
    ("Abundant", "Scarce"), ("Accelerate", "Slow down"), ("Admit", "Deny"), ("Advance", "Retreat"), ("Allow", "Forbid"),
    ("Amateur", "Professional"), ("Ample", "Insufficient"), ("Approve", "Reject"), ("Arrival", "Departure"), ("Asset", "Liability"),
    ("Attack", "Defend"), ("Barren", "Fertile"), ("Beautiful", "Ugly"), ("Begin", "End"), ("Bitter", "Sweet"),
    ("Blunt", "Sharp"), ("Borrow", "Lend"), ("Bright", "Dull"), ("Calm", "Agitated"), ("Captive", "Free"),
    ("Cheap", "Costly"), ("Clever", "Foolish"), ("Common", "Rare"), ("Complex", "Simple"), ("Conceal", "Reveal"),
    ("Contract", "Expand"), ("Courage", "Cowardice"), ("Cruel", "Kind"), ("Deep", "Shallow"), ("Defeat", "Victory"),
    ("Destroy", "Create"), ("Difficult", "Easy"), ("Divide", "Unite"), ("Doubt", "Trust"), ("Early", "Late"),
    ("Entrance", "Exit"), ("Exclude", "Include"), ("Export", "Import"), ("External", "Internal"), ("Fact", "Fiction"),
    ("Failure", "Success"), ("Fake", "Genuine"), ("Feeble", "Strong"), ("Forget", "Remember"), ("Fresh", "Stale"),
    ("Friend", "Enemy"), ("Frown", "Smile"), ("Gain", "Loss"), ("Giant", "Dwarf"), ("Gloomy", "Cheerful"),
    ("Hard", "Soft"), ("Harmful", "Harmless"), ("Hate", "Love"), ("Heavy", "Light"), ("Hostile", "Friendly"),
    ("Humid", "Dry"), ("Idle", "Busy"), ("Ignorance", "Knowledge"), ("Inhale", "Exhale"), ("Innocent", "Guilty"),
    ("Junior", "Senior"), ("Kind", "Cruel"), ("Lengthen", "Shorten"), ("Liquid", "Solid"), ("Loose", "Tight"),
    ("Lower", "Raise"), ("Merry", "Sad"), ("Minor", "Major"), ("Minimum", "Maximum"), ("Misery", "Happiness"),
    ("Noisy", "Quiet"), ("Obedient", "Disobedient"), ("Often", "Seldom"), ("Optimism", "Pessimism"), ("Order", "Chaos"),
    ("Original", "Copy"), ("Partial", "Complete"), ("Peace", "War"), ("Polite", "Rude"), ("Poverty", "Wealth"),
    ("Presence", "Absence"), ("Private", "Public"), ("Punish", "Reward"), ("Pure", "Impure"), ("Question", "Answer"),
    ("Reject", "Accept"), ("Rough", "Smooth"), ("Ruin", "Restore"), ("Sacred", "Profane"), ("Safe", "Dangerous"),
    ("Scatter", "Collect"), ("Severe", "Mild"), ("Sharp", "Blunt"), ("Shy", "Bold"), ("Sorrow", "Joy"),
    ("Spend", "Save"), ("Stingy", "Generous"), ("Stupid", "Intelligent"), ("Sunrise", "Sunset"), ("Swift", "Slow"),
    ("Temporary", "Permanent"), ("Tiny", "Huge"), ("Top", "Bottom"), ("Tragedy", "Comedy"), ("Truth", "Lie"),
    ("Ugly", "Beautiful"), ("Upward", "Downward"), ("Valid", "Invalid"), ("Vertical", "Horizontal"), ("Vice", "Virtue"),
    ("Visible", "Invisible"), ("Wide", "Narrow"), ("Wild", "Tame"), ("Win", "Lose"), ("Youth", "Old age"),
    ("Zeal", "Apathy"), ("Affluent", "Impoverished"), ("Amiable", "Hostile"), ("Ascent", "Descent"), ("Augment", "Diminish"),
    ("Benevolent", "Malevolent"), ("Brevity", "Verbosity"), ("Cordial", "Unfriendly"), ("Deficient", "Adequate"), ("Diligent", "Lazy"),
    ("Eminent", "Unknown"), ("Exodus", "Influx"), ("Frugal", "Extravagant"), ("Gregarious", "Unsociable"), ("Hamper", "Help"),
    ("Humility", "Pride"), ("Lenient", "Strict"), ("Meagre", "Plentiful"), ("Novice", "Expert"), ("Obscure", "Clear"),
    ("Prudent", "Rash"), ("Tranquil", "Turbulent"), ("Vague", "Precise"), ("Zenith", "Nadir"),
]
ONE_WORD3 = [
    ("A person who cannot be corrected", "Incorrigible"), ("A speech made without preparation", "Extempore"),
    ("One who loves his country", "Patriot"), ("One who betrays his country", "Traitor"), ("A place where coins are made", "Mint"),
    ("A place where bees are kept", "Apiary"), ("A place where dead bodies are kept", "Mortuary"),
    ("A list of books", "Catalogue"), ("One who does not believe in God", "Atheist"), ("One who believes in God", "Theist"),
    ("A study of birds", "Ornithology"), ("A study of insects", "Entomology"), ("A study of earthquakes", "Seismology"),
    ("A study of the mind", "Psychology"), ("A disease spreading over a large area", "Epidemic"),
    ("A disease spreading across many countries", "Pandemic"), ("Fear of water", "Hydrophobia"), ("Fear of heights", "Acrophobia"),
    ("Fear of closed spaces", "Claustrophobia"), ("Government by the people", "Democracy"), ("Government by one person", "Autocracy"),
    ("Government by a few", "Oligarchy"), ("Government by officials", "Bureaucracy"), ("Rule by the rich", "Plutocracy"),
    ("One who eats too much", "Glutton"), ("One who walks in sleep", "Somnambulist"), ("One who collects stamps", "Philatelist"),
    ("One who loves mankind", "Philanthropist"), ("One who hates mankind", "Misanthrope"), ("Killing of a king", "Regicide"),
    ("Killing of a brother", "Fratricide"), ("Killing of a human being", "Homicide"), ("Killing of oneself", "Suicide"),
    ("Killing of an infant", "Infanticide"), ("That which cannot be read", "Illegible"), ("That which cannot be seen", "Invisible"),
    ("That which cannot be avoided", "Inevitable"), ("That which cannot be imitated", "Inimitable"),
    ("That which cannot be believed", "Incredible"), ("That which can be eaten", "Edible"), ("That which cannot be cured", "Incurable"),
    ("That which cannot be repaired", "Irreparable"), ("That which cannot be defeated", "Invincible"),
    ("That which cannot be heard", "Inaudible"), ("That which cannot be described", "Indescribable"),
    ("A person who is present everywhere", "Omnipresent"), ("A person who knows everything", "Omniscient"),
    ("A person who is all-powerful", "Omnipotent"), ("A person who speaks two languages", "Bilingual"),
    ("A person who travels on foot", "Pedestrian"), ("One who leaves his country to live in another", "Emigrant"),
    ("One who comes into a country to live", "Immigrant"), ("A child whose parents are dead", "Orphan"),
    ("A woman whose husband is dead", "Widow"), ("A man whose wife is dead", "Widower"), ("A period of ten years", "Decade"),
    ("A period of a hundred years", "Century"), ("A period of a thousand years", "Millennium"), ("Happening every year", "Annual"),
    ("Happening every two years", "Biennial"), ("Lasting for a short time", "Transient"), ("Words written on a tomb", "Epitaph"),
    ("Life story written by oneself", "Autobiography"), ("Life story written by someone else", "Biography"),
    ("A remedy for all diseases", "Panacea"), ("Medicine that works against poison", "Antidote"),
    ("A place where grain is stored", "Granary"), ("A place where arms are kept", "Armoury"), ("A group of ships", "Fleet"),
    ("A doctor for children", "Paediatrician"), ("A doctor for the eyes", "Ophthalmologist"), ("A doctor for the skin", "Dermatologist"),
    ("A doctor for the heart", "Cardiologist"), ("A doctor for teeth", "Dentist"), ("One who looks on the bright side", "Optimist"),
    ("One who looks on the dark side", "Pessimist"), ("Animals that eat only plants", "Herbivores"),
    ("Animals that eat flesh", "Carnivores"), ("Animals that eat both plants and flesh", "Omnivores"),
    ("A person new to a job", "Novice"), ("A person easily deceived", "Gullible"), ("Work done without payment", "Voluntary"),
    ("Something no longer in use", "Obsolete"), ("A written statement made on oath", "Affidavit"),
    ("Handwriting that cannot be read", "Illegible"), ("The first speech of a new member", "Maiden speech"),
    ("Murder of a large number of people", "Massacre"), ("Too much talk", "Verbosity"),
]
IDIOMS3 = [
    ("At one's wits' end", "Totally confused"), ("Back to square one", "Start again from the beginning"),
    ("Beat a dead horse", "Waste effort on a finished matter"), ("Bite off more than one can chew", "Take on too much"),
    ("Blow hot and cold", "Keep changing one's opinion"), ("Bolt from the blue", "A complete surprise"),
    ("Burn one's boats", "Leave no way to go back"), ("By the skin of one's teeth", "Only just"),
    ("Call a spade a spade", "Speak frankly"), ("Chew the cud", "Think deeply"), ("Cut corners", "Do something cheaply or carelessly"),
    ("Draw the line", "Set a limit"), ("Eat humble pie", "Admit a mistake humbly"), ("Every cloud has a silver lining", "There is hope in every difficulty"),
    ("Fall flat", "Fail to have the expected effect"), ("Fly off the handle", "Lose one's temper suddenly"),
    ("Get cold feet", "Become nervous before an event"), ("Give up the ghost", "Die"), ("Go the extra mile", "Make more effort than expected"),
    ("Hang by a thread", "Be in great danger"), ("Have a chip on one's shoulder", "Hold a grudge"),
    ("Hit below the belt", "Act unfairly"), ("In a nutshell", "In brief"), ("Keep at arm's length", "Avoid being friendly"),
    ("Kill two birds with one stone", "Achieve two aims with one action"), ("Leave no stone unturned", "Try every possible means"),
    ("Let sleeping dogs lie", "Avoid stirring up old trouble"), ("Make hay while the sun shines", "Use an opportunity while it lasts"),
    ("Move heaven and earth", "Try everything possible"), ("Not one's cup of tea", "Not what one likes"),
    ("On the cards", "Likely to happen"), ("Over the moon", "Very happy"), ("Pay through the nose", "Pay too much"),
    ("Put the cart before the horse", "Do things in the wrong order"), ("Read between the lines", "Find the hidden meaning"),
    ("Rest on one's laurels", "Be satisfied with past success"), ("Sit on the fence", "Stay neutral"),
    ("Show the white feather", "Act like a coward"), ("Take to one's heels", "Run away"), ("Talk shop", "Talk about work"),
    ("The apple of one's eye", "Someone very dear"), ("Tie the knot", "Get married"), ("Turn over a new leaf", "Change for the better"),
    ("Under a cloud", "Under suspicion"), ("Walk on eggshells", "Be very careful not to offend"), ("Wet blanket", "One who spoils the fun"),
    ("When pigs fly", "Never"), ("Win hands down", "Win easily"), ("A storm in a teacup", "A big fuss over a small matter"),
    ("A drop in the ocean", "A very small amount"), ("All ears", "Listening eagerly"), ("An axe to grind", "A selfish motive"),
    ("Apple of discord", "Cause of a quarrel"), ("At sixes and sevens", "In confusion"), ("Beat about the bush", "Avoid the main point"),
    ("Cool one's heels", "Be kept waiting"), ("Gift of the gab", "Talent for speaking"), ("Hot potato", "A difficult issue"),
    ("Out of the woods", "Out of danger"), ("Pass the buck", "Shift responsibility"),
]


def vocab_questions(bank, rng):
    from .english import ANT, IDIOMS, ONE_WORD, SYN  # noqa: PLC0415
    from .english_more import ANT2, IDIOMS2, ONE_WORD2, SYN2  # noqa: PLC0415
    have_s = {a.lower() for a, _ in SYN + SYN2}
    have_a = {a.lower() for a, _ in ANT + ANT2}
    have_o = {b.lower() for _, b in ONE_WORD + ONE_WORD2}
    have_i = {a.lower() for a, _ in IDIOMS + IDIOMS2}
    syn = [(a, a, b, b) for a, b in SYN3 if a.lower() not in have_s]
    ant = [(a, a, b, b) for a, b in ANT3 if a.lower() not in have_a]
    ow = [(a, a, b, b) for a, b in ONE_WORD3 if b.lower() not in have_o]
    idi = [(a, a, b, b) for a, b in IDIOMS3 if a.lower() not in have_i]

    # Words linked as synonyms anywhere form one meaning cluster; a wrong option
    # never comes from the answer's (or the question word's) cluster.
    parent = {}

    def find(x):
        x = x.lower()
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in SYN + SYN2 + SYN3:
        parent[find(a)] = find(b)

    def cluster(w):
        return find(w)

    syn_b = [b for _, _, b, _ in syn]
    for a, _, b, _ in syn:
        bad = {cluster(a), cluster(b)}
        wrong = [w for w in syn_b if cluster(w) not in bad]
        bank.add(rng, f"Choose the word closest in meaning to '{a}'.", f"'{a}' के अर्थ के सबसे निकट शब्द चुनिए।", b, wrong,
                 f"{a} = {b}.", f"{a} = {b}।")
    syn_a = [a for a, _, _, _ in syn]
    for a, _, b, _ in syn:
        bad = {cluster(a), cluster(b)}
        wrong = [w for w in syn_a if cluster(w) not in bad]
        bank.add(rng, f"Which word means the same as '{b}'?", f"कौन-सा शब्द '{b}' का समानार्थी है?", a, wrong,
                 f"{a} = {b}.", f"{a} = {b}।")
    ant_b = [b for _, _, b, _ in ant]
    for a, _, b, _ in ant:
        bad = {cluster(b)}
        wrong = [w for w in ant_b if cluster(w) not in bad and w.lower() != a.lower()]
        bank.add(rng, f"Choose the word opposite in meaning to '{a}'.", f"'{a}' का विपरीतार्थी शब्द चुनिए।", b, wrong,
                 f"{a} ↔ {b}.", f"{a} ↔ {b}।")
    ant_a = [a for a, _, _, _ in ant]
    for a, _, b, _ in ant:
        bad = {cluster(a)}
        wrong = [w for w in ant_a if cluster(w) not in bad and w.lower() != b.lower()]
        bank.add(rng, f"'{b}' is the opposite of:", f"'{b}' किसका विलोम है?", a, wrong, f"{a} ↔ {b}.", f"{a} ↔ {b}।")
    bank.pairs(rng, ow, "Choose one word for: '{a}'.", "इसके लिए एक शब्द चुनिए: '{a}'.", "{a} – {b}.", "{a} – {b}।")
    bank.reverse_pairs(rng, ow, "'{b}' means:", "'{b}' का अर्थ है:", "{b} – {a}.", "{b} – {a}।")
    bank.pairs(rng, idi, "The idiom '{a}' means:", "मुहावरे '{a}' का अर्थ है:", "'{a}' – {b}.", "'{a}' – {b}।")
    bank.reverse_pairs(rng, idi, "Which idiom means '{b}'?", "किस मुहावरे का अर्थ '{b}' है?", "'{a}' – {b}.", "'{a}' – {b}।")
    return syn, ant, ow, idi


def build_bulk(bank, rng):
    """Adds the large English bank; returns rows for the study notes."""
    bank.area = "en_vocab"
    rows = vocab_questions(bank, rng)
    spelling_questions(bank, rng)
    bank.area = "en_grammar"
    tense_questions(bank, rng)
    errs = agreement_questions(bank, rng)
    tag_questions(bank, rng)
    article_questions(bank, rng)
    preposition_questions(bank, rng)
    comparison_questions(bank, rng)
    word_form_questions(bank, rng)
    confusable_questions(bank, rng)
    bank.area = "en_voice"
    voice_questions(bank, rng)
    bank.area = "en_error"
    error_spotting(bank, rng, errs)
    bank.area = None
    return rows
