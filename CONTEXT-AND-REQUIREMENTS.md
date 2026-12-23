# Uttarakhand Exam Saathi (उत्तराखंड परीक्षा साथी) — Context and Requirements

The single reference for what this app is, who it is for, how it is built and what it must do.
Read this before changing anything. Last updated: 26 Nov 2026.

---

## 1. Context

### 1.1 What it is
A Hindi-first, bilingual (Hindi / English) exam-preparation app for Uttarakhand state exams and the police, defence and
national exams that Uttarakhand candidates also sit. It has study notes with diagrams, exam-pattern mock tests, practice
questions, previous-year papers, district-wise GK for all 13 districts and a daily current-affairs capsule.
It runs on Android (the main target) and in a web browser, both built from one Flutter project
(package `in.ukexamprep.uk_learning_app`). All content ships inside the app, so it works fully offline.

### 1.2 Who it is for
- **Candidates preparing in Uttarakhand**, many on modest phones and patchy internet: small download (the arm64 APK is
  about 26 MB), no account needed, nothing to set up.
- **The owner**: builds and tests the app on a Mac and a Redmi Android phone; plans to publish on Google Play later.
- **Hindi first**: Hindi is the default language and the toggle is on every page. Study material is written for the
  Uttarakhand exams (Uttarakhand GK is a full subject), not copied from national guides.

### 1.3 What it is not
- **Not a copy of past papers.** The mock-test questions are original. Past papers are shown only as practice
  (no score until official answer keys are added); the app links to the official sources for the old papers.
- **Not an official source.** Patterns, vacancies and dates come from public notices and can change; the About page
  and exam pages say to confirm on the official site.
- **Not a server product.** There is no login and no back end for content. Firebase is optional (rankings, job alerts).

### 1.4 Business model
- **Free**: study notes, practice, Daily Challenge, the Current affairs page and Sets 1–2 of every paper.
- **Paid, one time (no subscription)**: ₹49 unlocks all 20 sets of one exam; ₹99 unlocks every exam.
  Rules in `lib/state/purchases.dart` (`AccessPolicy`); product IDs and prices in the README (Play Console list).
- **Ads** appear only as an assumption in `docs/REVENUE_ESTIMATE.md`; none are built into the app.

