import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../data/mock_test.dart';
import '../data/models.dart';
import '../data/test_session.dart';
import '../data/pyq.dart';

/// A finished mock test, saved on the device.
class Attempt {
  const Attempt({
    required this.examId,
    required this.paperId,
    required this.score,
    required this.maxScore,
    required this.correct,
    required this.wrong,
    required this.unanswered,
    required this.takenAt,
    required this.timeTakenSeconds,
    this.passed,
    this.setIndex = 0,
  });

  /// Which question set of the paper was taken (0-based).
  final int setIndex;

  /// Whether the score cleared the real minimum for the student's category
  /// (null for merit-only papers).
  final bool? passed;

  final String examId;
  final String paperId;
  final double score;
  final double maxScore;
  final int correct;
  final int wrong;
  final int unanswered;
  final DateTime takenAt;
  final int timeTakenSeconds;

  factory Attempt.fromResult(TestResult result, ReservationCategory category) =>
      Attempt(
        passed: result.verdictFor(category).passed,
        setIndex: result.test.setIndex,
        examId: result.test.exam.id,
        paperId: result.test.paper.id,
        score: result.score,
        maxScore: result.maxScore,
        correct: result.correct,
        wrong: result.wrong,
        unanswered: result.unanswered,
        takenAt: DateTime.now(),
        timeTakenSeconds: result.timeTakenSeconds,
      );

  Map<String, dynamic> toJson() => {
        'examId': examId,
        'paperId': paperId,
        'score': score,
        'maxScore': maxScore,
        'correct': correct,
        'wrong': wrong,
        'unanswered': unanswered,
        'takenAt': takenAt.toIso8601String(),
        'time': timeTakenSeconds,
        if (passed != null) 'passed': passed,
        'set': setIndex,
      };

  factory Attempt.fromJson(Map<String, dynamic> json) => Attempt(
        examId: json['examId'] as String,
        paperId: json['paperId'] as String,
        score: (json['score'] as num).toDouble(),
        maxScore: (json['maxScore'] as num).toDouble(),
        correct: json['correct'] as int,
        wrong: json['wrong'] as int,
        unanswered: json['unanswered'] as int,
        takenAt: DateTime.parse(json['takenAt'] as String),
        timeTakenSeconds: json['time'] as int? ?? 0,
        passed: json['passed'] as bool?,
        setIndex: json['set'] as int? ?? 0,
      );
}

class PracticeStat {
  PracticeStat({this.attempted = 0, this.correct = 0});

  int attempted;
  int correct;

  double get accuracy => attempted == 0 ? 0 : correct / attempted;
}

/// User settings and progress, stored on the device with SharedPreferences.
class AppState extends ChangeNotifier {
  static const _langKey = 'lang';
  static const _attemptsKey = 'attempts';
  static const _practiceKey = 'practice';
  static const _categoryKey = 'category';
  static const _readKey = 'read_topics';
  static const _dailyKey = 'daily_done';
  static const _mistakesKey = 'mistakes';
  static const _areaStatsKey = 'area_stats';
  static const _seenKey = 'seen_questions';
  static const _savedTopicsKey = 'saved_topics';
  static const _savedQuestionsKey = 'saved_questions';
  static const _maxMistakes = 500;
  static const _boardNameKey = 'board_name';
  static const _alertsKey = 'alerts_on';
  static const _followKey = 'followed_exams';
  static const _ranksKey = 'ranks';
  static const _seenNoticesKey = 'seen_notices';
  static const _sessionsKey = 'sessions';
  static const _pyqKey = 'pyq_answers';
  static const _pyqScoresKey = 'pyq_scores';
  static const _maxSessions = 30;

  // Answers chosen in previous-year papers: paper id → question number → option.
  final Map<String, Map<int, int>> _pyq = {};

  // Scores of finished past papers: paper id -> latest and best score.
  final Map<String, PyqScore> _pyqLast = {};
  final Map<String, PyqScore> _pyqBest = {};

