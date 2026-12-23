import 'dart:math';

import 'content_repository.dart';
import 'models.dart';

class MockSection {
  const MockSection({
    required this.title,
    required this.questions,
    required this.marksPerQuestion,
    required this.targetCount,
  });

  final LText title;
  final List<Question> questions;
  final double marksPerQuestion;

  /// Number of questions this section has in the real exam.
  final int targetCount;
}

/// A mock test assembled from the question bank following an exam paper's
/// section pattern.
class MockTest {
  MockTest({
    required this.exam,
    required this.paper,
    required this.sections,
    required this.durationSeconds,
    this.setIndex = 0,
  }) : allQuestions = [for (final s in sections) ...s.questions];

  final Exam exam;
  final ExamPaper paper;

  /// Which of the [MockTestBuilder.setCount] sets this is (0-based).
  final int setIndex;
  final List<MockSection> sections;
  final int durationSeconds;
  final List<Question> allQuestions;

  int get questionCount => allQuestions.length;

  /// True when the bank has fewer questions than the real paper.
  bool get isSample => questionCount < paper.totalQuestions;

  double get maxMarks => sections.fold(
      0.0, (sum, s) => sum + s.questions.length * s.marksPerQuestion);

  /// The section that the question at [index] (in [allQuestions]) belongs to.
  MockSection sectionAt(int index) {
    var remaining = index;
    for (final section in sections) {
      if (remaining < section.questions.length) return section;
      remaining -= section.questions.length;
    }
    return sections.last;
  }
}

class MockTestBuilder {
  /// Number of different question sets offered for every paper.
  static const setCount = 20;

  /// Stable string hash (FNV-1a) so a set has the same questions on every
  /// device and every run.
  static int _seed(String text) {
    var hash = 0x811c9dc5;
    for (final unit in text.codeUnits) {
      hash = ((hash ^ unit) * 0x01000193) & 0x7fffffff;
    }
    return hash;
  }

  /// Each section's question pool in a fixed shuffled order.
  static List<Question> _pool(
      ContentRepository repo, Exam exam, ExamPaper paper, int sectionIndex) {
    final pool = repo.questionsFor(paper.sections[sectionIndex].subjects)
      ..sort((a, b) => a.id.compareTo(b.id));
    pool.shuffle(Random(_seed('${exam.id}/${paper.id}/$sectionIndex')));
    return _spread(pool);
  }

  /// The same questions, with those that have a figure or table evenly spaced,
  /// so that every set gets its share of them.
  static List<Question> _spread(List<Question> pool) {
    final drawn = [
      for (final q in pool)
        if (q.hasFigure) q
    ];
    if (drawn.isEmpty || drawn.length == pool.length) return pool;
    final plain = [
      for (final q in pool)
        if (!q.hasFigure) q
    ];
    var d = 0, p = 0;
    return [
      for (var i = 0; i < pool.length; i++)
        // Take a figure question whenever fewer than their share so far.
        if (p == plain.length ||
            d * pool.length < (i + 1) * drawn.length - pool.length ~/ 2)
          drawn[d++]
        else
          plain[p++]
    ];
  }

  /// Builds set number [setIndex] (0-based). Set k takes the k-th block of
  /// each section's fixed pool, so consecutive sets don't repeat questions
  /// until the pool runs out; after that sets wrap around and mix questions.
  /// A question is never used twice in one test. If a subject runs short, the
  /// time is scaled down in proportion (minimum 5 minutes).
  static MockTest build(ContentRepository repo, Exam exam, ExamPaper paper,
      {int setIndex = 0}) {
    final used = <String>{};
    final sections = <MockSection>[];
    for (var i = 0; i < paper.sections.length; i++) {
      final section = paper.sections[i];
      final pool = _pool(repo, exam, paper, i)
          .where((q) => !used.contains(q.id))
          .toList();
      final n = min(section.questions, pool.length);
      final start =
          pool.isEmpty ? 0 : (setIndex * section.questions) % pool.length;
      final picked = [
        for (var k = 0; k < n; k++) pool[(start + k) % pool.length]
      ];
      if (picked.isEmpty) continue;
      used.addAll(picked.map((q) => q.id));
      sections.add(MockSection(
        title: section.title,
        questions: picked,
        marksPerQuestion: section.marksPerQuestion,
        targetCount: section.questions,
      ));
    }

    final count = sections.fold<int>(0, (sum, s) => sum + s.questions.length);
    final fullSeconds = paper.durationMinutes * 60;
    final scaled = paper.totalQuestions == 0
        ? fullSeconds
        : (fullSeconds * count / paper.totalQuestions).round();
    final duration = count == 0 ? 0 : max(min(300, fullSeconds), scaled);
    return MockTest(
        exam: exam,
        paper: paper,
        sections: sections,
        durationSeconds: duration,
        setIndex: setIndex);
  }

