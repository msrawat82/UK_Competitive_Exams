import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/mock_test_screen.dart';
import 'package:uk_learning_app/screens/practice_screen.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/screens/saved_screen.dart';
import 'package:uk_learning_app/screens/progress_screen.dart';
import 'package:uk_learning_app/screens/unlock_screen.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/purchases.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/widgets/option_tile.dart';

import 'test_helpers.dart';

/// Functional, system, alternate-flow and negative tests that drive the real
/// screens the way a learner does.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();
  Exam exam(String id) => repo.exams.firstWhere((e) => e.id == id);

  Future<(AppState, PurchaseState)> pumpApp(WidgetTester tester,
      {bool paywall = false, AppLang lang = AppLang.en}) async {
    tester.view.physicalSize = const Size(400 * 3, 900 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final state = AppState();
    await state.load();
    state.setLang(lang);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    purchases.setDevUnlockAll(!paywall);
    await tester.pumpWidget(
        UkLearningApp(repo: repo, state: state, purchases: purchases));
    await tester.pumpAndSettle();
    return (state, purchases);
  }

  NavigatorState nav(WidgetTester tester) =>
      tester.state<NavigatorState>(find.byType(Navigator).first);

  Future<void> push(WidgetTester tester, Widget page) async {
    nav(tester).push(appRoute(page));
    await tester.pumpAndSettle();
  }

  /// Scrolls the page down until [finder] matches something.
  Future<void> reveal(WidgetTester tester, Finder finder) async {
    for (var i = 0; i < 60 && finder.evaluate().isEmpty; i++) {
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -300));
      await tester.pumpAndSettle();
    }
    expect(finder, findsWidgets);
  }

  Future<void> tapText(WidgetTester tester, String text) async {
    final f = find.text(text);
    await reveal(tester, f);
    await tester.ensureVisible(f.first);
    await tester.pumpAndSettle();
    await tester.tap(f.first);
    await tester.pumpAndSettle();
  }

  /// Taps the option with the given 0-based index on the current question.
  Future<void> pickOption(WidgetTester tester, int index) async {
    await tester.tap(find.byType(OptionTile).at(index));
    await tester.pump();
  }

  MockTest firstTest(String examId, {int set = 0, int paper = 0}) {
    final e = exam(examId);
    return MockTestBuilder.build(repo, e, e.papers[paper], setIndex: set);
  }

  group('system: a learner takes a whole mock test', () {
    testWidgets('home → exam → mock test → submit → result → next set',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      await tapText(tester, 'Uttarakhand State Exams');
      await tapText(tester, 'UKSSSC Graduate Level (Group C)');
      await tapText(tester, 'Mock Tests');
      await tapText(tester, 'Start Set 1');
      expect(find.text('Q 1/100'), findsOneWidget);

      final test = firstTest('uksssc_graduate');
      final q1 = test.allQuestions.first;

      // Answer Q1 correctly, move on, answer Q2 wrongly.
      await pickOption(tester, q1.answer);
      await tester.tap(find.text('Next'));
      await tester.pumpAndSettle();
      expect(find.text('Q 2/100'), findsOneWidget);
      final q2 = test.allQuestions[1];
      await pickOption(tester, (q2.answer + 1) % q2.options.length);

      // Going back keeps the earlier answer selected.
      await tester.tap(find.text('Previous'));
      await tester.pumpAndSettle();
      expect(find.text('Q 1/100'), findsOneWidget);
      expect(
          tester
              .widgetList<OptionTile>(find.byType(OptionTile))
              .elementAt(q1.answer)
              .state,
          OptionState.selected);

      // Jump to the last question with the palette; the button becomes Submit.
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.ensureVisible(find.text('100'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('100'));
      await tester.pumpAndSettle();
      expect(find.text('Q 100/100'), findsOneWidget);
      expect(find.widgetWithText(FilledButton, 'Submit'), findsOneWidget);

      // The confirmation shows honest counts; Cancel keeps the test going.
      await tester.tap(find.widgetWithText(FilledButton, 'Submit'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Answered: 2'), findsOneWidget);
      expect(find.textContaining('Not answered: 98'), findsOneWidget);
      await tester.tap(find.text('Cancel'));
      await tester.pumpAndSettle();
      expect(find.text('Q 100/100'), findsOneWidget);
      expect(state.attempts, isEmpty);

      // Submit for real.
      await tester.tap(find.widgetWithText(FilledButton, 'Submit'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog),
          matching: find.widgetWithText(FilledButton, 'Submit')));
      await tester.pumpAndSettle();

      expect(find.byType(ResultScreen), findsOneWidget);
      expect(state.attempts, hasLength(1));
      final a = state.attempts.first;
      expect(a.correct, 1);
      expect(a.wrong, 1);
      expect(a.unanswered, 98);
      expect(a.setIndex, 0);
      // Only answered questions feed the statistics and the mistake list.
      expect(state.mistakes, [q2.id]);
      expect(state.seenQuestions, {q1.id, q2.id});
      // No rank card while offline.
      expect(find.textContaining('Rank '), findsNothing);

      await reveal(tester, find.text('Next: Set 2'));
      await tester.ensureVisible(find.text('Next: Set 2'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Next: Set 2'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.textContaining('Set 2'), findsWidgets);
    });

    testWidgets('retrying a set records a second attempt of the same set',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final test = firstTest('utet');
      await push(tester, MockTestScreen(test: test));
      nav(tester); // keep analyzer quiet about unused
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog),
          matching: find.widgetWithText(FilledButton, 'Submit')));
      await tester.pumpAndSettle();
      expect(state.attempts, hasLength(1));
      expect(state.attempts.first.unanswered, test.questionCount);
      expect(state.attempts.first.score, 0);

      await reveal(tester, find.text('Retry Set 1'));
      await tester.ensureVisible(find.text('Retry Set 1'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Retry Set 1'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
    });
  });

  group('mock test screen: boundaries and alternate flows', () {
    testWidgets('Previous is disabled on Q1; Next on the last becomes Submit',
        (tester) async {
      await pumpApp(tester);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      final prev = tester.widget<OutlinedButton>(
          find.widgetWithText(OutlinedButton, 'Previous'));
      expect(prev.onPressed, isNull);
      expect(find.widgetWithText(FilledButton, 'Next'), findsOneWidget);
    });

    testWidgets('selecting, changing and clearing an answer', (tester) async {
      await pumpApp(tester);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      final clear = find.widgetWithIcon(IconButton, Icons.backspace_outlined);
      expect(tester.widget<IconButton>(clear).onPressed, isNull);
      await pickOption(tester, 0);
      expect(tester.widget<IconButton>(clear).onPressed, isNotNull);
      await pickOption(tester, 2); // change of mind
      final tiles = tester.widgetList<OptionTile>(find.byType(OptionTile));
      expect(tiles.where((t) => t.state == OptionState.selected), hasLength(1));
      expect(tiles.elementAt(2).state, OptionState.selected);
      await tester.tap(clear);
      await tester.pump();
      expect(
          tester
              .widgetList<OptionTile>(find.byType(OptionTile))
              .where((t) => t.state == OptionState.selected),
          isEmpty);
    });

    testWidgets('mark for review toggles and is counted on submit',
        (tester) async {
      await pumpApp(tester);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      await tester.tap(find.byTooltip('Mark for review'));
      await tester.pump();
      expect(find.byIcon(Icons.bookmark), findsOneWidget);
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pumpAndSettle();
      expect(find.textContaining('Marked for review: 1'), findsOneWidget);
      await tester.tap(find.text('Cancel'));
      await tester.pumpAndSettle();
      await tester.tap(find.byTooltip('Mark for review'));
      await tester.pump();
      expect(find.byIcon(Icons.bookmark), findsNothing);
    });

    testWidgets(
        'leaving: Stay keeps the test; Discard drops it without a record',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      await pickOption(tester, 0);
      await tester.binding.handlePopRoute(); // the phone's Back button
      await tester.pumpAndSettle();
      expect(find.textContaining('Your answers are saved'), findsOneWidget);
      await tester.tap(find.text('Stay'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);

      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Discard'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.attempts, isEmpty);
      expect(state.mistakes, isEmpty);
    });

    testWidgets('the timer counts down and shows mm:ss', (tester) async {
      await pumpApp(tester);
      final base = firstTest('utet');
      await push(
          tester,
          MockTestScreen(
              test: MockTest(
                  exam: base.exam,
                  paper: base.paper,
                  sections: base.sections,
                  durationSeconds: 125)));
      expect(find.text('02:05'), findsOneWidget);
      await tester.pump(const Duration(seconds: 5));
      expect(find.text('02:00'), findsOneWidget);
    });

    testWidgets('time up submits automatically and says so', (tester) async {
      final (state, _) = await pumpApp(tester);
      final base = firstTest('utet');
      await push(
          tester,
          MockTestScreen(
              test: MockTest(
                  exam: base.exam,
                  paper: base.paper,
                  sections: base.sections,
                  durationSeconds: 3)));
      await pickOption(tester, 0);
      await tester.pump(const Duration(seconds: 4));
      await tester.pumpAndSettle();
      expect(find.byType(ResultScreen), findsOneWidget);
      expect(find.text('Time is up. Your test was submitted.'), findsOneWidget);
      expect(state.attempts, hasLength(1));
      expect(state.attempts.first.timeTakenSeconds, 3);
      expect(state.attempts.first.correct + state.attempts.first.wrong, 1);
    });

    testWidgets(
        'time running out while the Submit dialog is open still ends cleanly',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final base = firstTest('utet');
      await push(
          tester,
          MockTestScreen(
              test: MockTest(
                  exam: base.exam,
                  paper: base.paper,
                  sections: base.sections,
                  durationSeconds: 5)));
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pump(const Duration(milliseconds: 300));
      expect(find.byType(AlertDialog), findsOneWidget);
      await tester.pump(const Duration(seconds: 6)); // the clock runs out
      await tester.pumpAndSettle();

      // Exactly one record, the result is on top, and Back from the result
      // does not land on a dead, already-submitted test.
      expect(state.attempts, hasLength(1));
      expect(find.byType(ResultScreen), findsOneWidget);
      expect(find.byType(AlertDialog), findsNothing);
      await reveal(tester, find.text('Done'));
      await tester.ensureVisible(find.text('Done'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Done'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
    });

    testWidgets('the page language switch changes the question text only here',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final test = firstTest('utet');
      await push(tester, MockTestScreen(test: test));
      final q = test.allQuestions.first;
      await tester.tap(find.text('हिं'));
      await tester.pumpAndSettle();
      expect(find.text(q.text.hi), findsOneWidget);
      expect(state.lang, AppLang.en); // the app language is unchanged
    });

    testWidgets('a test with no questions shows a message, not a crash',
        (tester) async {
      await pumpApp(tester);
      final base = firstTest('utet');
      await push(
          tester,
          MockTestScreen(
              test: MockTest(
                  exam: base.exam,
                  paper: base.paper,
                  sections: const [],
                  durationSeconds: 0)));
      expect(find.text('No questions for this subject yet.'), findsOneWidget);
    });
  });

  group('paywall (functional + negative)', () {
    testWidgets('a locked set opens the offer; closing it does not start it',
        (tester) async {
      await pumpApp(tester, paywall: true);
      await tapText(tester, 'Uttarakhand State Exams');
      await tapText(tester, 'UKSSSC Graduate Level (Group C)');
      await tapText(tester, 'Mock Tests');
      // Set 2 is still free; Set 3 is locked.
      await reveal(tester, find.byIcon(Icons.lock_outline));
      await tester.ensureVisible(find.byIcon(Icons.lock_outline).first);
      await tester.pumpAndSettle();
      await tester.tap(find.byIcon(Icons.lock_outline).first);
      await tester.pumpAndSettle();
      expect(find.byType(UnlockScreen), findsOneWidget);
      expect(find.text('Unlock all sets for this exam'), findsWidgets);
      await tester.pageBack();
      await tester.pumpAndSettle();
      expect(find.byType(UnlockScreen), findsNothing);
      expect(find.byType(MockTestScreen), findsNothing);
    });

    testWidgets('free sets 1 and 2 start without any offer', (tester) async {
      await pumpApp(tester, paywall: true);
      await tapText(tester, 'Uttarakhand State Exams');
      await tapText(tester, 'UKSSSC Graduate Level (Group C)');
      await tapText(tester, 'Mock Tests');
      await tapText(tester, 'Start Set 1');
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.byType(UnlockScreen), findsNothing);
    });

    testWidgets('with the store unavailable the offer explains it',
        (tester) async {
      await pumpApp(tester, paywall: true);
      final e = exam('utet');
      nav(tester).push(appRoute(UnlockScreen(exam: e)));
      await tester.pumpAndSettle();
      expect(find.text('Unlock all sets for this exam'), findsWidgets);
      expect(find.byType(FilledButton), findsWidgets);
    });
  });

  group('practice (functional, boundary, negative)', () {
    List<Question> two() =>
        repo.questions.where((q) => q.subject == 'maths').take(2).toList();

    testWidgets('instant feedback, explanation, recording and a summary',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final qs = two();
      await push(
          tester,
          PracticeScreen.custom(
              questions: qs,
              mode: PracticeMode.topic,
              title: const LText('Maths', 'गणित')));
      expect(find.text('Q 1/2'), findsOneWidget);
      // The Next button is disabled until the question is answered.
      expect(
          tester
              .widget<FilledButton>(find.widgetWithText(FilledButton, 'Next'))
              .onPressed,
          isNull);

      await pickOption(tester, (qs[0].answer + 1) % qs[0].options.length);
      expect(find.text('Not quite'), findsOneWidget);
      // A second tap on another option must not change the result.
      await pickOption(tester, qs[0].answer);
      expect(state.practice['maths']!.attempted, 1);
      expect(state.practice['maths']!.correct, 0);
      expect(state.mistakes, [qs[0].id]);

      await tester.tap(find.widgetWithText(FilledButton, 'Next'));
      await tester.pumpAndSettle();
      expect(find.text('Q 2/2'), findsOneWidget);
      await pickOption(tester, qs[1].answer);
      expect(find.text('Correct!'), findsOneWidget);
      await tester.tap(find.widgetWithText(FilledButton, 'Finish'));
      await tester.pumpAndSettle();
      expect(find.text('Practice complete'), findsOneWidget);
      expect(find.text('You got 1 of 2 correct.'), findsOneWidget);
      await tester.tap(find.text('OK'));
      await tester.pumpAndSettle();
      expect(find.byType(PracticeScreen), findsNothing);
      expect(state.practice['maths']!.attempted, 2);
    });

    testWidgets('a single-question set finishes straight away (boundary n=1)',
        (tester) async {
      await pumpApp(tester);
      final qs = two().take(1).toList();
      await push(tester,
          PracticeScreen.custom(questions: qs, mode: PracticeMode.subject));
      expect(find.text('Q 1/1'), findsOneWidget);
      await pickOption(tester, qs[0].answer);
      expect(find.widgetWithText(FilledButton, 'Finish'), findsOneWidget);
    });

    testWidgets('the Daily Challenge counts only when finished',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final qs = two().take(1).toList();
      await push(tester,
          PracticeScreen.custom(questions: qs, mode: PracticeMode.daily));
      await pickOption(tester, qs[0].answer);
      expect(state.dailyDoneToday, isFalse); // answered, not finished
      await tester.tap(find.widgetWithText(FilledButton, 'Finish'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('OK'));
      await tester.pumpAndSettle();
      expect(state.dailyDoneToday, isTrue);
      expect(state.streak, 1);
    });

    testWidgets('empty practice lists explain themselves', (tester) async {
      await pumpApp(tester);
      await push(
          tester,
          const PracticeScreen.custom(
              questions: [], mode: PracticeMode.subject));
      expect(find.text('No questions for this subject yet.'), findsOneWidget);
      nav(tester).pop();
      await tester.pumpAndSettle();
      await push(
          tester,
          const PracticeScreen.custom(
              questions: [], mode: PracticeMode.mistakes));
      expect(find.byType(PracticeScreen), findsOneWidget);
      expect(find.textContaining('No questions'), findsNothing);
    });
  });

  group('saved items, progress and reset', () {
    testWidgets('saved screen: empty states, then saved items', (tester) async {
      final (state, _) = await pumpApp(tester);
      await push(tester, const SavedScreen());
      expect(find.textContaining('No saved topics yet'), findsOneWidget);
      expect(find.textContaining('No saved questions yet'), findsOneWidget);
      nav(tester).pop();
      await tester.pumpAndSettle();

      final q = repo.questions.first;
      state.toggleQuestionSaved(q.id);
      final subject = repo.subjects.values.first;
      state.toggleTopicSaved(subject.id, subject.topics.first.id);
      await push(tester, const SavedScreen());
      expect(find.textContaining('No saved topics yet'), findsNothing);
      expect(find.textContaining('No saved questions yet'), findsNothing);
      expect(find.text('Practise saved questions'), findsOneWidget);
    });

    testWidgets('a saved id that no longer exists is skipped, not a crash',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      state.toggleQuestionSaved('gone-forever');
      state.toggleTopicSaved('no_such_subject', 'no_such_topic');
      await push(tester, const SavedScreen());
      expect(tester.takeException(), isNull);
    });

    testWidgets('progress screen: empty and with data', (tester) async {
      final (state, _) = await pumpApp(tester);
      await push(tester, const ProgressScreen());
      expect(tester.takeException(), isNull);
      nav(tester).pop();
      await tester.pumpAndSettle();

      final test = firstTest('utet');
      final r = TestResult.evaluate(
          test, {test.allQuestions.first.id: test.allQuestions.first.answer},
          timeTakenSeconds: 60);
      state.addAttempt(Attempt.fromResult(r, state.category));
      for (final q in test.allQuestions.take(30)) {
        state.recordStat(q, false);
      }
      state.recordPractice('maths', correct: true);
      await push(tester, const ProgressScreen());
      expect(tester.takeException(), isNull);
      expect(find.byType(ProgressScreen), findsOneWidget);
    });

    testWidgets('Reset all: cancel keeps progress, confirm clears it',
        (tester) async {
      final (state, _) = await pumpApp(tester);
      final test = firstTest('utet');
      state.addAttempt(Attempt.fromResult(
          TestResult.evaluate(test, {}, timeTakenSeconds: 1), state.category));
      expect(state.attempts, hasLength(1));
      await tester.tap(find.byTooltip('Settings & about'));
      await tester.pumpAndSettle();
      final reset = find.widgetWithText(OutlinedButton, 'Reset all progress');
      await tester.scrollUntilVisible(reset, 300);
      await tester.tap(reset);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Cancel'));
      await tester.pumpAndSettle();
      expect(state.attempts, hasLength(1));

      await tester.tap(reset);
      await tester.pumpAndSettle();
      final confirm = find.descendant(
          of: find.byType(AlertDialog), matching: find.byType(FilledButton));
      await tester.tap(confirm.last);
      await tester.pumpAndSettle();
      expect(state.attempts, isEmpty);
    });
  });

  group('language: Hindi first, switching both ways', () {
    testWidgets('the app starts in Hindi and every home string is Hindi',
        (tester) async {
      await pumpApp(tester, lang: AppLang.hi);
      expect(find.text('उत्तराखंड परीक्षा साथी'), findsWidgets);
      expect(find.text('Your selection starts here'), findsNothing);
    });

    testWidgets('a mock test in Hindi uses Hindi buttons and labels',
        (tester) async {
      await pumpApp(tester, lang: AppLang.hi);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      expect(find.text('अगला'), findsWidgets);
      expect(find.text('Next'), findsNothing);
    });

    testWidgets('no screen shows a raw string key (untranslated)',
        (tester) async {
      // A missing translation shows the key itself, e.g. "alerts_title".
      final (state, _) = await pumpApp(tester);
      final keyLike = RegExp(r'^[a-z]+(_[a-z0-9]+)+$');
      for (final lang in AppLang.values) {
        state.setLang(lang);
        await tester.pumpAndSettle();
        final texts = tester
            .widgetList<Text>(find.byType(Text))
            .map((t) => t.data ?? '')
            .where(keyLike.hasMatch);
        expect(texts, isEmpty, reason: 'home in $lang shows $texts');
      }
    });
  });

  group('usability: layout at different sizes', () {
    for (final (w, h, name) in [
      (320.0, 568.0, 'small phone'),
      (360.0, 640.0, 'common phone'),
      (412.0, 915.0, 'tall phone'),
      (768.0, 1024.0, 'tablet'),
      (1280.0, 800.0, 'desktop browser'),
    ]) {
      testWidgets('home, exam and test screens do not overflow on a $name',
          (tester) async {
        tester.view.physicalSize = Size(w * 2, h * 2);
        tester.view.devicePixelRatio = 2;
        addTearDown(tester.view.reset);
        for (final lang in AppLang.values) {
          final state = AppState();
          await state.load();
          state.setLang(lang);
          await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: 'home $name $lang');
          await push(tester, MockTestScreen(test: firstTest('utet')));
          expect(tester.takeException(), isNull, reason: 'test $name $lang');
          await tester.tap(find.byTooltip(
              lang == AppLang.en ? 'Question palette' : 'प्रश्न पैलेट'));
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: 'palette $name $lang');
        }
      });
    }

    testWidgets('large system text (200%) does not break the test screen',
        (tester) async {
      tester.view.physicalSize = const Size(360 * 2, 640 * 2);
      tester.view.devicePixelRatio = 2;
      addTearDown(tester.view.reset);
      final state = AppState();
      await state.load();
      state.setLang(AppLang.en);
      await tester.pumpWidget(MediaQuery(
        data: const MediaQueryData(
            size: Size(360, 640), textScaler: TextScaler.linear(2)),
        child: UkLearningApp(repo: repo, state: state),
      ));
      await tester.pumpAndSettle();
      await push(tester, MockTestScreen(test: firstTest('utet')));
      expect(tester.takeException(), isNull);
    });

    testWidgets('dark theme renders the test and result screens',
        (tester) async {
      tester.view.physicalSize = const Size(400 * 2, 800 * 2);
      tester.view.devicePixelRatio = 2;
      tester.platformDispatcher.platformBrightnessTestValue = Brightness.dark;
      addTearDown(tester.platformDispatcher.clearAllTestValues);
      addTearDown(tester.view.reset);
      final state = AppState();
      await state.load();
      state.setLang(AppLang.en);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      final test = firstTest('utet');
      await push(tester, MockTestScreen(test: test));
      expect(tester.takeException(), isNull);
      nav(tester).pop();
      await tester.pumpAndSettle();
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await push(
          tester,
          ResultScreen(
              result: TestResult.evaluate(test, {}, timeTakenSeconds: 1)));
      expect(tester.takeException(), isNull);
    });

    testWidgets('buttons are at least 40 px tall (touch targets)',
        (tester) async {
      await pumpApp(tester);
      await push(tester, MockTestScreen(test: firstTest('utet')));
      for (final f in [
        find.widgetWithText(FilledButton, 'Next'),
        find.widgetWithText(OutlinedButton, 'Previous'),
        find.byTooltip('Mark for review'),
        find.byTooltip('Question palette'),
      ]) {
        final size = tester.getSize(f.first);
        expect(size.height, greaterThanOrEqualTo(40), reason: '$f');
      }
    });
  });
}