  /// The score from the last time [paperId] was finished, if it ever was.
  PyqScore? pyqLast(String paperId) => _pyqLast[paperId];

  /// The best score (highest marks) over all finished tries of [paperId].
  PyqScore? pyqBest(String paperId) => _pyqBest[paperId];

  /// Saves the score of a finished try of a keyed paper.
  void recordPyqScore(String paperId, PyqScore score) {
    _pyqLast[paperId] = score;
    final best = _pyqBest[paperId];
    if (best == null || score.marks > best.marks) _pyqBest[paperId] = score;
    _writePyqScores();
    notifyListeners();
  }

  void _writePyqScores() => _prefs?.setString(
      _pyqScoresKey,
      jsonEncode({
        for (final e in _pyqLast.entries)
          e.key: {
            'last': e.value.toJson(),
            'best': (_pyqBest[e.key] ?? e.value).toJson(),
          }
      }));

  /// The options chosen so far in past paper [paperId] (question number → index).
  Map<int, int> pyqAnswers(String paperId) =>
      Map.unmodifiable(_pyq[paperId] ?? const {});

  void setPyqAnswer(String paperId, int number, int? option) {
    final m = _pyq.putIfAbsent(paperId, () => {});
    if (option == null) {
      m.remove(number);
    } else {
      m[number] = option;
    }
    _writePyq();
    notifyListeners();
  }

  void clearPyq(String paperId) {
    _pyq.remove(paperId);
    _writePyq();
    notifyListeners();
  }

  void _writePyq() => _prefs?.setString(
      _pyqKey,
      jsonEncode({
        for (final e in _pyq.entries)
          e.key: {for (final a in e.value.entries) '${a.key}': a.value}
      }));

  // Last known rank per leaderboard ('exam__paper__sN' → rank, total).
  final Map<String, (int, int)> _ranks = {};

  /// Last known (rank, total) on [boardId], or null.
  (int, int)? rankOn(String boardId) => _ranks[boardId];

  void saveRank(String boardId, int rank, int total) {
    _ranks[boardId] = (rank, total);
    _prefs?.setString(
        _ranksKey,
        jsonEncode({
          for (final e in _ranks.entries) e.key: [e.value.$1, e.value.$2]
        }));
    notifyListeners();
  }

  // ---- Tests in progress (resume where you left off) ----------------------
  final Map<String, TestSession> _sessions = {};

  /// Unfinished tests, most recently saved first (at most one per paper).
  List<TestSession> get sessions =>
      _sessions.values.toList()..sort((a, b) => b.savedAt.compareTo(a.savedAt));

  TestSession? sessionFor(String examId, String paperId) =>
      _sessions['$examId/$paperId'];

  /// Saves (or replaces) the unfinished test of this paper. A session with no
  /// answers and no marks is not worth resuming, so it is removed instead.
  void saveSession(TestSession session) {
    if (!session.hasProgress) {
      clearSession(session.examId, session.paperId);
      return;
    }
    _sessions[session.key] = session;
    if (_sessions.length > _maxSessions) {
      final oldest = sessions.last;
      _sessions.remove(oldest.key);
    }
    _writeSessions();
    notifyListeners();
  }

  void clearSession(String examId, String paperId) {
    if (_sessions.remove('$examId/$paperId') != null) {
      _writeSessions();
      notifyListeners();
    }
  }

  void _writeSessions() => _prefs?.setString(
      _sessionsKey, jsonEncode([for (final s in _sessions.values) s.toJson()]));

  // ---- Online features (rankings, job alerts) -----------------------------
  bool _online = false;
  String _boardName = '';
  bool _alertsOn = false;
  final Set<String> _followed = {};

  /// True once Firebase has started (see main.dart).
  bool get online => _online;

  void markOnline() {
    _online = true;
    notifyListeners();
  }

