"""More General English: extra word lists, voice, narration and error spotting.

The VOICE, NARRATION and ERRORS tables are also used for the
"rewrite as directed" tasks of the UPSC CAPF Paper II writing sets."""

SYN2 = [("Abandon", "Desert"), ("Accurate", "Exact"), ("Affluent", "Prosperous"), ("Agile", "Nimble"), ("Alleviate", "Relieve"),
        ("Ambiguous", "Unclear"), ("Amiable", "Pleasant"), ("Apathy", "Indifference"), ("Arduous", "Difficult"), ("Audacious", "Daring"),
        ("Austere", "Simple"), ("Belligerent", "Aggressive"), ("Bizarre", "Strange"), ("Callous", "Heartless"), ("Candour", "Frankness"),
        ("Chaos", "Disorder"), ("Comprehend", "Understand"), ("Conceal", "Hide"), ("Concise", "Brief"), ("Conspicuous", "Noticeable"),
        ("Contempt", "Scorn"), ("Covet", "Desire"), ("Credible", "Believable"), ("Curtail", "Reduce"), ("Defer", "Postpone"),
        ("Deplete", "Exhaust"), ("Diminish", "Lessen"), ("Discreet", "Careful"), ("Docile", "Obedient"), ("Eloquent", "Expressive"),
        ("Endeavour", "Attempt"), ("Enigma", "Mystery"), ("Exemplary", "Ideal"), ("Fallacy", "Misconception"), ("Fervent", "Passionate"),
        ("Frugal", "Thrifty"), ("Futile", "Useless"), ("Gratify", "Please"), ("Hamper", "Hinder"), ("Haughty", "Proud"),
        ("Impartial", "Unbiased"), ("Imminent", "Impending"), ("Incessant", "Constant"), ("Indolent", "Lazy"), ("Inevitable", "Unavoidable"),
        ("Jeopardy", "Danger"), ("Laudable", "Praiseworthy"), ("Malice", "Spite"), ("Mitigate", "Lessen"), ("Mundane", "Ordinary"),
        ("Negligent", "Careless"), ("Ominous", "Threatening"), ("Pragmatic", "Practical"), ("Precarious", "Unstable"), ("Prolific", "Productive"),
        ("Rectify", "Correct"), ("Resilient", "Tough"), ("Scrutinise", "Examine"), ("Tenacious", "Persistent"), ("Vindicate", "Justify")]

ANT2 = [("Abundance", "Scarcity"), ("Acquit", "Convict"), ("Admire", "Despise"), ("Affirm", "Deny"), ("Amateur", "Professional"),
        ("Assemble", "Disperse"), ("Attract", "Repel"), ("Barbaric", "Civilised"), ("Bold", "Timid"), ("Candid", "Secretive"),
        ("Capture", "Release"), ("Cautious", "Reckless"), ("Comedy", "Tragedy"), ("Compulsory", "Optional"), ("Conceal", "Reveal"),
        ("Condemn", "Praise"), ("Confident", "Diffident"), ("Constructive", "Destructive"), ("Credit", "Debit"), ("Deficit", "Surplus"),
        ("Diligent", "Lazy"), ("Dynamic", "Static"), ("Eager", "Reluctant"), ("Exterior", "Interior"), ("Feasible", "Impractical"),
        ("Frank", "Evasive"), ("Gradual", "Sudden"), ("Harmony", "Conflict"), ("Hasty", "Deliberate"), ("Inferior", "Superior"),
        ("Intentional", "Accidental"), ("Lenient", "Strict"), ("Liberty", "Slavery"), ("Literate", "Illiterate"), ("Lucid", "Obscure"),
        ("Majority", "Minority"), ("Modest", "Boastful"), ("Neglect", "Attend"), ("Novice", "Expert"), ("Patience", "Impatience"),
        ("Praise", "Criticise"), ("Prosperity", "Adversity"), ("Rational", "Irrational"), ("Shallow", "Deep"), ("Shrink", "Swell"),
        ("Sober", "Drunk"), ("Transient", "Permanent"), ("Vague", "Definite"), ("Vertical", "Horizontal"), ("Zenith", "Nadir")]

