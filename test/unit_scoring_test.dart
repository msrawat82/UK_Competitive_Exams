import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:uk_learning_app/cloud/cloud_service.dart';
import 'package:uk_learning_app/data/content_repository.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/state/purchases.dart';

import 'test_helpers.dart';

/// Unit, boundary-value and negative tests for mock-test building, scoring,
/// verdicts, ranks and the paywall rule.
void main() {
  final repo = loadRepoFromDisk();
  Exam exam(String id) => repo.exams.firstWhere((e) => e.id == id);
  MockTest build(String examId, {int paper = 0, int set = 0}) {
    final e = exam(examId);
    return MockTestBuilder.build(repo, e, e.papers[paper], setIndex: set);
  }

  /// Answers every question the same way: [correct] right, [wrong] wrong and
  /// the rest unanswered, spread in test order.
  TestResult sit(MockTest t, {int correct = 0, int wrong = 0}) {
    final qs = t.allQuestions;
    final answers = <String, int>{};
    for (var i = 0; i < correct; i++) {
      answers[qs[i].id] = qs[i].answer;
    }
    for (var i = correct; i < correct + wrong; i++) {
      answers[qs[i].id] = (qs[i].answer + 1) % qs[i].options.length;
    }
    return TestResult.evaluate(t, answers, timeTakenSeconds: 100);
  }

  group('scoring (boundary values)', () {
    test('nothing answered scores 0 and everything is unanswered', () {
      final t = build('utet');
      final r = sit(t);
      expect(r.score, 0);
      expect(r.correct, 0);
      expect(r.wrong, 0);
      expect(r.unanswered, t.questionCount);
      expect(r.accuracy, 0); // no division by zero
    });

    test('every answer right scores the maximum', () {
      final t = build('utet');
      final r = sit(t, correct: t.questionCount);
      expect(r.score, r.maxScore);
      expect(r.maxScore, t.maxMarks);
      expect(r.accuracy, 1);
      expect(r.unanswered, 0);
    });

    test('every answer wrong loses the negative-marking share of the maximum',
        () {
      final t = build('ssc_gd'); // negative marking paper
      final r = sit(t, wrong: t.questionCount);
      expect(t.paper.negativeMarking, greaterThan(0));
      expect(r.score, closeTo(-r.maxScore * t.paper.negativeMarking, 1e-9));
      expect(r.score, lessThan(0));
      expect(r.accuracy, 0);
    });

    test('a paper without negative marking never goes below zero', () {
      final e = repo.exams
          .firstWhere((e) => e.papers.any((p) => p.negativeMarking == 0));
      final p = e.papers.firstWhere((p) => p.negativeMarking == 0);
      final t = MockTestBuilder.build(repo, e, p);
      final r = sit(t, wrong: t.questionCount);
      expect(r.score, 0);
    });

    test('one question: first (0), last (n-1) and one past the end', () {
      final t = build('utet');
      final first = sit(t, correct: 1);
      expect(first.correct, 1);
      final last = TestResult.evaluate(
          t, {t.allQuestions.last.id: t.allQuestions.last.answer},
          timeTakenSeconds: 1);
      expect(last.correct, 1);
      // An answer for a question that is not in this test is ignored.
      final stray =
          TestResult.evaluate(t, {'does-not-exist': 0}, timeTakenSeconds: 1);
      expect(stray.correct + stray.wrong, 0);
      expect(stray.unanswered, t.questionCount);
    });

    test('an out-of-range option index counts as wrong, not a crash', () {
      final t = build('utet');
      final q = t.allQuestions.first;
      final r = TestResult.evaluate(t, {q.id: 99}, timeTakenSeconds: 1);
      expect(r.wrong, 1);
      final negative = TestResult.evaluate(t, {q.id: -1}, timeTakenSeconds: 1);
      expect(negative.wrong, 1);
    });

    test('counts always add up to the number of questions', () {
      for (final id in ['utet', 'ssc_gd', 'ukpsc_upper_pcs']) {
        final t = build(id);
        for (final (c, w) in [(0, 0), (3, 2), (t.questionCount, 0), (0, 5)]) {
          final r = sit(t, correct: c, wrong: w);
          expect(r.correct + r.wrong + r.unanswered, t.questionCount);
        }
      }
    });

    test('time taken is recorded as given, including zero', () {
      final t = build('utet');
      expect(
          TestResult.evaluate(t, {}, timeTakenSeconds: 0).timeTakenSeconds, 0);
    });
  });

  group('verdict at the pass mark (boundary values)', () {
    test('a score exactly at the minimum passes; just below fails', () {
      final t = build('utet');
      final rule = t.paper.scoring;
      expect(rule.hasMinimum, isTrue);
      final percent = rule.percentFor(ReservationCategory.ur)!;
      final needed = t.maxMarks * percent / 100;
      final atMark = sit(t,
          correct: (needed / (t.sections.first.marksPerQuestion)).ceil());
      expect(atMark.verdictFor(ReservationCategory.ur).passed, isTrue);
      final below = sit(t,
          correct: (needed / t.sections.first.marksPerQuestion).ceil() - 1);
      expect(below.verdictFor(ReservationCategory.ur).passed, isFalse);
    });

    test('a merit-only paper has no pass/fail', () {
      final e = repo.exams
          .firstWhere((e) => e.papers.any((p) => !p.scoring.hasMinimum));
      final p = e.papers.firstWhere((p) => !p.scoring.hasMinimum);
      final r = sit(MockTestBuilder.build(repo, e, p), correct: 5);
      final v = r.verdictFor(ReservationCategory.ur);
      expect(v.passed, isNull);
      expect(v.requiredMarks, isNull);
    });

    test('every category resolves to a pass mark for every paper', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          for (final c in ReservationCategory.values) {
            if (p.scoring.hasMinimum) {
              expect(p.scoring.percentFor(c), isNotNull,
                  reason: '${e.id}/${p.id}/$c');
            }
          }
        }
      }
    });
  });

  group('building a mock test (boundary values)', () {
    test('set 0, 1, 19 build; 20, 21 and a negative index wrap or stay valid',
        () {
      final e = exam('uksssc_graduate');
      final p = e.papers.first;
      final base = MockTestBuilder.build(repo, e, p);
      for (final set in [0, 1, 19, 20, 21, 39, 40, -1, -20, 1000]) {
        final t = MockTestBuilder.build(repo, e, p, setIndex: set);
        expect(t.questionCount, base.questionCount, reason: 'set $set');
        final ids = t.allQuestions.map((q) => q.id).toList();
        expect(ids.toSet().length, ids.length,
            reason: 'duplicates in set $set');
      }
    });

    test('the same set is identical on every build (stable across devices)',
        () {
      final a = build('uksssc_graduate', set: 7);
      final b = build('uksssc_graduate', set: 7);
      expect(a.allQuestions.map((q) => q.id), b.allQuestions.map((q) => q.id));
      expect(a.durationSeconds, b.durationSeconds);
    });

    test('different sets differ', () {
      final a = build('uksssc_graduate', set: 0);
      final b = build('uksssc_graduate', set: 1);
      expect(a.allQuestions.map((q) => q.id).toList(),
          isNot(b.allQuestions.map((q) => q.id).toList()));
    });

    test('every paper of every exam builds a full set with full time', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          if (p.sections.isEmpty) continue;
          final t = MockTestBuilder.build(repo, e, p);
          expect(t.isSample, isFalse, reason: '${e.id}/${p.id}');
          expect(t.questionCount, p.totalQuestions, reason: '${e.id}/${p.id}');
          expect(t.durationSeconds, p.durationMinutes * 60,
              reason: '${e.id}/${p.id}');
        }
      }
    });

    test('sectionAt handles the first, last and an out-of-range index', () {
      final t = build('uksssc_graduate');
      expect(t.sectionAt(0), t.sections.first);
      expect(t.sectionAt(t.questionCount - 1), t.sections.last);
      expect(t.sectionAt(t.questionCount + 50), t.sections.last);
    });

    test('an empty bank gives an empty test with zero time, not an error', () {
      final empty = ContentRepository.fromJsonStrings(
        examsJson: '[]',
        subjectsJson: '[]',
        questionFiles: const [],
      );
      expect(empty.questions, isEmpty);
      final e = exam('utet');
      final t = MockTestBuilder.build(empty, e, e.papers.first);
      expect(t.questionCount, 0);
      expect(t.durationSeconds, 0);
      expect(t.maxMarks, 0);
      expect(t.isSample, isTrue);
    });

    test('a short bank scales the time down, never below 5 minutes', () {
      ContentRepository tiny(int n) => ContentRepository.fromJsonStrings(
            examsJson: File('assets/content/exams.json').readAsStringSync(),
            subjectsJson:
                File('assets/content/subjects.json').readAsStringSync(),
            questionFiles: [
              jsonEncode([
                for (var i = 0; i < n; i++)
                  {
                    'id': 'tiny$i',
                    'subject': 'pedagogy',
                    'q': {'en': 'Q$i', 'hi': 'प्रश्न$i'},
                    'options': ['a', 'b', 'c', 'd'],
                    'answer': 0,
                    'explanation': 'e',
                  }
              ])
            ],
          );
      final e = exam('utet');
      final p = e.papers.first; // 150 questions, 150 minutes
      final one = MockTestBuilder.build(tiny(1), e, p);
      expect(one.questionCount, 1);
      expect(one.durationSeconds, 300); // floor of 5 minutes
      expect(one.isSample, isTrue);
      final ten = MockTestBuilder.build(tiny(10), e, p);
      expect(ten.questionCount, 10);
      expect(ten.durationSeconds, 600); // 10/150 of 150 min = 10 min
      expect(MockTestBuilder.availableCount(tiny(10), p), 10);
      expect(MockTestBuilder.uniqueSets(tiny(10), e, p), 1);
    });

    test('uniqueSets is between 1 and 20 and matches the real overlap', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          final n = MockTestBuilder.uniqueSets(repo, e, p);
          expect(n, inInclusiveRange(1, MockTestBuilder.setCount));
          final seen = <String>{};
          for (var s = 0; s < n; s++) {
            for (final q in MockTestBuilder.build(repo, e, p, setIndex: s)
                .allQuestions) {
              expect(seen.add(q.id), isTrue,
                  reason: '${e.id}/${p.id} repeats a question in set $s');
            }
          }
        }
      }
    });
  });

  group('rank maths (boundary values)', () {
    RankResult rank(int rank, int total) => RankResult(
        rank: rank,
        total: total,
        myScore: 1,
        top: const [],
        firstAttempt: true);

    test('alone on the board: better than 100%, no division by zero', () {
      expect(rank(1, 1).betterThanPercent, 100);
    });

    test('first of 2 is 100%, last of 2 is 0%', () {
      expect(rank(1, 2).betterThanPercent, 100);
      expect(rank(2, 2).betterThanPercent, 0);
    });

    test('middle and large boards round sensibly', () {
      expect(rank(2, 3).betterThanPercent, 50);
      expect(rank(1, 1000).betterThanPercent, 100);
      expect(rank(1000, 1000).betterThanPercent, 0);
      expect(rank(500, 1000).betterThanPercent, inInclusiveRange(49, 51));
    });

    test('board id and topic names are stable', () {
      expect(boardIdFor('utet', 'paper1', 0), 'utet__paper1__s1');
      expect(boardIdFor('utet', 'paper1', 19), 'utet__paper1__s20');
      expect(examTopic('utet'), 'exam_utet');
      expect(alertTopics({}), {'all'});
      expect(alertTopics({'a', 'b'}), {'all', 'exam_a', 'exam_b'});
    });

    test('with no online service, every online call fails or is empty',
        () async {
      final none = NoCloud();
      expect(none.available, isFalse);
      await expectLater(
          none.submitScore(
              boardId: 'x', name: 'n', score: 1, maxScore: 2, seconds: 3),
          throwsA(isA<StateError>()));
      await expectLater(none.currentRank('x'), throwsA(isA<StateError>()));
      expect(await none.notices(), isEmpty);
      expect(await none.enableNotifications(), isFalse);
      await none.setTopics({'all'});
      expect(await none.watchNotices().isEmpty, isTrue);
    });
  });

  group('paywall rule (boundary values)', () {
    test('only sets 1 and 2 are free: index 1 free, index 2 locked', () {
      expect(AccessPolicy.isFreeSet(0), isTrue);
      expect(AccessPolicy.isFreeSet(1), isTrue);
      expect(AccessPolicy.isFreeSet(2), isFalse);
      expect(AccessPolicy.isFreeSet(19), isFalse);
    });

    test('a negative index counts as free; an exam pack is per exam', () {
      expect(AccessPolicy.isFreeSet(-1), isTrue);
      expect(AccessPolicy.examProduct('utet'), 'exam_utet');
      expect(AccessPolicy.examProduct('utet'),
          isNot(AccessPolicy.examProduct('ssc_gd')));
    });
  });
}