  /// Name shown on leaderboards ('' = not chosen yet).
  String get boardName => _boardName;

  void setBoardName(String name) {
    _boardName = name.trim();
    _prefs?.setString(_boardNameKey, _boardName);
    notifyListeners();
  }

  bool get alertsOn => _alertsOn;

  void setAlertsOn(bool on) {
    _alertsOn = on;
    _prefs?.setBool(_alertsKey, on);
    notifyListeners();
  }

  // Notice ids already shown or skipped; null until the first check.
  List<String>? _seenNotices;

  /// Notices already notified (null = never checked, so nothing is old yet).
  Set<String>? get seenNoticeIds =>
      _seenNotices == null ? null : Set.unmodifiable(_seenNotices!);

  void markNoticesSeen(Iterable<String> ids) {
    final list = [...?_seenNotices];
    for (final id in ids) {
      if (!list.contains(id)) list.add(id);
    }
    _seenNotices = list.length > 200 ? list.sublist(list.length - 200) : list;
    _prefs?.setStringList(_seenNoticesKey, _seenNotices!);
  }

  /// Exam ids whose recruitment alerts the learner follows.
  Set<String> get followedExams => Set.unmodifiable(_followed);

  void toggleFollow(String examId) {
    if (!_followed.remove(examId)) _followed.add(examId);
    _prefs?.setStringList(_followKey, _followed.toList());
    notifyListeners();
  }

  // ---- Daily challenge streak -------------------------------------------
  final Set<String> _dailyDone = {};

  static String dayKey(DateTime d) =>
      '${d.year}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

  bool get dailyDoneToday => _dailyDone.contains(dayKey(DateTime.now()));

  int get dailyCount => _dailyDone.length;

  /// Consecutive days with a finished daily challenge, ending today or yesterday.
  int get streak {
    var day = DateTime.now();
    if (!_dailyDone.contains(dayKey(day))) {
      day = day.subtract(const Duration(days: 1));
    }
    var count = 0;
    while (_dailyDone.contains(dayKey(day))) {
      count++;
      day = day.subtract(const Duration(days: 1));
    }
    return count;
  }

  /// Longest run of consecutive days ever.
  int get longestStreak {
    final days = [
      for (final d in _dailyDone)
        if (DateTime.tryParse(d) != null) DateTime.parse(d)
    ]..sort();
    var best = 0, run = 0;
    DateTime? prev;
    for (final d in days) {
      run =
          prev != null && d.difference(prev).inHours.abs() <= 25 ? run + 1 : 1;
      if (run > best) best = run;
      prev = d;
    }
    return best;
  }

  int get readTotal => _readTopics.length;

  int get practiceTotal =>
      _practice.values.fold(0, (sum, p) => sum + p.attempted);

  void markDailyDone() {
    if (_dailyDone.add(dayKey(DateTime.now()))) {
      _prefs?.setStringList(_dailyKey, _dailyDone.toList());
      notifyListeners();
    }
  }

  // ---- Mistakes to revise ------------------------------------------------
  final List<String> _mistakes = [];

  /// Question ids answered wrongly and not yet answered right since.
  List<String> get mistakes => List.unmodifiable(_mistakes);

  void recordAnswers(Map<String, bool> results) {
    for (final entry in results.entries) {
      _mistakes.remove(entry.key);
      if (!entry.value) _mistakes.insert(0, entry.key);
    }
    if (_mistakes.length > _maxMistakes) {
      _mistakes.removeRange(_maxMistakes, _mistakes.length);
    }
    _prefs?.setStringList(_mistakesKey, _mistakes);
    notifyListeners();
  }

  // ---- Results by study area (for weak-area tracking) ----------------------
  /// Key is the subject, a bar, then the area (empty if none); value is attempted and correct.
  final Map<String, PracticeStat> _areaStats = {};
  final Set<String> _seen = {};

  Map<String, PracticeStat> get areaStats => Map.unmodifiable(_areaStats);

