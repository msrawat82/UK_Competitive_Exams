import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/data/pyq.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/pyq_screens.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/state/purchases.dart';
import 'package:uk_learning_app/widgets/question_figure.dart';

import 'package:uk_learning_app/widgets/fit_text.dart';

import 'test_helpers.dart';

/// Previous year papers with official answer keys: a fourth exam tab, papers
/// listed by year, scoring with negative marking, a review of every question.
void main() {
  final repo = loadRepoFromDisk();
  const keyedId = 'uksssc_graduate_2022_key001';
  const plainId = 'ukpsc_ae_2013_plain1';

  Map<String, Object> question(int n, String en, List<String> options,
          {int? a, String? x, List<String>? t}) =>
      {
        'n': n,
        'q': {'en': en, 'hi': 'हिंदी $en'},
        'options': [
          for (final o in options) {'en': o, 'hi': 'हि $o'}
        ],
        if (a != null) 'a': a,
        if (x != null) 'x': x,
        if (t != null) 't': t,
      };

  final files = {
    'index.json': jsonEncode([
      {
        'id': keyedId,
        'exam': 'uksssc_graduate',
        'year': '2022',
        'title': {'en': 'Patwari 2022', 'hi': 'पटवारी 2022'},
        'minutes': 120,
        'skipped': 0,
        'count': 3,
        'keyed': true,
        'cancelled': 1,
        'nokey': 1,
      },
      {
        'id': 'uksssc_graduate_2019_key002',
        'exam': 'uksssc_graduate',
        'year': '2019',
        'title': {'en': 'Patwari 2019', 'hi': 'पटवारी 2019'},
        'count': 1,
        'keyed': true,
      },
      {
        'id': plainId,
        'exam': 'ukpsc_ae',
        'year': '2013',
        'title': {'en': 'AE 2013', 'hi': 'एई 2013'},
        'count': 1,
      },
    ]),
    '$keyedId.json': jsonEncode({
      'keyed': true,
      'questions': [
        question(1, 'Capital of Uttarakhand',
            ['Nainital', 'Dehradun', 'Haldwani', 'Almora'],
            a: 1, t: ['hi']),
        question(2, 'Longest river', ['Ganga', 'Yamuna', 'Kosi', 'Ramganga'],
            a: 0),
        question(
            3, 'Highest peak', ['Kamet', 'Chaukhamba', 'Nanda Devi', 'Trishul'],
            a: 2),
        question(4, 'Dropped question', ['A1', 'B1', 'C1', 'D1'],
            x: 'cancelled'),
        question(5, 'No key question', ['A2', 'B2', 'C2', 'D2'], x: 'nokey'),
      ],
    }),
    'uksssc_graduate_2019_key002.json': jsonEncode({
      'keyed': true,
      'questions': [
        question(1, 'Old question', ['p', 'q', 'r', 's'], a: 3),
      ],
    }),
    '$plainId.json': jsonEncode({
      'questions': [
        question(1, 'No key paper question', ['w', 'x', 'y', 'z']),
      ],
    }),
  };

  setUp(() {
    SharedPreferences.setMockInitialValues({});
    PyqStore.instance = PyqStore.fromData(files);
  });

  Future<AppState> open(WidgetTester tester,
      {AppLang lang = AppLang.en, double height = 900}) async {
    tester.view.physicalSize = Size(400 * 3, height * 3);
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

  group('data: the answer keys in the bundled papers', () {
    final dir = Directory('assets/content/pyq');
    final index =
        (jsonDecode(File('${dir.path}/index.json').readAsStringSync()) as List)
            .cast<Map<String, dynamic>>();
    final keyed = index.where((p) => p['keyed'] == true).toList();

    test('the six exams with answer keys have their papers', () {
      final byExam = <String, int>{};
      for (final p in keyed) {
        byExam[p['exam'] as String] = (byExam[p['exam']] ?? 0) + 1;
      }
      expect(byExam, {
        'uksssc_graduate': 1,
        'ukpsc_upper_pcs': 10,
        'ukpsc_lower_pcs': 3,
        'uksssc_forest_guard': 1,
        'uksssc_inter_group_c': 1,
        'ukpsc_fro': 3,
      });
      for (final id in byExam.keys) {
        expect(repo.exams.any((e) => e.id == id), isTrue, reason: id);
      }
    });

    test('the app ships only keyed papers and keyed, complete questions', () {
      expect(keyed.length, index.length, reason: 'a paper without a key');
      for (final p in index) {
        final paper =
            jsonDecode(File('${dir.path}/${p['id']}.json').readAsStringSync())
                as Map<String, dynamic>;
        for (final q
            in (paper['questions'] as List).cast<Map<String, dynamic>>()) {
          expect(q['a'], isNotNull, reason: '${p['id']} Q${q['n']} has no key');
          expect(q['x'], isNull, reason: '${p['id']} Q${q['n']}');
          final stem = (q['q']['en'] as String).trim();
          expect(RegExp(r'^[a-z]|^\d{1,3}\s*[.)]\s').hasMatch(stem), isFalse,
              reason: '${p['id']} Q${q['n']} starts mid-sentence: $stem');
        }
      }
    });

    test('every figure question has something to draw', () {
      var figures = 0;
      for (final p in index) {
        final paper =
            jsonDecode(File('${dir.path}/${p['id']}.json').readAsStringSync())
                as Map<String, dynamic>;
        for (final raw
            in (paper['questions'] as List).cast<Map<String, dynamic>>()) {
          final q = PyqQuestion.fromJson(raw)!;
          final where = '${p['id']} Q${q.number}';
          expect(q.figure == null, raw['fig'] == null, reason: where);
          expect(q.table == null, raw['tbl'] == null, reason: where);
          if (raw['of'] is List) {
            expect(q.optionFigures!.length, 4, reason: where);
          }
          if (q.figure != null || q.table != null || q.optionFigures != null) {
            figures++;
            expect(q.unofficial, raw['u'] == 1, reason: where);
          }
        }
      }
      expect(figures, 83);
    });

    testWidgets('a question can have a figure and figures as options',
        (tester) async {
      Map<String, Object> square(String label) => {
            'w': 100,
            'h': 60,
            'd': [
              ['p', 0, 0, 100, 0, 100, 60],
              [
                't',
                50,
                30,
                {'en': label, 'hi': label},
                14,
                'c',
                1,
                1
              ],
            ]
          };
      PyqStore.instance = PyqStore.fromData({
        'index.json': jsonEncode([
          {
            'id': keyedId,
            'exam': 'uksssc_graduate',
            'year': '2022',
            'title': {'en': 'Patwari 2022', 'hi': 'पटवारी 2022'},
            'count': 1,
            'keyed': true,
          }
        ]),
        '$keyedId.json': jsonEncode({
          'questions': [
            {
              ...question(1, 'Pick the figure', ['w', 'x', 'y', 'z'], a: 0),
              'fig': square('?'),
              'of': [square('a'), square('b'), square('c'), null],
              'q2': {'en': 'Which one fits?', 'hi': 'कौन सा?'},
            }
          ]
        }),
      });
      await open(tester);
      final info = (await PyqStore.instance.index()).single;
      await push(tester, PyqPaperScreen(info: info));
      expect(find.byType(FigureView), findsNWidgets(4));
      expect(find.text('Which one fits?'), findsOneWidget);
      expect(find.text('z'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });

    testWidgets('a typed-out question draws its table', (tester) async {
      PyqStore.instance = PyqStore.fromData({
        'index.json': jsonEncode([
          {
            'id': keyedId,
            'exam': 'uksssc_graduate',
            'year': '2022',
            'title': {'en': 'Patwari 2022', 'hi': 'पटवारी 2022'},
            'count': 1,
            'keyed': true,
          }
        ]),
        '$keyedId.json': jsonEncode({
          'questions': [
            {
              ...question(1, 'Find the missing number', ['1', '2', '3', '4'],
                  a: 0),
              'tbl': {
                'r': [
                  ['5', '4'],
                  ['6', '?']
                ]
              },
              'u': 1,
            }
          ]
        }),
      });
      await open(tester);
      final info = (await PyqStore.instance.index()).single;
      await push(tester, PyqPaperScreen(info: info));
      expect(find.byType(QuestionTableView), findsOneWidget);
      expect(find.text('?'), findsOneWidget);
      expect(find.byType(Image), findsNothing);
      expect(find.text('Answer not from an official key'), findsOneWidget);
    });

    test('every keyed paper is consistent with its index entry', () {
      for (final info in keyed) {
        final paper = jsonDecode(
                File('${dir.path}/${info['id']}.json').readAsStringSync())
            as Map<String, dynamic>;
        final qs = (paper['questions'] as List).cast<Map<String, dynamic>>();
        final numbers = qs.map((q) => q['n']).toList();
        expect(numbers.toSet().length, numbers.length,
            reason: '${info['id']} has a repeated question number');
        var scorable = 0, cancelled = 0, noKey = 0;
        for (final q in qs) {
          final opts = q['options'] as List;
          expect(opts.length, 4, reason: '${info['id']} Q${q['n']}');
          for (final o in opts) {
            expect((o['en'] as String).trim(), isNotEmpty,
                reason: '${info['id']} Q${q['n']} has an empty option');
          }
          expect((q['q']['en'] as String).trim(), isNotEmpty);
          final a = q['a'];
          if (a != null) {
            expect(a is int && a >= 0 && a < 4, isTrue,
                reason: '${info['id']} Q${q['n']} answer $a');
            expect(q['x'], isNull);
            scorable++;
          } else if (q['x'] == 'cancelled') {
            cancelled++;
          } else {
            expect(q['x'], 'nokey', reason: '${info['id']} Q${q['n']}');
            noKey++;
          }
        }
        expect(info['count'], scorable, reason: '${info['id']} count');
        expect(info['cancelled'] ?? 0, cancelled, reason: '${info['id']}');
        expect(info['nokey'] ?? 0, noKey, reason: '${info['id']}');
        expect(scorable, greaterThan(25), reason: '${info['id']} is too small');
      }
    });

    test('most questions are available in both languages', () {
      var total = 0, both = 0;
      for (final info in keyed) {
        final paper = jsonDecode(
                File('${dir.path}/${info['id']}.json').readAsStringSync())
            as Map<String, dynamic>;
        for (final q
            in (paper['questions'] as List).cast<Map<String, dynamic>>()) {
          if (q['a'] == null) continue;
          total++;
          if (q['q']['en'] != q['q']['hi']) both++;
          for (final l in (q['t'] as List? ?? const [])) {
            expect(l, anyOf('en', 'hi'), reason: '${info['id']} Q${q['n']}');
          }
        }
      }
      expect(both / total, greaterThan(0.85),
          reason: '$both of $total questions have both languages');
    });

    test('there are no figure-only or placeholder papers titled by scan noise',
        () {
      for (final p in keyed) {
        final title = (p['title']['en'] as String);
        expect(title, isNot('Question paper'), reason: p['id'] as String);
        expect(title.contains("'"), isFalse, reason: title);
      }
    });
  });

  group('scoring', () {
    PyqPaper paper() => PyqPaper(
          const PyqInfo(
              id: 'p', exam: 'e', year: '2020', title: LText.empty, count: 3),
          [
            for (final (n, a) in [(1, 1), (2, 0), (3, 2)])
              PyqQuestion(n, LText.empty, const [], answer: a),
            const PyqQuestion(4, LText.empty, []), // no key: never counted
          ],
        );

    test('right answers earn marks, wrong ones lose a quarter', () {
      final s = paper().score({1: 1, 2: 3}, negativeFraction: 0.25);
      expect((s.correct, s.wrong, s.unattempted), (1, 1, 1));
      expect(s.marks, 0.75);
      expect(s.maxMarks, 3);
      expect(s.accuracy, 0.5);
      expect(s.percent, 25);
    });

    test('marks per question and a perfect score', () {
      final s = paper().score({1: 1, 2: 0, 3: 2},
          marksPerQuestion: 2, negativeFraction: 0.25);
      expect(s.marks, 6);
      expect(s.maxMarks, 6);
      expect(s.unattempted, 0);
    });

    test('a bad attempt can go below zero, and an empty one scores zero', () {
      final bad = paper().score({1: 0, 2: 1, 3: 0}, negativeFraction: 1 / 3);
      expect(bad.marks, closeTo(-1, 1e-9));
      final none = paper().score({}, negativeFraction: 0.25);
      expect(none.marks, 0);
      expect(none.accuracy, 0);
    });

    test('a score survives being saved and read back', () {
      final s = paper().score({1: 1}, negativeFraction: 0.25);
      final back = PyqScore.fromJson(s.toJson())!;
      expect((back.correct, back.wrong, back.unattempted, back.marks),
          (s.correct, s.wrong, s.unattempted, s.marks));
      expect(PyqScore.fromJson({'c': 'x'}), isNull);
    });
  });

  group('the store', () {
    test('a keyed paper leaves out cancelled and no-key questions', () async {
      final index = await PyqStore.instance.index();
      final info = index.firstWhere((p) => p.id == keyedId);
      expect(info.keyed, isTrue);
      expect((info.count, info.cancelled, info.noKey), (3, 1, 1));
      final paper = await PyqStore.instance.load(info);
      expect(paper!.questions.map((q) => q.number), [1, 2, 3]);
      expect(paper.questions.map((q) => q.answer), [1, 0, 2]);
    });

    test('a paper without a key keeps every question and has no answers',
        () async {
      final info =
          (await PyqStore.instance.index()).firstWhere((p) => p.id == plainId);
      expect(info.keyed, isFalse);
      final paper = await PyqStore.instance.load(info);
      expect(paper!.questions.single.answer, isNull);
    });
  });

  group('the exam screen', () {
    Future<void> openExam(WidgetTester tester, String examId) async {
      await PyqStore.instance.index(); // as at start-up
      await open(tester);
      await push(tester,
          ExamScreen(exam: repo.exams.firstWhere((e) => e.id == examId)));
    }

    testWidgets('an exam with answer keys has the tabs in the right order',
        (tester) async {
      await openExam(tester, 'uksssc_graduate');
      final labels = tester
          .widgetList<FitText>(find.descendant(
              of: find.byType(Tab), matching: find.byType(FitText)))
          .map((t) => t.text)
          .toList();
      expect(labels,
          ['Overview', 'Study', 'Mock Tests', 'Previous Years Questions']);
    });

    testWidgets(
        'the papers are listed by year, newest first, and the mock '
        'tests tab no longer carries the old card', (tester) async {
      await openExam(tester, 'uksssc_graduate');
      await tester.tap(find.byType(Tab).at(2));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(find.text('Previous attempts'), 200,
          scrollable: find.byType(Scrollable).last);
      expect(find.text('Previous year papers'), findsNothing);

      await tester.ensureVisible(find.byType(Tab).at(3));
      await tester.tap(find.byType(Tab).at(3));
      await tester.pumpAndSettle();
      final y22 = tester.getTopLeft(find.text('2022')).dy;
      final y19 = tester.getTopLeft(find.text('2019')).dy;
      expect(y22, lessThan(y19));
      expect(find.text('Patwari 2022'), findsOneWidget);
      expect(find.textContaining('3 questions'), findsWidgets);
      expect(find.textContaining('left out'), findsNothing);
      expect(find.textContaining('Marking: +1 for a right answer'),
          findsOneWidget);
    });

    testWidgets(
        'an exam whose papers have no key has the tab too, with its papers '
        'and no scoring note, and no card on the Mock Tests tab',
        (tester) async {
      await openExam(tester, 'ukpsc_ae');
      expect(find.byType(Tab), findsNWidgets(4));
      await tester.tap(find.byType(Tab).at(2));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(find.text('Previous attempts'), 200,
          scrollable: find.byType(Scrollable).last);
      expect(find.text('Previous year papers'), findsNothing);
      await tester.ensureVisible(find.byType(Tab).at(3));
      await tester.tap(find.byType(Tab).at(3));
      await tester.pumpAndSettle();
      expect(find.text('AE 2013'), findsOneWidget);
      expect(find.textContaining('Marking:'), findsNothing);
    });

    testWidgets('an exam with no past papers still has the tab, with a message',
        (tester) async {
      await openExam(tester, 'ukpsc_je');
      expect(find.byType(Tab), findsNWidgets(4));
      await tester.ensureVisible(find.byType(Tab).at(3));
      await tester.tap(find.byType(Tab).at(3));
      await tester.pumpAndSettle();
      expect(find.textContaining('coming soon'), findsOneWidget);
    });

    testWidgets(
        'the four tabs share the full width, Past Papers at the right '
        'end', (tester) async {
      await openExam(tester, 'uksssc_graduate');
      final width =
          tester.view.physicalSize.width / tester.view.devicePixelRatio;
      final last = tester.getRect(find.byType(Tab).at(3));
      expect(last.right, closeTo(width, 8)); // the right end of the bar
      expect(last.left, greaterThan(width / 2));
      for (var i = 0; i < 4; i++) {
        final r = tester.getRect(find.byType(Tab).at(i));
        expect(r.left, greaterThanOrEqualTo(0));
        expect(r.right, lessThanOrEqualTo(width + 1));
      }
    });

    for (final lang in [AppLang.en, AppLang.hi]) {
      for (final scale in [1.0, 1.3]) {
        testWidgets('four tabs fit a small phone: $lang at text size $scale',
            (tester) async {
          await PyqStore.instance.index();
          tester.view.physicalSize = const Size(320 * 3, 568 * 3);
          tester.view.devicePixelRatio = 3;
          addTearDown(tester.view.reset);
          tester.platformDispatcher.textScaleFactorTestValue = scale;
          addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
          final state = AppState();
          await state.load();
          state.setLang(lang);
          final purchases = PurchaseState(NoBilling());
          await purchases.load();
          await tester.pumpWidget(
              UkLearningApp(repo: repo, state: state, purchases: purchases));
          await tester.pumpAndSettle();
          await push(
              tester,
              ExamScreen(
                  exam:
                      repo.exams.firstWhere((e) => e.id == 'uksssc_graduate')));
          expect(find.byType(Tab), findsNWidgets(4));
          expect(tester.takeException(), isNull);
          for (var i = 0; i < 4; i++) {
            await tester.tap(find.byType(Tab).at(i));
            await tester.pumpAndSettle();
            expect(tester.takeException(), isNull);
          }
        });
      }
    }

    testWidgets('the tab label is in Hindi when the app is in Hindi',
        (tester) async {
      await PyqStore.instance.index();
      await open(tester, lang: AppLang.hi);
      await push(
          tester,
          ExamScreen(
              exam: repo.exams.firstWhere((e) => e.id == 'uksssc_graduate')));
      expect(find.text('पिछले वर्षों के प्रश्न'), findsOneWidget);
    });

    testWidgets(
        'the tab is there on the very first frame, before anything is read',
        (tester) async {
      await open(tester);
      PyqStore.instance = PyqStore.fromData(files); // nothing read yet
      await push(
          tester,
          ExamScreen(
              exam: repo.exams.firstWhere((e) => e.id == 'uksssc_graduate')));
      expect(find.byType(Tab), findsNWidgets(4));
      await tester.pumpAndSettle();
      expect(find.text('Patwari 2022'), findsNothing); // not opened yet
    });
  });

  group('practising a paper and getting the score', () {
    Future<AppState> startPaper(WidgetTester tester,
        {double height = 900}) async {
      await PyqStore.instance.index();
      final state = await open(tester, height: height);
      final info =
          (await PyqStore.instance.index()).firstWhere((p) => p.id == keyedId);
      await push(tester, PyqPaperScreen(info: info));
      return state;
    }

    testWidgets(
        'finish asks first, then shows marks with negative marking, '
        'and saves the best score', (tester) async {
      final state = await startPaper(tester);
      // Q1: right (b), Q2: wrong (d), Q3: left blank.
      await tester.tap(find.text('Dehradun'));
      await tester.pump();
      await tester.tap(find.text('Next'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Ramganga'));
      await tester.pump();
      await tester.tap(find.text('Next'));
      await tester.pumpAndSettle();
      expect(find.text('Highest peak'), findsOneWidget);

      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();
      expect(find.text('Finish this paper?'), findsOneWidget);
      expect(find.textContaining('answered 2 of 3'), findsOneWidget);

      // "Keep going" leaves the paper as it was.
      await tester.tap(find.text('Keep going'));
      await tester.pumpAndSettle();
      expect(find.byType(PyqResultScreen), findsNothing);

      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();

      expect(find.byType(PyqResultScreen), findsOneWidget);
      expect(find.text('0.75 out of 3'), findsOneWidget);
      expect(find.text('Accuracy 50%'), findsOneWidget);
      expect(find.text('Right'), findsOneWidget);
      expect(find.text('Wrong'), findsWidgets);
      expect(state.pyqBest(keyedId)!.marks, 0.75);
      expect(state.pyqLast(keyedId)!.correct, 1);
    });

    testWidgets(
        'the review marks the right answer and the wrong pick, and '
        'can show only wrong or skipped questions', (tester) async {
      await startPaper(tester,
          height: 3000); // tall, so every review tile is built
      await tester.tap(find.text('Dehradun'));
      await tester.pump();
      await tester.tap(find.text('Next'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Ramganga'));
      await tester.pump();
      await tester.tap(find.byTooltip('Finish and see score'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();

      expect(find.byIcon(Icons.check_circle), findsNWidgets(3));
      expect(find.byIcon(Icons.cancel), findsOneWidget);
      expect(find.text('Capital of Uttarakhand'), findsOneWidget);

      await tester.tap(find.widgetWithText(ChoiceChip, 'Wrong'));
      await tester.pumpAndSettle();
      expect(find.text('Longest river'), findsOneWidget);
      expect(find.text('Capital of Uttarakhand'), findsNothing);

      await tester.tap(find.widgetWithText(ChoiceChip, 'Not attempted'));
      await tester.pumpAndSettle();
      expect(find.text('Highest peak'), findsOneWidget);
      expect(find.text('Longest river'), findsNothing);
    });

    testWidgets(
        'a translated question shows a note in that language only, and '
        'the language toggle switches the text', (tester) async {
      await startPaper(tester);
      expect(find.text('Capital of Uttarakhand'), findsOneWidget);
      expect(find.byIcon(Icons.translate), findsNothing);

      await tester.tap(find.byType(PageLangToggle));
      await tester.pumpAndSettle();
      expect(find.text('हिंदी Capital of Uttarakhand'), findsOneWidget);
      expect(find.text('Capital of Uttarakhand'), findsNothing);
      expect(find.byIcon(Icons.translate), findsOneWidget);
      expect(find.textContaining('यह हिन्दी पाठ अनुवाद है'), findsOneWidget);

      await tester.tap(find.byType(PageLangToggle));
      await tester.pumpAndSettle();
      expect(find.text('Capital of Uttarakhand'), findsOneWidget);
      expect(find.byIcon(Icons.translate), findsNothing);
    });

    testWidgets('the same note is shown in the review of a translated question',
        (tester) async {
      await startPaper(tester, height: 3000);
      await tester.tap(find.byTooltip('Finish and see score'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();
      expect(find.byIcon(Icons.translate), findsNothing);
      await tester.tap(find.byType(PageLangToggle));
      await tester.pumpAndSettle();
      expect(find.byIcon(Icons.translate), findsOneWidget);
    });

    testWidgets('try again clears the answers and starts at question 1',
        (tester) async {
      final state = await startPaper(tester);
      await tester.tap(find.text('Dehradun'));
      await tester.pump();
      await tester.tap(find.byTooltip('Finish and see score'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();

      await tester.tap(find.text('Try again'));
      await tester.pumpAndSettle();
      expect(find.byType(PyqResultScreen), findsNothing);
      expect(state.pyqAnswers(keyedId), isEmpty);
      expect(find.text('Capital of Uttarakhand'), findsOneWidget);
      // The best score is kept for the list.
      expect(state.pyqBest(keyedId), isNotNull);
    });

    testWidgets('the best score is shown in the list and kept after a restart',
        (tester) async {
      final state = await startPaper(tester);
      await tester.tap(find.text('Dehradun'));
      await tester.pump();
      await tester.tap(find.byTooltip('Finish and see score'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Finish and see score').last);
      await tester.pumpAndSettle();
      expect(state.pyqBest(keyedId)!.marks, 1);

      final restarted = AppState();
      await restarted.load();
      expect(restarted.pyqBest(keyedId)!.marks, 1);
      expect(restarted.pyqBest(keyedId)!.maxMarks, 3);
    });

    test('a worse try does not replace the best score; a reset clears it',
        () async {
      final state = AppState();
      await state.load();
      const good =
          PyqScore(correct: 3, wrong: 0, unattempted: 0, marks: 3, maxMarks: 3);
      const bad = PyqScore(
          correct: 1, wrong: 2, unattempted: 0, marks: 0.5, maxMarks: 3);
      state.recordPyqScore('uksssc_graduate_2022_x', good);
      state.recordPyqScore('uksssc_graduate_2022_x', bad);
      expect(state.pyqBest('uksssc_graduate_2022_x')!.marks, 3);
      expect(state.pyqLast('uksssc_graduate_2022_x')!.marks, 0.5);
      state.resetExam('uksssc_graduate');
      expect(state.pyqBest('uksssc_graduate_2022_x'), isNull);
      expect(state.pyqLast('uksssc_graduate_2022_x'), isNull);
    });
  });
}
