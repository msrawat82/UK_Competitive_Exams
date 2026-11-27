# Testing

Run everything from the project folder.

```bash
./dev.sh test           # unit, widget, layout and content tests (about 1 minute)
./dev.sh check          # checks the content files and the news builder
./dev.sh emulator       # start the Android emulator
./dev.sh integration    # system tests on the emulator (about 3 minutes)
```

## What each kind of test covers

| Kind | Where | What it checks |
|---|---|---|
| Unit | `test/unit_state_test.dart`, `unit_scoring_test.dart`, `unit_purchase_flow_test.dart` | Saved progress, streaks, badges, weak areas, scoring, pass marks, rank maths, the paywall rule, purchase flows |
| Boundary value | same files | Exactly at, just below and just above every limit: 199/200 attempts, 499/500 mistakes, set 1/2/3 and 19/20, 79.9%/80%, 3/4 answers per area, 24/25 topics read, 1-question tests, 5-minute time floor |
| Negative | same files, `flows_test.dart` | Damaged or wrongly typed saved data, no store, store errors and cancels, a stuck store, empty question bank, an out-of-range answer, leaving a test, offline use |
| Alternate data and flow | `flows_test.dart`, `writing_test.dart` | Hindi and English, retry vs next set, Stay/Leave, Cancel/Submit, time running out (also while a dialog is open), changing or clearing an answer, locked sets |
| Functional | `flows_test.dart`, `writing_test.dart`, `online_test.dart` | Each feature on the real screens: mock test, practice, daily challenge, saved items, progress, reset, writing paper, ranks, job alerts, settings |
| Integration | `online_test.dart`, `flows_test.dart` | Screens with state, saved data, the online service (a fake) and purchases working together |
| System | `integration_test/app_test.dart` | The real app on an Android device: start-up, a whole mock test, saved data surviving a restart, settings, every exam page, the real Firebase connection and notifications (read-only, nothing is written to the live leaderboard) |
| Usability | `layout_sweep_test.dart`, `flows_test.dart`, `writing_test.dart` | Every screen at 320, 360, 412 and 800 px wide, in both languages, large system text (200%), dark theme, touch-target size |
| Resume | `test/resume_test.dart`, `integration_test/app_test.dart` | Partly answered tests: saved after every change and when the app goes to the background, Save/Discard/Stay on leaving, resume with answers, marks, position and time, one highlighted card per paper, switching sets, locked sets, changed sets, home Resume cards, writing papers |
| News capsule | `tool/news/test_capsule.py` and `tool/news/test_digest.py` (Python), `test/news_test.dart` | The nightly builder (rolling sections, who's-who evidence and two-night confirmation, topics, noise, duplicates, language split, list sizes, old news, failing feeds, too few headlines) and the app side (damaged files, https-only links, saved copy, timeouts, offline, old capsule, layout) |
| Content | `content_integrity_test.dart`, `content_test.dart`, `tool/validate_content.py` | Every question, note and link: unique ids, 4 distinct options, valid answer, both languages, no duplicates, balanced answer positions, no ambiguous options, 20 sets per paper that never share a question |

## Before a release

1. `./dev.sh test` and `./dev.sh check` pass.
2. `./dev.sh integration` passes on the emulator.
3. Try the release build on a real phone: `flutter build apk --release`, then check start-up time, a full mock test, notifications and (with a Play Store test account) a test purchase. The emulator cannot judge speed.

## Known limits

- Rank submission to the live leaderboard is tested against a fake, and against the real Firebase rules by hand. It is not part of the automated device test because it would add test scores to the live board.
- A real push notification (sent from the Firebase console) has to be checked by hand.
- Google Play purchases need a Play Console test account.
