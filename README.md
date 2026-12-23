# Uttarakhand Exam Saathi (उत्तराखंड परीक्षा साथी)

One app for preparation and last-minute revision – Hindi-first, made only for Uttarakhand, and fully offline. It has study notes with diagrams, exam-pattern mock tests, district-wise GK, a current-affairs capsule and links to official notifications. Play Store texts are in `store_listing/`.

## What's in the app

**25 exam modules (44 papers)**, grouped on the home screen:

| Group | Modules |
|---|---|
| Uttarakhand State | UKSSSC Graduate Level, UKPSC Upper PCS (Paper I + CSAT), UKPSC Lower PCS, Forest Guard, LT Assistant Teacher, UTET (Paper I + II), Inter-level Group C, UKPSC Assistant Engineer (Combined State Engineering Service), UKPSC Combined Junior Engineer, UKPSC Forest Range Officer (Prelims), UKPSC Assistant Professor (general practice only) |
| Police & Defence | Uttarakhand Police Constable and SI, Agniveer GD, ITBP, SSB, BSF, CRPF, SSC CPO (SI, Paper 1 + Paper 2), UPSC CAPF Assistant Commandant (Paper I + Paper II) |
| National | SSC GD, SSC CGL, SSC CHSL, RRB NTPC, RRB Group D |

Each module has three tabs: **Overview** (pattern, scoring, syllabus, career path), **Study** (notes and practice per subject) and **Mock Tests**.

**Mock tests**
- Full-length papers with the real number of questions, sections, time and marking (see `scoring` in `exams.json`: `min_marks`, `qualifying` or `merit`). Category-wise pass marks appear only where the exam really has them.
- **20 question sets per paper.** Each set is fixed (same questions on every device). "Start Set k" offers the set after the last one taken; the student can also pick any set, and each set shows its best score. Retry the same set or go to the next one from the result screen.
- **Figure questions:** maths and reasoning include about 2,900 questions asked with a diagram, chart or table (counting figures, Venn diagrams, missing number, dice and cube nets, mirror and water images, figure series; pie charts, bar graphs, tables, angles and areas). Every set of a paper with maths or reasoning gets its share, and each figure question belongs to one paper, so no two exams' mock tests show the same one. `tool/gen/visual_exams.py` says how many each paper gets, how hard, which kinds and what the charts are about; most are asked only in mocks, not in practice. `tool/gen/visual.py` and `visual_exams.py` draw them and work out each answer from the same data; the app paints them (`lib/widgets/question_figure.dart`), so there are no image files.
- **SSC CPO Paper 2**: 200 English questions per set; the English bank is large enough for all 20 sets without a repeated question.
- **UPSC CAPF Paper II** (descriptive): 20 timed writing sets – two essays (choice of topics, English or Hindi), counter-argument, report, précis, comprehension and language skills – with model answers, a self-check list and self-marking.
- Reset one exam's progress (Tests tab) or all progress (Settings, My progress).

**Daily news**: the Current affairs page shows today's important Uttarakhand headlines (and a few national ones), plus daily-updated Who's who, Landmark events, Economy & schemes, and Events, pilgrimage & governance. All of it is collected from news feeds and refreshed by itself every hour from 8:01 AM to 11:01 PM (the four rolling sections move once a day); when there is nothing new, the last items stay. See `docs/NEWS_CAPSULE.md`.

**Resume where you left off**: a mock test or writing paper that is left half-finished is saved automatically (answers, marks, position and time left; the clock stops while you are away). The set's card is highlighted on the exam page with a Resume button, and the home screen shows up to three Resume shortcuts.

**Engagement**: Daily Challenge (10 questions a day, same for everyone, with a streak), "Revise my mistakes" (wrong answers from tests and practice), and badges on the My progress page.

**Explanations**: every generated fact question says why each wrong option is wrong (the fact that option belongs to) and links to the study topic that covers it ("Read more", `AREA_TOPIC` in `tool/gen/areas.py`).