ONE_WORD2 = [("A person who is new to a profession", "Novice"), ("A cure for all diseases", "Panacea"), ("Fear of water", "Hydrophobia"),
             ("One who is all-powerful", "Omnipotent"), ("Murder of a brother", "Fratricide"), ("Murder of a human being", "Homicide"),
             ("A person who walks in sleep", "Somnambulist"), ("A place where clothes are kept", "Wardrobe"), ("A place where arms are kept", "Armoury"),
             ("A place where orphans live", "Orphanage"), ("A place where grain is stored", "Granary"), ("A person who leaves own country to live in another", "Emigrant"),
             ("A person who comes into a country to live", "Immigrant"), ("Words written on a tomb", "Epitaph"), ("A handwriting that cannot be read", "Illegible"),
             ("That which cannot be avoided", "Inevitable"), ("That which cannot be corrected", "Incorrigible"), ("That which cannot be imitated", "Inimitable"),
             ("A government by a few", "Oligarchy"), ("Government by officials", "Bureaucracy"), ("A person who is easily deceived", "Gullible"),
             ("One who looks on the bright side", "Optimist"), ("One who looks on the dark side", "Pessimist"), ("A short stay at a place", "Sojourn"),
             ("A person who shows off learning", "Pedant"), ("A woman whose husband is dead", "Widow"), ("A man whose wife is dead", "Widower"),
             ("Study of the mind", "Psychology"), ("Study of insects", "Entomology"), ("Study of earthquakes", "Seismology"),
             ("A group of ships", "Fleet"), ("A group of soldiers", "Battalion"), ("A speech delivered without notes", "Impromptu"),
             ("Medical study of children", "Paediatrics"), ("A doctor for eye diseases", "Ophthalmologist"), ("One who collects stamps", "Philatelist"),
             ("A person who does not eat meat", "Vegetarian"), ("Happening every year", "Annual"), ("Happening every two years", "Biennial"),
             ("An animal that lives both on land and in water", "Amphibian")]

IDIOMS2 = [("Add fuel to the fire", "Make a bad situation worse"), ("At daggers drawn", "Bitterly hostile"), ("Bad blood", "Ill feeling"),
           ("Bell the cat", "Do a dangerous task for others"), ("Between the devil and the deep sea", "Between two dangers"),
           ("Bird's eye view", "A general view from above"), ("Black sheep", "A disgraceful member of a group"), ("Break the news", "Tell bad news gently"),
           ("By hook or by crook", "By any means"), ("Cock and bull story", "An unbelievable story"), ("Crocodile tears", "False sorrow"),
           ("Cut a sorry figure", "Make a poor impression"), ("Face the music", "Accept criticism or punishment"), ("Feather in one's cap", "An achievement to be proud of"),
           ("Get into hot water", "Get into trouble"), ("Give a cold shoulder", "Treat with deliberate unfriendliness"), ("Go to the dogs", "Be ruined"),
           ("Hand in glove", "Closely associated (often in wrongdoing)"), ("Hold one's tongue", "Remain silent"), ("In the nick of time", "Just in time"),
           ("Keep the wolf from the door", "Avoid starvation"), ("Lion's share", "The largest part"), ("Make a clean breast of", "Confess fully"),
           ("Nip in the bud", "Stop at an early stage"), ("Null and void", "Having no legal force"), ("Out of the blue", "Unexpectedly"),
           ("Play second fiddle", "Take a less important role"), ("Put a spoke in one's wheel", "Obstruct someone's plan"), ("Rain cats and dogs", "Rain heavily"),
           ("Red-letter day", "A memorable day"), ("See eye to eye", "Agree fully"), ("Smell a rat", "Suspect something wrong"),
           ("Steal the show", "Get the most attention"), ("Take the bull by the horns", "Face a problem boldly"), ("Through thick and thin", "In all circumstances"),
           ("To the backbone", "Thoroughly"), ("Up in arms", "Very angry and protesting"), ("Wear one's heart on one's sleeve", "Show feelings openly"),
           ("With a heavy heart", "Sadly"), ("Yeoman's service", "Excellent help")]

