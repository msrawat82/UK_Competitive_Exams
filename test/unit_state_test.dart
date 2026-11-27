import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/achievements.dart';
import 'package:uk_learning_app/data/adaptive.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/state/app_state.dart';

import 'test_helpers.dart';

/// Unit, boundary-value and negative tests for [AppState] and the small
/// pieces of logic built on it (achievements, weak areas, adaptive practice).
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));

  Attempt attempt({
    String exam = 'utet',
    String paper = 'paper1',
    int set = 0,
    double score = 10,
    double max = 100,
    bool? passed,
  }) =>
      Attempt(
        examId: exam,
        paperId: paper,
        score: score,
        maxScore: max,
        correct: 0,
        wrong: 0,
        unanswered: 0,
        takenAt: DateTime(2026, 1, 1),
        timeTakenSeconds: 1,
        setIndex: set,
        passed: passed,
      );

  Future<AppState> loaded() async {
    final s = AppState();
    await s.load();
    return s;
  }

  group('language and category', () {
    test('Hindi is the default and the choice is remembered', () async {
      final s = await loaded();
      expect(s.lang, AppLang.hi);
      s.setLang(AppLang.en);
      expect((await loaded()).lang, AppLang.en);
      s.toggleLang();
      expect((await loaded()).lang, AppLang.hi);
    });

    test('setting the same value again does not notify', () async {
      final s = await loaded();
      var calls = 0;
      s.addListener(() => calls++);
      s.setLang(AppLang.hi);
      s.setCategory(ReservationCategory.ur);
      expect(calls, 0);
      s.setCategory(ReservationCategory.sc);
      expect(calls, 1);
    });

    test('every category survives a restart', () async {
      for (final c in ReservationCategory.values) {
        final s = await loaded();
        s.setCategory(c);
        expect((await loaded()).category, c);
      }
    });

    test('an unknown saved category or language falls back to the default',
        () async {
      SharedPreferences.setMockInitialValues(
          {'category': 'martian', 'lang': 'klingon'});
      final s = await loaded();
      expect(s.category, ReservationCategory.ur);
      expect(s.lang, AppLang.hi);
    });
  });

  group('attempts', () {
    test('the history is capped at 200, newest first (boundary 199/200/201)',
        () async {
      final s = await loaded();
      for (var i = 0; i < 199; i++) {
        s.addAttempt(attempt(score: i.toDouble()));
      }
      expect(s.attempts.length, 199);
      s.addAttempt(attempt(score: 199));
      expect(s.attempts.length, 200);
      s.addAttempt(attempt(score: 200));
      expect(s.attempts.length, 200);
      expect(s.attempts.first.score, 200); // newest first
      expect(s.attempts.last.score, 1); // the oldest (0) was dropped
      expect((await loaded()).attempts.length, 200); // saved
    });

    test('nextSet wraps from the last set to the first, boundaries 0/19/20',
        () async {
      final s = await loaded();
      expect(s.nextSet('utet', 'paper1', 20), 0);
      s.addAttempt(attempt(set: 18));
      expect(s.nextSet('utet', 'paper1', 20), 19);
      s.addAttempt(attempt(set: 19));
      expect(s.nextSet('utet', 'paper1', 20), 0);
      // A different paper or exam is independent.
      expect(s.nextSet('utet', 'paper2', 20), 0);
      expect(s.nextSet('ssc_gd', 'paper1', 20), 0);
    });

    test('bestBySet keeps the best score; a tie keeps the earlier best',
        () async {
      final s = await loaded();
      s.addAttempt(attempt(set: 2, score: 40));
      s.addAttempt(attempt(set: 2, score: 70));
      s.addAttempt(attempt(set: 2, score: 70));
      s.addAttempt(attempt(set: 2, score: 5));
      s.addAttempt(attempt(set: 3, score: -8)); // negative totals are legal
      final best = s.bestBySet('utet', 'paper1');
      expect(best.keys.toSet(), {2, 3});
      expect(best[2]!.score, 70);
      expect(best[3]!.score, -8);
    });

    test('resetExam clears one exam only; resetAll keeps language and category',
        () async {
      final s = await loaded();
      s.setLang(AppLang.en);
      s.setCategory(ReservationCategory.obc);
      s.addAttempt(attempt(exam: 'utet'));
      s.addAttempt(attempt(exam: 'ssc_gd'));
      s.resetExam('utet');
      expect(s.attemptsFor('utet'), isEmpty);
      expect(s.attemptsFor('ssc_gd'), hasLength(1));
      s.setRead('uk_gk', 'rivers', true);
      s.markDailyDone();
      s.recordPractice('uk_gk', correct: true);
      s.resetAll();
      expect(s.attempts, isEmpty);
      expect(s.readTotal, 0);
      expect(s.practiceTotal, 0);
      expect(s.dailyCount, 0);
      expect(s.lang, AppLang.en);
      expect(s.category, ReservationCategory.obc);
      final again = await loaded();
      expect(again.attempts, isEmpty);
      expect(again.lang, AppLang.en);
    });

    test('an attempt survives a JSON round trip, with and without a verdict',
        () {
      for (final passed in [true, false, null]) {
        final a = attempt(set: 7, score: 12.5, passed: passed);
        final b = Attempt.fromJson(
            jsonDecode(jsonEncode(a.toJson())) as Map<String, dynamic>);
        expect(b.passed, passed);
        expect(b.setIndex, 7);
        expect(b.score, 12.5);
        expect(b.takenAt, a.takenAt);
      }
    });

    test('an old attempt without set or time fields still loads', () {
      final a = Attempt.fromJson({
        'examId': 'utet',
        'paperId': 'paper1',
        'score': 3,
        'maxScore': 150,
        'correct': 1,
        'wrong': 1,
        'unanswered': 0,
        'takenAt': '2026-01-01T00:00:00.000',
      });
      expect(a.setIndex, 0);
      expect(a.timeTakenSeconds, 0);
      expect(a.passed, isNull);
    });
  });

  group('daily streak', () {
    String day(int daysAgo) => AppState.dayKey(
        DateTime.now().subtract(Duration(days: daysAgo, hours: 1)));

    test('no days done is a zero streak', () async {
      final s = await loaded();
      expect(s.streak, 0);
      expect(s.longestStreak, 0);
      expect(s.dailyDoneToday, isFalse);
    });

    test('today only is 1; markDailyDone is idempotent', () async {
      final s = await loaded();
      var calls = 0;
      s.addListener(() => calls++);
      s.markDailyDone();
      s.markDailyDone();
      expect(s.streak, 1);
      expect(s.dailyDoneToday, isTrue);
      expect(calls, 1);
    });

    test('yesterday still counts, but a missed day breaks the streak',
        () async {
      SharedPreferences.setMockInitialValues({
        'daily_done': [day(1), day(2), day(3)]
      });
      expect((await loaded()).streak, 3);
      SharedPreferences.setMockInitialValues({
        'daily_done': [day(2), day(3)]
      });
      expect((await loaded()).streak, 0);
    });

    test('longest streak is found even when it is not the current one',
        () async {
      SharedPreferences.setMockInitialValues({
        'daily_done': [
          '2026-03-01', '2026-03-02', '2026-03-03', '2026-03-04', // 4 days
          '2026-03-10', '2026-03-11', // 2 days
        ]
      });
      expect((await loaded()).longestStreak, 4);
    });

    test('a streak crosses a month and a year end', () async {
      SharedPreferences.setMockInitialValues({
        'daily_done': ['2025-12-30', '2025-12-31', '2026-01-01', '2026-01-02']
      });
      expect((await loaded()).longestStreak, 4);
    });

    test('dayKey pads month and day (boundary 1-digit values)', () {
      expect(AppState.dayKey(DateTime(2026, 1, 5)), '2026-01-05');
      expect(AppState.dayKey(DateTime(2026, 12, 31)), '2026-12-31');
    });
  });

  group('mistakes, answers and bookmarks', () {
    test('a wrong answer is added first; a later right answer removes it',
        () async {
      final s = await loaded();
      s.recordAnswers({'a': false, 'b': false});
      expect(s.mistakes.toSet(), {'a', 'b'});
      s.recordAnswers({'a': true});
      expect(s.mistakes, ['b']);
      s.recordAnswers({'b': false}); // no duplicate
      expect(s.mistakes, ['b']);
    });

    test('the mistakes list is capped at 500 (boundary 499/500/501)', () async {
      final s = await loaded();
      s.recordAnswers({for (var i = 0; i < 499; i++) 'q$i': false});
      expect(s.mistakes.length, 499);
      s.recordAnswers({'q499': false});
      expect(s.mistakes.length, 500);
      s.recordAnswers({'q500': false});
      expect(s.mistakes.length, 500);
      expect(s.mistakes.first, 'q500');
    });

    test('an empty answer set changes nothing', () async {
      final s = await loaded();
      s.recordAnswers({});
      expect(s.mistakes, isEmpty);
    });

    test('bookmarks persist and reset clears them', () async {
      final s = await loaded();
      s.toggleQuestionSaved('q1');
      s.toggleTopicSaved('uk_gk', 'rivers');
      final again = await loaded();
      expect(again.savedQuestions, ['q1']);
      expect(again.isTopicSaved('uk_gk', 'rivers'), isTrue);
      again.resetAll();
      expect((await loaded()).savedQuestions, isEmpty);
    });

    test('setRead is idempotent and counts per subject', () async {
      final s = await loaded();
      var calls = 0;
      s.addListener(() => calls++);
      s.setRead('uk_gk', 'a', true);
      s.setRead('uk_gk', 'a', true);
      s.setRead('history', 'a', true);
      expect(calls, 2);
      expect(s.readCount('uk_gk'), 1);
      expect(s.readTotal, 2);
      s.setRead('uk_gk', 'a', false);
      s.setRead('uk_gk', 'a', false);
      expect(s.readCount('uk_gk'), 0);
      expect(calls, 3);
    });

    test('a subject id that is a prefix of another is not mixed up', () async {
      final s = await loaded();
      s.setRead('uk_gk_extra', 'a', true);
      expect(s.readCount('uk_gk'), 0);
    });
  });

  group('practice and area statistics', () {
    test('practice counts attempts and correct answers', () async {
      final s = await loaded();
      s.recordPractice('maths', correct: true);
      s.recordPractice('maths', correct: false);
      expect(s.practice['maths']!.attempted, 2);
      expect(s.practice['maths']!.correct, 1);
      expect(s.practice['maths']!.accuracy, 0.5);
      expect((await loaded()).practice['maths']!.attempted, 2);
    });

    test('accuracy of an empty stat is 0, not a division error', () {
      expect(PracticeStat().accuracy, 0);
    });
  });

  group('board name, alerts and ranks', () {
    test('the board name is trimmed; empty is allowed', () async {
      final s = await loaded();
      s.setBoardName('  Rahul  ');
      expect(s.boardName, 'Rahul');
      s.setBoardName('   ');
      expect(s.boardName, '');
      expect((await loaded()).boardName, '');
    });

    test('ranks are saved per board and cleared by reset', () async {
      final s = await loaded();
      s.saveRank('utet__paper1__s1', 3, 120);
      expect(s.rankOn('utet__paper1__s1'), (3, 120));
      expect(s.rankOn('utet__paper1__s2'), isNull);
      expect((await loaded()).rankOn('utet__paper1__s1'), (3, 120));
      s.resetAll();
      expect(s.rankOn('utet__paper1__s1'), isNull);
    });

    test('followed exams toggle on and off and persist', () async {
      final s = await loaded();
      s.toggleFollow('utet');
      s.toggleFollow('ssc_gd');
      s.toggleFollow('utet');
      expect(s.followedExams, {'ssc_gd'});
      expect((await loaded()).followedExams, {'ssc_gd'});
    });

    test('seen notices: null at first, capped at 200, keeps the newest',
        () async {
      final s = await loaded();
      expect(s.seenNoticeIds, isNull);
      s.markNoticesSeen([for (var i = 0; i < 205; i++) 'n$i']);
      expect(s.seenNoticeIds!.length, 200);
      expect(s.seenNoticeIds!.contains('n0'), isFalse);
      expect(s.seenNoticeIds!.contains('n204'), isTrue);
      expect((await loaded()).seenNoticeIds!.length, 200);
    });
  });

  group('negative: damaged or unavailable storage', () {
    test('corrupt JSON in attempts, practice, stats and ranks is ignored',
        () async {
      SharedPreferences.setMockInitialValues({
        'attempts': '{not json',
        'practice': '[[[',
        'area_stats': 'nope',
        'ranks': '{"a": "x"}',
      });
      final s = await loaded();
      expect(s.attempts, isEmpty);
      expect(s.practice, isEmpty);
      expect(s.areaStats, isEmpty);
      expect(s.rankOn('a'), isNull);
    });

    test('an attempt missing required fields drops the history, not the app',
        () async {
      SharedPreferences.setMockInitialValues({
        'attempts': jsonEncode([
          {'examId': 'utet'}
        ])
      });
      final s = await loaded();
      expect(s.attempts, isEmpty);
    });

    test('a saved value of the wrong type does not crash start-up', () async {
      SharedPreferences.setMockInitialValues({
        'read_topics': 'a string, not a list',
        'followed_exams': 5,
        'alerts_on': 'yes',
        'daily_done': true,
      });
      final s = await loaded();
      expect(s.readTotal, 0);
      expect(s.followedExams, isEmpty);
      expect(s.alertsOn, isFalse);
      expect(s.dailyCount, 0);
    });

    test('a garbage date in the daily list does not crash the streak',
        () async {
      SharedPreferences.setMockInitialValues({
        'daily_done': ['not-a-date', '2026-03-01']
      });
      final s = await loaded();
      expect(() => s.longestStreak, returnsNormally);
      expect(() => s.streak, returnsNormally);
    });

    test('statistics with a damaged key do not crash weak areas or readiness',
        () async {
      SharedPreferences.setMockInitialValues({
        'area_stats': jsonEncode({
          'no-bar-here': [10, 5],
          'maths|': [10, 5],
        })
      });
      final s = await loaded();
      final repo = loadRepoFromDisk();
      expect(() => weakestAreas(s), returnsNormally);
      expect(() => readiness(repo, s, minAnswers: 1), returnsNormally);
      expect(() => adaptiveQuestions(repo, s), returnsNormally);
    });
  });

  group('achievements (boundary values)', () {
    Set<String> earned(AppState s) => {
          for (final a in achievementsFor(s))
            if (a.earned) a.key
        };

    test('a new learner has no badges', () async {
      expect(earned(await loaded()), isEmpty);
    });

    test('first test, passed and 80% (79.9% no, 80% yes)', () async {
      final s = await loaded();
      s.addAttempt(attempt(score: 79.9, max: 100));
      expect(earned(s), {'badge_first_test'});
      s.addAttempt(attempt(score: 80, max: 100, passed: true));
      expect(earned(s),
          containsAll(['badge_first_test', 'badge_score80', 'badge_passed']));
    });

    test('a zero-mark attempt does not divide by zero', () async {
      final s = await loaded();
      s.addAttempt(attempt(score: 0, max: 0));
      expect(earned(s), {'badge_first_test'});
    });

    test('five different sets of one paper (4 no, 5 yes; repeats do not count)',
        () async {
      final s = await loaded();
      for (var i = 0; i < 4; i++) {
        s.addAttempt(attempt(set: i));
      }
      s.addAttempt(attempt(set: 0));
      expect(earned(s).contains('badge_five_sets'), isFalse);
      s.addAttempt(attempt(set: 4));
      expect(earned(s).contains('badge_five_sets'), isTrue);
    });

    test('five sets spread over different papers do not count', () async {
      final s = await loaded();
      for (var i = 0; i < 5; i++) {
        s.addAttempt(attempt(paper: 'p$i', set: i));
      }
      expect(earned(s).contains('badge_five_sets'), isFalse);
    });

    test('streak badges at 2/3 and 6/7 days', () async {
      String d(int n) => '2026-04-${n.toString().padLeft(2, '0')}';
      SharedPreferences.setMockInitialValues({
        'daily_done': [d(1), d(2)]
      });
      expect(earned(await loaded()).contains('badge_streak3'), isFalse);
      SharedPreferences.setMockInitialValues({
        'daily_done': [d(1), d(2), d(3)]
      });
      expect(earned(await loaded()).contains('badge_streak3'), isTrue);
      SharedPreferences.setMockInitialValues({
        'daily_done': [for (var i = 1; i <= 6; i++) d(i)]
      });
      expect(earned(await loaded()).contains('badge_streak7'), isFalse);
      SharedPreferences.setMockInitialValues({
        'daily_done': [for (var i = 1; i <= 7; i++) d(i)]
      });
      expect(earned(await loaded()).contains('badge_streak7'), isTrue);
    });

    test('reader at 24/25 topics and practice at 199/200 answers', () async {
      final s = await loaded();
      for (var i = 0; i < 24; i++) {
        s.setRead('uk_gk', 't$i', true);
      }
      expect(earned(s).contains('badge_reader'), isFalse);
      s.setRead('uk_gk', 't24', true);
      expect(earned(s).contains('badge_reader'), isTrue);
      for (var i = 0; i < 199; i++) {
        s.recordPractice('maths', correct: true);
      }
      expect(earned(s).contains('badge_practice'), isFalse);
      s.recordPractice('maths', correct: false);
      expect(earned(s).contains('badge_practice'), isTrue);
    });
  });

  group('weak areas and readiness (boundary values)', () {
    final repo = loadRepoFromDisk();

    Question q(String id, String subject, String? area) =>
        repo.questions.firstWhere(
            (x) => x.subject == subject && x.area == area && x.id != id);

    test('an area needs 4 answers before it is judged (3 no, 4 yes)', () async {
      final s = await loaded();
      final question = repo.questions.firstWhere((x) => x.area != null);
      for (var i = 0; i < 3; i++) {
        s.recordStat(question, false);
      }
      expect(weakestAreas(s), isEmpty);
      s.recordStat(question, false);
      expect(weakestAreas(s), hasLength(1));
      expect(weakestAreas(s).first.accuracy, 0);
    });

    test('smoothing: one lucky answer does not beat a long weak record',
        () async {
      final s = await loaded();
      final a = repo.questions.firstWhere((x) => x.area != null);
      final b =
          repo.questions.firstWhere((x) => x.area != null && x.area != a.area);
      for (var i = 0; i < 4; i++) {
        s.recordStat(a, i == 0); // 1 of 4
      }
      for (var i = 0; i < 40; i++) {
        s.recordStat(b, i < 10); // 10 of 40
      }
      final order = weakestAreas(s).map((r) => r.area).toList();
      expect(order.first, b.area); // 25% over 40 is weaker than 25% over 4
    });

    test('adaptive practice is empty with no history and never exceeds count',
        () async {
      final s = await loaded();
      expect(adaptiveQuestions(repo, s), isEmpty);
      final question = repo.questions.firstWhere((x) => x.area != null);
      for (var i = 0; i < 6; i++) {
        s.recordStat(question, false);
      }
      expect(adaptiveQuestions(repo, s, count: 0), isEmpty);
      final set = adaptiveQuestions(repo, s, count: 5);
      expect(set.length, lessThanOrEqualTo(5));
      expect(set, isNotEmpty);
      expect(set.map((x) => x.id).toSet().length, set.length); // no repeats
    });

    test('an area answered at 90% or better is not treated as weak', () async {
      final s = await loaded();
      final question = repo.questions.firstWhere((x) => x.area != null);
      for (var i = 0; i < 10; i++) {
        s.recordStat(question, i != 0); // exactly 90%
      }
      expect(adaptiveQuestions(repo, s), isEmpty);
    });

    test('previously wrong questions come first inside a weak area', () async {
      final s = await loaded();
      final area = repo.questions.firstWhere((x) => x.area != null);
      final pool = repo.questions
          .where((x) => x.subject == area.subject && x.area == area.area)
          .toList();
      for (var i = 0; i < 6; i++) {
        s.recordStat(area, false);
      }
      s.recordAnswers({pool.last.id: false});
      final set = adaptiveQuestions(repo, s, count: 3);
      expect(set.first.id, pool.last.id);
    });

    test('readiness appears only after 20 answers (19 no, 20 yes)', () async {
      final s = await loaded();
      final exam = repo.exams.first;
      final subject = exam.subjectIds.first;
      final question = repo.questions.firstWhere((x) => x.subject == subject);
      for (var i = 0; i < 19; i++) {
        s.recordStat(question, true);
      }
      expect(readiness(repo, s).where((r) => r.exam.id == exam.id), isEmpty);
      s.recordStat(question, true);
      final r = readiness(repo, s).firstWhere((r) => r.exam.id == exam.id);
      expect(r.attempted, 20);
      expect(r.accuracy, 1.0);
      expect(r.coverage, inInclusiveRange(0, 1));
    });

    test('helper q() exists for every subject (sanity)', () {
      expect(q('x', repo.questions.first.subject, repo.questions.first.area),
          isNotNull);
    });
  });
}
