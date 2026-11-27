import 'package:flutter_test/flutter_test.dart';
import 'package:uk_learning_app/data/adaptive.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/data/models.dart';

import 'test_helpers.dart';

void main() {
  final repo = loadRepoFromDisk();

  group('content', () {
    test('loads all exam modules and subjects', () {
      expect(repo.exams.length, greaterThanOrEqualTo(15));
      expect(repo.subjects, isNotEmpty);
      expect(repo.questions, isNotEmpty);
    });

    test('every exam section uses known subjects, each only once per paper',
        () {
      for (final exam in repo.exams) {
        for (final paper in exam.papers) {
          final seen = <String>{};
          for (final section in paper.sections) {
            for (final id in section.subjects) {
              expect(repo.subjects.containsKey(id), isTrue,
                  reason: '${exam.id}/${paper.id}: $id');
              expect(seen.add(id), isTrue,
                  reason: '${exam.id}/${paper.id}: $id repeated');
            }
          }
        }
      }
    });

    test('questions are well formed', () {
      final ids = <String>{};
      for (final q in repo.questions) {
        expect(ids.add(q.id), isTrue, reason: 'duplicate id ${q.id}');
        expect(q.options.length, 4, reason: q.id);
        expect(q.answer, inInclusiveRange(0, q.options.length - 1),
            reason: q.id);
        expect(q.text.en, isNotEmpty, reason: q.id);
        expect(q.text.hi, isNotEmpty, reason: q.id);
        expect(repo.subjects.containsKey(q.subject), isTrue, reason: q.id);
      }
    });

    test(
        'BSF, CRPF, SSC CPO and UPSC CAPF modules exist; every exam has a career path',
        () {
      final ids = repo.exams.map((e) => e.id).toSet();
      expect(
          ids,
          containsAll(
              ['bsf_constable', 'crpf_constable', 'ssc_cpo', 'upsc_capf_ac']));
      for (final exam in repo.exams) {
        expect(exam.career.en, isNotEmpty, reason: exam.id);
        expect(exam.career.hi, isNotEmpty, reason: exam.id);
      }
      final capf =
          repo.exams.firstWhere((e) => e.id == 'upsc_capf_ac').papers.first;
      expect(capf.totalQuestions, 125);
      expect(capf.totalMarks, 250);
      expect(capf.penaltyPerWrong, closeTo(2 / 3, 1e-3));
      expect(
          repo.exams
              .firstWhere((e) => e.id == 'ssc_cpo')
              .papers
              .first
              .totalQuestions,
          200);
    });

    test('SSC CPO Paper 2 is 200 English questions with category-wise minimums',
        () {
      final paper = repo.exams.firstWhere((e) => e.id == 'ssc_cpo').papers[1];
      expect(paper.totalQuestions, 200);
      expect(paper.sections.single.subjects, ['english']);
      expect(paper.penaltyPerWrong, closeTo(0.25, 1e-9));
      expect(paper.scoring.isCategoryWise, isTrue);
    });

    test('UPSC CAPF Paper II has 20 writing sets of 200 marks each', () {
      final exam = repo.exams.firstWhere((e) => e.id == 'upsc_capf_ac');
      final paper = exam.papers[1];
      expect(paper.descriptive, isTrue);
      expect(paper.totalMarks, 200);
      final sets = repo.writingSetsFor(exam, paper);
      expect(sets.length, 20);
      for (final set in sets) {
        expect(set.maxMarks, 200, reason: 'set ${set.number}');
        final essays = set.tasks.where((t) => t.kind == 'essay').toList();
        expect(essays.length, 2);
        for (final e in essays) {
          expect(e.choices.length, 3);
          expect(e.choices.map((c) => c.topic.en).toSet().length, 3);
        }
        for (final t in set.tasks) {
          expect(t.prompt.en, isNotEmpty);
          expect(t.model.en.isNotEmpty || t.choices.isNotEmpty, isTrue);
        }
      }
      // Sets differ: no two sets have the same report and counter-argument.
      final combos = sets
          .map((s) => '${s.tasks[2].prompt.en}|${s.tasks[3].prompt.en}')
          .toSet();
      expect(combos.length, 20);
    });

    test('daily questions are fixed per date and differ between dates', () {
      final a = repo.dailyQuestions(DateTime(2026, 11, 10));
      final b = repo.dailyQuestions(DateTime(2026, 11, 10));
      final c = repo.dailyQuestions(DateTime(2026, 11, 11));
      expect(a.length, 10);
      expect(a.map((q) => q.id).toSet().length, 10);
      expect(a.map((q) => q.id), b.map((q) => q.id));
      expect(
          a
              .map((q) => q.id)
              .toSet()
              .intersection(c.map((q) => q.id).toSet())
              .length,
          lessThan(10));
      expect(a.map((q) => q.subject).toSet().length, greaterThanOrEqualTo(5));
    });

    test('category-wise pass marks only where they really differ', () {
      bool byCategory(String id) =>
          repo.exams.firstWhere((e) => e.id == id).hasCategoryRules;
      expect(byCategory('agniveer_gd'),
          isFalse); // no caste reservation in the Army
      expect(byCategory('ukpsc_upper_pcs'),
          isFalse); // CSAT 33% for all, Paper I merit
      expect(byCategory('uksssc_graduate'), isTrue);
      expect(byCategory('itbp_constable'), isTrue);
      expect(byCategory('ssc_cpo'), isTrue);
      expect(byCategory('upsc_capf_ac'), isFalse);
    });

    test('every generated question area has a name, in both languages', () {
      for (final q in repo.questions.where((q) => q.area != null)) {
        final name = repo.areaNames[q.area];
        expect(name, isNotNull, reason: '${q.id}: ${q.area}');
        expect(name!.en, isNotEmpty);
        expect(name.hi, isNotEmpty);
      }
      expect(repo.questions.where((q) => q.area != null).length,
          greaterThan(4000));
    });

    test('every area links to a study topic that exists', () {
      for (final area in repo.areaNames.keys) {
        expect(repo.areaTopics[area], isNotNull, reason: area);
      }
      for (final q in repo.questions.where((q) => q.area != null)) {
        expect(repo.topicFor(q), isNotNull, reason: '${q.id}: ${q.area}');
      }
    });

    test('"why wrong" reasons line up with the options', () {
      final withWhy = repo.questions.where((q) => q.why != null).toList();
      expect(withWhy.length, greaterThan(1500));
      for (final q in withWhy) {
        expect(q.why!.length, q.options.length, reason: q.id);
        expect(q.why![q.answer], isNull, reason: q.id);
        for (var i = 0; i < q.options.length; i++) {
          final w = q.whyNot(i);
          if (w == null) continue;
          expect(w.en, isNotEmpty, reason: q.id);
          // A reason never describes the right answer.
          expect(
              w.en.contains(q.options[q.answer].en) &&
                  !w.en.contains(q.options[i].en),
              isFalse,
              reason: '${q.id} option $i');
        }
      }
    });

    test('all 13 districts have a profile and their own questions', () {
      expect(repo.districts.length, 13);
      for (final d in repo.districts) {
        expect(d.stats, isNotEmpty, reason: d.id);
        expect(d.facts, isNotEmpty, reason: d.id);
        expect(repo.districtQuestions(d.id).length, greaterThanOrEqualTo(20),
            reason: d.id);
      }
    });

    test('state map has every district, each label inside its outline', () {
      bool inside((double, double) p, List<(double, double)> poly) {
        var c = false;
        for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) {
          final (xi, yi) = poly[i];
          final (xj, yj) = poly[j];
          if ((yi > p.$2) != (yj > p.$2) &&
              p.$1 < (xj - xi) * (p.$2 - yi) / (yj - yi) + xi) {
            c = !c;
          }
        }
        return c;
      }

      expect(repo.stateMap.shapes.keys.toSet(),
          repo.districts.map((d) => d.id).toSet());
      for (final e in repo.stateMap.shapes.entries) {
        expect(inside(e.value.label, e.value.points), isTrue, reason: e.key);
      }
    });

    test('every exam links to its official recruiting body', () {
      for (final e in repo.exams) {
        final body = repo.officialLinks.forExam(e.id);
        expect(body, isNotNull, reason: e.id);
        for (final l in body!.links) {
          expect(l.url.startsWith('https://'), isTrue, reason: l.url);
          expect(l.url.contains(' '), isFalse, reason: l.url);
        }
      }
    });

    test('current-affairs capsule has items and questions', () {
      expect(repo.currentAffairs.asOf.isEmpty, isFalse);
      expect(repo.currentAffairs.sections, isNotEmpty);
      expect(repo.questions.where((q) => q.area == 'u_current').length,
          greaterThanOrEqualTo(15));
    });

    test('every diagram belongs to a study topic that exists', () {
      expect(repo.diagrams.length, greaterThanOrEqualTo(25));
      for (final d in repo.diagrams) {
        final parts = d.topic.split('/');
        final subject = repo.subjects[parts.first];
        expect(subject, isNotNull, reason: d.id);
        expect(subject!.topics.any((t) => t.id == parts[1]), isTrue,
            reason: d.id);
        expect(d.items, isNotEmpty, reason: d.id);
      }
    });

    test('every subject has notes and questions', () {
      for (final subject in repo.subjects.values) {
        expect(subject.topics, isNotEmpty, reason: subject.id);
        expect(repo.questionsFor([subject.id]), isNotEmpty, reason: subject.id);
      }
    });
  });

  group('mock tests', () {
    test('build without duplicates and within section limits', () {
      for (final exam in repo.exams) {
        for (final paper in exam.papers.where((p) => !p.descriptive)) {
          final mock = MockTestBuilder.build(repo, exam, paper, setIndex: 1);
          final ids = mock.allQuestions.map((q) => q.id).toList();
          expect(ids.toSet().length, ids.length,
              reason: '${exam.id}/${paper.id}');
          expect(
              mock.questionCount, MockTestBuilder.availableCount(repo, paper));
          expect(mock.questionCount, greaterThan(0));
          expect(mock.durationSeconds,
              inInclusiveRange(1, paper.durationMinutes * 60));
          for (final s in mock.sections) {
            expect(s.questions.length, lessThanOrEqualTo(s.targetCount));
          }
        }
      }
    });

    test('scoring applies negative marking', () {
      final exam = repo.exams.firstWhere((e) => e.id == 'agniveer_gd');
      final paper = exam.papers.first;
      final mock = MockTestBuilder.build(repo, exam, paper, setIndex: 2);

      final allRight = {for (final q in mock.allQuestions) q.id: q.answer};
      final best = TestResult.evaluate(mock, allRight, timeTakenSeconds: 10);
      expect(best.score, closeTo(mock.maxMarks, 1e-9));
      expect(best.correct, mock.questionCount);
      expect(best.accuracy, 1);

      final allWrong = {
        for (final q in mock.allQuestions) q.id: (q.answer + 1) % 4
      };
      final worst = TestResult.evaluate(mock, allWrong, timeTakenSeconds: 10);
      // Agniveer CEE: 2 marks per question, 0.5 deducted per wrong answer.
      expect(worst.score, closeTo(-0.5 * mock.questionCount, 1e-9));

      final none = TestResult.evaluate(mock, {}, timeTakenSeconds: 0);
      expect(none.score, 0);
      expect(none.unanswered, mock.questionCount);
    });

    test('every mock paper has the real number of questions and full time', () {
      for (final exam in repo.exams) {
        for (final paper in exam.papers.where((p) => !p.descriptive)) {
          final mock = MockTestBuilder.build(repo, exam, paper, setIndex: 4);
          expect(mock.questionCount, paper.totalQuestions,
              reason: '${exam.id}/${paper.id}');
          expect(mock.isSample, isFalse, reason: '${exam.id}/${paper.id}');
          expect(mock.durationSeconds, paper.durationMinutes * 60,
              reason: '${exam.id}/${paper.id}');
          expect(mock.maxMarks, closeTo(paper.totalMarks, 1e-9),
              reason: '${exam.id}/${paper.id}');
        }
      }
    });

    test('marks lost per wrong answer match each exam', () {
      double penalty(String examId, [int paper = 0]) => repo.exams
          .firstWhere((e) => e.id == examId)
          .papers[paper]
          .penaltyPerWrong;
      expect(penalty('uksssc_graduate'), closeTo(0.25, 1e-9));
      expect(penalty('ukpsc_upper_pcs', 1), closeTo(0.375, 1e-9)); // 1/4 of 1.5
      expect(penalty('agniveer_gd'), closeTo(0.5, 1e-9));
      expect(penalty('ssc_gd'), closeTo(0.25, 1e-9));
      expect(penalty('ssc_cgl'), closeTo(0.5, 1e-9));
      expect(penalty('rrb_ntpc'), closeTo(1 / 3, 1e-3));
      expect(penalty('utet'), 0);
      expect(penalty('itbp_constable'), 0);
    });

    test('category-wise verdicts follow the real qualifying rules', () {
      TestResult resultWithCorrect(String examId, int paperIndex, int correct) {
        final exam = repo.exams.firstWhere((e) => e.id == examId);
        final mock = MockTestBuilder.build(repo, exam, exam.papers[paperIndex],
            setIndex: 5);
        final answers = {
          for (final q in mock.allQuestions.take(correct)) q.id: q.answer,
        };
        return TestResult.evaluate(mock, answers, timeTakenSeconds: 60);
      }

      // UTET: General 60% (90/150), OBC 50% (75), SC/ST 40% (60).
      final utet = resultWithCorrect('utet', 0, 75);
      expect(utet.score, 75);
      expect(utet.verdictFor(ReservationCategory.ur).passed, isFalse);
      expect(utet.verdictFor(ReservationCategory.obc).passed, isTrue);
      expect(utet.verdictFor(ReservationCategory.sc).passed, isTrue);
      expect(utet.verdictFor(ReservationCategory.ur).requiredMarks,
          closeTo(90, 1e-9));

      // UKPSC CSAT: qualifying at 33% of 150 = 49.5 marks (1.5 per question).
      expect(
          resultWithCorrect('ukpsc_upper_pcs', 1, 33)
              .verdictFor(ReservationCategory.ur)
              .passed,
          isTrue);
      expect(
          resultWithCorrect('ukpsc_upper_pcs', 1, 32)
              .verdictFor(ReservationCategory.ur)
              .passed,
          isFalse);

      // UKPSC GS Paper I is merit-only: no pass/fail.
      expect(
          resultWithCorrect('ukpsc_upper_pcs', 0, 100)
              .verdictFor(ReservationCategory.ur)
              .passed,
          isNull);

      // UKSSSC: 45% General, 35% SC/ST.
      final uksssc = resultWithCorrect('uksssc_graduate', 0, 40);
      expect(uksssc.verdictFor(ReservationCategory.ur).passed, isFalse);
      expect(uksssc.verdictFor(ReservationCategory.st).passed, isTrue);

      // SSC GD: 2 marks each; UR needs 30% of 160 = 48.
      expect(
          resultWithCorrect('ssc_gd', 0, 24)
              .verdictFor(ReservationCategory.ur)
              .passed,
          isTrue);
      expect(
          resultWithCorrect('ssc_gd', 0, 23)
              .verdictFor(ReservationCategory.ur)
              .passed,
          isFalse);
      expect(
          resultWithCorrect('ssc_gd', 0, 20)
              .verdictFor(ReservationCategory.obc)
              .passed,
          isTrue);
    });

    test(
        '20 sets per paper: same set is stable, consecutive sets do not repeat questions',
        () {
      for (final exam in repo.exams) {
        for (final paper in exam.papers.where((p) => !p.descriptive)) {
          final unique = MockTestBuilder.uniqueSets(repo, exam, paper);
          expect(unique, greaterThanOrEqualTo(1));
          final first = MockTestBuilder.build(repo, exam, paper)
              .allQuestions
              .map((q) => q.id)
              .toList();
          final again = MockTestBuilder.build(repo, exam, paper)
              .allQuestions
              .map((q) => q.id)
              .toList();
          expect(first, again, reason: '${exam.id}/${paper.id}');
          if (unique >= 2) {
            final second = MockTestBuilder.build(repo, exam, paper, setIndex: 1)
                .allQuestions
                .map((q) => q.id)
                .toSet();
            expect(second.intersection(first.toSet()), isEmpty,
                reason: '${exam.id}/${paper.id}');
          }
          final last = MockTestBuilder.build(repo, exam, paper,
              setIndex: MockTestBuilder.setCount - 1);
          expect(last.questionCount, paper.totalQuestions,
              reason: '${exam.id}/${paper.id}');
        }
      }
      final cpo2 = repo.exams.firstWhere((e) => e.id == 'ssc_cpo').papers[1];
      expect(
          MockTestBuilder.uniqueSets(
              repo, repo.exams.firstWhere((e) => e.id == 'ssc_cpo'), cpo2),
          greaterThanOrEqualTo(5));
    });

    test('offered sets never share a question, for every paper', () {
      for (final exam in repo.exams) {
        for (final paper in exam.papers.where((p) => !p.descriptive)) {
          final ready = MockTestBuilder.uniqueSets(repo, exam, paper);
          final seen = <String>{};
          for (var k = 0; k < ready; k++) {
            final ids = MockTestBuilder.build(repo, exam, paper, setIndex: k)
                .allQuestions
                .map((q) => q.id);
            for (final id in ids) {
              expect(seen.add(id), isTrue,
                  reason:
                      '${exam.id}/${paper.id}: $id repeats in set ${k + 1}');
            }
          }
        }
      }
    });

    test('sectionAt maps question index to its section', () {
      final exam = repo.exams.first;
      final mock =
          MockTestBuilder.build(repo, exam, exam.papers.first, setIndex: 3);
      var index = 0;
      for (final section in mock.sections) {
        for (var i = 0; i < section.questions.length; i++) {
          expect(identical(mock.sectionAt(index), section), isTrue);
          index++;
        }
      }
    });
  });

  group('weak areas and adaptive practice', () {
    test('weakest area is ranked first and needs enough answers', () {
      final state = AppState();
      final pct = repo.questions.firstWhere((q) => q.area == 'm_percentage');
      final work = repo.questions.firstWhere((q) => q.area == 'm_work');
      final speed = repo.questions.firstWhere((q) => q.area == 'm_speed');
      for (var i = 0; i < 6; i++) {
        state.recordStat(pct, i < 5); // 5 of 6
        state.recordStat(work, i < 2); // 2 of 6
      }
      for (var i = 0; i < 3; i++) {
        state.recordStat(speed, false); // too few answers to judge
      }
      final weak = weakestAreas(state);
      expect(weak.map((r) => r.area), ['m_work', 'm_percentage']);
      expect(weak.first.attempted, 6);
      expect(weak.first.label(repo).en, 'Time & Work');
    });

    test('adaptive set comes from weak areas, wrong answers first', () {
      final state = AppState();
      final work = repo.questions.where((q) => q.area == 'm_work').toList();
      for (var i = 0; i < 6; i++) {
        state.recordStat(work[i], false);
      }
      state.recordAnswers({work[2].id: false});
      final set = adaptiveQuestions(repo, state, count: 10);
      expect(set.length, 10);
      expect(set.every((q) => q.area == 'm_work'), isTrue);
      expect(set.first.id, work[2].id); // the saved mistake leads
      expect(set.map((q) => q.id).toSet().length, 10);
      // Nothing answered yet means nothing to target.
      expect(adaptiveQuestions(repo, AppState()), isEmpty);
    });

    test('readiness needs enough answers and counts only the exam subjects',
        () {
      final state = AppState();
      final exam = repo.exams.firstWhere((e) => e.id == 'utet');
      final maths = repo.questions
          .firstWhere((q) => q.subject == 'maths' && q.area != null);
      expect(readiness(repo, state), isEmpty);
      for (var i = 0; i < 25; i++) {
        state.recordStat(maths, i < 20);
      }
      final rows = readiness(repo, state);
      final utet = rows.firstWhere((r) => r.exam.id == exam.id);
      expect(utet.attempted, 25);
      expect(utet.accuracy, closeTo(0.8, 1e-9));
      expect(rows.where((r) => !r.exam.subjectIds.contains('maths')), isEmpty);
    });
  });
}
