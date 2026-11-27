import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/data/test_session.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/mock_test_screen.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/screens/unlock_screen.dart';
import 'package:uk_learning_app/screens/writing_screen.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/state/purchases.dart';
import 'package:uk_learning_app/widgets/option_tile.dart';

import 'test_helpers.dart';

/// "Resume where I left off": partly answered tests are saved and can be
/// continued from the exam page and from the home screen.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();
  Exam exam(String id) => repo.exams.firstWhere((e) => e.id == id);

  MockTest build(String examId, {int set = 0, int paper = 0}) {
    final e = exam(examId);
    return MockTestBuilder.build(repo, e, e.papers[paper], setIndex: set);
  }

  /// A saved test with the first [answered] questions answered.
  TestSession saved(MockTest t,
      {int answered = 3,
      int remaining = 3000,
      int index = 0,
      List<String> marked = const [],
      DateTime? at}) {
    final qs = t.allQuestions;
    return TestSession(
      examId: t.exam.id,
      paperId: t.paper.id,
      setIndex: t.setIndex,
      signature: signatureOf(qs.map((q) => q.id)),
      total: qs.length,
      remainingSeconds: remaining,
      savedAt: at ?? DateTime(2026, 11, 12, 10),
      index: index,
      answers: {for (var i = 0; i < answered; i++) qs[i].id: qs[i].answer},
      marked: marked,
    );
  }

  group('the saved tests (storage)', () {
    test('a session survives a restart, with answers, marks and time left',
        () async {
      final s = AppState();
      await s.load();
      final t = build('utet');
      s.saveSession(saved(t,
          answered: 5,
          remaining: 1234,
          index: 4,
          marked: [t.allQuestions[2].id]));
      final again = AppState();
      await again.load();
      final r = again.sessionFor('utet', t.paper.id)!;
      expect(r.answers.length, 5);
      expect(r.remainingSeconds, 1234);
      expect(r.index, 4);
      expect(r.marked, [t.allQuestions[2].id]);
      expect(r.setIndex, 0);
    });

    test('a test with no answers and no marks is not worth saving', () async {
      final s = AppState();
      await s.load();
      final t = build('utet');
      s.saveSession(saved(t, answered: 0));
      expect(s.sessions, isEmpty);
      s.saveSession(saved(t, answered: 2));
      expect(s.sessions, hasLength(1));
      s.saveSession(saved(t, answered: 0)); // the learner cleared everything
      expect(s.sessions, isEmpty);
    });

    test('a mark alone counts as progress', () async {
      final s = AppState();
      await s.load();
      final t = build('utet');
      s.saveSession(saved(t, answered: 0, marked: [t.allQuestions.first.id]));
      expect(s.sessions, hasLength(1));
    });

    test('one session per paper: saving another set replaces it', () async {
      final s = AppState();
      await s.load();
      s.saveSession(saved(build('utet', set: 2)));
      s.saveSession(saved(build('utet', set: 4)));
      expect(s.sessions, hasLength(1));
      expect(s.sessions.single.setIndex, 4);
    });

    test('different papers and exams each keep their own, newest first',
        () async {
      final s = AppState();
      await s.load();
      s.saveSession(saved(build('utet'), at: DateTime(2026, 11, 1)));
      s.saveSession(saved(build('utet', paper: 1), at: DateTime(2026, 11, 3)));
      s.saveSession(saved(build('ssc_gd'), at: DateTime(2026, 11, 2)));
      expect(s.sessions.map((x) => x.examId), ['utet', 'ssc_gd', 'utet']);
      expect(s.sessions.first.paperId, exam('utet').papers[1].id);
    });

    test('clearing removes only that paper; reset exam removes that exam',
        () async {
      final s = AppState();
      await s.load();
      s.saveSession(saved(build('utet')));
      s.saveSession(saved(build('utet', paper: 1)));
      s.saveSession(saved(build('ssc_gd')));
      s.clearSession('utet', exam('utet').papers[0].id);
      expect(s.sessions, hasLength(2));
      s.resetExam('utet');
      expect(s.sessions.map((x) => x.examId), ['ssc_gd']);
      s.resetAll();
      expect(s.sessions, isEmpty);
      final again = AppState();
      await again.load();
      expect(again.sessions, isEmpty);
    });

    test('listeners are told when a session is saved or cleared', () async {
      final s = AppState();
      await s.load();
      var calls = 0;
      s.addListener(() => calls++);
      final t = build('utet');
      s.saveSession(saved(t));
      s.clearSession('utet', t.paper.id);
      s.clearSession('utet', t.paper.id); // nothing to clear: no call
      expect(calls, 2);
    });

    test('the list is capped at 30 sessions, dropping the oldest', () async {
      final s = AppState();
      await s.load();
      final base = saved(build('utet'));
      for (var n = 0; n < 35; n++) {
        s.saveSession(TestSession(
          examId: 'exam$n',
          paperId: 'p',
          setIndex: 0,
          signature: base.signature,
          total: base.total,
          remainingSeconds: 100,
          savedAt: DateTime(2026, 1, 1).add(Duration(hours: n)),
          answers: base.answers,
        ));
      }
      expect(s.sessions.length, 30);
      expect(s.sessions.last.savedAt,
          DateTime(2026, 1, 1).add(const Duration(hours: 5)));
      expect(s.sessions.first.savedAt,
          DateTime(2026, 1, 1).add(const Duration(hours: 34)));
    });

    test('one damaged saved session does not lose the others', () async {
      final good = saved(build('utet')).toJson();
      SharedPreferences.setMockInitialValues(
          {'sessions': '[${_json(good)}, {"exam": "x"}, 5, null]'});
      final s = AppState();
      await s.load();
      expect(s.sessions, hasLength(1));
    });

    test('unreadable or wrongly typed saved sessions are ignored', () async {
      for (final value in ['{broken', '"text"', '{}']) {
        SharedPreferences.setMockInitialValues({'sessions': value});
        final s = AppState();
        await s.load();
        expect(s.sessions, isEmpty, reason: value);
      }
      SharedPreferences.setMockInitialValues({'sessions': 7});
      final s = AppState();
      await s.load();
      expect(s.sessions, isEmpty);
    });

    test('time left and position are kept inside sensible limits', () {
      final j = saved(build('utet')).toJson()
        ..['left'] = -50
        ..['i'] = 9999;
      final s = TestSession.fromJson(j);
      expect(s.remainingSeconds, 1);
      expect(s.index, s.total - 1);
    });

    test('a session of zero questions is refused', () {
      final j = saved(build('utet')).toJson()..['total'] = 0;
      expect(() => TestSession.fromJson(j), throwsFormatException);
    });

    test('a writing session round-trips', () {
      final w = TestSession(
        examId: 'upsc_capf_ac',
        paperId: 'paper2',
        setIndex: 3,
        signature: 'abc',
        total: 7,
        remainingSeconds: 900,
        savedAt: DateTime(2026, 11, 12),
        index: 2,
        texts: ['one two', '', 'three'],
        choices: [0, 1, 0],
        writing: true,
      );
      final r = TestSession.fromJson(w.toJson());
      expect(r.writing, isTrue);
      expect(r.texts, ['one two', '', 'three']);
      expect(r.choices, [0, 1, 0]);
      expect(r.answered, 2); // two tasks have text
      expect(r.hasProgress, isTrue);
    });

    test(
        'the set fingerprint is stable, order-sensitive and changes with the questions',
        () {
      expect(signatureOf(['a', 'b', 'c']), signatureOf(['a', 'b', 'c']));
      expect(signatureOf(['a', 'b', 'c']), isNot(signatureOf(['c', 'b', 'a'])));
      expect(signatureOf(['a', 'b']), isNot(signatureOf(['a', 'b', 'c'])));
      expect(signatureOf(['ab', 'c']), isNot(signatureOf(['a', 'bc'])));
      expect(signatureOf([]), isNotEmpty);
    });
  });

  Future<(AppState, PurchaseState)> open(WidgetTester tester,
      {AppLang lang = AppLang.en,
      bool paywall = false,
      void Function(AppState)? seed,
      double width = 400}) async {
    tester.view.physicalSize = Size(width * 3, 900 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final state = AppState();
    await state.load();
    state.setLang(lang);
    seed?.call(state);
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

  Future<void> tapOption(WidgetTester tester, int i) async {
    await tester.tap(find.byType(OptionTile).at(i));
    await tester.pump();
  }

  Future<void> reveal(WidgetTester tester, Finder f) async {
    for (var i = 0; i < 60 && f.evaluate().isEmpty; i++) {
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -300));
      await tester.pumpAndSettle();
    }
    expect(f, findsWidgets);
    await tester.ensureVisible(f.first);
    await tester.pumpAndSettle();
  }

  group('a test in progress (saving)', () {
    testWidgets('every answer is saved at once, even if the app is killed',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      expect(state.sessionFor('utet', t.paper.id),
          isNull); // opening alone saves nothing
      await tapOption(tester, 1);
      final s = state.sessionFor('utet', t.paper.id)!;
      expect(s.answers, {t.allQuestions.first.id: 1});
      expect(s.total, t.questionCount);

      // "Killed": a fresh start reads what is on the device.
      final restarted = AppState();
      await restarted.load();
      expect(restarted.sessionFor('utet', t.paper.id)!.answers.length, 1);
    });

    testWidgets('changing, clearing and marking are saved too', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tapOption(tester, 2);
      expect(state.sessionFor('utet', t.paper.id)!.answers.values, [2]);
      await tester.tap(find.byTooltip('Mark for review'));
      await tester.pump();
      expect(state.sessionFor('utet', t.paper.id)!.marked,
          [t.allQuestions.first.id]);
      await tester
          .tap(find.widgetWithIcon(IconButton, Icons.backspace_outlined));
      await tester.pump();
      expect(state.sessionFor('utet', t.paper.id)!.answers, isEmpty);
      expect(state.sessionFor('utet', t.paper.id)!.hasProgress,
          isTrue); // still marked
    });

    testWidgets('moving between questions saves the position', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      for (var i = 0; i < 4; i++) {
        await tester.tap(find.widgetWithText(FilledButton, 'Next'));
        await tester.pumpAndSettle();
      }
      expect(state.sessionFor('utet', t.paper.id)!.index, 4);
    });

    testWidgets('the time left is saved when the app goes to the background',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.pump(const Duration(seconds: 7));
      tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.paused);
      final left = state.sessionFor('utet', t.paper.id)!.remainingSeconds;
      expect(left, t.durationSeconds - 7);
      tester.binding.handleAppLifecycleStateChanged(AppLifecycleState.resumed);
    });

    testWidgets('the time left is also refreshed every 15 seconds',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.pump(const Duration(seconds: 16));
      expect(state.sessionFor('utet', t.paper.id)!.remainingSeconds,
          lessThanOrEqualTo(t.durationSeconds - 15));
    });

    testWidgets('Save and leave keeps the test and closes the screen',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      expect(find.textContaining('Your answers are saved'), findsOneWidget);
      await tester.tap(find.text('Save and leave'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.sessionFor('utet', t.paper.id), isNotNull);
      expect(state.attempts, isEmpty); // not submitted
    });

    testWidgets('Discard throws the progress away', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Discard'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.sessionFor('utet', t.paper.id), isNull);
    });

    testWidgets('Stay keeps going and keeps saving', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Stay'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      await tapOption(tester, 1);
      expect(state.sessionFor('utet', t.paper.id)!.answers.values, [1]);
    });

    testWidgets(
        'leaving with nothing answered offers a plain Leave and saves nothing',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      expect(find.text('Leave the test?'), findsOneWidget);
      expect(find.text('Save and leave'), findsNothing);
      await tester.tap(find.text('Leave'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.sessions, isEmpty);
    });

    testWidgets('the home button also offers to save', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      await tester.tap(find.byTooltip('Home'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Save and leave'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.sessionFor('utet', t.paper.id), isNotNull);
    });

    testWidgets('submitting removes the saved test', (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      expect(state.sessions, hasLength(1));
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog),
          matching: find.widgetWithText(FilledButton, 'Submit')));
      await tester.pumpAndSettle();
      expect(find.byType(ResultScreen), findsOneWidget);
      expect(state.sessions, isEmpty);
      expect(state.attempts, hasLength(1));
    });

    testWidgets('time running out removes the saved test', (tester) async {
      final (state, _) = await open(tester);
      final base = build('utet');
      final t = MockTest(
          exam: base.exam,
          paper: base.paper,
          sections: base.sections,
          durationSeconds: 3);
      await push(tester, MockTestScreen(test: t));
      await tapOption(tester, 0);
      expect(state.sessions, hasLength(1));
      await tester.pump(const Duration(seconds: 4));
      await tester.pumpAndSettle();
      expect(find.byType(ResultScreen), findsOneWidget);
      expect(state.sessions, isEmpty);
    });
  });

  group('continuing a saved test', () {
    testWidgets('answers, marks, position and time are all back',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      final s = saved(t,
          answered: 3,
          remaining: 3000,
          index: 2,
          marked: [t.allQuestions[2].id]);
      await push(tester, MockTestScreen(test: t, resume: s));
      expect(find.text('Q 3/${t.questionCount}'), findsOneWidget);
      expect(find.text('50:00'), findsOneWidget);
      final q = t.allQuestions[2];
      final tiles =
          tester.widgetList<OptionTile>(find.byType(OptionTile)).toList();
      expect(tiles[q.answer].state, OptionState.selected);
      expect(find.byIcon(Icons.bookmark), findsOneWidget); // marked
      expect(state.attempts, isEmpty);
    });

    testWidgets('the clock keeps counting down from the saved time',
        (tester) async {
      await open(tester);
      final t = build('utet');
      await push(
          tester, MockTestScreen(test: t, resume: saved(t, remaining: 125)));
      expect(find.text('02:05'), findsOneWidget);
      await tester.pump(const Duration(seconds: 5));
      expect(find.text('02:00'), findsOneWidget);
    });

    testWidgets('submitting after resuming counts the old and the new answers',
        (tester) async {
      final (state, _) = await open(tester);
      final t = build('utet');
      await push(
          tester, MockTestScreen(test: t, resume: saved(t, answered: 4)));
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pumpAndSettle();
      expect(find.textContaining('Answered: 4'), findsOneWidget);
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog),
          matching: find.widgetWithText(FilledButton, 'Submit')));
      await tester.pumpAndSettle();
      expect(state.attempts.single.correct, 4);
      expect(state.attempts.single.setIndex, 0);
      expect(state.sessions, isEmpty);
    });

    testWidgets(
        'answers to questions that are no longer in the set are ignored',
        (tester) async {
      await open(tester);
      final t = build('utet');
      final s = saved(t, answered: 2);
      final damaged = TestSession(
        examId: s.examId,
        paperId: s.paperId,
        setIndex: s.setIndex,
        signature: s.signature,
        total: s.total,
        remainingSeconds: 3000,
        savedAt: s.savedAt,
        answers: {...s.answers, 'gone-forever': 1},
        marked: ['also-gone'],
      );
      await push(tester, MockTestScreen(test: t, resume: damaged));
      await tester.tap(find.byTooltip('Question palette'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(Drawer), matching: find.text('Submit')));
      await tester.pumpAndSettle();
      expect(find.textContaining('Answered: 2'), findsOneWidget);
      expect(find.textContaining('Marked for review: 0'), findsOneWidget);
    });

    testWidgets('a saved position past the end is brought back inside the test',
        (tester) async {
      await open(tester);
      final t = build('utet');
      final j = saved(t).toJson()..['i'] = t.questionCount - 1;
      await push(
          tester, MockTestScreen(test: t, resume: TestSession.fromJson(j)));
      expect(
          find.text('Q ${t.questionCount}/${t.questionCount}'), findsOneWidget);
      expect(find.widgetWithText(FilledButton, 'Submit'),
          findsOneWidget); // last question
    });

    testWidgets('saved time longer than the test is cut to the test length',
        (tester) async {
      await open(tester);
      final t = build('utet');
      await push(
          tester, MockTestScreen(test: t, resume: saved(t, remaining: 999999)));
      final h = t.durationSeconds ~/ 3600;
      final m = (t.durationSeconds % 3600) ~/ 60;
      expect(
          find.text(h > 0
              ? '$h:${m.toString().padLeft(2, '0')}:00'
              : '${m.toString().padLeft(2, '0')}:00'),
          findsOneWidget);
    });
  });

  group('the exam page: one highlighted card per paper', () {
    Future<void> openMocks(WidgetTester tester, String examId) async {
      await push(tester, ExamScreen(exam: exam(examId)));
      await tester.tap(find.text('Mock Tests'));
      await tester.pumpAndSettle();
    }

    testWidgets(
        'an unfinished set is highlighted and the main button says Resume',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      final (state, _) = await open(tester,
          seed: (s) => s.saveSession(saved(t, answered: 12, remaining: 2710)));
      await openMocks(tester, 'uksssc_graduate');
      expect(find.text('Resume Set 3'), findsOneWidget);
      expect(find.text('Start Set 1'), findsNothing);
      expect(find.textContaining('12 of 100 answered · 45:10 left'),
          findsOneWidget);
      // exactly one card shows the "in progress" icon
      await reveal(tester, find.byIcon(Icons.play_circle_fill));
      expect(find.byIcon(Icons.play_circle_fill),
          findsNWidgets(2)); // button + the one card
      expect(state.sessions, hasLength(1));
    });

    testWidgets(
        'with nothing unfinished the old Start button and blue next-set card remain',
        (tester) async {
      await open(tester);
      await openMocks(tester, 'uksssc_graduate');
      expect(find.text('Start Set 1'), findsOneWidget);
      expect(find.text('Resume Set 1'), findsNothing);
    });

    testWidgets('Resume opens the test with the answers back', (tester) async {
      final t = build('uksssc_graduate', set: 2);
      await open(tester,
          seed: (s) => s.saveSession(saved(t, answered: 5, index: 3)));
      await openMocks(tester, 'uksssc_graduate');
      await tester.tap(find.text('Resume Set 3'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.text('Q 4/100'), findsOneWidget);
      expect(find.textContaining('Set 3'), findsWidgets);
    });

    testWidgets('tapping the highlighted card resumes without asking',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      await open(tester, seed: (s) => s.saveSession(saved(t)));
      await openMocks(tester, 'uksssc_graduate');
      await reveal(tester,
          find.byTooltip('In progress: 3 of 100 answered · 50:00 left'));
      await tester
          .tap(find.byTooltip('In progress: 3 of 100 answered · 50:00 left'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.byType(AlertDialog), findsNothing);
    });

    testWidgets('Discard asks first; cancel keeps it, confirm removes it',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      final (state, _) =
          await open(tester, seed: (s) => s.saveSession(saved(t)));
      await openMocks(tester, 'uksssc_graduate');
      await tester.tap(find.widgetWithText(TextButton, 'Discard'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Discard your unfinished Set 3?'),
          findsOneWidget);
      await tester.tap(find.text('Cancel'));
      await tester.pumpAndSettle();
      expect(state.sessions, hasLength(1));
      await tester.tap(find.widgetWithText(TextButton, 'Discard'));
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog), matching: find.text('Discard')));
      await tester.pumpAndSettle();
      expect(state.sessions, isEmpty);
      expect(find.text('Start Set 1'), findsOneWidget);
    });

    testWidgets('starting another set asks; Cancel changes nothing',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      final (state, _) =
          await open(tester, seed: (s) => s.saveSession(saved(t)));
      await openMocks(tester, 'uksssc_graduate');
      await reveal(tester, find.text('5'));
      await tester.tap(find.text('5').first);
      await tester.pumpAndSettle();
      expect(find.textContaining('unfinished Set 3'), findsOneWidget);
      await tester.tap(find.text('Cancel'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsNothing);
      expect(state.sessionFor('uksssc_graduate', t.paper.id)!.setIndex, 2);
    });

    testWidgets('starting another set can discard the unfinished one',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      final (state, _) =
          await open(tester, seed: (s) => s.saveSession(saved(t)));
      await openMocks(tester, 'uksssc_graduate');
      await reveal(tester, find.text('5'));
      await tester.tap(find.text('5').first);
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog), matching: find.text('Start Set 5')));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.textContaining('Set 5'), findsWidgets);
      expect(find.text('Q 1/100'), findsOneWidget); // fresh
      expect(state.sessionFor('uksssc_graduate', t.paper.id), isNull);
    });

    testWidgets('starting another set can instead resume the unfinished one',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      await open(tester, seed: (s) => s.saveSession(saved(t, index: 1)));
      await openMocks(tester, 'uksssc_graduate');
      await reveal(tester, find.text('5'));
      await tester.tap(find.text('5').first);
      await tester.pumpAndSettle();
      await tester.tap(find.descendant(
          of: find.byType(AlertDialog), matching: find.text('Resume Set 3')));
      await tester.pumpAndSettle();
      expect(find.text('Q 2/100'), findsOneWidget);
    });

    testWidgets('each paper has its own highlighted card', (tester) async {
      final e = exam('ukpsc_upper_pcs');
      expect(e.papers.length, greaterThanOrEqualTo(2));
      final t1 = MockTestBuilder.build(repo, e, e.papers[0], setIndex: 1);
      final t2 = MockTestBuilder.build(repo, e, e.papers[1], setIndex: 3);
      await open(tester, seed: (s) {
        s.saveSession(saved(t1));
        s.saveSession(saved(t2));
      });
      await openMocks(tester, 'ukpsc_upper_pcs');
      expect(find.text('Resume Set 2'), findsOneWidget);
      expect(find.text('Resume Set 4'), findsOneWidget);
    });

    testWidgets(
        'a locked unfinished set goes through the offer before resuming',
        (tester) async {
      final t = build('uksssc_graduate', set: 6);
      await open(tester, paywall: true, seed: (s) => s.saveSession(saved(t)));
      await openMocks(tester, 'uksssc_graduate');
      await tester.tap(find.text('Resume Set 7'));
      await tester.pumpAndSettle();
      expect(find.byType(UnlockScreen), findsOneWidget);
      expect(find.byType(MockTestScreen), findsNothing);
    });

    testWidgets(
        'a saved test that no longer matches the set starts fresh with a note',
        (tester) async {
      final t = build('uksssc_graduate', set: 2);
      final s = saved(t);
      final stale = TestSession(
        examId: s.examId,
        paperId: s.paperId,
        setIndex: s.setIndex,
        signature: 'old-version',
        total: s.total,
        remainingSeconds: 3000,
        savedAt: s.savedAt,
        answers: s.answers,
      );
      final (state, _) = await open(tester, seed: (x) => x.saveSession(stale));
      await openMocks(tester, 'uksssc_graduate');
      await tester.tap(find.text('Resume Set 3'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.text('Q 1/100'), findsOneWidget);
      expect(find.textContaining('changed in a new version'), findsOneWidget);
      expect(state.sessionFor('uksssc_graduate', t.paper.id), isNull);
    });

    testWidgets('Hindi: the card, button and dialog texts', (tester) async {
      final t = build('uksssc_graduate', set: 2);
      await open(tester,
          lang: AppLang.hi,
          seed: (s) => s.saveSession(saved(t, answered: 12, remaining: 2710)));
      await push(tester, ExamScreen(exam: exam('uksssc_graduate')));
      await tester.tap(find.text('मॉक टेस्ट'));
      await tester.pumpAndSettle();
      expect(find.text('सेट 3 जारी रखें'), findsOneWidget);
      expect(find.textContaining('100 में से 12 उत्तर दिए · 45:10 शेष'),
          findsOneWidget);
    });
  });

  group('the home screen', () {
    testWidgets('no shortcut at all for a new learner', (tester) async {
      await open(tester);
      expect(find.textContaining('Resume:'), findsNothing);
      expect(find.textContaining('Continue:'), findsNothing);
    });

    testWidgets('with only finished tests the old "Continue" shortcut stays',
        (tester) async {
      await open(tester, seed: (s) {
        final t = build('ssc_cgl');
        s.addAttempt(Attempt.fromResult(
            TestResult.evaluate(t, {}, timeTakenSeconds: 1), s.category));
      });
      await reveal(tester, find.textContaining('Continue:'));
      expect(find.textContaining('Continue:'), findsOneWidget);
      expect(find.textContaining('Last mock score'), findsOneWidget);
    });

    testWidgets('an unfinished test shows a Resume card with its progress',
        (tester) async {
      final t = build('ssc_cgl', set: 1);
      await open(tester,
          seed: (s) => s.saveSession(saved(t, answered: 12, remaining: 2710)));
      await reveal(
          tester, find.text('Resume: ${exam('ssc_cgl').shortName.en} · Set 2'));
      expect(find.text('Resume: ${exam('ssc_cgl').shortName.en} · Set 2'),
          findsOneWidget);
      expect(find.textContaining('12 of'), findsOneWidget);
      expect(find.textContaining('Continue:'), findsNothing);
    });

    testWidgets('at most three Resume cards, the most recent first',
        (tester) async {
      final ids = ['ssc_cgl', 'ssc_gd', 'utet', 'uksssc_graduate'];
      await open(tester, seed: (s) {
        for (var i = 0; i < ids.length; i++) {
          s.saveSession(saved(build(ids[i]), at: DateTime(2026, 11, 1 + i)));
        }
      });
      await reveal(tester, find.textContaining('Resume:'));
      expect(find.textContaining('Resume:'), findsNWidgets(3));
      final first = tester
          .getTopLeft(find
              .text('Resume: ${exam('uksssc_graduate').shortName.en} · Set 1'))
          .dy;
      final second = tester
          .getTopLeft(find.text('Resume: ${exam('utet').shortName.en} · Set 1'))
          .dy;
      expect(first, lessThan(second));
      expect(find.text('Resume: ${exam('ssc_cgl').shortName.en} · Set 1'),
          findsNothing); // the oldest
    });

    testWidgets('tapping a Resume card goes straight back into the test',
        (tester) async {
      final t = build('ssc_cgl', set: 1);
      await open(tester,
          seed: (s) => s.saveSession(saved(t, answered: 4, index: 5)));
      await reveal(tester, find.textContaining('Resume:'));
      await tester.tap(find.textContaining('Resume:'));
      await tester.pumpAndSettle();
      expect(find.byType(MockTestScreen), findsOneWidget);
      expect(find.text('Q 6/${t.questionCount}'), findsOneWidget);
    });

    testWidgets('the card disappears once the test is finished or discarded',
        (tester) async {
      final t = build('ssc_cgl');
      final (state, _) =
          await open(tester, seed: (s) => s.saveSession(saved(t)));
      await reveal(tester, find.textContaining('Resume:'));
      expect(find.textContaining('Resume:'), findsOneWidget);
      state.clearSession('ssc_cgl', t.paper.id);
      await tester.pumpAndSettle();
      expect(find.textContaining('Resume:'), findsNothing);
    });

    testWidgets('a saved test of an exam that no longer exists is skipped',
        (tester) async {
      final t = build('ssc_cgl');
      final s = saved(t);
      final ghost = TestSession(
        examId: 'removed_exam',
        paperId: 'p',
        setIndex: 0,
        signature: 'x',
        total: 10,
        remainingSeconds: 100,
        savedAt: DateTime(2026, 11, 12),
        answers: const {'q': 0},
      );
      await open(tester, seed: (x) {
        x.saveSession(ghost);
        x.saveSession(s);
      });
      await reveal(tester, find.textContaining('Resume:'));
      expect(find.textContaining('Resume:'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });

    testWidgets('Hindi', (tester) async {
      final t = build('ssc_cgl', set: 1);
      await open(tester,
          lang: AppLang.hi, seed: (s) => s.saveSession(saved(t)));
      await reveal(tester, find.textContaining('जारी रखें:'));
      expect(find.textContaining('जारी रखें:'), findsOneWidget);
      expect(find.textContaining('उत्तर दिए'), findsOneWidget);
    });
  });

  group('writing papers', () {
    final e = exam('upsc_capf_ac');
    final paper = e.papers.firstWhere((p) => p.descriptive);
    final sets = repo.writingSetsFor(e, paper);

    Future<AppState> openWriting(WidgetTester tester,
        {TestSession? resume, int set = 0}) async {
      final (state, _) = await open(tester);
      await push(
          tester,
          WritingTestScreen(
              exam: e,
              paper: paper,
              set: sets[set],
              setIndex: set,
              resume: resume));
      return state;
    }

    testWidgets('typing is saved a moment after the learner stops',
        (tester) async {
      final state = await openWriting(tester);
      await tester.enterText(find.byType(TextField), 'India is a vast country');
      await tester.pump(const Duration(seconds: 1));
      expect(state.sessionFor(e.id, paper.id), isNull); // not yet
      await tester.pump(const Duration(seconds: 2));
      final s = state.sessionFor(e.id, paper.id)!;
      expect(s.writing, isTrue);
      expect(s.texts.first, 'India is a vast country');
      expect(s.total, sets[0].tasks.length);
    });

    testWidgets(
        'Save and leave, then continue with the same text, task and time',
        (tester) async {
      final state = await openWriting(tester);
      await tester.enterText(find.byType(TextField), 'first answer text');
      await tester.tap(find.widgetWithText(FilledButton, 'Next'));
      await tester.pumpAndSettle();
      await tester.enterText(find.byType(TextField), 'second answer');
      await tester.pump(const Duration(seconds: 5));
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Save and leave'));
      await tester.pumpAndSettle();
      final s = state.sessionFor(e.id, paper.id)!;
      expect(s.index, 1);
      expect(s.texts.sublist(0, 2), ['first answer text', 'second answer']);
      expect(s.remainingSeconds, lessThan(paper.durationMinutes * 60));

      await push(
          tester,
          WritingTestScreen(
              exam: e, paper: paper, set: sets[0], setIndex: 0, resume: s));
      expect(find.text('second answer'), findsOneWidget);
      expect(find.text('2 words'), findsOneWidget);
      await tester.tap(find.widgetWithText(OutlinedButton, 'Previous'));
      await tester.pumpAndSettle();
      expect(find.text('first answer text'), findsOneWidget);
    });

    testWidgets('the chosen essay topic is remembered', (tester) async {
      final state = await openWriting(tester);
      final essay = sets[0].tasks.indexWhere((t) => t.choices.isNotEmpty);
      for (var i = 0; i < essay; i++) {
        await tester.tap(find.widgetWithText(FilledButton, 'Next'));
        await tester.pumpAndSettle();
      }
      final topics = sets[0].tasks[essay].choices;
      await tester.tap(find.text(topics[1].topic.en).first);
      await tester.enterText(find.byType(TextField), 'essay words here');
      await tester.pump(const Duration(seconds: 3));
      expect(state.sessionFor(e.id, paper.id)!.choices[essay], 1);
    });

    testWidgets('Discard removes it; finishing removes it', (tester) async {
      final state = await openWriting(tester);
      await tester.enterText(find.byType(TextField), 'some text');
      await tester.pump(const Duration(seconds: 3));
      expect(state.sessions, hasLength(1));
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Discard'));
      await tester.pumpAndSettle();
      expect(state.sessions, isEmpty);
    });

    testWidgets('finishing the paper removes the saved one', (tester) async {
      final state = await openWriting(tester);
      await tester.enterText(find.byType(TextField), 'some text');
      await tester.pump(const Duration(seconds: 3));
      for (var i = 0; i < sets[0].tasks.length - 1; i++) {
        await tester.tap(find.widgetWithText(FilledButton, 'Next'));
        await tester.pumpAndSettle();
      }
      await tester
          .tap(find.widgetWithText(FilledButton, 'Finish & see model answers'));
      await tester.pumpAndSettle();
      expect(state.sessions, isEmpty);
    });

    testWidgets('leaving with nothing written saves nothing', (tester) async {
      final state = await openWriting(tester);
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      expect(find.text('Save and leave'), findsNothing);
      await tester.tap(find.text('Leave'));
      await tester.pumpAndSettle();
      expect(state.sessions, isEmpty);
    });

    testWidgets('from the exam page a writing paper resumes too',
        (tester) async {
      final s = TestSession(
        examId: e.id,
        paperId: paper.id,
        setIndex: 1,
        signature: WritingTestScreen.signature(sets[1]),
        total: sets[1].tasks.length,
        remainingSeconds: 4000,
        savedAt: DateTime(2026, 11, 12),
        index: 1,
        texts: ['alpha beta', ...List.filled(sets[1].tasks.length - 1, '')],
        choices: List.filled(sets[1].tasks.length, 0),
        writing: true,
      );
      await open(tester, seed: (x) => x.saveSession(s));
      await push(tester, ExamScreen(exam: e));
      await tester.tap(find.text('Mock Tests'));
      await tester.pumpAndSettle();
      await reveal(tester, find.text('Resume Set 2'));
      expect(find.text('Resume Set 2'), findsOneWidget);
      expect(
          find.textContaining('1 of ${s.total} tasks written'), findsOneWidget);
      await tester.tap(find.text('Resume Set 2'));
      await tester.pumpAndSettle();
      expect(find.byType(WritingTestScreen), findsOneWidget);
    });
  });

  group('layout', () {
    for (final w in [320.0, 360.0, 412.0]) {
      testWidgets(
          'exam page, home and dialogs fit at ${w.toInt()} px, in both languages',
          (tester) async {
        for (final lang in AppLang.values) {
          final t = build('uksssc_graduate', set: 2);
          await open(tester,
              lang: lang,
              width: w,
              seed: (s) => s.saveSession(saved(t, answered: 12)));
          expect(tester.takeException(), isNull, reason: 'home $lang $w');
          await push(tester, ExamScreen(exam: exam('uksssc_graduate')));
          await tester
              .tap(find.text(lang == AppLang.en ? 'Mock Tests' : 'मॉक टेस्ट'));
          await tester.pumpAndSettle();
          for (var i = 0; i < 3; i++) {
            await tester.drag(
                find.byType(Scrollable).first, const Offset(0, -200));
            await tester.pumpAndSettle();
          }
          expect(tester.takeException(), isNull, reason: 'exam page $lang $w');
          await push(
              tester, MockTestScreen(test: t, resume: saved(t, answered: 12)));
          await tester.binding.handlePopRoute();
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: 'dialog $lang $w');
          await tester.tap(find.byType(TextButton).first);
          await tester.pumpAndSettle();
        }
      });
    }
  });
}

String _json(Map<String, dynamic> m) => jsonEncode(m);