  /// Ids of every question answered at least once.
  Set<String> get seenQuestions => Set.unmodifiable(_seen);

  /// Records one answered question (from a test, practice or the daily set).
  void recordStat(Question q, bool correct) {
    final stat = _areaStats.putIfAbsent(
        '${q.subject}|${q.area ?? ''}', PracticeStat.new);
    stat.attempted++;
    if (correct) stat.correct++;
    _seen.add(q.id);
    _saveStats();
  }

  void _saveStats() {
    _prefs?.setString(
      _areaStatsKey,
      jsonEncode({
        for (final e in _areaStats.entries)
          e.key: [e.value.attempted, e.value.correct]
      }),
    );
    _prefs?.setStringList(_seenKey, _seen.toList());
    notifyListeners();
  }

  // ---- Bookmarks (saved topics and questions) ----------------------------
  final List<String> _savedTopics = [];
  final List<String> _savedQuestions = [];

  /// 'subjectId/topicId' keys, newest first.
  List<String> get savedTopics => List.unmodifiable(_savedTopics);

  /// Question ids, newest first.
  List<String> get savedQuestions => List.unmodifiable(_savedQuestions);

  bool isTopicSaved(String subjectId, String topicId) =>
      _savedTopics.contains('$subjectId/$topicId');

  bool isQuestionSaved(String questionId) =>
      _savedQuestions.contains(questionId);

  void toggleTopicSaved(String subjectId, String topicId) {
    final key = '$subjectId/$topicId';
    if (!_savedTopics.remove(key)) _savedTopics.insert(0, key);
    _prefs?.setStringList(_savedTopicsKey, _savedTopics);
    notifyListeners();
  }

  void toggleQuestionSaved(String questionId) {
    if (!_savedQuestions.remove(questionId)) {
      _savedQuestions.insert(0, questionId);
    }
    _prefs?.setStringList(_savedQuestionsKey, _savedQuestions);
    notifyListeners();
  }

  void _extraReset() {
    _pyq.clear();
    _prefs?.remove(_pyqKey);
    _pyqLast.clear();
    _pyqBest.clear();
    _prefs?.remove(_pyqScoresKey);
    _sessions.clear();
    _prefs?.remove(_sessionsKey);
    _ranks.clear();
    _prefs?.remove(_ranksKey);
    _areaStats.clear();
    _seen.clear();
    _prefs?.remove(_areaStatsKey);
    _prefs?.remove(_seenKey);
    _savedTopics.clear();
    _savedQuestions.clear();
    _prefs?.remove(_savedTopicsKey);
    _prefs?.remove(_savedQuestionsKey);
    _dailyDone.clear();
    _mistakes.clear();
    _prefs?.remove(_dailyKey);
    _prefs?.remove(_mistakesKey);
  }

  final Set<String> _readTopics = {};

  bool isRead(String subjectId, String topicId) =>
      _readTopics.contains('$subjectId/$topicId');

  int readCount(String subjectId) =>
      _readTopics.where((key) => key.startsWith('$subjectId/')).length;

  void setRead(String subjectId, String topicId, bool read) {
    final key = '$subjectId/$topicId';
    final changed = read ? _readTopics.add(key) : _readTopics.remove(key);
    if (!changed) return;
    _prefs?.setStringList(_readKey, _readTopics.toList());
    notifyListeners();
  }

  static const _maxAttempts = 200;

  SharedPreferences? _prefs;

  AppLang _lang = AppLang.hi;
  AppLang get lang => _lang;

  ReservationCategory _category = ReservationCategory.ur;

  /// Used to apply category-wise minimum qualifying marks.
  ReservationCategory get category => _category;

  void setCategory(ReservationCategory category) {
    if (category == _category) return;
    _category = category;
    _prefs?.setString(_categoryKey, category.name);
    notifyListeners();
  }