  // The question bank never changes while the app runs, so these results are
  // worked out once per paper instead of on every screen rebuild.
  static final _uniqueCache = Expando<Map<String, int>>('uniqueSets');
  static final _availableCache = Expando<Map<String, int>>('availableCount');

  /// How many sets in a row have no question in common (at least 1).
  static int uniqueSets(ContentRepository repo, Exam exam, ExamPaper paper) =>
      (_uniqueCache[repo] ??= {}).putIfAbsent(
          '${exam.id}/${paper.id}', () => _uniqueSets(repo, exam, paper));

  static int _uniqueSets(ContentRepository repo, Exam exam, ExamPaper paper) {
    var unique = setCount;
    for (var i = 0; i < paper.sections.length; i++) {
      final need = paper.sections[i].questions;
      if (need == 0) continue;
      unique = min(unique, _pool(repo, exam, paper, i).length ~/ need);
    }
    return max(1, unique);
  }

  /// How many questions a mock for [paper] would contain with the current bank.
  static int availableCount(ContentRepository repo, ExamPaper paper) =>
      (_availableCache[repo] ??= {}).putIfAbsent(
          paper.id + paper.hashCode.toString(),
          () => _availableCount(repo, paper));

  static int _availableCount(ContentRepository repo, ExamPaper paper) {
    final used = <String>{};
    var total = 0;
    for (final section in paper.sections) {
      final pool = repo
          .questionsFor(section.subjects)
          .where((q) => !used.contains(q.id))
          .toList();
      final picked = pool.take(section.questions);
      used.addAll(picked.map((q) => q.id));
      total += picked.length;
    }
    return total;
  }
}

/// Outcome of a mock under the exam's real qualifying rule.
class Verdict {
  const Verdict(
      {required this.rule,
      required this.passed,
      required this.requiredMarks,
      required this.percent});

  final ScoringRule rule;

  /// Null for merit-only papers that have no fixed pass mark.
  final bool? passed;
  final double? requiredMarks;
  final double? percent;
}

class SectionScore {
  SectionScore(this.title, this.maxScore);

  final LText title;
  final double maxScore;
  int correct = 0;
  int wrong = 0;
  int unanswered = 0;
  double score = 0;
}

class TestResult {
  TestResult._({
    required this.test,
    required this.answers,
    required this.sectionScores,
    required this.timeTakenSeconds,
  });

  final MockTest test;

  /// Question id → chosen option index.
  final Map<String, int> answers;
  final List<SectionScore> sectionScores;
  final int timeTakenSeconds;

  int get correct => sectionScores.fold(0, (sum, s) => sum + s.correct);
  int get wrong => sectionScores.fold(0, (sum, s) => sum + s.wrong);
  int get unanswered => sectionScores.fold(0, (sum, s) => sum + s.unanswered);
  double get score => sectionScores.fold(0.0, (sum, s) => sum + s.score);
  double get maxScore => test.maxMarks;

  /// Share of attempted questions answered correctly (0–1).
  double get accuracy => correct + wrong == 0 ? 0 : correct / (correct + wrong);

  /// Whether this score clears the paper's real minimum for [category].
  Verdict verdictFor(ReservationCategory category) {
    final rule = test.paper.scoring;
    final percent = rule.hasMinimum ? rule.percentFor(category) : null;
    if (percent == null) {
      return Verdict(
          rule: rule, passed: null, requiredMarks: null, percent: null);
    }
    final required = maxScore * percent / 100;
    return Verdict(
      rule: rule,
      passed: score >= required - 1e-9,
      requiredMarks: required,
      percent: percent,
    );
  }

  /// Scores each answer: + marks for correct, − marks × negative-marking
  /// fraction for wrong, 0 for unanswered.
  static TestResult evaluate(MockTest test, Map<String, int> answers,
      {required int timeTakenSeconds}) {
    final scores = <SectionScore>[];
    for (final section in test.sections) {
      final s = SectionScore(
          section.title, section.questions.length * section.marksPerQuestion);
      for (final q in section.questions) {
        final chosen = answers[q.id];
        if (chosen == null) {
          s.unanswered++;
        } else if (chosen == q.answer) {
          s.correct++;
          s.score += section.marksPerQuestion;
        } else {
          s.wrong++;
          s.score -= section.marksPerQuestion * test.paper.negativeMarking;
        }
      }
      scores.add(s);
    }
    return TestResult._(
      test: test,
      answers: Map.unmodifiable(answers),
      sectionScores: scores,
      timeTakenSeconds: timeTakenSeconds,
    );
  }
}
