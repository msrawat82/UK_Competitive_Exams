import '../data/models.dart';

/// One row of a leaderboard.
class LeaderEntry {
  const LeaderEntry(
      {required this.name,
      required this.score,
      required this.seconds,
      this.isMe = false});

  final String name;
  final double score;
  final int seconds;
  final bool isMe;
}

/// Where a learner stands among everyone who took the same mock set.
class RankResult {
  const RankResult({
    required this.rank,
    required this.total,
    required this.myScore,
    required this.top,
    required this.firstAttempt,
  });

  /// 1 = best. Learners with the same score share a rank.
  final int rank;

  /// Number of learners on this board (including this one).
  final int total;

  /// The score that counts on the board (the first attempt of this set).
  final double myScore;
  final List<LeaderEntry> top;

  /// False when this attempt was a retry; the board keeps the first one.
  final bool firstAttempt;

  /// Share of other learners scoring below this one (0–100).
  int get betterThanPercent =>
      total <= 1 ? 100 : (((total - rank) / (total - 1)) * 100).round();
}

/// A recruitment notice published by the app team (Firestore 'notices').
class Notice {
  const Notice({
    required this.id,
    required this.title,
    required this.body,
    required this.url,
    required this.examIds,
    required this.date,
  });

  final String id;
  final LText title;
  final LText body;

  /// Official page to open; empty if none.
  final String url;

  /// Exams this notice is about (empty = everyone).
  final List<String> examIds;
  final DateTime date;
}

/// Online features: mock-test rankings and job alerts. The app works fully
/// without them; [available] is false until Firebase is configured
/// (see docs/FIREBASE_SETUP.md).
abstract class CloudService {
  /// Set at start-up (main.dart); tests can swap in a fake.
  static CloudService instance = NoCloud();

  bool get available;

  /// Records the first attempt of a mock set and returns the rank.
  /// Throws when offline.
  Future<RankResult> submitScore({
    required String boardId,
    required String name,
    required double score,
    required double maxScore,
    required int seconds,
  });

  /// Current rank on [boardId] without adding a score; null if this learner
  /// has no score there yet. Throws when offline.
  Future<RankResult?> currentRank(String boardId);

  /// Latest notices, newest first. Throws when offline.
  Future<List<Notice>> notices({int limit = 30});

  /// The latest notices, sent again whenever one is added or changed.
  Stream<List<Notice>> watchNotices({int limit = 20});

  /// Asks for permission to show notifications; returns whether granted.
  Future<bool> enableNotifications();

  /// Follows exactly these topics (`all` and `exam_<id>`).
  Future<void> setTopics(Set<String> topics);
}

/// Used when Firebase is not configured: online features are hidden.
class NoCloud implements CloudService {
  @override
  bool get available => false;

  @override
  Future<RankResult> submitScore({
    required String boardId,
    required String name,
    required double score,
    required double maxScore,
    required int seconds,
  }) =>
      Future.error(StateError('Online features are not configured'));

  @override
  Future<RankResult?> currentRank(String boardId) =>
      Future.error(StateError('Online features are not configured'));

  @override
  Future<List<Notice>> notices({int limit = 30}) async => const [];

  @override
  Stream<List<Notice>> watchNotices({int limit = 20}) => const Stream.empty();

  @override
  Future<bool> enableNotifications() async => false;

  @override
  Future<void> setTopics(Set<String> topics) async {}
}

/// Leaderboard id for one set of one paper.
String boardIdFor(String examId, String paperId, int setIndex) =>
    '${examId}__${paperId}__s${setIndex + 1}';

/// Notification topic for an exam.
String examTopic(String examId) => 'exam_$examId';

/// Notification topics for the followed exams (plus general notices).
Set<String> alertTopics(Set<String> examIds) =>
    {'all', for (final id in examIds) examTopic(id)};