  final List<Attempt> _attempts = [];
  List<Attempt> get attempts => List.unmodifiable(_attempts);

  final Map<String, PracticeStat> _practice = {};
  Map<String, PracticeStat> get practice => Map.unmodifiable(_practice);

  // Saved values can be damaged or of an unexpected type (an old version, a
  // cleared or edited browser store). Reading never throws; it falls back.
  static List<String> _list(SharedPreferences p, String key) {
    try {
      return p.getStringList(key) ?? const [];
    } catch (_) {
      return const [];
    }
  }

  static String? _text(SharedPreferences p, String key) {
    try {
      return p.getString(key);
    } catch (_) {
      return null;
    }
  }

  static bool? _flag(SharedPreferences p, String key) {
    try {
      return p.getBool(key);
    } catch (_) {
      return null;
    }
  }

  Future<void> load() async {
    try {
      _prefs = await SharedPreferences.getInstance();
    } catch (_) {
      return; // Storage unavailable: run with defaults.
    }
    final prefs = _prefs!;

    final lang = _text(prefs, _langKey);
    if (lang == AppLang.en.name) _lang = AppLang.en;

    _readTopics.addAll(_list(prefs, _readKey));
    _dailyDone.addAll(_list(prefs, _dailyKey));
    _mistakes.addAll(_list(prefs, _mistakesKey));
    _seen.addAll(_list(prefs, _seenKey));
    try {
      final rawStats = _text(prefs, _areaStatsKey);
      if (rawStats != null) {
        (jsonDecode(rawStats) as Map<String, dynamic>).forEach((k, v) {
          final list = v as List;
          _areaStats[k] =
              PracticeStat(attempted: list[0] as int, correct: list[1] as int);
        });
      }
    } catch (_) {
      _areaStats.clear();
    }
    _savedTopics.addAll(_list(prefs, _savedTopicsKey));
    _savedQuestions.addAll(_list(prefs, _savedQuestionsKey));
    _boardName = _text(prefs, _boardNameKey) ?? '';
    _alertsOn = _flag(prefs, _alertsKey) ?? false;
    _followed.addAll(_list(prefs, _followKey));
    try {
      final raw = _text(prefs, _sessionsKey);
      if (raw != null) {
        for (final item in jsonDecode(raw) as List) {
          try {
            final s = TestSession.fromJson(item as Map<String, dynamic>);
            _sessions[s.key] = s;
          } catch (_) {} // one damaged session must not lose the others
        }
      }
    } catch (_) {
      _sessions.clear();
    }
    _seenNotices = prefs.containsKey(_seenNoticesKey)
        ? _list(prefs, _seenNoticesKey)
        : null;
    try {
      final raw = _text(prefs, _ranksKey);
      if (raw != null) {
        (jsonDecode(raw) as Map<String, dynamic>).forEach((k, v) {
          final l = v as List;
          _ranks[k] = (l[0] as int, l[1] as int);
        });
      }
    } catch (_) {
      _ranks.clear();
    }

    try {
      final raw = _text(prefs, _pyqKey);
      if (raw != null) {
        (jsonDecode(raw) as Map<String, dynamic>).forEach((paper, answers) {
          final m = <int, int>{};
          (answers as Map<String, dynamic>).forEach((n, o) {
            final number = int.tryParse(n);
            if (number != null && o is int && o >= 0 && o < 4) m[number] = o;
          });
          _pyq[paper] = m;
        });
      }
    } catch (_) {
      _pyq.clear();
    }

    try {
      final raw = _text(prefs, _pyqScoresKey);
      if (raw != null) {
        (jsonDecode(raw) as Map<String, dynamic>).forEach((paper, v) {
          final last = PyqScore.fromJson((v as Map)['last']);
          final best = PyqScore.fromJson(v['best']);
          if (last != null) _pyqLast[paper] = last;
          if (best != null) _pyqBest[paper] = best;
        });
      }
    } catch (_) {
      _pyqLast.clear();
      _pyqBest.clear();
    }

    final savedCategory = _text(prefs, _categoryKey);
    for (final c in ReservationCategory.values) {
      if (c.name == savedCategory) _category = c;
    }

    try {
      final raw = _text(prefs, _attemptsKey);
      if (raw != null) {
        _attempts.addAll(
          (jsonDecode(raw) as List)
              .map((a) => Attempt.fromJson(a as Map<String, dynamic>)),
        );
      }
      final rawPractice = _text(prefs, _practiceKey);
      if (rawPractice != null) {
        (jsonDecode(rawPractice) as Map<String, dynamic>).forEach((id, value) {
          final v = value as Map<String, dynamic>;
          _practice[id] =
              PracticeStat(attempted: v['a'] as int, correct: v['c'] as int);
        });
      }
    } catch (_) {
      // Corrupt saved data: start fresh rather than crash.
      _attempts.clear();
      _practice.clear();
    }
    notifyListeners();
  }

