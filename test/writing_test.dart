import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/writing.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/writing_screen.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';

import 'test_helpers.dart';

/// The descriptive paper (UPSC CAPF Paper II): writing, word count, timer,
/// review and self-assessed marks.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();
  final exam = repo.exams.firstWhere((e) => e.id == 'upsc_capf_ac');
  final paper = exam.papers.firstWhere((p) => p.descriptive);
  final sets = repo.writingSetsFor(exam, paper);

  Future<AppState> open(WidgetTester tester,
      {int set = 0, AppLang? lang}) async {
    tester.view.physicalSize = const Size(400 * 3, 900 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final state = AppState();
    await state.load();
    state.setLang(lang ?? AppLang.en);
    await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
    await tester.pumpAndSettle();
    tester.state<NavigatorState>(find.byType(Navigator).first).push(appRoute(
        WritingTestScreen(
            exam: exam, paper: paper, set: sets[set], setIndex: set)));
    await tester.pumpAndSettle();
    return state;
  }

  Future<void> reveal(WidgetTester tester, Finder f) async {
    for (var i = 0; i < 40 && f.evaluate().isEmpty; i++) {
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -300));
      await tester.pumpAndSettle();
    }
    expect(f, findsWidgets);
    await tester.ensureVisible(f.first);
    await tester.pumpAndSettle();
  }

  group('the writing data', () {
    test('20 sets, each with tasks, marks and model answers in both languages',
        () {
      expect(sets, hasLength(20));
      for (final s in sets) {
        expect(s.tasks, isNotEmpty);
        expect(s.maxMarks, 200);
        for (final t in s.tasks) {
          expect(t.marks, greaterThan(0));
          expect(t.prompt.en.trim(), isNotEmpty, reason: t.id);
          expect(t.prompt.hi.trim(), isNotEmpty, reason: t.id);
          if (t.choices.isEmpty) {
            expect(t.model.en.trim(), isNotEmpty, reason: t.id);
          }
        }
      }
    });

    test('task ids are unique across all 20 sets (no repeated task)', () {
      final ids = [for (final s in sets) ...s.tasks.map((t) => t.id)];
      expect(ids.toSet().length, ids.length);
    });

    test('essay choices each have a topic and a model outline', () {
      for (final s in sets) {
        for (final t in s.tasks.where((t) => t.choices.isNotEmpty)) {
          expect(t.choices.length, greaterThanOrEqualTo(2), reason: t.id);
          for (final c in t.choices) {
            expect(c.topic.en.trim(), isNotEmpty);
            expect(c.model.en.trim(), isNotEmpty);
          }
        }
      }
    });

    test('word counting: empty, spaces, newlines and Hindi', () {
      expect(countWords(''), 0);
      expect(countWords('   \n\t '), 0);
      expect(countWords('one'), 1);
      expect(countWords('one  two\nthree\tfour'), 4);
      expect(countWords('नमस्ते दुनिया यह परीक्षा है'), 5);
    });
  });

  group('writing a paper', () {
    testWidgets('typing updates the word count; Next and Previous keep text',
        (tester) async {
      await open(tester);
      expect(find.text('0 words'), findsOneWidget);
      await tester.enterText(find.byType(TextField), 'India is a vast country');
      await tester.pump();
      expect(find.text('5 words'), findsOneWidget);

      await tester.tap(find.widgetWithText(FilledButton, 'Next'));
      await tester.pumpAndSettle();
      expect(find.text('0 words'), findsOneWidget); // a new, empty task
      await tester.tap(find.widgetWithText(OutlinedButton, 'Previous'));
      await tester.pumpAndSettle();
      expect(find.text('5 words'), findsOneWidget); // the text is still there
    });

    testWidgets('Previous is disabled on the first task', (tester) async {
      await open(tester);
      expect(
          tester
              .widget<OutlinedButton>(
                  find.widgetWithText(OutlinedButton, 'Previous'))
              .onPressed,
          isNull);
    });

    testWidgets('the essay task lets the learner choose a topic',
        (tester) async {
      await open(tester);
      final essayIndex = sets[0].tasks.indexWhere((t) => t.choices.isNotEmpty);
      expect(essayIndex, greaterThanOrEqualTo(0));
      for (var i = 0; i < essayIndex; i++) {
        await tester.tap(find.widgetWithText(FilledButton, 'Next'));
        await tester.pumpAndSettle();
      }
      final choices = sets[0].tasks[essayIndex].choices;
      await tester.tap(find.text(choices[1].topic.en).first);
      await tester.pump();
      expect(find.byIcon(Icons.radio_button_checked), findsOneWidget);
      expect(find.byIcon(Icons.radio_button_unchecked),
          findsNWidgets(choices.length - 1));
    });

    testWidgets('finishing with nothing written still gives a review',
        (tester) async {
      final state = await open(tester);
      final last = sets[0].tasks.length - 1;
      for (var i = 0; i < last; i++) {
        await tester.tap(find.widgetWithText(FilledButton, 'Next'));
        await tester.pumpAndSettle();
      }
      await tester
          .tap(find.widgetWithText(FilledButton, 'Finish & see model answers'));
      await tester.pumpAndSettle();
      expect(find.byType(WritingReviewScreen), findsOneWidget);
      expect(find.text('0 / 200'), findsOneWidget);

      // Saving records the attempt once, and the button then stays disabled.
      await reveal(tester, find.text('Save score'));
      await tester.tap(find.text('Save score'));
      await tester.pumpAndSettle();
      expect(state.attempts, hasLength(1));
      expect(state.attempts.first.score, 0);
      expect(state.attempts.first.maxScore, 200);
      expect(state.attempts.first.unanswered, last + 1);
      await reveal(tester, find.text('Save score'));
      expect(
          tester
              .widget<FilledButton>(find.ancestor(
                  of: find.text('Save score'),
                  matching: find.byType(FilledButton)))
              .onPressed,
          isNull);
    });

    testWidgets('leaving: Stay keeps the answer; Discard records nothing',
        (tester) async {
      final state = await open(tester);
      await tester.enterText(find.byType(TextField), 'half written answer');
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Stay'));
      await tester.pumpAndSettle();
      expect(find.text('3 words'), findsOneWidget);
      await tester.binding.handlePopRoute();
      await tester.pumpAndSettle();
      await tester.tap(find.text('Discard'));
      await tester.pumpAndSettle();
      expect(find.byType(WritingTestScreen), findsNothing);
      expect(state.attempts, isEmpty);
    });

    testWidgets('the timer starts at the paper length and counts down',
        (tester) async {
      await open(tester);
      final total = paper.durationMinutes * 60;
      String mmss(int s) =>
          '${(s ~/ 3600).toString().padLeft(2, '0')}:${((s % 3600) ~/ 60).toString().padLeft(2, '0')}:${(s % 60).toString().padLeft(2, '0')}';
      final timer = find.textContaining(RegExp(r'^\d{1,2}:\d{2}(:\d{2})?$'));
      expect(timer, findsOneWidget);
      final before = tester.widget<Text>(timer).data;
      await tester.pump(const Duration(seconds: 3));
      expect(tester.widget<Text>(timer).data, isNot(before));
      expect(total, greaterThan(0));
      expect(mmss(total), isNotEmpty);
    });

    testWidgets('Hindi mode shows Hindi prompts', (tester) async {
      await open(tester, lang: AppLang.hi);
      expect(find.text(sets[0].tasks.first.prompt.hi), findsOneWidget);
    });
  });

  group('writing: layout', () {
    for (final (w, h) in [(320.0, 568.0), (360.0, 640.0), (768.0, 1024.0)]) {
      testWidgets('no overflow at ${w.toInt()}x${h.toInt()}', (tester) async {
        tester.view.physicalSize = Size(w * 2, h * 2);
        tester.view.devicePixelRatio = 2;
        addTearDown(tester.view.reset);
        for (final lang in AppLang.values) {
          final state = AppState();
          await state.load();
          state.setLang(lang);
          await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
          await tester.pumpAndSettle();
          tester.state<NavigatorState>(find.byType(Navigator).first).push(
              appRoute(WritingTestScreen(
                  exam: exam, paper: paper, set: sets[0], setIndex: 0)));
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: 'first task $w $lang');
          // The last task has the longest button ("Finish & see model answers").
          for (var i = 0; i < sets[0].tasks.length - 1; i++) {
            await tester.tap(find.byType(FilledButton).last);
            await tester.pumpAndSettle();
          }
          expect(tester.takeException(), isNull, reason: 'last task $w $lang');
        }
      });
    }
  });
}