# Active sentence, correct passive.
VOICE = [
    ("Ravi writes a letter.", "A letter is written by Ravi."), ("The teacher praised the students.", "The students were praised by the teacher."),
    ("She is cooking dinner.", "Dinner is being cooked by her."), ("They have finished the work.", "The work has been finished by them."),
    ("The police will catch the thief.", "The thief will be caught by the police."), ("He was reading a novel.", "A novel was being read by him."),
    ("Who broke the window?", "By whom was the window broken?"), ("Close the door.", "Let the door be closed."),
    ("The army built a bridge over the river.", "A bridge was built over the river by the army."), ("We must obey the rules.", "The rules must be obeyed by us."),
    ("The cat killed the rat.", "The rat was killed by the cat."), ("Farmers grow wheat in Punjab.", "Wheat is grown in Punjab by farmers."),
    ("She had posted the letter.", "The letter had been posted by her."), ("The workers are repairing the road.", "The road is being repaired by the workers."),
    ("The minister will open the school.", "The school will be opened by the minister."), ("Somebody has stolen my bicycle.", "My bicycle has been stolen."),
    ("The guard checked our passes.", "Our passes were checked by the guard."), ("You should complete the form.", "The form should be completed by you."),
    ("The children were flying kites.", "Kites were being flown by the children."), ("The company has hired ten engineers.", "Ten engineers have been hired by the company."),
    ("The doctor examined the patient.", "The patient was examined by the doctor."), ("He sings a song.", "A song is sung by him."),
    ("The storm destroyed many houses.", "Many houses were destroyed by the storm."), ("They will announce the results tomorrow.", "The results will be announced tomorrow."),
    ("The jawans guard the border.", "The border is guarded by the jawans."), ("The officer gave him a medal.", "He was given a medal by the officer."),
    ("Please help me.", "You are requested to help me."), ("The commission conducts the examination.", "The examination is conducted by the commission."),
    ("Rekha was painting the wall.", "The wall was being painted by Rekha."), ("They had elected him captain.", "He had been elected captain by them."),
    ("The court can punish the offender.", "The offender can be punished by the court."), ("I know her.", "She is known to me."),
    ("The fire fighters put out the fire.", "The fire was put out by the fire fighters."), ("Mother is making tea.", "Tea is being made by mother."),
    ("The villagers have planted many trees.", "Many trees have been planted by the villagers."), ("The board will declare the results.", "The results will be declared by the board."),
    ("The boy kicked the ball.", "The ball was kicked by the boy."), ("The government provides free textbooks.", "Free textbooks are provided by the government."),
    ("Shut the gate.", "Let the gate be shut."), ("The engineers had designed the dam.", "The dam had been designed by the engineers."),
]

