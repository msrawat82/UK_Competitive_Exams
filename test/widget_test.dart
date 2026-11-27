import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/widgets/notes_view.dart';

import 'test_helpers.dart';

void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));

  Future<AppState> pumpApp(WidgetTester tester) async {
    final state = AppState();
    await state.load();
    await tester
        .pumpWidget(UkLearningApp(repo: loadRepoFromDisk(), state: state));
    await tester.pumpAndSettle();
    return state;
  }

  Future<void> tapText(WidgetTester tester, String title) async {
    await tester.scrollUntilVisible(find.text(title), 300);
    await tester.ensureVisible(find.text(title));
    await tester.pumpAndSettle();
    await tester.tap(find.text(title));
    await tester.pumpAndSettle();
  }

  Future<void> openGroup(WidgetTester tester, String title) =>
      tapText(tester, title);

  testWidgets(
      'home shows groups; exams are on the second level; app language switches',
      (tester) async {
    await pumpApp(tester);
    expect(find.text('उत्तराखंड की हर परीक्षा के लिए एक ऐप'), findsOneWidget);
    expect(find.text('UKSSSC स्नातक स्तरीय परीक्षा (समूह ग)'), findsNothing);

    await tester.tap(find.text('English')); // app-level switch
    await tester.pumpAndSettle();
    expect(find.text('One app for every Uttarakhand exam'), findsOneWidget);

    await openGroup(tester, 'Uttarakhand State Exams');
    expect(find.text('UKSSSC Graduate Level (Group C)'), findsOneWidget);
  });

  testWidgets('page-level switch changes only that page', (tester) async {
    final state = await pumpApp(tester);
    state.setLang(AppLang.en);
    await tester.pumpAndSettle();
    await openGroup(tester, 'Uttarakhand State Exams');

    await tester.tap(find.text('हिं')); // this page only
    await tester.pumpAndSettle();
    expect(find.text('UKSSSC स्नातक स्तरीय परीक्षा (समूह ग)'), findsOneWidget);
    expect(state.lang, AppLang.en);

    // A page opened from here keeps the page's language.
    await tester.tap(find.text('UKSSSC स्नातक स्तरीय परीक्षा (समूह ग)'));
    await tester.pumpAndSettle();
    expect(find.text('मॉक टेस्ट'), findsOneWidget);
    await tester.tap(find.text('मॉक टेस्ट'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('सेट 1 शुरू करें'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('प्रश्न 1/100'), findsOneWidget); // mock test follows

    // Switch the mock test to English; it changes there and the exam page behind stays Hindi.
    await tester.tap(find.text('EN'));
    await tester.pump();
    expect(find.text('Q 1/100'), findsOneWidget);
    await tester.tap(find.text('हिं'));
    await tester.pump();
    expect(find.text('प्रश्न 1/100'), findsOneWidget);
    await tester.tap(find.text('EN'));
    await tester.pump();

    // Leaving the test asks for confirmation; go back to the exam page.
    await tester.pageBack();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Leave'));
    await tester.pumpAndSettle();
    expect(find.text('मॉक टेस्ट'), findsOneWidget);

    // Home is unaffected by page switches.
    await tester.pageBack();
    await tester.pumpAndSettle();
    await tester.pageBack();
    await tester.pumpAndSettle();
    expect(find.text('Uttarakhand State Exams'),
        findsOneWidget); // home still in English
  });

  testWidgets(
      'category picker appears only for exams with category-wise pass marks',
      (tester) async {
    final state = await pumpApp(tester);
    state.setLang(AppLang.en);
    await tester.pumpAndSettle();
    await openGroup(tester, 'Police & Defence');

    await tapText(tester, 'Indian Army Agniveer (General Duty)');
    await tester.tap(find.text('Mock Tests'));
    await tester.pumpAndSettle();
    expect(find.text('Your category'), findsNothing);

    await tester.pageBack();
    await tester.pumpAndSettle();
    await tapText(tester, 'ITBP Constable');
    await tester.tap(find.text('Mock Tests'));
    await tester.pumpAndSettle();
    expect(find.text('Your category'), findsOneWidget);
  });

  testWidgets('every topic in the notes renders, including tables',
      (tester) async {
    final repo = loadRepoFromDisk();
    for (final subject in repo.subjects.values) {
      for (final topic in subject.topics) {
        for (final text in [topic.content.en, topic.content.hi]) {
          await tester.pumpWidget(MaterialApp(
            home: Scaffold(
                body: SingleChildScrollView(child: NotesView(text: text))),
          ));
          expect(tester.takeException(), isNull,
              reason: '${subject.id}/${topic.id}');
        }
      }
    }
    await tester.pumpWidget(const MaterialApp(
      home: Scaffold(
          body: NotesView(text: '| A | B |\n|---|---|\n| 1 | **2** |')),
    ));
    expect(find.byType(Table), findsOneWidget);
    expect(find.text('A'), findsOneWidget);
  });

  testWidgets('opens an exam and starts a mock test', (tester) async {
    final state = await pumpApp(tester);
    state.toggleLang(); // English
    await tester.pumpAndSettle();
    await openGroup(tester, 'Uttarakhand State Exams');

    await tester.tap(find.text('UKSSSC Graduate Level (Group C)'));
    await tester.pumpAndSettle();
    expect(find.text('Conducted by'), findsOneWidget);

    await tester.tap(find.text('Mock Tests'));
    await tester.pumpAndSettle();
    expect(find.text('Or choose a set'), findsOneWidget);
    await tester.tap(find.text('Start Set 1'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));

    expect(find.text('Q 1/100'), findsOneWidget);
    expect(find.textContaining('Set 1'), findsWidgets);
    await tester.tap(find.text('A').first);
    await tester.pump();
    expect(find.byType(LinearProgressIndicator), findsOneWidget);
  });

  test('bookmarks save, toggle and are cleared by reset', () {
    final state = AppState();
    expect(state.isTopicSaved('uk_gk', 'rivers'), isFalse);
    state.toggleTopicSaved('uk_gk', 'rivers');
    state.toggleQuestionSaved('gmat0001');
    state.toggleQuestionSaved('gmat0002');
    expect(state.isTopicSaved('uk_gk', 'rivers'), isTrue);
    expect(state.savedQuestions, ['gmat0002', 'gmat0001']); // newest first
    state.toggleQuestionSaved('gmat0002');
    expect(state.isQuestionSaved('gmat0002'), isFalse);
    state.toggleTopicSaved('uk_gk', 'rivers');
    expect(state.savedTopics, isEmpty);
    state.toggleTopicSaved('uk_gk', 'rivers');
    state.resetAll();
    expect(state.savedTopics, isEmpty);
    expect(state.savedQuestions, isEmpty);
  });

  test('next set follows the latest attempt; reset clears it', () {
    final state = AppState();
    expect(state.nextSet('utet', 'paper1', 20), 0);
    Attempt attempt(int set, double score) => Attempt(
          examId: 'utet',
          paperId: 'paper1',
          score: score,
          maxScore: 150,
          correct: 0,
          wrong: 0,
          unanswered: 0,
          takenAt: DateTime(2026),
          timeTakenSeconds: 1,
          setIndex: set,
        );
    state.addAttempt(attempt(0, 50));
    expect(state.nextSet('utet', 'paper1', 20), 1);
    state.addAttempt(attempt(19, 70));
    expect(state.nextSet('utet', 'paper1', 20), 0); // wraps after Set 20
    state.addAttempt(attempt(0, 90));
    expect(state.bestBySet('utet', 'paper1')[0]!.score, 90);
    state.recordAnswers({'q1': false, 'q2': true});
    expect(state.mistakes, ['q1']);
    state.recordAnswers({'q1': true});
    expect(state.mistakes, isEmpty);
    state.resetExam('utet');
    expect(state.attemptsFor('utet'), isEmpty);
    expect(state.nextSet('utet', 'paper1', 20), 0);
    state.recordAnswers({'q3': false});
    state.resetAll();
    expect(state.mistakes, isEmpty);
    expect(state.streak, 0);
  });
}
