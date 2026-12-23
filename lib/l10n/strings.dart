import '../data/models.dart';

/// UI strings in English and Hindi. Content text (exams, notes, questions)
/// comes from the JSON files instead.
class Strings {
  static String get(String key, AppLang lang) {
    final pair = _strings[key];
    if (pair == null) return key;
    return lang == AppLang.hi ? pair[1] : pair[0];
  }

  /// [get] with {name} placeholders filled in.
  /// Both languages of [key], for places that take an LText.
  static LText both(String key) =>
      LText(get(key, AppLang.en), get(key, AppLang.hi));

  static String format(String key, AppLang lang, Map<String, Object> values) {
    var text = get(key, lang);
    values
        .forEach((name, value) => text = text.replaceAll('{$name}', '$value'));
    return text;
  }

  static const Map<String, List<String>> _strings = {
    'app_title': ['Uttarakhand Exam Saathi', 'उत्तराखंड परीक्षा साथी'],
    'home_subtitle': [
      'Study notes and mock tests for Uttarakhand government job exams',
      'उत्तराखंड सरकारी नौकरी परीक्षाओं हेतु अध्ययन सामग्री एवं मॉक टेस्ट',
    ],
    'cat_state': ['Uttarakhand State Exams', 'उत्तराखंड राज्य परीक्षाएँ'],
    'cat_defence': ['Police & Defence', 'पुलिस एवं रक्षा'],
    'cat_national': ['National Exams', 'राष्ट्रीय परीक्षाएँ'],
    'switch_lang': ['हिंदी', 'English'],
    'tab_overview': ['Overview', 'परिचय'],
    'tab_study': ['Study', 'अध्ययन'],
    'tab_tests': ['Mock Tests', 'मॉक टेस्ट'],
    'conducting_body': ['Conducted by', 'आयोजक'],
    'posts': ['Posts', 'पद'],
    'eligibility': ['Eligibility', 'पात्रता'],
    'applicants': ['Applicants / posts', 'आवेदक / पद'],
    'official_site': ['Official website', 'आधिकारिक वेबसाइट'],
    'exam_pattern': ['Exam pattern', 'परीक्षा पैटर्न'],
    'syllabus': ['Syllabus', 'पाठ्यक्रम'],
    'section': ['Section', 'खंड'],
    'questions_short': ['Qs', 'प्रश्न'],
    'marks': ['Marks', 'अंक'],
    'n_questions': ['{n} questions', '{n} प्रश्न'],
    'n_marks': ['{n} marks', '{n} अंक'],
    'n_minutes': ['{n} min', '{n} मिनट'],
    'negative': ['−{n} per wrong answer', 'प्रत्येक गलत उत्तर पर −{n}'],
    'no_negative': ['No negative marking', 'ऋणात्मक अंकन नहीं'],
    'qualifying': ['Qualifying paper', 'क्वालिफाइंग प्रश्नपत्र'],
    'verify_banner': [
      'Pattern is based on recent notifications. Always confirm with the official notification.',
      'पैटर्न हाल की अधिसूचनाओं पर आधारित है। हमेशा आधिकारिक अधिसूचना से पुष्टि करें।',
    ],
    'subjects_in_exam': ['Subjects in this exam', 'इस परीक्षा के विषय'],
    'subject_meta': [
      '{r}/{t} topics read · {q} practice questions',
      '{t} में से {r} टॉपिक पढ़े · {q} अभ्यास प्रश्न'
    ],
    'n_read': ['{r} of {t} topics read', '{t} में से {r} टॉपिक पढ़े'],
    'mark_read': ['Mark as read', 'पढ़ लिया – चिह्नित करें'],
    'read_done': ['Read (tap to undo)', 'पढ़ा गया (हटाने हेतु टैप करें)'],
    'next_topic': ['Next topic', 'अगला टॉपिक'],
    'prev_topic': ['Previous', 'पिछला'],
    'study_notes': ['Study notes', 'अध्ययन सामग्री'],
    'practice': ['Practice', 'अभ्यास'],
    'no_questions': [
      'No questions for this subject yet.',
      'इस विषय में अभी प्रश्न नहीं हैं।'
    ],
    'no_notes': [
      'Notes for this subject are coming soon.',
      'इस विषय की सामग्री शीघ्र आएगी।'
    ],
    'start_test': ['Start test', 'टेस्ट शुरू करें'],
    'sample_note': [
      'Sample mock: {n} of {total} questions available in this version. Time is scaled to match.',
      'नमूना मॉक: इस संस्करण में {total} में से {n} प्रश्न उपलब्ध। समय उसी अनुपात में।',
    ],
    'previous_attempts': ['Previous attempts', 'पिछले प्रयास'],
    'pyq_title': ['Previous year papers', 'पिछले वर्षों के प्रश्नपत्र'],
    'pyq_subtitle': [
      'Real papers of this exam to attempt in the app',
      'इस परीक्षा के वास्तविक प्रश्नपत्र, ऐप में हल करने हेतु'
    ],
    'pyq_none': [
      'Past papers with official answer keys for this exam are coming soon.',
      'इस परीक्षा के आधिकारिक उत्तर कुंजी वाले पिछले प्रश्नपत्र जल्द ही जोड़े जाएँगे।'
    ],
    'pyq_count': ['{n} questions', '{n} प्रश्न'],
    'pyq_answered': ['{a} of {n} answered', '{n} में से {a} हल'],
    'pyq_minutes': ['{n} min', '{n} मिनट'],
    'pyq_skipped': [
      '{n} questions with figures are not included',
      'चित्र वाले {n} प्रश्न शामिल नहीं हैं'
    ],
    'pyq_q_of': ['Question {i} of {n}', 'प्रश्न {i} / {n}'],
    'pyq_original_no': ['Q. {n} in the paper', 'प्रश्नपत्र में प्रश्न {n}'],
    'pyq_prev': ['Previous', 'पिछला'],
    'pyq_next': ['Next', 'अगला'],
    'pyq_finish': ['Finish', 'समाप्त'],
    'pyq_jump': ['All questions', 'सभी प्रश्न'],
    'pyq_clear_choice': ['Clear choice', 'चयन हटाएँ'],
    'pyq_done_title': ['Answers saved', 'उत्तर सहेजे गए'],
    'pyq_done_body': [
      'You answered {a} of {n} questions. The official answer key is not in the app yet, so there is no score. Your answers stay saved; when the key is added you will see your result.',
      'आपने {n} में से {a} प्रश्न हल किए। आधिकारिक उत्तर कुंजी अभी ऐप में नहीं है, इसलिए अंक नहीं दिए गए। आपके उत्तर सहेजे रहेंगे; कुंजी जुड़ने पर परिणाम दिखेगा।'
    ],
    'pyq_restart': ['Clear my answers', 'मेरे उत्तर हटाएँ'],
    'tab_pyq': ['Previous Years Questions', 'पिछले वर्षों के प्रश्न'],
    'pyq_keyed_note': [
      'Real previous years questions. Answer each one, then tap Finish to see your marks and the right answers. Where an answer is not from an official key, the question says so.',
      'पिछले वर्षों के वास्तविक प्रश्न। हर प्रश्न हल करें, फिर समाप्त दबाकर अपने अंक और सही उत्तर देखें। जहाँ उत्तर आधिकारिक कुंजी से नहीं है, वहाँ प्रश्न पर यह लिखा है।'
    ],
    'pyq_unofficial': [
      'Answer not from an official key',
      'उत्तर आधिकारिक कुंजी से नहीं है'
    ],
    'pyq_translated_en': [
      'This English version is a translation; the printed paper has this question in Hindi only.',
      'यह अंग्रेज़ी पाठ अनुवाद है; मुद्रित प्रश्नपत्र में यह प्रश्न केवल हिन्दी में है।'
    ],
    'pyq_translated_hi': [
      'This Hindi version is a translation; the printed paper has this question in English only.',
      'यह हिन्दी पाठ अनुवाद है; मुद्रित प्रश्नपत्र में यह प्रश्न केवल अंग्रेज़ी में है।'
    ],
    'pyq_marking': [
      'Marking: +{c} for a right answer, −{w} for a wrong answer.',
      'अंकन: सही उत्तर पर +{c}, गलत उत्तर पर −{w}।'
    ],
    'pyq_best': ['Best: {m} / {t}', 'सर्वश्रेष्ठ: {m} / {t}'],
    'pyq_see_score': ['Finish and see score', 'समाप्त करें और अंक देखें'],
    'pyq_confirm_title': ['Finish this paper?', 'यह प्रश्नपत्र समाप्त करें?'],
    'pyq_confirm_body': [
      'You have answered {a} of {n} questions. Finish and see your score?',
      'आपने {n} में से {a} प्रश्न हल किए हैं। समाप्त करके अंक देखें?'
    ],
    'pyq_keep_going': ['Keep going', 'जारी रखें'],
    'pyq_result_title': ['Your result', 'आपका परिणाम'],
    'pyq_marks': ['Marks', 'अंक'],
    'pyq_marks_of': ['{m} out of {t}', '{t} में से {m}'],
    'pyq_correct': ['Right', 'सही'],
    'pyq_wrong': ['Wrong', 'गलत'],
    'pyq_unattempted': ['Not attempted', 'हल नहीं किए'],
    'pyq_accuracy': ['Accuracy {p}%', 'सटीकता {p}%'],
    'pyq_review': ['Review every question', 'हर प्रश्न देखें'],
    'pyq_filter_all': ['All', 'सभी'],
    'pyq_filter_wrong': ['Wrong', 'गलत'],
    'pyq_filter_skipped': ['Not attempted', 'हल नहीं किए'],
    'pyq_your_answer': ['Your answer', 'आपका उत्तर'],
    'pyq_right_answer': ['Correct answer', 'सही उत्तर'],
    'pyq_try_again': ['Try again', 'फिर से हल करें'],
    'pyq_all_papers': ['All papers', 'सभी प्रश्नपत्र'],
    'pyq_nothing_here': [
      'No questions in this view.',
      'इस सूची में कोई प्रश्न नहीं।'
    ],
    'pyq_load_error': [
      'This paper could not be opened.',
      'यह प्रश्नपत्र खुल नहीं सका।'
    ],
    'no_attempts': [
      'No attempts yet. Start a mock test above.',
      'अभी कोई प्रयास नहीं। ऊपर से मॉक टेस्ट शुरू करें।'
    ],
    'q_of': ['Q {i}/{n}', 'प्रश्न {i}/{n}'],
    'prev': ['Previous', 'पिछला'],
    'next': ['Next', 'अगला'],
    'mark_review': ['Mark for review', 'समीक्षा हेतु चिह्नित करें'],
    'clear': ['Clear answer', 'उत्तर हटाएँ'],
    'submit': ['Submit', 'जमा करें'],
    'submit_confirm': ['Submit the test?', 'टेस्ट जमा करें?'],
    'submit_confirm_body': [
      'Answered: {a}\nNot answered: {u}\nMarked for review: {m}',
      'उत्तरित: {a}\nअनुत्तरित: {u}\nसमीक्षा हेतु चिह्नित: {m}'
    ],
    'cancel': ['Cancel', 'रद्द करें'],
    'exit_confirm': [
      'Leave the test? Your answers will be lost.',
      'टेस्ट छोड़ें? आपके उत्तर सहेजे नहीं जाएँगे।'
    ],
    'leave': ['Leave', 'छोड़ें'],
    'stay': ['Stay', 'रुकें'],
    'time_up': [
      'Time is up. Your test was submitted.',
      'समय समाप्त। आपका टेस्ट जमा कर दिया गया।'
    ],
    'palette': ['Question palette', 'प्रश्न पैलेट'],
    'answered': ['Answered', 'उत्तरित'],
    'not_answered': ['Not answered', 'अनुत्तरित'],
    'marked': ['Marked', 'चिह्नित'],
    'result': ['Result', 'परिणाम'],
    'score': ['Score', 'अंक'],
    'correct': ['Correct', 'सही'],
    'wrong': ['Wrong', 'गलत'],
    'unanswered': ['Skipped', 'छोड़े'],
    'accuracy': ['Accuracy', 'सटीकता'],
    'time_taken': ['Time taken', 'लिया गया समय'],
    'section_wise': ['Section-wise score', 'खंडवार अंक'],
    'review_answers': ['Review answers', 'उत्तरों की समीक्षा'],
    'your_answer': ['Your answer', 'आपका उत्तर'],
    'correct_answer': ['Correct answer', 'सही उत्तर'],
    'explanation': ['Explanation', 'व्याख्या'],
    'districts_title': ['District-wise GK', 'ज़िलेवार सामान्य ज्ञान'],
    'districts_intro': [
      'All 13 districts of Uttarakhand: key Census 2011 figures, places, temples, fairs, institutions and the facts asked most often – with a quiz for each district.',
      'उत्तराखंड के सभी 13 ज़िले: जनगणना 2011 के मुख्य आँकड़े, स्थान, मंदिर, मेले, संस्थान और सबसे अधिक पूछे जाने वाले तथ्य – हर ज़िले के लिए क्विज़ सहित।'
    ],
    'garhwal_division': ['Garhwal division', 'गढ़वाल मंडल'],
    'kumaon_division': ['Kumaon division', 'कुमाऊँ मंडल'],
    'map_tap': [
      'Tap a district to open it.',
      'खोलने के लिए किसी ज़िले पर टैप करें।'
    ],
    'map_tap_other': [
      'Tap another district on the map to open it.',
      'दूसरा ज़िला खोलने के लिए नक्शे पर उस पर टैप करें।'
    ],
    'district_quiz_all': [
      'Quiz: {n} questions from all districts',
      'क्विज़: सभी ज़िलों से {n} प्रश्न'
    ],
    'district_quiz': [
      'Practise {n} questions on this district',
      'इस ज़िले के {n} प्रश्नों का अभ्यास करें'
    ],
    'all_districts': ['All 13 districts', 'सभी 13 ज़िले'],
    'most_asked': ['Most asked in exams', 'परीक्षाओं में सबसे अधिक पूछे गए'],
    'places_temples': ['Places & temples', 'स्थान एवं मंदिर'],
    'fairs_festivals': ['Fairs & festivals', 'मेले एवं त्योहार'],
    'institutions': ['Institutions & parks', 'संस्थान एवं उद्यान'],
    'links_title': [
      'Official links & past papers',
      'आधिकारिक लिंक एवं पुराने प्रश्न पत्र'
    ],
    'links_intro': [
      'Recruitment notifications, old question papers, answer keys and syllabus come only from the official websites below. Tap a button to open the page in your browser. Links checked: {d}.',
      'भर्ती विज्ञप्तियाँ, पुराने प्रश्न पत्र, उत्तर कुंजी और पाठ्यक्रम केवल नीचे दी गई आधिकारिक वेबसाइटों से लें। पृष्ठ ब्राउज़र में खोलने के लिए बटन दबाएँ। लिंक जाँचे गए: {d}।'
    ],
    'links_note': [
      'This app is not connected with any government body. Always confirm dates, fees and eligibility in the official notification.',
      'यह ऐप किसी सरकारी संस्था से जुड़ा नहीं है। तिथियाँ, शुल्क और पात्रता सदैव आधिकारिक विज्ञप्ति में देखें।'
    ],
    'link_failed': [
      'Could not open the link. Address: {u}',
      'लिंक नहीं खुला। पता: {u}'
    ],
    'exam_links': [
      'Notifications & past papers',
      'विज्ञप्तियाँ एवं पुराने प्रश्न पत्र'
    ],
    'ca_title': ['Current affairs capsule', 'समसामयिकी कैप्सूल'],
    'ca_intro': [
      'Uttarakhand current affairs that matter for state exams, curated and checked. Updated up to {d}.',
      'राज्य परीक्षाओं के लिए उपयोगी उत्तराखंड समसामयिकी, चुनी और जाँची हुई। {d} तक अद्यतन।'
    ],
    'news_head': ['Today\'s headlines', 'आज की सुर्खियाँ'],
    'news_updated': [
      'Updated {t}. Collected automatically from news publishers every hour (8 AM to 11 PM).',
      '{t} को अद्यतन। समाचार प्रकाशकों से हर घंटे (सुबह 8 से रात 11 बजे तक) अपने-आप संकलित।'
    ],
    'news_state': ['Uttarakhand', 'उत्तराखंड'],
    'news_india': ['India: key national news', 'भारत: प्रमुख राष्ट्रीय समाचार'],
    'news_loading': [
      'Loading the latest headlines…',
      'ताज़ा सुर्खियाँ लोड हो रही हैं…'
    ],
    'news_offline': [
      'Could not load the latest headlines. Check your internet. The curated notes below still work.',
      'ताज़ा सुर्खियाँ नहीं मिल सकीं। इंटरनेट जाँचें। नीचे के चुने हुए नोट्स चलते रहेंगे।'
    ],
    'news_stale': [
      'These headlines are from {d}. New ones appear when you are online.',
      'ये सुर्खियाँ {d} की हैं। ऑनलाइन होने पर नई सुर्खियाँ आ जाएँगी।'
    ],
    'news_mixed': [
      'Showing headlines in both languages, because few were available in this one today.',
      'आज इस भाषा में कम सुर्खियाँ थीं, इसलिए दोनों भाषाओं की दिखाई जा रही हैं।'
    ],
    'news_none': [
      'No important headlines yet today.',
      'आज अभी कोई ज़रूरी सुर्खी नहीं।'
    ],
    'news_disclaimer': [
      'Headlines are collected automatically from news publishers and are not checked by this app. Tap one to read the full story at the publisher. Always confirm facts in an official source.',
      'सुर्खियाँ समाचार प्रकाशकों से अपने-आप ली गई हैं और इस ऐप द्वारा जाँची नहीं गई हैं। पूरी खबर प्रकाशक के पेज पर पढ़ने के लिए टैप करें। तथ्य हमेशा आधिकारिक स्रोत से जाँचें।'
    ],
    'news_more': ['Show {n} more', '{n} और दिखाएँ'],
    'news_less': ['Show fewer', 'कम दिखाएँ'],
    'news_ago_min': ['{n} min ago', '{n} मिनट पहले'],
    'news_ago_h': ['{n} h ago', '{n} घंटे पहले'],
    'news_ago_d': ['{n} d ago', '{n} दिन पहले'],
    'news_also': ['also in {n} more', '{n} और में भी'],
    'news_curated': ['Curated notes and quiz', 'चुने हुए नोट्स व क्विज़'],
    'news_read': ['Read at the publisher', 'प्रकाशक के पेज पर पढ़ें'],
    'ca_live_intro': [
      'These sections are checked against the news every day. When there is nothing new, the last items stay. Last checked {t}. Confirm important facts in an official source.',
      'ये खंड हर दिन समाचारों से जाँचे जाते हैं। कुछ नया न हो तो पिछली प्रविष्टियाँ बनी रहती हैं। अंतिम जाँच: {t}। ज़रूरी तथ्य आधिकारिक स्रोत से अवश्य मिलाएँ।'
    ],
    'ca_who': ['Who\'s who', 'कौन क्या है'],
    'ca_checked': ['checked {d}', '{d} को जाँचा'],
    'ca_open': ['Read at the publisher', 'प्रकाशक के पेज पर पढ़ें'],
    'ca_quiz': [
      'Practise {n} current-affairs questions',
      'समसामयिकी के {n} प्रश्नों का अभ्यास करें'
    ],
    'uk_corner': ['Uttarakhand corner', 'उत्तराखंड विशेष'],
    'districts_sub': [
      '13 district profiles with a map and quizzes',
      'मानचित्र एवं क्विज़ सहित 13 ज़िलों की जानकारी'
    ],
    'ca_sub': ['Up to {d}', '{d} तक'],
    'ca_sub_live': ['Checked {d}', '{d} को जाँचा'],
    'links_sub': [
      'Notifications, old papers, answer keys',
      'विज्ञप्तियाँ, पुराने प्रश्न पत्र, उत्तर कुंजी'
    ],
    'try_again': ['Try again', 'फिर प्रयास करें'],
    'rank_loading': ['Finding your rank…', 'आपकी रैंक देखी जा रही है…'],
    'rank_offline': [
      'Connect to the internet to see your rank among everyone who took this set.',
      'इस सेट को देने वाले सभी अभ्यर्थियों में अपनी रैंक देखने के लिए इंटरनेट से जुड़ें।'
    ],
    'rank_of': ['Rank {r} of {n}', '{n} में रैंक {r}'],
    'rank_better': [
      'You scored better than {p}% of learners on this set.',
      'इस सेट पर आपने {p}% अभ्यर्थियों से बेहतर अंक पाए।'
    ],
    'rank_first_only': [
      'Rankings use your first attempt of each set ({s} marks); retries are for practice.',
      'रैंकिंग हर सेट के पहले प्रयास ({s} अंक) से बनती है; दोबारा प्रयास अभ्यास के लिए हैं।'
    ],
    'rank_note': [
      'Ranks compare first attempts of the same set. Ties share a rank.',
      'रैंक एक ही सेट के पहले प्रयासों की तुलना है। बराबर अंक पर रैंक समान।'
    ],
    'top_10': ['Top 10', 'शीर्ष 10'],
    'my_ranks': ['My ranks', 'मेरी रैंक'],
    'rank_none': ['Not on the leaderboard', 'लीडरबोर्ड पर नहीं'],
    'rank_ask_title': [
      'Publish your score to the leaderboard?',
      'क्या अपना स्कोर लीडरबोर्ड पर प्रकाशित करें?'
    ],
    'rank_ask_body': [
      'Your score ({s} of {m}), your time and the name "{n}" will be visible to everyone who takes this set. A published score cannot be changed or removed from the app.',
      'आपका स्कोर ({m} में से {s}), लगा समय और नाम "{n}" इस सेट को देने वाले सभी को दिखेगा। प्रकाशित स्कोर ऐप से बदला या हटाया नहीं जा सकता।'
    ],
    'rank_publish': ['Publish my score', 'मेरा स्कोर प्रकाशित करें'],
    'rank_change_name': ['Change name', 'नाम बदलें'],
    'rank_retry_note': [
      'Only your first attempt of a set can go on the leaderboard.',
      'लीडरबोर्ड पर किसी सेट का केवल पहला प्रयास जा सकता है।'
    ],
    'rank_offline_short': [
      'Offline – connect to see your rank',
      'ऑफ़लाइन – रैंक देखने हेतु इंटरनेट जोड़ें'
    ],
    'rank_short': ['Rank {r}/{n}', 'रैंक {r}/{n}'],
    'board_as': ['Shown as: {n}', 'नाम: {n}'],
    'board_default_name': ['Aspirant', 'अभ्यर्थी'],
    'board_name_title': ['Your name on leaderboards', 'लीडरबोर्ड पर आपका नाम'],
    'board_name_help': [
      'Other learners can see this name. Use a first name or nickname – not your phone number.',
      'अन्य अभ्यर्थी यह नाम देख सकते हैं। पहला नाम या उपनाम लिखें – फ़ोन नंबर नहीं।'
    ],
    'board_name_hint': ['e.g. Pooja R.', 'जैसे पूजा आर.'],
    'alerts_title': ['Job alerts', 'भर्ती सूचनाएँ'],
    'alerts_sub': [
      'New recruitments for the exams you follow',
      'आपकी चुनी परीक्षाओं की नई भर्तियाँ'
    ],
    'alerts_intro': [
      'Get a notification when a recruitment you care about is announced. Always apply only on the official website.',
      'आपकी परीक्षा की भर्ती घोषित होने पर सूचना पाएँ। आवेदन सदैव केवल आधिकारिक वेबसाइट पर करें।'
    ],
    'alerts_unavailable': [
      'Job alerts need an internet connection. Open this page again when you are online.',
      'भर्ती सूचनाओं के लिए इंटरनेट चाहिए। ऑनलाइन होने पर यह पेज फिर खोलें।'
    ],
    'alerts_switch': ['Notify me', 'मुझे सूचित करें'],
    'alerts_switch_sub': [
      'General notices plus the exams you follow below',
      'सामान्य सूचनाएँ तथा नीचे चुनी परीक्षाएँ'
    ],
    'alerts_follow': ['Exams I follow', 'मेरी परीक्षाएँ'],
    'alerts_latest': ['Latest notices', 'नवीनतम सूचनाएँ'],
    'alerts_none': ['No notices yet.', 'अभी कोई सूचना नहीं।'],
    'alerts_offline': [
      'Could not load notices – check your internet.',
      'सूचनाएँ लोड नहीं हुईं – इंटरनेट जाँचें।'
    ],
    'alerts_denied': [
      'Notifications are blocked. Allow them in the phone settings for this app.',
      'सूचनाएँ बंद हैं। फ़ोन की सेटिंग में इस ऐप के लिए अनुमति दें।'
    ],
    'alerts_note': [
      'Notices are summaries prepared by the app team with a link to the official page. Dates, fees and eligibility are as per the official notification.',
      'सूचनाएँ ऐप टीम द्वारा तैयार सारांश हैं, आधिकारिक पेज के लिंक सहित। तिथियाँ, शुल्क एवं पात्रता आधिकारिक विज्ञप्ति के अनुसार।'
    ],
    'open_official': ['Open official page', 'आधिकारिक पेज खोलें'],
    'why_not': ['Why not “{o}”?', '“{o}” क्यों नहीं?'],
    'read_more': ['Read more: {t}', 'और पढ़ें: {t}'],
    'not_attempted': ['Not attempted', 'प्रयास नहीं किया'],
    'retake': ['Retake', 'दोबारा दें'],
    'done': ['Done', 'पूर्ण'],
    'progress': ['My progress', 'मेरी प्रगति'],
    'mock_history': ['Mock test history', 'मॉक टेस्ट इतिहास'],
    'practice_stats': ['Practice by subject', 'विषयवार अभ्यास'],
    'practice_stat_line': ['{c} of {a} correct', '{a} में से {c} सही'],
    'no_practice': ['No practice yet.', 'अभी कोई अभ्यास नहीं।'],
    'about': ['Settings & about', 'सेटिंग्स एवं परिचय'],
    'disclaimer_title': ['Disclaimer', 'अस्वीकरण'],
    'disclaimer': [
      'This is an independent learning app. It is not affiliated with, endorsed by, or connected to the Government of Uttarakhand, UKSSSC, UKPSC, UBSE, the Indian Army, ITBP, SSB, SSC or the Railway Recruitment Boards. Exam details are compiled from public notifications and news reports; always check the official websites below.',
      'यह एक स्वतंत्र शिक्षण ऐप है। इसका उत्तराखंड सरकार, UKSSSC, UKPSC, विद्यालयी शिक्षा परिषद, भारतीय सेना, आईटीबीपी, एसएसबी, एसएससी या रेलवे भर्ती बोर्ड से कोई संबंध नहीं है और न ही उनके द्वारा अनुमोदित है। परीक्षा संबंधी जानकारी सार्वजनिक अधिसूचनाओं एवं समाचारों से संकलित है; कृपया नीचे दी गई आधिकारिक वेबसाइटें अवश्य देखें।',
    ],
    'sources': ['Official sources', 'आधिकारिक स्रोत'],
    'content_note_title': ['About the questions', 'प्रश्नों के बारे में'],
    'content_note': [
      'Practice questions are original questions written to match each exam\'s syllabus and pattern. They are not official previous-year papers.',
      'अभ्यास प्रश्न प्रत्येक परीक्षा के पाठ्यक्रम एवं पैटर्न के अनुसार तैयार किए गए मौलिक प्रश्न हैं। ये आधिकारिक पिछले वर्षों के प्रश्नपत्र नहीं हैं।',
    ],
    'well_done': ['Correct!', 'सही उत्तर!'],
    'not_quite': ['Not quite', 'गलत उत्तर'],
    'finish': ['Finish', 'समाप्त'],
    'practice_done': ['Practice complete', 'अभ्यास पूर्ण'],
    'practice_done_body': [
      'You got {c} of {n} correct.',
      'आपने {n} में से {c} सही किए।'
    ],
    'ok': ['OK', 'ठीक है'],
    'cat_ur': ['General (UR)', 'सामान्य (UR)'],
    'cat_obc': ['OBC', 'ओबीसी'],
    'cat_ews': ['EWS', 'ईडब्ल्यूएस'],
    'cat_sc': ['SC', 'एससी'],
    'cat_st': ['ST', 'एसटी'],
    'your_category': ['Your category', 'आपकी श्रेणी'],
    'how_scored': ['How it is scored', 'अंकन कैसे होता है'],
    'marking_line': [
      '+{c} for correct · −{w} for wrong · 0 for skipped',
      'सही पर +{c} · गलत पर −{w} · छोड़े पर 0'
    ],
    'marking_line_no_neg': [
      '+{c} for correct · no negative marking',
      'सही पर +{c} · कोई ऋणात्मक अंकन नहीं'
    ],
    'type_merit': [
      'Merit-based: no fixed pass mark',
      'मेरिट आधारित: कोई निश्चित उत्तीर्णांक नहीं'
    ],
    'type_min': ['Minimum qualifying marks', 'न्यूनतम अर्हक अंक'],
    'type_qualifying': [
      'Qualifying paper: pass marks',
      'क्वालिफाइंग प्रश्नपत्र: उत्तीर्णांक'
    ],
    'qualified': ['Qualified', 'उत्तीर्ण / अर्ह'],
    'not_qualified': ['Not qualified', 'अनुत्तीर्ण / अनर्ह'],
    'hero_greeting': [
      'PREPARATION + LAST-MINUTE REVISION',
      'तैयारी + अंतिम समय का रिवीज़न'
    ],
    'hero_title': [
      'Your selection starts here',
      'आपका चयन यहीं से शुरू होता है'
    ],
    // Under the logo on the home page.
    'banner_motto': ['ALWAYS PREPARED!', 'हमेशा तैयार!'],
    // The banner's words. "Works Offline" and "Hindi-first" are in the box
    // below them (hero_bilingual), so they are not repeated here.
    'hero_made_for': ['Made for Uttarakhand.', 'उत्तराखंड के लिए बनाया गया।'],
    'hero_contents': [
      'Notes, real-pattern mock tests, detailed district GK and current affairs.',
      'नोट्स, परीक्षा पैटर्न मॉक टेस्ट, विस्तृत ज़िलेवार सामान्य ज्ञान और समसामयिकी।'
    ],
    'hero_promise': [
      'From day one to the night before the exam.',
      'पहले दिन से परीक्षा की पिछली रात तक।'
    ],
    'last_title': [
      'Exam in a few days? Revise fast.',
      'परीक्षा कुछ ही दिन दूर है? तेज़ी से दोहराएँ।'
    ],
    'last_sub': [
      'Your last-minute quick reference, preparation guide and mock tests – in one app, in Hindi and English.',
      'अंतिम समय का त्वरित संदर्भ, तैयारी गाइड और मॉक टेस्ट – एक ही ऐप में, हिंदी और अंग्रेज़ी में।',
    ],
    'last_p1': ['Quick-reference notes', 'त्वरित संदर्भ नोट्स'],
    'last_p2': ['Real-pattern mock tests', 'परीक्षा पैटर्न मॉक टेस्ट'],
    'last_p3': ['Revise my mistakes', 'गलतियाँ दोहराएँ'],
    'last_p4': ['10-minute daily challenge', '10 मिनट की दैनिक चुनौती'],
    'last_plan': [
      'Last 7 days: skim notes → practise → one mock a day → revise your mistakes.',
      'अंतिम 7 दिन: नोट्स देखें → अभ्यास करें → रोज़ एक मॉक → अपनी गलतियाँ दोहराएँ।',
    ],
    'hero_exams': ['{n} exams', '{n} परीक्षाएँ'],
    'hero_questions': ['{n} questions', '{n} प्रश्न'],
    'hero_topics': ['{n} study topics', '{n} अध्ययन टॉपिक'],
    'hero_bilingual': [
      'Hindi-first · Works Offline',
      'हिंदी-प्रथम · बिना इंटरनेट के'
    ],
    'stat_mocks': ['Mock tests', 'मॉक टेस्ट'],
    'stat_topics': ['Topics read', 'पढ़े टॉपिक'],
    'stat_accuracy': ['Practice accuracy', 'अभ्यास सटीकता'],
    'continue': ['Continue', 'जारी रखें'],
    'last_score': ['Last mock score: {s} / {t}', 'पिछला मॉक स्कोर: {s} / {t}'],
    'choose_group': ['Choose your exam group', 'अपना परीक्षा समूह चुनें'],
    'cat_state_desc': [
      'UKSSSC, UKPSC and UTET – Patwari, Lekhpal, PCS, Forest Guard, Teacher, Junior Assistant',
      'UKSSSC, UKPSC एवं UTET – पटवारी, लेखपाल, पीसीएस, वन आरक्षी, शिक्षक, कनिष्ठ सहायक',
    ],
    'cat_defence_desc': [
      'Uttarakhand Police, Army Agniveer, ITBP, SSB, BSF, CRPF, SSC CPO (Sub-Inspector), UPSC CAPF (Assistant Commandant)',
      'उत्तराखंड पुलिस, सेना अग्निवीर, आईटीबीपी, एसएसबी, बीएसएफ, सीआरपीएफ, एसएससी सीपीओ (उपनिरीक्षक), UPSC CAPF (सहायक कमांडेंट)',
    ],
    'cat_national_desc': [
      'SSC GD, CGL, CHSL and Railway NTPC, Group D',
      'एसएससी जीडी, सीजीएल, सीएचएसएल एवं रेलवे एनटीपीसी, ग्रुप डी'
    ],
    'n_exams': ['{n} exams', '{n} परीक्षाएँ'],
    'minutes_short': ['min', 'मिनट'],
    'why_title': [
      'Why prepare with Uttarakhand Exam Saathi?',
      'उत्तराखंड परीक्षा साथी से पढ़ाई क्यों करें?'
    ],
    'ben_real_title': ['Real exam experience', 'वास्तविक परीक्षा जैसा अनुभव'],
    'ben_real_text': [
      'Full-length mock tests with the real number of questions, timer, negative marking and pass marks.',
      'वास्तविक प्रश्न संख्या, समय, ऋणात्मक अंकन एवं उत्तीर्णांक वाले पूर्ण मॉक टेस्ट।',
    ],
    'ben_uk_title': ['Only for Uttarakhand', 'केवल उत्तराखंड के लिए'],
    'ben_uk_text': [
      'All 13 districts, deep state GK, current affairs and every UKSSSC, UKPSC, UTET and police exam – plus the central exams our youth take.',
      'सभी 13 ज़िले, विस्तृत राज्य सामान्य ज्ञान, समसामयिकी और UKSSSC, UKPSC, UTET व पुलिस की हर परीक्षा – साथ में हमारे युवाओं की केंद्रीय परीक्षाएँ भी।',
    ],
    'ben_lang_title': ['Hindi-first, English too', 'हिंदी-प्रथम, अंग्रेज़ी भी'],
    'ben_lang_text': [
      'Opens in Hindi; switch any page to English in one tap – just like the bilingual exam paper.',
      'ऐप हिंदी में खुलता है; एक टैप में कोई भी पेज अंग्रेज़ी में बदलें – द्विभाषी प्रश्नपत्र की तरह।',
    ],
    'ben_offline_title': ['Works Offline', 'बिना इंटरनेट के'],
    'ben_offline_text': [
      'Notes and tests are inside the app – study anywhere, even in villages with weak network.',
      'नोट्स एवं टेस्ट ऐप के अंदर – कमज़ोर नेटवर्क वाले गाँवों में भी पढ़ें।',
    ],
    'ben_notes_title': ['Unified preparation', 'एकीकृत तैयारी'],
    'ben_notes_text': [
      'Notes with diagrams, practice with "why wrong" answers, mock tests, weak-area tracking and official links – no juggling books, PDFs and apps.',
      'आरेख सहित नोट्स, "गलत क्यों" वाले उत्तरों के साथ अभ्यास, मॉक टेस्ट, कमज़ोर क्षेत्रों की पहचान और आधिकारिक लिंक – किताबों, पीडीएफ़ और ऐप्स में भटकना नहीं।',
    ],
    'ben_progress_title': ['Know where you stand', 'अपनी स्थिति जानें'],
    'ben_progress_text': [
      'See if you would qualify, your section-wise scores and which topics you have finished.',
      'जानें कि आप उत्तीर्ण होंगे या नहीं, खंडवार अंक और कौन-से टॉपिक पूरे हुए।',
    ],
    'how_title': ['How it works', 'कैसे काम करता है'],
    'step1_title': ['Choose', 'चुनें'],
    'step1_text': ['Pick your exam', 'अपनी परीक्षा चुनें'],
    'step2_title': ['Study', 'पढ़ें'],
    'step2_text': ['Read notes and practise', 'नोट्स पढ़ें, अभ्यास करें'],
    'step3_title': ['Test', 'परखें'],
    'step3_text': [
      'Take a full mock and check your result',
      'पूर्ण मॉक दें, परिणाम देखें'
    ],
    'tip_title': ['Tip of the day', 'आज की टिप'],
    'tip_0': [
      'Read one Uttarakhand GK topic every day – it appears in 10 of these exams.',
      'हर दिन उत्तराखंड सामान्य ज्ञान का एक टॉपिक पढ़ें – यह इनमें से 10 परीक्षाओं में आता है।'
    ],
    'tip_1': [
      'Leave a question if you are unsure – wrong answers cost marks in most exams.',
      'संदेह हो तो प्रश्न छोड़ दें – अधिकांश परीक्षाओं में गलत उत्तर पर अंक कटते हैं।'
    ],
    'tip_2': [
      'Take one full mock a week with the real timer to build exam stamina.',
      'परीक्षा की आदत हेतु सप्ताह में एक पूर्ण मॉक वास्तविक समय के साथ दें।'
    ],
    'tip_3': [
      'Revise yesterday’s notes for 10 minutes before starting a new topic.',
      'नया टॉपिक शुरू करने से पहले 10 मिनट कल के नोट्स दोहराएँ।'
    ],
    'tip_4': [
      'After each mock, read the explanations of every wrong answer.',
      'हर मॉक के बाद प्रत्येक गलत उत्तर की व्याख्या पढ़ें।'
    ],
    'tip_5': [
      'Practise maths and reasoning daily – speed comes only with practice.',
      'गणित एवं तर्कशक्ति का रोज़ अभ्यास करें – गति अभ्यास से ही आती है।'
    ],
    'copyright': [
      '© 2026 Ghaam Labs. All rights reserved.',
      '© 2026 Ghaam Labs. सर्वाधिकार सुरक्षित।'
    ],
    'copyright_title': ['Copyright', 'कॉपीराइट'],
    'property_note': [
      'This app, its design and its original content are the property of Ghaam Labs. Previous years question papers and official notices belong to the bodies that issued them.',
      'यह ऐप, इसका डिज़ाइन और इसकी मौलिक सामग्री Ghaam Labs की संपत्ति है। पिछले वर्षों के प्रश्नपत्र और आधिकारिक अधिसूचनाएँ उन्हें जारी करने वाली संस्थाओं की हैं।'
    ],
    'footer_disclaimer': [
      'Independent learning app – not affiliated with any government body.',
      'स्वतंत्र शिक्षण ऐप – किसी सरकारी संस्था से संबद्ध नहीं।',
    ],
    'home': ['Home', 'होम'],
    'career': ['Career path', 'करियर पथ'],
    'career_note': [
      'Typical path; promotions depend on departmental exams, seniority and vacancies.',
      'सामान्य पथ; पदोन्नति विभागीय परीक्षा, वरिष्ठता एवं रिक्तियों पर निर्भर।',
    ],
    'page_lang_tooltip': [
      'Show this page in the other language',
      'यह पेज दूसरी भाषा में देखें'
    ],
    'app_language': ['App language', 'ऐप की भाषा'],
    'app_language_note': [
      'Applies to the whole app. You can also switch any single page with the हिं/EN button at its top.',
      'पूरे ऐप पर लागू। किसी एक पेज को उसके ऊपर दिए हिं/EN बटन से भी बदल सकते हैं।',
    ],
    'all_candidates': ['All candidates', 'सभी अभ्यर्थी'],
    'needed_marks_all': [
      'Needed {m} of {t} marks ({p}%) – same for all candidates',
      'सभी अभ्यर्थियों हेतु {t} में से {m} अंक ({p}%) आवश्यक'
    ],
    'needed_marks': [
      'Needed {m} of {t} marks ({p}%) for {cat}',
      '{cat} हेतु {t} में से {m} अंक ({p}%) आवश्यक'
    ],
    'margin_above': ['{m} marks above the minimum', 'न्यूनतम से {m} अंक अधिक'],
    'margin_below': ['{m} marks short of the minimum', 'न्यूनतम से {m} अंक कम'],
    'merit_result': [
      'No fixed pass mark – your rank decides. Aim well above past cut-offs.',
      'कोई निश्चित उत्तीर्णांक नहीं – आपकी रैंक निर्णायक है। पिछले कट-ऑफ से काफ़ी अधिक अंक का लक्ष्य रखें।'
    ],
    'partial_note': [
      'This mock has {n} of {total} questions because the question bank is short for some subjects, so the result is indicative.',
      'प्रश्न बैंक में कुछ विषयों के प्रश्न कम होने से इस मॉक में {total} में से {n} प्रश्न हैं, अतः परिणाम सांकेतिक है।',
    ],
    'version': ['Version', 'संस्करण'],

    // ---- Question sets ----
    'set_n': ['Set {n}', 'सेट {n}'],
    'resume_card': ['Resume: {e} · Set {n}', 'जारी रखें: {e} · सेट {n}'],
    'resume_progress': [
      '{a} of {n} answered · {t} left',
      '{n} में से {a} उत्तर दिए · {t} शेष'
    ],
    'resume_progress_w': [
      '{a} of {n} tasks written · {t} left',
      '{n} में से {a} प्रश्न लिखे · {t} शेष'
    ],
    'resume_set': ['Resume Set {n}', 'सेट {n} जारी रखें'],
    'resume_discard': ['Discard', 'छोड़ दें'],
    'discard_ask': [
      'Discard your unfinished Set {n}? Your answers will be lost.',
      'अपना अधूरा सेट {n} छोड़ दें? आपके उत्तर मिट जाएँगे।'
    ],
    'exit_save': [
      'Leave the test? Your answers are saved, so you can resume from where you left off. The timer stops while you are away.',
      'टेस्ट से बाहर जाएँ? आपके उत्तर सहेज लिए जाएँगे, आप जहाँ रुके थे वहीं से फिर शुरू कर सकते हैं। आपके जाने पर टाइमर रुक जाएगा।'
    ],
    'exit_nothing': ['Leave the test?', 'टेस्ट छोड़ें?'],
    'save_leave': ['Save and leave', 'सहेजें और निकलें'],
    'other_unfinished': [
      'You have an unfinished Set {a} in this paper ({p}). Start Set {b} instead? The unfinished one will be discarded.',
      'इस पेपर में आपका सेट {a} अधूरा है ({p})। क्या इसके बजाय सेट {b} शुरू करें? अधूरा सेट छोड़ दिया जाएगा।'
    ],
    'set_updated': [
      'This set changed in a new version, so your saved answers could not be restored. Starting fresh.',
      'नए संस्करण में यह सेट बदल गया है, इसलिए आपके सहेजे उत्तर वापस नहीं लाए जा सके। नए सिरे से शुरू हो रहा है।'
    ],
    'in_progress_tip': ['In progress: {p}', 'जारी: {p}'],
    'start_set': ['Start Set {n}', 'सेट {n} शुरू करें'],
    'choose_set': ['Or choose a set', 'या कोई सेट चुनें'],
    'sets_of': ['{n} different question sets', '{n} अलग-अलग प्रश्न सेट'],
    'all_sets_unique': [
      'No question repeats across the 20 sets.',
      '20 सेटों में कोई प्रश्न दोहराया नहीं गया है।'
    ],
    'sets_ready_note': [
      '{u} of {t} sets are ready. No question repeats in any set. The other sets will open as new questions are added.',
      '{t} में से {u} सेट तैयार हैं। किसी भी सेट में कोई प्रश्न दोहराया नहीं गया है। बाकी सेट नए प्रश्न जुड़ने पर खुलेंगे।',
    ],
    'set_soon': [
      'Coming soon – new questions are being added',
      'जल्द आ रहा है – नए प्रश्न जोड़े जा रहे हैं'
    ],
    'descriptive': ['Descriptive (written)', 'वर्णनात्मक (लिखित)'],
    'best_in_set': ['Best: {s}', 'सर्वश्रेष्ठ: {s}'],
    'retry_set': ['Retry Set {n}', 'सेट {n} दोबारा'],
    'next_set': ['Next: Set {n}', 'अगला: सेट {n}'],

    // ---- Bookmarks ----
    'saved_title': ['Saved', 'सहेजे गए'],
    'saved_topics': ['Saved topics', 'सहेजे गए टॉपिक'],
    'saved_questions': ['Saved questions', 'सहेजे गए प्रश्न'],
    'saved_empty_topics': [
      'No saved topics yet. Tap the star on any study topic.',
      'अभी कोई टॉपिक सहेजा नहीं गया। किसी भी अध्ययन टॉपिक पर तारे को दबाएँ।'
    ],
    'saved_empty_questions': [
      'No saved questions yet. Tap the star on any question in a test or practice.',
      'अभी कोई प्रश्न सहेजा नहीं गया। टेस्ट या अभ्यास में किसी प्रश्न पर तारे को दबाएँ।'
    ],
    'save': ['Save', 'सहेजें'],
    'unsave': ['Remove from saved', 'सहेजे से हटाएँ'],
    'saved_n': ['{n} saved', '{n} सहेजे गए'],
    'practice_saved': ['Practise saved questions', 'सहेजे प्रश्नों का अभ्यास'],
    // ---- Weak areas and readiness ----
    'weak_title': ['Weak areas', 'कमज़ोर क्षेत्र'],
    'weak_sub': [
      'Your lowest-scoring areas, from tests and practice. Tap one to practise it.',
      'टेस्ट व अभ्यास के आधार पर आपके सबसे कम अंक वाले क्षेत्र। अभ्यास हेतु किसी पर दबाएँ।'
    ],
    'weak_none': [
      'Answer a few questions in each area (at least 4) and your weak areas will show here.',
      'हर क्षेत्र में कुछ प्रश्न (कम से कम 4) हल करें, कमज़ोर क्षेत्र यहाँ दिखेंगे।'
    ],
    'weak_practise': [
      'Practise my weak areas',
      'मेरे कमज़ोर क्षेत्रों का अभ्यास'
    ],
    'weak_practise_sub': [
      '15 questions: ones you got wrong, then new ones',
      '15 प्रश्न: पहले जो गलत हुए, फिर नए'
    ],
    'area_correct': ['{c} of {a} correct', '{a} में से {c} सही'],
    'ready_title': ['Exam readiness', 'परीक्षा तैयारी'],
    'ready_note': [
      'Based on your answers so far. It shows how your practice is going; it does not predict your result.',
      'अब तक के आपके उत्तरों पर आधारित। यह अभ्यास की स्थिति बताता है, परिणाम का अनुमान नहीं।'
    ],
    'ready_none': [
      'Answer at least 20 questions in an exam\'s subjects to see its readiness.',
      'किसी परीक्षा के विषयों में कम से कम 20 प्रश्न हल करें, उसकी तैयारी यहाँ दिखेगी।'
    ],
    'ready_accuracy': ['Accuracy', 'सटीकता'],
    'ready_notes': ['Notes read', 'पढ़े नोट्स'],
    'weak_mode_title': ['Weak-area practice', 'कमज़ोर क्षेत्र अभ्यास'],
    // ---- Paid access ----
    'unlock_title': [
      'Unlock all sets for this exam',
      'इस परीक्षा के सभी सेट अनलॉक करें'
    ],
    'unlock_sub': [
      'Sets 1 and 2 of every paper are free. Unlock the rest once – no subscription.',
      'हर पेपर के सेट 1 और 2 मुफ़्त हैं। बाकी सेट एक बार में अनलॉक करें – कोई मासिक शुल्क नहीं।',
    ],
    'unlock_b1': [
      'Every full-length set that is ready, for each paper',
      'हर पेपर के सभी तैयार पूर्ण-लंबाई सेट'
    ],
    'unlock_b2': [
      'Real exam pattern, timing and scoring in every set',
      'हर सेट में असली परीक्षा पैटर्न, समय और अंकन'
    ],
    'unlock_b3': [
      'Pay once, keep forever – works offline',
      'एक बार भुगतान, हमेशा के लिए – ऑफ़लाइन चलता है'
    ],
    'unlock_b4': [
      'Study notes, practice and Daily Challenge stay free',
      'अध्ययन सामग्री, अभ्यास और दैनिक चुनौती मुफ़्त रहेंगे'
    ],
    'buy_exam_title': ['This exam', 'यह परीक्षा'],
    'buy_exam_sub': ['All sets of {exam}', '{exam} के सभी सेट'],
    'buy_all_title': ['All exams', 'सभी परीक्षाएँ'],
    'buy_all_sub': [
      'All sets of all {n} exams',
      'सभी {n} परीक्षाओं के सभी सेट'
    ],
    'best_value': ['Best value', 'सबसे किफ़ायती'],
    'buy_for': ['Buy for {p}', '{p} में ख़रीदें'],
    'restore_purchases': ['Restore purchases', 'ख़रीदारी पुनः प्राप्त करें'],
    'store_unavailable': [
      'Purchases work in the Android app installed from Google Play.',
      'ख़रीदारी Google Play से इंस्टॉल किए गए Android ऐप में होती है।',
    ],
    'unlocked_msg': [
      'Unlocked! All sets are now open.',
      'अनलॉक हो गया! अब सभी सेट खुले हैं।'
    ],
    'purchase_failed': [
      'Purchase did not complete: {e}',
      'ख़रीदारी पूरी नहीं हुई: {e}'
    ],
    'free_sets_note': [
      'Sets 1–2 free · Sets 3–{n} need unlocking',
      'सेट 1–2 मुफ़्त · सेट 3–{n} अनलॉक करें'
    ],
    'free_sets_third': [
      'Sets 1–2 free · Set 3 needs unlocking',
      'सेट 1–2 मुफ़्त · सेट 3 अनलॉक करें'
    ],
    'free_sets_all': ['All sets are free', 'सभी सेट मुफ़्त हैं'],
    'purchases': ['Purchases', 'ख़रीदारी'],
    'notif_title': ['Notifications', 'सूचनाएँ'],
    'notif_allow': ['Allow notifications', 'सूचनाएँ चालू करें'],
    'notif_allow_web': [
      'Get a browser notification for each new job notice of the exams you follow, while this app is open in a browser tab.',
      'जब यह ऐप ब्राउज़र टैब में खुला हो, तब आपकी चुनी परीक्षाओं की हर नई भर्ती सूचना पर ब्राउज़र सूचना पाएँ।'
    ],
    'notif_allow_app': [
      'Get job alerts for general notices and the exams you follow.',
      'सामान्य सूचनाओं और आपकी चुनी परीक्षाओं की भर्ती सूचनाएँ पाएँ।'
    ],
    'notif_offline': [
      'Needs internet. Open Settings again when you are online.',
      'इंटरनेट चाहिए। ऑनलाइन होने पर सेटिंग्स फिर खोलें।'
    ],
    'notif_choose_exams': ['Choose exams', 'परीक्षाएँ चुनें'],
    'notif_test': ['Send a test notification', 'परीक्षण सूचना भेजें'],
    'notif_test_body': [
      'Notifications are working. New job notices will appear like this.',
      'सूचनाएँ काम कर रही हैं। नई भर्ती सूचनाएँ ऐसे ही दिखेंगी।'
    ],
    'notif_unsupported': [
      'This browser cannot show notifications.',
      'यह ब्राउज़र सूचनाएँ नहीं दिखा सकता।'
    ],
    'alerts_denied_web': [
      'Notifications are blocked for this site. Click the icon to the left of the web address, allow Notifications, then try again.',
      'इस साइट के लिए सूचनाएँ बंद हैं। वेब पते के बाईं ओर के आइकन पर क्लिक करें, Notifications की अनुमति दें, फिर दोबारा प्रयास करें।'
    ],
    'owned_all_access': ['All exams unlocked', 'सभी परीक्षाएँ अनलॉक'],
    'owned_n_exams': ['{n} exam(s) unlocked', '{n} परीक्षा(एँ) अनलॉक'],
    'owned_none': [
      'No purchases yet. Sets 1–2 of every paper are free.',
      'अभी कोई ख़रीदारी नहीं। हर पेपर के सेट 1–2 मुफ़्त हैं।'
    ],
    'unlocked_badge': ['Unlocked', 'अनलॉक'],

    // ---- Reset ----
    'reset_exam': [
      'Reset this exam\'s progress',
      'इस परीक्षा की प्रगति रीसेट करें'
    ],
    'reset_exam_body': [
      'For this exam only, this deletes:\n• Mock test results (sets start again from Set 1)\n• Unfinished tests\n• Previous years questions: your answers and scores\n\nThis cannot be undone.',
      'केवल इस परीक्षा के लिए यह मिट जाएगा:\n• मॉक टेस्ट के परिणाम (सेट फिर से सेट 1 से शुरू होंगे)\n• अधूरे टेस्ट\n• पिछले वर्षों के प्रश्न: आपके उत्तर और अंक\n\nइसे वापस नहीं किया जा सकता।',
    ],
    'reset_all': ['Reset all progress', 'सारी प्रगति रीसेट करें'],
    'reset_all_body': [
      'This deletes:\n• Mock test results and scores\n• Unfinished tests, including written answers\n• Practice scores, weak areas and exam readiness\n• Topics marked as read\n• Saved topics and saved questions\n• Mistakes to revise\n• Previous years questions: your answers and scores\n• Daily Challenge streak and badges\n\nKept: language, category, purchases, job alerts and your leaderboard name. Scores you have already published stay on the leaderboard.\n\nThis cannot be undone.',
      'यह सब मिट जाएगा:\n• मॉक टेस्ट के परिणाम और अंक\n• अधूरे टेस्ट, लिखे हुए उत्तर सहित\n• अभ्यास स्कोर, कमज़ोर क्षेत्र और परीक्षा तैयारी\n• पढ़े हुए चिह्नित टॉपिक\n• सहेजे गए टॉपिक और प्रश्न\n• दोहराने वाली गलतियाँ\n• पिछले वर्षों के प्रश्न: आपके उत्तर और अंक\n• दैनिक चुनौती की स्ट्रीक और बैज\n\nबना रहेगा: भाषा, वर्ग, ख़रीदारी, भर्ती सूचनाएँ और लीडरबोर्ड वाला नाम। पहले से प्रकाशित स्कोर लीडरबोर्ड पर बने रहेंगे।\n\nइसे वापस नहीं किया जा सकता।',
    ],
    'reset': ['Reset', 'रीसेट'],
    'reset_done': ['Progress reset', 'प्रगति रीसेट हो गई'],

    // ---- Daily challenge, mistakes, badges ----
    'daily_title': ['Daily Challenge', 'दैनिक चुनौती'],
    'daily_sub': [
      '10 fresh questions every day. Keep your streak alive!',
      'हर दिन 10 नए प्रश्न। अपनी स्ट्रीक बनाए रखें!'
    ],
    'daily_done_sub': [
      'Done for today. Come back tomorrow for a new set.',
      'आज की चुनौती पूरी। कल नए प्रश्नों के लिए आएँ।'
    ],
    'streak_days': ['{n}-day streak', '{n} दिन की स्ट्रीक'],
    'start': ['Start', 'शुरू करें'],
    'play_again': ['Play again', 'फिर से खेलें'],
    'mistakes_title': ['Revise my mistakes', 'मेरी गलतियाँ दोहराएँ'],
    'mistakes_sub': [
      '{n} questions you got wrong. Answer them right to clear them.',
      'आपके {n} गलत प्रश्न। सही उत्तर देकर इन्हें हटाएँ।'
    ],
    'mistakes_empty': [
      'No mistakes saved. Wrong answers from tests and practice appear here.',
      'कोई गलती सहेजी नहीं गई। टेस्ट व अभ्यास के गलत उत्तर यहाँ दिखेंगे।'
    ],
    'badges': ['Badges', 'बैज'],
    'badges_earned': ['{n} of {t} earned', '{t} में से {n} प्राप्त'],
    'badge_first_test': ['First mock', 'पहला मॉक'],
    'badge_first_test_d': [
      'Finish your first mock test',
      'अपना पहला मॉक टेस्ट पूरा करें'
    ],
    'badge_five_sets': ['Set explorer', 'सेट खोजी'],
    'badge_five_sets_d': [
      'Take 5 different sets of one paper',
      'एक पेपर के 5 अलग सेट दें'
    ],
    'badge_passed': ['Qualified', 'उत्तीर्ण'],
    'badge_passed_d': [
      'Clear the minimum marks in a mock',
      'किसी मॉक में न्यूनतम अंक पार करें'
    ],
    'badge_score80': ['Top scorer', 'टॉप स्कोरर'],
    'badge_score80_d': [
      'Score 80% or more in a mock',
      'किसी मॉक में 80% या अधिक अंक'
    ],
    'badge_streak3': ['On fire', 'जोश में'],
    'badge_streak3_d': [
      '3-day daily-challenge streak',
      '3 दिन की दैनिक चुनौती स्ट्रीक'
    ],
    'badge_streak7': ['Week warrior', 'सप्ताह योद्धा'],
    'badge_streak7_d': [
      '7-day daily-challenge streak',
      '7 दिन की दैनिक चुनौती स्ट्रीक'
    ],
    'badge_reader': ['Bookworm', 'पुस्तक-प्रेमी'],
    'badge_reader_d': [
      'Mark 25 topics as read',
      '25 टॉपिक पढ़े गए चिह्नित करें'
    ],
    'badge_practice': ['Practice pro', 'अभ्यास प्रो'],
    'badge_practice_d': [
      'Answer 200 practice questions',
      '200 अभ्यास प्रश्न हल करें'
    ],

    // ---- Descriptive (writing) papers ----
    'writing_paper': ['Writing practice', 'लेखन अभ्यास'],
    'task_n': ['Task {n} of {t}', 'प्रश्न {n} / {t}'],
    'words_n': ['{n} words', '{n} शब्द'],
    'word_limit': ['Word limit: about {n}', 'शब्द सीमा: लगभग {n}'],
    'write_here': ['Write your answer here…', 'अपना उत्तर यहाँ लिखें…'],
    'finish_writing': [
      'Finish & see model answers',
      'पूर्ण करें व आदर्श उत्तर देखें'
    ],
    'model_answer': ['Model answer', 'आदर्श उत्तर'],
    'checklist': [
      'Self-check: tick what your answer did',
      'स्व-मूल्यांकन: जो आपके उत्तर में है उसे चुनें'
    ],
    'self_score': ['Your self-assessed marks', 'आपके स्व-मूल्यांकित अंक'],
    'save_score': ['Save score', 'स्कोर सहेजें'],
    'writing_note': [
      'Examiners check this paper by hand. Essays may be written in English or Hindi; the other parts are in English only. Write within the time, then compare with the model answer and give yourself marks honestly.',
      'यह पेपर परीक्षक स्वयं जाँचते हैं। निबंध अंग्रेज़ी या हिंदी में लिखा जा सकता है; अन्य भाग केवल अंग्रेज़ी में। समय में लिखें, फिर आदर्श उत्तर से तुलना कर ईमानदारी से अंक दें।',
    ],
  };
}