# Direct speech, correct indirect speech.
NARRATION = [
    ('He said, "I am tired."', "He said that he was tired."), ('She said to me, "I will help you."', "She told me that she would help me."),
    ('The teacher said, "The earth goes round the sun."', "The teacher said that the earth goes round the sun."),
    ('He said to me, "Where do you live?"', "He asked me where I lived."), ('She said to him, "Are you ready?"', "She asked him if he was ready."),
    ('The officer said to the soldiers, "March forward."', "The officer ordered the soldiers to march forward."),
    ('Mother said to me, "Do not go out in the rain."', "Mother told me not to go out in the rain."),
    ('He said, "I have finished my work."', "He said that he had finished his work."), ('Ram said, "I saw a tiger."', "Ram said that he had seen a tiger."),
    ('She said, "I am writing a letter."', "She said that she was writing a letter."), ('He said to her, "Please lend me your pen."', "He requested her to lend him her pen."),
    ('They said, "We will come tomorrow."', "They said that they would come the next day."), ('He said, "I can swim."', "He said that he could swim."),
    ('The boy said, "I was playing."', "The boy said that he had been playing."), ('She said to me, "What are you doing?"', "She asked me what I was doing."),
    ('He said to us, "Let us go for a walk."', "He proposed to us that we should go for a walk."), ('He said, "What a beautiful view!"', "He exclaimed that it was a very beautiful view."),
    ('The guide said to us, "Do not touch the paintings."', "The guide told us not to touch the paintings."),
    ('She said, "I may be late today."', "She said that she might be late that day."), ('He said to me, "Did you see the match?"', "He asked me whether I had seen the match."),
    ('The captain said, "We must win this match."', "The captain said that they had to win that match."),
    ('He said, "My father is a soldier."', "He said that his father was a soldier."), ('Sita said to Gita, "Will you come with me?"', "Sita asked Gita if she would come with her."),
    ('The coach said to the players, "Practise daily."', "The coach advised the players to practise daily."), ('He said, "I lost my purse yesterday."', "He said that he had lost his purse the day before."),
    ('She said to me, "Why are you late?"', "She asked me why I was late."), ('He said, "I live here."', "He said that he lived there."),
    ('The principal said, "Honesty is the best policy."', "The principal said that honesty is the best policy."),
    ('He said to his servant, "Bring me a glass of water."', "He ordered his servant to bring him a glass of water."),
    ('She said, "I have been waiting for an hour."', "She said that she had been waiting for an hour."),
]

# (part A, part B, part C, index of the wrong part (3 = no error), corrected sentence)
ERRORS = [
    ("Each of the students", "have submitted", "the assignment.", 1, "Each of the students has submitted the assignment."),
    ("He is one of the best player", "in our", "school team.", 0, "He is one of the best players in our school team."),
    ("She has been living", "in Dehradun", "since five years.", 2, "She has been living in Dehradun for five years."),
    ("Neither he nor his friends", "was present", "at the meeting.", 1, "Neither he nor his friends were present at the meeting."),
    ("The news", "are", "very encouraging.", 1, "The news is very encouraging."),
    ("I am looking forward", "to meet", "you soon.", 1, "I am looking forward to meeting you soon."),
    ("He did not", "went to", "the office yesterday.", 1, "He did not go to the office yesterday."),
    ("The furniture", "in this room", "are new.", 2, "The furniture in this room is new."),
    ("She is", "more cleverer", "than her brother.", 1, "She is cleverer than her brother."),
    ("If I was", "the captain,", "I would change the plan.", 0, "If I were the captain, I would change the plan."),
    ("No sooner did he reach", "the station", "when the train left.", 2, "No sooner did he reach the station than the train left."),
    ("The police", "has arrested", "the culprits.", 1, "The police have arrested the culprits."),
    ("He gave me", "an useful", "piece of advice.", 1, "He gave me a useful piece of advice."),
    ("Mathematics", "is", "my favourite subject.", 3, "Mathematics is my favourite subject. (No error)"),
    ("Hardly had I entered", "the room", "than the phone rang.", 2, "Hardly had I entered the room when the phone rang."),
    ("One should keep", "his promises", "at all costs.", 1, "One should keep one's promises at all costs."),
    ("He is senior", "than me", "by two years.", 1, "He is senior to me by two years."),
    ("Twenty kilometres", "are", "a long distance to walk.", 1, "Twenty kilometres is a long distance to walk."),
    ("The cattle", "is grazing", "in the field.", 1, "The cattle are grazing in the field."),
    ("Unless you do not work hard,", "you will not", "pass the exam.", 0, "Unless you work hard, you will not pass the exam."),
    ("She asked me", "where was I", "going.", 1, "She asked me where I was going."),
    ("The sceneries", "of Uttarakhand", "are beautiful.", 0, "The scenery of Uttarakhand is beautiful."),
    ("I have", "seen him", "yesterday.", 1, "I saw him yesterday."),
    ("He is", "too weak", "that he cannot walk.", 2, "He is so weak that he cannot walk."),
    ("The jawans", "fought bravely", "to defend the post.", 3, "The jawans fought bravely to defend the post. (No error)"),
    ("Despite of", "the rain,", "the match continued.", 0, "Despite the rain, the match continued."),
    ("Each boy and each girl", "were given", "a book.", 1, "Each boy and each girl was given a book."),
    ("He has", "less friends", "than his brother.", 1, "He has fewer friends than his brother."),
    ("The Prime Minister", "along with his ministers", "are visiting the dam.", 2, "The Prime Minister, along with his ministers, is visiting the dam."),
    ("She prefers", "walking", "than running.", 2, "She prefers walking to running."),
    ("Although he was ill,", "but he", "attended the parade.", 1, "Although he was ill, he attended the parade."),
    ("He told", "that he", "would come.", 0, "He said that he would come."),
    ("The informations", "you gave", "were correct.", 0, "The information you gave was correct."),
    ("We discussed", "about", "the problem.", 1, "We discussed the problem."),
    ("My brother", "is elder", "than me.", 1, "My brother is older than me."),
    ("I will", "return back", "the book tomorrow.", 1, "I will return the book tomorrow."),
    ("The child", "was laying", "on the bed.", 1, "The child was lying on the bed."),
    ("Ten years", "have passed", "since he joined the force.", 3, "Ten years have passed since he joined the force. (No error)"),
    ("Let him", "and I", "finish the job.", 1, "Let him and me finish the job."),
    ("He is", "the most tallest", "boy in the class.", 1, "He is the tallest boy in the class."),
    ("The committee", "have submitted", "its report.", 1, "The committee has submitted its report."),
    ("I am", "used to work", "late at night.", 1, "I am used to working late at night."),
    ("She don't", "like", "spicy food.", 0, "She doesn't like spicy food."),
    ("He reached", "at the office", "on time.", 1, "He reached the office on time."),
    ("Rice and curry", "is", "my favourite meal.", 3, "Rice and curry is my favourite meal. (No error)"),
]