**Uttarakhand corner** (home screen): District-wise GK – a schematic map of all 13 districts, a profile for each (Census 2011 figures, places, fairs, institutions, most-asked facts) and a quiz per district (`tool/gen/uk_districts.py` → `districts.json`); a curated current-affairs capsule with a quiz (`tool/gen/current_affairs.py` → `current_affairs.json`, update `AS_OF` and the items before each release); and official links – notifications, old papers, answer keys and syllabus of every recruiting body (`tool/gen/official_links.py` → `links.json`, also shown on each exam's Overview).

**Diagrams**: 27 original diagrams drawn by the app from data (flow, cycle, tree, layers/pyramid, timeline, nested sets, Venn, compass) at the top of their study topics (`tool/gen/diagrams.py` → `diagrams.json`, `lib/widgets/diagram_view.dart`).

**Content**: 20 subjects, about 190 study topics (written notes, detailed notes and fact tables) and about 21,700 original questions. No past-paper questions are copied; the app links to the official old papers instead.

**Online (optional, Firebase free plan)**: mock-test rankings (rank, percentile and top 10 per set, first attempt only, anonymous sign-in) and job alerts (follow exams, push notifications by topic, notices list). Off until Firebase is connected – see `docs/FIREBASE_SETUP.md`; rules in `firestore.rules`; code in `lib/cloud/`.

## Content sources and generators

| Path | What |
|---|---|
| `assets/content/subjects.json` | Core study notes |
| `tool/notes/*.py` → `tool/build_notes.py` → `assets/content/notes_extra.json` | Detailed notes (tables, worked examples) |
| `tool/gen/*.py` → `tool/generate_questions.py` → `assets/content/questions/generated/` | Generated questions, fact tables (`notes_generated.json`) and CAPF writing sets (`writing.json`) |
| `assets/content/questions/<subject>.json` | Hand-written questions |

After changing content run:
```bash
python3 tool/generate_questions.py
```
```bash
python3 tool/build_notes.py
```
```bash
python3 -I tool/validate_content.py
```

## Running locally

`./dev.sh` controls the local web preview and other tasks (also available as VS Code tasks):
```bash
./dev.sh start
```
```bash
./dev.sh stop
```
Other commands: `status`, `chrome`, `emulator`, `android`, `devices`, `test`, `integration`, `check`, `questions`, `news`, `news-schedule`. See `docs/TESTING.md` for the tests.

**App icon**: `python3 tool/make_icon.py` redraws the icon (a Brahma Kamal, the state flower, opening around a golden pen nib over two page-like leaves) and writes every size: Android adaptive and older-phone icons, the 512 px Play Store icon (`store_listing/play_store_icon_512.png`), the web favicon and the web app icons. `python3 tool/make_feature_graphic.py` draws the 1024×500 Play feature graphic (`store_listing/play_feature_graphic_1024x500.png`).

## Project layout

```
assets/content/
  exams.json             exam modules, paper patterns, syllabus
  subjects.json          subjects and study notes (light markdown)
  questions/<subject>.json   question bank, one file per subject
lib/
  data/                  models, content loading, mock-test builder + scoring
  state/                 language + progress (saved on device)
  l10n/strings.dart      UI text in English and Hindi
  screens/               home, exam, subject/notes, practice, mock test, result, progress, about
  widgets/               option tile, notes renderer, helpers
test/                    content checks, scoring tests, widget tests
tool/validate_content.py content checker (no Flutter needed)
```

## Run it

1. Install Flutter (stable). The guide is at https://docs.flutter.dev/get-started/install/macos. You also need Android Studio for the Android SDK and an emulator.
2. Generate the Android platform folder. Existing files are not overwritten:
   ```bash
   flutter create --org in.ukexamprep --project-name uk_learning_app --platforms android .
   ```
3. Get packages, run the tests, and start the app:
   ```bash
   flutter pub get
   flutter test
   flutter run
   ```

## Adding content

- **Questions:** add items to `assets/content/questions/<subject>.json`. Each needs `id` (unique), `subject`, `q` {en, hi}, 4 `options`, `answer` (0–3) and `explanation` {en, hi}. An option may be given in one language only, as in the Hindi grammar questions.
- **Notes:** edit `topics` in `subjects.json`, or add a topic to a file in `tool/notes/` and run `tool/build_notes.py`. Supported formatting: `## Heading`, `### Sub-heading`, `- bullet`, `| tables |`, `> tip` and `**bold**`.
- **Engineering exams:** Civil, Electrical and Mechanical each have two technical papers of 180 questions (2 marks each). They have two full sets each so far (about 80% of the questions are computed practice, the rest are facts); the exam page shows "X of 20 sets are ready". Questions come from `tool/gen/civil_*.py`, `elec_*.py` and `mech_*.py` (formulas and numeric answers are computed). Add rows or templates there, run `./dev.sh questions`, and remove the exam from `growing` in `test/content_integrity_test.dart` once it reaches 20 sets.
- **Assistant Professor:** the real exam is subject-only; the app has no degree-level subject questions yet, so it offers a general-awareness practice paper only.
- **Previous year papers:** real UKPSC/UKSSSC papers of the exams in the app, in English and Hindi, answered one question at a time on the exam's Tests tab. `./dev.sh pyq` reads the PDFs in `Previous_Year_Papers/` with macOS text recognition (the Hindi in those PDFs uses an old non-Unicode font), splits them into questions and writes `assets/content/pyq/`. Questions that need a figure, or whose options could not be read, are left out of the text reading; figure questions are retyped by hand (below). Six exams (UKSSSC Graduate Level, UKPSC Upper and Lower PCS, UKSSSC Forest Guard and Intermediate Level, UKPSC Forest Range Officer) have official answer keys, so they get a fourth tab, **Previous Years Questions**, where a finished paper is scored with the exam's negative marking and every question is reviewed with its right answer. The keys and the hand-corrected text live in `tool/pyq/answer_keys.json` (made from the completed answer sheet with `python3 tool/pyq/import_answers.py <sheet.xlsx>`, needs openpyxl) and `./dev.sh pyq` re-applies them. The app ships only what can be scored: `tool/pyq/publish.py` (run by `./dev.sh pyq`) keeps the keyed papers, and in them only questions that have a key, are not cancelled and are complete (no lost passage, table, figure or cut-off stem). Questions printed in one language only, or with an unreadable part, are left out too. Papers of other exams are not shipped until they get a key. The full set stays in `build/pyq_full/`. Questions that came through garbled are mended by hand in `tool/pyq/repairs.py`, each checked against the printed page, which also names the ones to leave out. **Figure questions:** `tool/pyq/figures.json` lists the questions that need their figure, chart or table, with the answer and where each is printed. They are retyped in Hindi and English in `tool/pyq/drawn.py`, where the figures are also drawn as lines, circles and text (`tool/pyq/drawing.py`); `tool/pyq/figures.py` adds them to the keyed papers. The app paints the figures and tables itself (`lib/widgets/question_figure.dart`), so nothing is a scan, and, when the answer did not come from the answer sheet, says "Answer not from an official key". Questions printed in one language only have a translation for the other (`tool/pyq/translations/`, marked in the app).
- **New exam:** add an entry to `exams.json`. Each paper section lists the `subjects` it draws from. A subject may appear only once per paper.
- After editing, run `python3 -I tool/validate_content.py`. It reports errors, plus how many questions each mock can draw from the bank.

## Paid access (Google Play Billing)

- **Free:** study notes, practice, Daily Challenge, and Sets 1–2 of every paper.
- **Paid, one-time (no subscription):** ₹49 unlocks all 20 sets of one exam; ₹99 unlocks every exam. Rules are in `lib/state/purchases.dart` (`AccessPolicy`).
- Locked sets show a lock icon and open the offer screen (`lib/screens/unlock_screen.dart`). Settings has "Restore purchases" for a new phone.
- Purchases use the official `in_app_purchase` plugin and are acknowledged so Google does not refund them. Unlocks are saved on the device. A server check of purchase tokens can be added later against piracy.
- The web preview has no store, so the buy buttons stay disabled there.

### Products to create in Play Console
In Play Console → Monetise → **In-app products**, create these **one-time products** (IDs must match exactly) and set them Active:

| Product ID | Price |
|---|---|
| `all_access` | ₹99 |
| `exam_uksssc_graduate` | ₹49 |
| `exam_ukpsc_upper_pcs` | ₹49 |
| `exam_ukpsc_lower_pcs` | ₹49 |
| `exam_uksssc_forest_guard` | ₹49 |
| `exam_uksssc_lt_teacher` | ₹49 |
| `exam_utet` | ₹49 |
| `exam_uksssc_inter_group_c` | ₹49 |
| `exam_uk_police_constable` | ₹49 |
| `exam_uk_police_si` | ₹49 |
| `exam_agniveer_gd` | ₹49 |
| `exam_itbp_constable` | ₹49 |
| `exam_ssb_constable` | ₹49 |
| `exam_bsf_constable` | ₹49 |
| `exam_crpf_constable` | ₹49 |
| `exam_ssc_cpo` | ₹49 |
| `exam_upsc_capf_ac` | ₹49 |
| `exam_ssc_gd` | ₹49 |
| `exam_ssc_cgl` | ₹49 |
| `exam_ssc_chsl` | ₹49 |
| `exam_rrb_ntpc` | ₹49 |
| `exam_rrb_group_d` | ₹49 |

Then set up a **payments profile** (merchant account), add your Gmail as a **licence tester** (Setup → Licence testing) to buy without being charged, and upload the app to a testing track. Purchases only work in a build installed from Google Play (internal or closed testing is enough).

## Content protection
- `FLAG_SECURE` in `android/app/src/main/kotlin/.../MainActivity.kt` blocks screenshots, screen recording and screen sharing, and hides the app in the recent-apps view.
- Questions, notes and model answers cannot be selected or copied, and the app has no export, print or share feature.
- Not covered: photographing the screen with another phone, rooted phones, and unzipping the app file to read the bundled JSON (encrypting the content files would make that harder).

## Before publishing on Google Play

- [ ] Have a subject teacher review the generated questions and notes.
- [ ] Check every pattern against the latest official notification. All modules are flagged "verify".
- [ ] Set the application id, app name and launcher icon. Then create an upload keystore and a signed app bundle (`flutter build appbundle`).
- [ ] Publish a privacy policy URL. The app stores progress only on the device and collects no personal data.
- [ ] Put the "not a government app" disclaimer and the official source links in the store description too. Google Play requires this for apps that show government information.
- [ ] Complete the Data safety form, the content rating and the target audience (13+).

## Exam-style questions and past-paper spelling

- `tool/gen/enrich.py` and `tool/gen/enrich_more.py` add multi-statement, match-the-list, ordering, "which is NOT" and assertion–reason questions to every subject, built from the same fact tables (maths and reasoning ones are computed). `python3 tool/format_report.py` prints the exam-style share per subject; `test/content_integrity_test.dart` keeps a minimum for each.
- `tool/pyq/spellfix.py` runs at the end of `./dev.sh pyq`. It drops questions the parser could not separate cleanly and fixes OCR slips (dropped anusvara, look-alike letters) using the word lists already on the machine. Every change is written to `build/pyq_spellfix_log.json`.
