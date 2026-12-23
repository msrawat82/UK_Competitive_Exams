import 'dart:math';

import '../state/app_state.dart';
import 'content_repository.dart';
import 'models.dart';

/// Accuracy in one study area (or in a whole subject for untagged questions).
class AreaResult {
  const AreaResult(
      this.key, this.subject, this.area, this.attempted, this.correct);

  /// Subject, a bar, then the area (empty for untagged questions).
  final String key;
  final String subject;
  final String? area;
  final int attempted;
  final int correct;

  double get accuracy => attempted == 0 ? 0 : correct / attempted;

  /// Accuracy nudged towards 50% when there are few answers, so one lucky or
  /// unlucky question does not decide the ranking.
  double get smoothed => (correct + 1) / (attempted + 2);

  LText label(ContentRepository repo) =>
      (area != null ? repo.areaNames[area] : null) ??
      repo.subjects[subject]?.name ??
      LText(subject, subject);
}

/// Minimum answers in an area before it is judged.
const minAnswersForArea = 4;

/// The subject part of a stats key ('subject|area'); tolerates a damaged key
/// that has no bar.
String subjectOfKey(String key) {
  final bar = key.indexOf('|');
  return bar < 0 ? key : key.substring(0, bar);
}

List<AreaResult> areaResults(AppState state) {
  final out = <AreaResult>[];
  state.areaStats.forEach((key, stat) {
    final subject = subjectOfKey(key);
    final bar = key.indexOf('|');
    final area = bar < 0 ? '' : key.substring(bar + 1);
    out.add(AreaResult(key, subject, area.isEmpty ? null : area, stat.attempted,
        stat.correct));
  });
  return out;
}

/// Areas with enough answers, weakest first.
List<AreaResult> weakestAreas(AppState state) =>
    areaResults(state).where((r) => r.attempted >= minAnswersForArea).toList()
      ..sort((a, b) => a.smoothed.compareTo(b.smoothed));

/// Questions of one result row (same subject and area).
List<Question> questionsOf(ContentRepository repo, AreaResult r) => [
      for (final q in repo.questions)
        if (q.subject == r.subject && q.area == r.area) q,
    ];

/// A practice set aimed at the student's weak areas, using plain rules:
/// weakest areas first; inside an area, questions answered wrongly before,
/// then questions never seen, then the rest; areas take turns.
List<Question> adaptiveQuestions(ContentRepository repo, AppState state,
    {int count = 15, int areas = 4}) {
  final weak =
      weakestAreas(state).where((r) => r.accuracy < 0.9).take(areas).toList();
  if (weak.isEmpty) return const [];
  final rng = Random(DateTime.now().day * 7919 + state.seenQuestions.length);
  final wrong = state.mistakes.toSet();
  final queues = <List<Question>>[];
  for (final r in weak) {
    // Questions kept for mock tests come back only once answered wrongly there.
    final pool = [
      for (final q in questionsOf(repo, r))
        if (!q.mockOnly || wrong.contains(q.id)) q
    ]..shuffle(rng);
    int rank(Question q) =>
        wrong.contains(q.id) ? 0 : (state.seenQuestions.contains(q.id) ? 2 : 1);
    pool.sort((a, b) => rank(a).compareTo(rank(b)));
    queues.add(pool);
  }
  final out = <Question>[];
  var i = 0;
  while (out.length < count && queues.any((q) => q.isNotEmpty)) {
    final queue = queues[i % queues.length];
    if (queue.isNotEmpty) out.add(queue.removeAt(0));
    i++;
  }
  return out;
}

/// Accuracy and notes coverage for one exam's subjects.
class ReadinessResult {
  const ReadinessResult(this.exam, this.attempted, this.correct,
      this.topicsRead, this.topicsTotal);

  final Exam exam;
  final int attempted;
  final int correct;
  final int topicsRead;
  final int topicsTotal;

  double get accuracy => attempted == 0 ? 0 : correct / attempted;
  double get coverage => topicsTotal == 0 ? 0 : topicsRead / topicsTotal;
}

/// Exams on which the student has answered at least [minAnswers] questions.
List<ReadinessResult> readiness(ContentRepository repo, AppState state,
    {int minAnswers = 20}) {
  final out = <ReadinessResult>[];
  for (final exam in repo.exams) {
    var attempted = 0, correct = 0, read = 0, total = 0;
    for (final id in exam.subjectIds) {
      final subject = repo.subjects[id];
      if (subject == null) continue;
      total += subject.topics.length;
      read += state.readCount(id);
    }
    state.areaStats.forEach((key, stat) {
      if (exam.subjectIds.contains(subjectOfKey(key))) {
        attempted += stat.attempted;
        correct += stat.correct;
      }
    });
    if (attempted >= minAnswers) {
      out.add(ReadinessResult(exam, attempted, correct, read, total));
    }
  }
  out.sort((a, b) => b.attempted.compareTo(a.attempted));
  return out;
}