AUX = ["is", "are", "was", "were", "has been", "have been", "had been", "will be", "is being", "was being", "are being", "were being",
       "can be", "must be", "should be"]


def _swap_aux(sentence, rng, n=3):
    """Wrong versions of a sentence made by changing its helping verb."""
    out = []
    words = f" {sentence} "
    found = [a for a in sorted(AUX, key=len, reverse=True) if f" {a} " in words]
    if not found:
        return out
    a = found[0]
    others = [x for x in AUX if x != a]
    rng.shuffle(others)
    for o in others:
        cand = words.replace(f" {a} ", f" {o} ", 1).strip()
        if cand != sentence and cand not in out:
            out.append(cand)
        if len(out) >= n + 3:
            break
    return out


def _narration_wrong(indirect, rng):
    swaps = [("was", "is"), ("had", "has"), ("would", "will"), ("could", "can"), ("might", "may"), ("he ", "I "), ("she ", "I "),
             ("asked", "said"), ("told", "said to"), ("that day", "today"), ("the next day", "tomorrow"), ("there", "here"),
             ("his", "my"), ("her", "my"), ("lived", "live"), ("were", "are")]
    out = []
    rng.shuffle(swaps)
    for a, b in swaps:
        if f" {a}" in f" {indirect}":
            cand = f" {indirect}".replace(f" {a}", f" {b}", 1).strip()
            if cand != indirect and cand not in out:
                out.append(cand)
    return out


