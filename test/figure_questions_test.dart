import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/practice_screen.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/purchases.dart';
import 'package:uk_learning_app/widgets/option_tile.dart';
import 'package:uk_learning_app/widgets/question_figure.dart';

import 'test_helpers.dart';

/// Mock test questions that are asked with a figure, chart or table.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();
  final drawn = repo.questions.where((q) => q.hasFigure).toList();

  test('every offered set of a maths or reasoning paper has some', () {
    for (final e in repo.exams) {
      for (final p in e.papers.where((p) => !p.descriptive)) {
        final subjects = {for (final s in p.sections) ...s.subjects};
        if (!subjects.contains('maths') && !subjects.contains('reasoning')) {
          continue;
        }
        for (var k = 0; k < MockTestBuilder.uniqueSets(repo, e, p); k++) {
          final set = MockTestBuilder.build(repo, e, p, setIndex: k);
          expect(set.allQuestions.where((q) => q.hasFigure), isNotEmpty,
              reason: '${e.id}/${p.id} set ${k + 1}');
        }
      }
    }
  });

  test('no figure question is in the mocks of two papers', () {
    final owner = <String, String>{};
    final wanted = <String, int>{};
    for (final e in repo.exams) {
      for (final p in e.papers.where((p) => !p.descriptive)) {
        final key = '${e.id}/${p.id}';
        for (var k = 0; k < MockTestBuilder.uniqueSets(repo, e, p); k++) {
          final set = MockTestBuilder.build(repo, e, p, setIndex: k);
          for (final q in set.allQuestions.where((q) => q.hasFigure)) {
            expect(q.mock, key, reason: '${q.id} is reserved for ${q.mock}');
            expect(owner[q.id], isNull,
                reason: '${q.id}: ${owner[q.id]} and $key set ${k + 1}');
            owner[q.id] = '$key set ${k + 1}';
            wanted[key] = (wanted[key] ?? 0) + 1;
          }
        }
      }
    }
    // Every question reserved for a paper is asked there.
    expect(owner.length, drawn.length);
    for (final q in drawn) {
      expect(owner, contains(q.id), reason: '${q.mock} never asks ${q.id}');
    }
  });

  test('questions kept for mock tests stay out of practice', () {
    final kept = drawn.where((q) => q.mockOnly).toList();
    expect(kept, isNotEmpty);
    final practice = {
      for (final q in repo.questionsFor(['maths', 'reasoning'])) q.id
    };
    expect(kept.where((q) => practice.contains(q.id)), isEmpty);
    for (var day = 0; day < 60; day++) {
      final today =
          repo.dailyQuestions(DateTime(2027).add(Duration(days: day)));
      expect(today.where((q) => q.mockOnly), isEmpty);
    }
  });

  test('figures that are options are four different drawings', () {
    final questions = drawn.where((q) => q.optionFigures != null).toList();
    expect(questions, isNotEmpty);
    for (final q in questions) {
      expect(q.optionFigures!.map((f) => '${f!.shapes}').toSet(), hasLength(4),
          reason: q.id);
      expect([
        for (final o in q.options) o.en
      ], [
        'Figure A',
        'Figure B',
        'Figure C',
        'Figure D'
      ], reason: q.id);
    }
  });

  test('every figure and table can be read', () {
    for (final q in drawn) {
      for (final f in [q.figure, ...?q.optionFigures]) {
        if (f == null) continue;
        expect(f.shapes, isNotEmpty, reason: q.id);
        expect(f.width, inInclusiveRange(10, 420), reason: q.id);
        expect(f.height, inInclusiveRange(10, 420), reason: q.id);
      }
      expect(q.table?.rows.length ?? 3, greaterThanOrEqualTo(3), reason: q.id);
    }
  });

  // One of each way a figure can appear, on a narrow phone with large text.
  testWidgets('they can be answered on a small screen', (tester) async {
    tester.view.physicalSize = const Size(320 * 2, 640 * 2);
    tester.view.devicePixelRatio = 2;
    tester.platformDispatcher.textScaleFactorTestValue = 1.6;
    addTearDown(tester.view.reset);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
    final picked = [
      drawn.firstWhere((q) => q.figure != null && q.optionFigures == null),
      drawn.firstWhere((q) => q.table != null),
      drawn.firstWhere((q) => q.figure != null && q.optionFigures != null),
      drawn.lastWhere((q) => q.area == 'm_di' && q.figure != null),
    ];
    final state = AppState();
    await state.load();
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await tester.pumpWidget(
        UkLearningApp(repo: repo, state: state, purchases: purchases));
    await tester.pumpAndSettle();
    for (final lang in AppLang.values) {
      state.setLang(lang);
      for (final Question q in picked) {
        final navigator =
            tester.state<NavigatorState>(find.byType(Navigator).first);
        navigator.push(MaterialPageRoute<void>(
            builder: (_) => PracticeScreen.custom(
                questions: [q], mode: PracticeMode.subject)));
        await tester.pumpAndSettle();
        expect(find.byType(QuestionBody), findsOneWidget);
        final answer = find
            .byWidgetPredicate((w) => w is OptionTile && w.index == q.answer);
        await tester.scrollUntilVisible(answer, 150,
            scrollable: find.byType(Scrollable).first);
        await tester.ensureVisible(answer);
        await tester.pumpAndSettle();
        await tester.tap(answer);
        await tester.pumpAndSettle();
        expect(tester.takeException(), isNull, reason: '${q.id} $lang');
        navigator.pop();
        await tester.pumpAndSettle();
      }
    }
  });
}
