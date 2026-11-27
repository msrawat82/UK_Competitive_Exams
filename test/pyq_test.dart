import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/pyq.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/pyq_screens.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/state/purchases.dart';

import 'test_helpers.dart';

/// Previous-year papers: listed per exam, answered one question at a time,
/// answers kept on the device; no score until official keys are added.
void main() {
  final repo = loadRepoFromDisk();
  const paperId = 'uksssc_graduate_2022_abc123';
  final files = {
    'index.json': jsonEncode([
      {
        'id': paperId,
        'exam': 'uksssc_graduate',
        'year': '2022',
        'title': {'en': 'Patwari/Lekhpal 2022', 'hi': 'पटवारी/लेखपाल 2022'},
        'minutes': 120,
        'skipped': 3,
        'count': 2,
      },
      {'id': 'broken'}, // ignored
    ]),
    '$paperId.json': jsonEncode({
      'questions': [
        {
          'n': 21,
          'q': {
            'en': 'Which local wind blows in Alpine valleys?',
            'hi': 'आल्प्स की घाटी में कौन-सी स्थानीय पवन चलती है?'
          },
          'options': [
            {'en': 'Sirocco', 'hi': 'सिरोको'},
            {'en': 'Foehn', 'hi': 'फ़ॉन'},
            {'en': 'Harmattan', 'hi': 'हरमट्टन'},
            {'en': 'Khamsin', 'hi': 'खमसिन'},
          ],
        },
        {
          'n': 22,
          'q': {
            'en': 'Lowest sex ratio in 2011?',
            'hi': '2011 में न्यूनतम लिंगानुपात?'
          },
          'options': [
            {'en': 'Haryana', 'hi': 'हरियाणा'},
            {'en': 'Bihar', 'hi': 'बिहार'},
            {'en': 'Gujarat', 'hi': 'गुजरात'},
            {'en': 'Sikkim', 'hi': 'सिक्किम'},
          ],
        },
        {'n': 23, 'q': 'no options'}, // ignored
      ],
    }),
  };

  setUp(() {
    SharedPreferences.setMockInitialValues({});
    PyqStore.instance = PyqStore.fromData(files);
  });

  Future<AppState> open(WidgetTester tester,
      {AppLang lang = AppLang.en}) async {
    tester.view.physicalSize = const Size(400 * 3, 900 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final state = AppState();
    await state.load();
    state.setLang(lang);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await tester.pumpWidget(
        UkLearningApp(repo: repo, state: state, purchases: purchases));
    await tester.pumpAndSettle();
    return state;
  }

  Future<void> push(WidgetTester tester, Widget page) async {
    tester
        .state<NavigatorState>(find.byType(Navigator).first)
        .push(appRoute(page));
    await tester.pumpAndSettle();
  }

  test('the store reads the index and skips damaged entries', () async {
    final index = await PyqStore.instance.index();
    expect(index.map((p) => p.id), [paperId]);
    final paper = await PyqStore.instance.load(index.single);
    expect(paper!.questions.map((q) => q.number), [21, 22]);
    expect(await PyqStore.instance.forExam('ukpsc_ae'), isEmpty);
  });

  test('an app without bundled papers simply has none', () async {
    PyqStore.instance = PyqStore.fromData({});
    expect(await PyqStore.instance.index(), isEmpty);
  });

  testWidgets('the exam Tests tab links to the papers of that exam',
      (tester) async {
    await open(tester);
    await push(
        tester,
        ExamScreen(
            exam: repo.exams.firstWhere((e) => e.id == 'uksssc_graduate')));
    await tester.tap(find.byType(Tab).at(2));
    await tester.pumpAndSettle();
    await tester.scrollUntilVisible(find.text('Previous year papers'), 200,
        scrollable: find.byType(Scrollable).last);
    await tester.tap(find.text('Previous year papers'));
    await tester.pumpAndSettle();
    expect(find.byType(PyqListScreen), findsOneWidget);
    expect(find.text('Patwari/Lekhpal 2022'), findsOneWidget);
    expect(find.textContaining('0 of 2 answered'), findsOneWidget);
  });

  testWidgets('answers are saved, kept after a restart, and not scored',
      (tester) async {
    final state = await open(tester);
    final info = (await PyqStore.instance.index()).single;
    await push(tester, PyqPaperScreen(info: info));
    expect(
        find.text('Which local wind blows in Alpine valleys?'), findsOneWidget);
    expect(find.text('Q. 21 in the paper'), findsOneWidget);
    await tester.tap(find.text('Foehn'));
    await tester.pump();
    expect(state.pyqAnswers(paperId), {21: 1});

    await tester.tap(find.text('Next'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Bihar'));
    await tester.pump();
    await tester.tap(find.text('Finish'));
    await tester.pumpAndSettle();
    expect(find.textContaining('You answered 2 of 2'), findsOneWidget);
    expect(find.textContaining('no score'), findsOneWidget);

    final restarted = AppState();
    await restarted.load();
    expect(restarted.pyqAnswers(paperId), {21: 1, 22: 1});
  });

  testWidgets('papers show in Hindi and choices can be cleared',
      (tester) async {
    final state = await open(tester, lang: AppLang.hi);
    final info = (await PyqStore.instance.index()).single;
    await push(tester, PyqPaperScreen(info: info));
    expect(find.text('आल्प्स की घाटी में कौन-सी स्थानीय पवन चलती है?'),
        findsOneWidget);
    await tester.tap(find.text('सिरोको'));
    await tester.pump();
    expect(state.pyqAnswers(paperId), {21: 0});
    await tester.tap(find.text('चयन हटाएँ'));
    await tester.pump();
    expect(state.pyqAnswers(paperId), isEmpty);
  });

  test('resetting an exam clears its past-paper answers', () async {
    final s = AppState();
    await s.load();
    s.setPyqAnswer(paperId, 21, 2);
    s.setPyqAnswer('ukpsc_ae_2021_x', 5, 1);
    s.resetExam('uksssc_graduate');
    expect(s.pyqAnswers(paperId), isEmpty);
    expect(s.pyqAnswers('ukpsc_ae_2021_x'), {5: 1});
  });
}