def build_more(bank, rng):
    """Adds the extra English questions to [bank]; returns rows for notes."""
    from .english import ANT, IDIOMS, ONE_WORD, SYN  # noqa: PLC0415

    syn = [(a, a, b, b) for a, b in SYN + SYN2]
    ant = [(a, a, b, b) for a, b in ANT + ANT2]
    ow = [(a, a, b, b) for a, b in ONE_WORD + ONE_WORD2]
    idi = [(a, a, b, b) for a, b in IDIOMS + IDIOMS2]
    bank.area = "en_vocab"
    bank.pairs(rng, [(a, a, b, b) for a, b in SYN2], "Choose the synonym of '{a}'.", "'{a}' का समानार्थी चुनिए।", "{a} = {b}.", "{a} = {b}।")
    bank.pairs(rng, [(a, a, b, b) for a, b in ANT2], "Choose the antonym of '{a}'.", "'{a}' का विलोम चुनिए।", "{a} ↔ {b}.", "{a} ↔ {b}।")
    bank.pairs(rng, [(a, a, b, b) for a, b in ONE_WORD2], "One word for '{a}':", "'{a}' के लिए एक शब्द (अंग्रेज़ी में):", "{a} – {b}.", "{a} – {b}।")
    bank.pairs(rng, [(a, a, b, b) for a, b in IDIOMS2], "What does the idiom '{a}' mean?", "मुहावरे '{a}' का अर्थ क्या है?", "'{a}' – {b}.", "'{a}' – {b}।")
    # The reverse direction for every list.
    bank.reverse_pairs(rng, syn, "'{b}' is a synonym of which word?", "'{b}' किस शब्द का समानार्थी है?", "{a} = {b}.", "{a} = {b}।")
    bank.reverse_pairs(rng, ant, "'{b}' is the antonym of which word?", "'{b}' किस शब्द का विलोम है?", "{a} ↔ {b}.", "{a} ↔ {b}।")
    bank.reverse_pairs(rng, ow, "What does '{b}' mean?", "'{b}' का अर्थ क्या है?", "{b} – {a}.", "{b} – {a}।")
    bank.reverse_pairs(rng, idi, "Which idiom means '{b}'?", "किस मुहावरे का अर्थ '{b}' है?", "'{a}' – {b}.", "'{a}' – {b}।")

    bank.area = "en_voice"
    passives = [p for _, p in VOICE]
    for active, passive in VOICE:
        wrong = _swap_aux(passive, rng) + [p for p in rng.sample(passives, 6) if p != passive]
        bank.add(rng, f"Choose the passive voice of:\n{active}", f"निम्न वाक्य का कर्मवाच्य (passive voice) चुनिए:\n{active}",
                 passive, wrong[:6], f"Passive: {passive}", f"कर्मवाच्य: {passive}", difficulty=2)
    for active, passive in VOICE:
        wrong = [a for a, _ in rng.sample(VOICE, 6) if a != active]
        bank.add(rng, f"Choose the active voice of:\n{passive}", f"निम्न वाक्य का कर्तृवाच्य (active voice) चुनिए:\n{passive}",
                 active, wrong, f"Active: {active}", f"कर्तृवाच्य: {active}", difficulty=2)

    for direct, indirect in NARRATION:
        wrong = _narration_wrong(indirect, rng) + [i for _, i in rng.sample(NARRATION, 5) if i != indirect]
        bank.add(rng, f"Choose the indirect speech of:\n{direct}", f"निम्न वाक्य का अप्रत्यक्ष कथन (indirect speech) चुनिए:\n{direct}",
                 indirect, wrong[:5], f"Indirect: {indirect}", f"अप्रत्यक्ष कथन: {indirect}", difficulty=2)

    bank.area = "en_error"
    for a, b, c, bad, fixed in ERRORS:
        parts = [f"(A) {a}", f"(B) {b}", f"(C) {c}", "(D) No error"]
        sentence = f"{a} / {b} / {c} / No error"
        correct = parts[bad]
        wrong = [p for i, p in enumerate(parts) if i != bad]
        bank.add(rng, f"Spot the error:\n{sentence}", f"त्रुटि वाला भाग पहचानिए:\n{sentence}", correct, wrong,
                 f"Correct sentence: {fixed}", f"सही वाक्य: {fixed}", difficulty=2)
    return syn, ant, ow, idi