### 1.5 Ground rules for anyone changing it
1. **Never mention the AI assistant that helped build this** (its name, in any spelling or case) anywhere in the app,
   project files, code, folders, commit text or store listing. A test ("the assistant's name appears nowhere in the
   project") enforces it, so run the full test suite before every build.
2. **Never use "UK" to mean Uttarakhand** in anything the user can see. Write "Uttarakhand" (Hindi: उत्तराखंड). Internal ids
   such as `uk_gk` and `uk_police_si` are fine because users never see them. (The UK as the United Kingdom is written "U.K.".)
3. **No question may repeat across the sets a paper offers.** A paper offers only as many sets as its question pool allows
   (`MockTestBuilder.uniqueSets`); engineering exams currently have two full sets per technical paper.
4. **Content changes go through the generators**, not by editing the generated JSON. Hand-written questions are the
   only files in `assets/content/questions/` you edit directly.
5. **Every change gets tests**; run the whole check (section 6) before saying it is done.
6. **Keep Hindi and English in step.** Every question, option and explanation has both. Hindi-subject questions carry
   the same Hindi text in both fields.
7. **Plain language** in everything a candidate reads; explain jargon.
8. Don't install packages without asking; versions are pinned in `pubspec.yaml` / `pubspec.lock`.
9. Never put real keys, passwords or signing keys in the repo. The Android build is **debug-signed** for now (testing
   only, not Play-ready).

---

## 2. Architecture

### 2.1 Tech stack
| Part | Technology |
|---|---|
| App | Flutter / Dart (SDK ≥ 3.5), Material 3; one code base for Android and web |
| State | Plain Flutter state classes (`AppState`, `PurchaseState`, language scope); progress saved with `shared_preferences` |
| Content | JSON files in `assets/content/`, loaded at start-up (past papers loaded only when opened) |
| Purchases | Official `in_app_purchase` plugin (Google Play Billing); a no-store fallback on web and in tests |
| Online (optional) | Firebase: Auth (anonymous), Cloud Firestore (rankings, notices), Messaging (job alerts); off until configured |
| News | Python capsule builder (`tool/news`) publishing one small JSON file to Firebase Hosting; the app downloads it and keeps a copy |
| Content tools | Python 3 (generators, validators, notes builder, past-paper reader) |
| Past-paper reading | macOS PDFKit and Vision OCR (Hindi and English) through PyObjC; offline spell fixing from word lists on the Mac |
| Tests | `flutter test` (unit, widget, layout, content); `integration_test` on an Android emulator; Python tests for the news builder |
| Local run | `./dev.sh` (web preview at http://localhost:8765, emulator, tests, content tools) |

### 2.2 Folder map
| Path | What it holds |
|---|---|
| `lib/main.dart`, `lib/theme.dart` | App start-up, brand colours and gradient |
| `lib/data/` | Models, content loading, `MockTestBuilder` (picks questions for each set), scoring, past papers (`pyq.dart`) |
| `lib/state/` | `app_state.dart` (progress, saved tests, streaks, badges, past-paper answers), `purchases.dart`, language scope |
| `lib/l10n/strings.dart` | Every piece of app text in English and Hindi |
| `lib/screens/` | Home, category, exam (Overview / Study / Mock Tests, plus Previous Years Questions for exams with answer keys), subject notes, practice, mock test, result, writing (CAPF Paper II), past papers, districts, Uttarakhand corner, news, progress, saved, unlock, about |
| `lib/widgets/` | Notes renderer, option tiles, diagrams, highlight banner, scoring widgets, helpers |
| `lib/cloud/` | Optional Firebase services and notice alerts |
| `assets/content/exams.json` | The 25 exam modules: papers, sections, marks, timing, syllabus, career path |
| `assets/content/subjects.json`, `notes_extra.json`, `notes_generated.json` | Study notes (written, detailed, and fact tables built from the generators) |
| `assets/content/questions/<subject>.json` | Hand-written questions |
| `assets/content/questions/generated/` | Generated questions (one file per subject) — **do not edit** |
| `assets/content/pyq/` | Previous-year papers (`index.json` + one file per paper) |
| `assets/content/districts.json`, `current_affairs.json`, `diagrams.json`, `links.json`, `writing.json`, `areas.json` | District profiles, hand-checked current affairs, diagrams, official links, CAPF writing sets, weak-area map |
| `tool/gen/` | Question generators and fact tables; `formats.py`, `enrich.py`, `enrich_more.py` build the exam-style formats, `visual.py` and `visual_exams.py` the figure questions |
| `tool/generate_questions.py` | Runs all generators and writes the generated question files, fact-file topics and writing sets |
| `tool/validate_content.py`, `tool/shortfall.py`, `tool/format_report.py` | Content checker, pool check, exam-style share per subject |
| `tool/build_notes.py`, `tool/notes/` | Detailed notes |
| `tool/pyq/` | Past-paper pipeline: `inventory.py`, `extract.py`, `titles.py`, `spell.py`, `spellfix.py`, `corrections.json`, and the answer keys (`import_answers.py`, `answers.py`, `answer_keys.json`) |
| `tool/news/` | News capsule builder and its hourly schedule (8:01 AM to 11:01 PM) |
| `test/`, `integration_test/` | All tests (section 6) |
| `Previous_Year_Papers/`, `Syllabus/` | Source PDFs of past papers and syllabi (inputs only; not shipped in the app) |
| `dist/` | Test APKs (`…-arm64-test.apk`, universal `…-test.apk`) |
| `docs/` | `TESTING.md`, `FIREBASE_SETUP.md`, `NEWS_CAPSULE.md`, `REVENUE_ESTIMATE.md` |
| `store_listing/` | Play Store texts (English, Hindi) and graphics |

### 2.3 How a mock test is built
- Each paper is a list of sections; each section names the subjects it draws from and how many questions.
- `MockTestBuilder` shuffles each subject's pool with a fixed seed, so **set *k* is the same on every device**.
  The pool is split into non-overlapping sets: sets offered = pool ÷ questions needed (up to 20).
- A figure question carries the one paper it belongs to (`mock`); only that paper's mocks ask it. Those made just for
  mocks (`mockOnly`) are left out of practice and the daily challenge. Each paper's figure questions are dealt evenly
  over its offered sets and spaced through each section; the rest of a section comes from the shared pool.
- Questions are stored once per language; the page toggle shows either language without reloading.

---

## 3. Functional requirements

### 3.1 Home
- Exam groups (Uttarakhand State, Police & Defence, National), search, language toggle, a revision banner
  ("last 7 days": notes → practice → one mock a day → redo mistakes), Daily Challenge card, news section,
  Uttarakhand corner (districts, current affairs, recruitment alerts, official links and old papers).
- Counts on the hero card (exams, questions, topics) come from the bundled content.
- The hero card shows an appointment letter with an "ALWAYS PREPARED!" stamp (`lib/widgets/selection_banner_art.dart`) under
  the line "Your selection starts here". The earlier Himalaya banner is kept in `docs/archive/home_banner_himalaya/`
  (picture, old screen code and restore steps); its painter is still in `lib/widgets/himalaya_painter.dart`.

### 3.2 Exam modules (25, 44 papers)
- **Uttarakhand State (11):** UKSSSC Graduate Level, Forest Guard, Inter-level Group C; UKPSC Upper PCS (Paper I + CSAT)
  and Lower PCS; UKPSC Assistant Engineer, Combined JE, Forest Range Officer, Assistant Professor; LT Assistant Teacher;
  UTET (Paper I + II).
- **Police & Defence (9):** Uttarakhand Police Constable and SI (two papers), Agniveer GD, ITBP, SSB, BSF, CRPF,
  SSC CPO (Paper 1 + 2), UPSC CAPF Assistant Commandant (Paper I + II descriptive).
- **National (5):** SSC GD, SSC CGL, SSC CHSL, RRB NTPC, RRB Group D.
- Each module has three tabs: **Overview** (pattern, marking, syllabus, career path, official links), **Study**
  (subject notes and practice) and **Mock Tests**.
- Split rules that follow the real papers: UKSSSC Graduate / Forest Guard / Police Constable = Hindi 20, GS 40,
  Uttarakhand 40; Inter-level Group C = GK/GS 75 + Hindi 25; Police SI Paper 1 = 300 questions, Paper 2 = 100.

### 3.3 Mock tests
- **Full-length papers** with the real number of questions, sections, time and marking (negative marking, `min_marks`,
  `qualifying` or `merit` as in `exams.json`). Category-wise pass marks appear only where the exam has them.
- **20 sets per paper**, each fixed. "Start Set *k*" offers the set after the last one taken; any set can be chosen;
  each set shows its best score. Sets 1–2 are free, the rest need an unlock.
- **Figure questions** (maths and reasoning, 2,908; no two exams' mock tests share one): the figure is drawn by the app from shapes stored with the question
  (`fig`, `tbl`, and `of` when the four options are figures), never an image or a scan. Answers are worked out by
  `tool/gen/visual.py` and `visual_exams.py` from the same data as the figure. `visual_exams.py` also sets, per paper,
  the level (1–3), the mix of kinds and the subject of the charts and diagrams.
- **Resume**: a half-finished test is saved automatically (answers, marks, position, time left; the clock stops while
  away) and its set card is highlighted. Save / Discard / Stay on leaving.
- **Results**: score, pass/fail where it applies, per-subject and per-area breakdown, review of every question with
  explanations ("why each wrong option is wrong" for generated fact questions, plus "Read more" to the study topic).
- **Test pages**: each paper's heading is shown in a highlighted gradient banner; "Previous year papers" is a matching
  banner card.
- **CAPF Paper II** (descriptive): 20 timed writing sets (two essays with choice of topic, counter-argument, report,
  précis, comprehension, language) with model answers and a self-check.
- **Reset** one exam's progress (Tests tab) or all progress (Settings → My progress).
- **Rankings** (optional, Firebase): rank, percentile and top 10 per set, first attempt only. A score is
  published only after the learner taps "Publish my score".

### 3.4 Question types ("exam-style")
Every subject carries a real share of the formats used in the actual papers, not only one-line recall:
multi-statement ("Which of the statements given above is/are correct?"), match List-I with List-II, arrange in order,
"which is NOT", assertion–reason, conclusions / assumptions / courses of action (reasoning), sentence checks (English).
- Current share of the generated bank: about 25% overall (UK GK 25%, History/Polity/Geography/Economy 26–30%,
  Science 33%, Pedagogy 38%, Computer 35%, Defence 45%, Hindi 30%, Maths 27%, Reasoning 21%, English 17%, engineering
  23–33%). `python3 tool/format_report.py` prints it; a test keeps a minimum for every subject.
- Maths and reasoning formats are **computed**, so their answers are exact. Fact formats are built from the same
  verified fact tables as the plain questions, so the answer is always the fact in the table.
- Engineering papers (Civil, Electrical, Mechanical, two papers each) mix computed numerical questions, concept
  questions and statement sets.

### 3.5 Study notes and practice
- About 190 study topics across 20 subjects (written notes, detailed notes with tables and worked examples, and
  generated fact files), 27 data-drawn diagrams (flow, cycle, tree, pyramid, timeline, Venn, compass…).
- Practice mode per subject and per area, with instant explanations; "Revise my mistakes" (wrong answers from tests
  and practice); saved/bookmarked questions; badges and the My progress page.
- **Daily Challenge**: 10 questions a day, the same for everyone, with a streak.

### 3.6 Previous-year papers
- Real UKPSC / UKSSSC (and other covered-exam) papers, **116 papers, about 12,170 questions**, in English and Hindi,
  on each exam's Tests tab, grouped by year.
- One question at a time with options a–d, Previous / Next and a jump grid.
- **Exams with official answer keys** (UKSSSC Graduate Level, UKPSC Upper PCS, UKPSC Lower PCS, UKSSSC Forest Guard,
  UKSSSC Intermediate Level, UKPSC Forest Range Officer: 19 papers, 1,805 questions) have scored papers in the fourth exam tab, **Past
  Papers**, after Overview, Study and Mock Tests (the four tabs share the full width, Previous Years Questions at the right end), with the papers grouped by year (newest first). Finishing a paper
  scores it with the exam's own marking (+1 for a right answer, −0.25 for a wrong one) and shows marks, right / wrong /
  not attempted, accuracy, and a review of every question with the correct answer. The best and the latest score are
  saved on the device and the best is shown in the list. Questions the commission cancelled or that have no key are left
  out of the paper (the list says how many); "Try again" clears the answers.
- **Cut-off questions fixed.** The scan reader used to take numbered statement lines inside a question ("1. Ministry of
  Home Affairs") as new question numbers, which cut questions apart and dropped real ones. It now keeps them inside the
  question, and `answers.py` only gives an answer to the question it was made for (checked against the original sheet text,
  `tool/pyq/add_sources.py`). Questions that are newly recovered in keyed papers have no answer yet: they are listed in
  `docs/pyq_answer_sheets/PYQ-Answers-Needed.xlsx` (made by `tool/pyq/export_missing.py`; merge the filled sheet back with
  `import_answers.py --merge`). Until answered they are left out of scoring.
- **Both languages.** Many printed papers could be read in one language only. The other language was translated (814
  questions looked at; 654 questions carry a translated text; the rest, such as Hindi grammar and English comprehension, are
  left in their own language). A translated question shows a small note, "This Hindi / English version is a translation", and
  the page language toggle switches the question, the options and the review. The translations live in
  `tool/pyq/translations/*.json` and are applied by `tool/pyq/answers.py`; they are not official wording and should be
  checked by a subject expert.
- Every exam has the Previous Years Questions tab. Exams whose papers have no key (Assistant Engineer, Junior Engineer, Assistant
  Professor, Police) list their papers there for practice: answers are saved but not scored. Exams with no past papers
  yet (for example LT Grade and UTET) show a short message. Nothing is placed on the Mock Tests tab any more.
- The answers and the hand-corrected question text come from `tool/pyq/answer_keys.json`, made from the completed
  answer sheet by `tool/pyq/import_answers.py` and applied by `tool/pyq/answers.py` on every `./dev.sh pyq`.
- Only exams the app covers are included. Questions that did not parse cleanly or could not be read are left out.
- Questions that need a figure, chart or table are retyped and their figures redrawn (never shown as scans), in keyed
  papers only (`tool/pyq/figures.json`, `tool/pyq/drawn.py`, `tool/pyq/figures.py`). The paper's question number is not
  part of the figure. An answer that did not come from the answer sheet is marked "Answer not from an official key";
  doubtful ones are listed under `left_out` and are not shipped.
- Text is read by OCR; `tool/pyq/spellfix.py` corrects the common reading slips (see 4.3).

### 3.7 Uttarakhand corner
- **District-wise GK**: a schematic map of all 13 districts, a profile for each (Census 2011 figures, places, fairs,
  institutions, most-asked facts) and a quiz per district.
- **Current affairs**: hourly capsule (headlines, Who's who, Landmark events, Economy & schemes, Events/pilgrimage &
  governance), saved for offline use; hand-checked starting items are never removed.
- **Official links and old papers**, **recruitment alerts** (follow exams; push notifications if Firebase is set up).

### 3.8 Language and UI
- Hindi / English toggle on every page; all app text lives in `lib/l10n/strings.dart`.
- Light and dark themes; brand colours blue, saffron and emerald; no meaning is carried by colour alone.
- Layouts hold at 320, 360, 412 and 800 px wide, with large system text (200%), in both languages.

### 3.9 Paid access
- Free: notes, practice, Daily Challenge, current affairs, Sets 1–2 of every paper.
- ₹49 unlocks one exam (20 sets); ₹99 unlocks all exams. Locked sets show a lock and open the offer screen.
- Settings has "Restore purchases". Purchases are acknowledged; unlocks are saved on the device.
- The web preview has no store, so buy buttons stay disabled there.

---

## 4. Data

### 4.1 Content sources
| Content | Source |
|---|---|
| Hand-written questions, notes, district profiles, exam patterns | Written for this app from public syllabi and notices |
| Generated questions | Python fact tables in `tool/gen/` (history, polity, geography, economy, science, environment, Uttarakhand GK, pedagogy, computer, defence, Hindi, English, maths, reasoning, six engineering subjects) |
| Syllabi | PDFs in `Syllabus/` (reviewed against the exams' notices) |
| Past papers | PDFs in `Previous_Year_Papers/` (about 430 files; 172 distinct papers read, 116 kept) |
| Current affairs | Public news feeds (Google News searches, Amar Ujala, Times of India, Hindustan Times, The Hindu, PIB) |

### 4.2 Content pipeline (run after changing content)
```bash
python3 tool/generate_questions.py      # regenerate the question bank, fact files, writing sets
python3 tool/build_notes.py             # detailed notes
python3 -I tool/validate_content.py     # content check (exit 0 = OK)
python3 tool/format_report.py           # exam-style share per subject
./dev.sh pyq                            # rebuild past papers from the PDFs (slow the first time; OCR is cached)
```

### 4.3 Past-paper quality rules
- Hindi in the PDFs uses a legacy font, so pages are read by OCR (Vision, Hindi + English) and cached in
  `build/pyq_ocr_cache/`.
- `tool/pyq/extract.py` pairs English and Hindi, drops figure questions, empty options and questions it cannot parse;
  `spellfix.py` then drops questions with options inside the stem or swallowed text and corrects spelling.
- Spelling fixes use only word lists already on the Mac (no downloads). Automatic rules are strict (look-alike letters,
  dropped anusvara/chandrabindu, stray visarga); everything else is in the hand-checked `tool/pyq/corrections.json`.
  Every change is logged to `build/pyq_spellfix_log.json`. Names, abbreviations and accepted spelling variants are left as printed.

### 4.4 Stored on the device
Progress, attempts and best scores, saved/resumable tests, Daily Challenge streak, badges, past-paper answers,
purchases (unlocks), language and theme. Nothing leaves the phone unless the optional online features are on.

### 4.5 Counts (current)
25 exams, 44 papers, 20 subjects, about 21,700 generated + hand-written questions (2,908 with a figure or table), about 12,170 past-paper questions,
about 190 study topics, 27 diagrams, 13 districts. Past papers add about 7 MB to the app.

---

## 5. Non-functional requirements

### 5.1 Usability and accessibility
- Hindi-first, plain wording, large touch targets, readable on small phones.
- Works offline from first launch; no sign-in required.
- Test headings and the past-paper entry are highlighted for focus.

### 5.2 Honesty and safety
- Patterns, vacancies and dates are marked as from public notices; the app tells candidates to confirm officially.
- Only keyed papers and keyed, complete, not-cancelled questions are shipped (tool/pyq/publish.py); exams without keys show a "coming soon" message on the Previous Years Questions tab. No notice about misread words or missing keys is shown.
- Facts must be right. The Census 2011 district figures were written from memory and need checking against the official tables.

### 5.3 Privacy and security
- No account, no personal data collected by default. Optional Firebase uses anonymous sign-in only.
- A mock score and leaderboard name are uploaded only when the learner chooses to publish them.
- No secrets in the repo; Firestore rules are in `firestore.rules`.
- Release builds must use a proper signing key (not yet created).

### 5.4 Size and performance
- arm64-only APK about 26 MB (the universal APK is about 62 MB and installs to roughly 3× the file size).
- Past papers and large notes load only when opened; question banks load once at start-up.
- Web builds use `--pwa-strategy=none` so a new build always shows (the old service-worker cache hid new cards);
  `web/reset.html` clears a stuck cache.

### 5.5 Reliability
- Damaged or missing saved data must never crash the app (loaded tolerantly).
- A paper with fewer questions than its pool offers fewer sets, not repeated questions.
- If the news file cannot be fetched, the saved copy is shown.

---

## 6. Testing and quality gates
- `./dev.sh test` — about 390 tests today: unit (state, scoring, purchase flow), widget and flow tests, layout sweep
  (every exam, subject, language, width and text size), content integrity (no repeated questions across offered sets,
  sections match the real splits, format shares, no "UK" for Uttarakhand, the assistant's name absent), past-paper tests, news tests.
- `./dev.sh check` — content files and the news builder; `python3 -I tool/validate_content.py` alone needs no Flutter.
- `./dev.sh integration` — system tests on the Android emulator (about 3 minutes).
- **Before every build:** `flutter analyze` (must be clean), `flutter test` (all pass), the content validator (exit 0)
  and the name test in 1.5 (part of `flutter test`).
- Details in `docs/TESTING.md`.

### 6.1 Building the Android test APK
```bash
export PATH="$HOME/development/flutter/bin:$PATH" XDG_CONFIG_HOME=~/development/.config
export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home" JAVA_TOOL_OPTIONS="-Djava.net.preferIPv4Stack=true"
flutter build apk --release --target-platform android-arm64
```
Raise the build number in `pubspec.yaml` (the part after `+`) for each build you install over a previous one.
The output is `build/app/outputs/flutter-apk/app-release.apk`; copy it to `dist/` with a clear name.
A "problem while parsing the package" error on the phone usually means the file was cut short in transfer: check the
size (it must match the file on the Mac) and copy it again by cable or Drive.

---

## 7. Known limitations
- **Past-paper answer keys exist only for six exams** (19 papers); other exams' papers are not scored. LT Grade and UTET
  have no past papers in the app. Figure questions are retyped and redrawn by hand; most of their answers are not from an official key.
- **OCR slips remain** in past papers (a stray letter inside a name or number, rare Hindi words); the original papers'
  own typos are only fixed where clearly wrong. About half the past-paper questions are in one language only.
- Some booklets may carry the wrong "Paper I / II" label; a few papers are titled only "Question paper".
- **Agricultural Engineering** has no question bank; the Assistant Professor exam has only a general practice paper
  (the real exam is subject-only).
- Engineering exams have two full sets per technical paper, not 20.
- Not every question is exam-style (plain recall questions remain, as in the real papers).
- **Census 2011 district figures** are from memory and unverified.
- The Android build is **debug-signed** (test only). Play Store release needs a signing key, store listing, billing
  products and a Firebase project.
- The web preview cannot buy; the news capsule needs the Mac to be on to publish (hourly, 8:01 AM to 11:01 PM).

## 8. Open items / ideas not yet built
- Answer keys for the other exams' past papers (Engineering, Assistant Professor, Police); past papers for LT Grade and UTET.
- A timer for past papers (they are untimed practice today).
- Figure questions for the exams whose papers have no key yet.
- Agricultural Engineering bank; more sets for engineering papers.
- Verify the Census figures; second review of Hindi spellings.
- Release signing, Play Console products (`all_access`, `exam_*`), Firebase project, store listing finalisation.
- Server check of purchase tokens (optional, later).