  void toggleLang() => setLang(_lang == AppLang.hi ? AppLang.en : AppLang.hi);

  /// App-wide language; pages can still override it for themselves.
  void setLang(AppLang lang) {
    if (lang == _lang) return;
    _lang = lang;
    _prefs?.setString(_langKey, _lang.name);
    notifyListeners();
  }

  void addAttempt(Attempt attempt) {
    _attempts.insert(0, attempt);
    if (_attempts.length > _maxAttempts) _attempts.removeLast();
    _saveAttempts();
    notifyListeners();
  }

  void recordPractice(String subjectId, {required bool correct}) {
    final stat = _practice.putIfAbsent(subjectId, PracticeStat.new);
    stat.attempted++;
    if (correct) stat.correct++;
    _prefs?.setString(
      _practiceKey,
      jsonEncode({
        for (final e in _practice.entries)
          e.key: {'a': e.value.attempted, 'c': e.value.correct},
      }),
    );
    notifyListeners();
  }

  List<Attempt> attemptsFor(String examId) =>
      _attempts.where((a) => a.examId == examId).toList();

  /// The set to offer next: the one after the most recent attempt.
  int nextSet(String examId, String paperId, int setCount) {
    for (final a in _attempts) {
      if (a.examId == examId && a.paperId == paperId) {
        return (a.setIndex + 1) % setCount;
      }
    }
    return 0;
  }

  /// Best attempt for each set already taken.
  Map<int, Attempt> bestBySet(String examId, String paperId) {
    final best = <int, Attempt>{};
    for (final a
        in _attempts.where((a) => a.examId == examId && a.paperId == paperId)) {
      final current = best[a.setIndex];
      if (current == null || a.score > current.score) best[a.setIndex] = a;
    }
    return best;
  }

  /// Clears the mock-test history of one exam (its sets start again at Set 1).
  void resetExam(String examId) {
    _attempts.removeWhere((a) => a.examId == examId);
    _sessions.removeWhere((_, s) => s.examId == examId);
    _pyq.removeWhere((id, _) => id.startsWith('${examId}_'));
    _pyqLast.removeWhere((id, _) => id.startsWith('${examId}_'));
    _pyqBest.removeWhere((id, _) => id.startsWith('${examId}_'));
    _writePyq();
    _writePyqScores();
    _writeSessions();
    _saveAttempts();
    notifyListeners();
  }

  /// Clears all progress: mock history, practice stats, topics read and
  /// daily-challenge streak. Language and category settings are kept.
  void resetAll() {
    _attempts.clear();
    _practice.clear();
    _readTopics.clear();
    _extraReset();
    _saveAttempts();
    _prefs?.remove(_practiceKey);
    _prefs?.remove(_readKey);
    notifyListeners();
  }

  void _saveAttempts() => _prefs?.setString(
      _attemptsKey, jsonEncode(_attempts.map((a) => a.toJson()).toList()));
}
