/// A mock test (or writing paper) that was started but not finished, saved on
/// the device so the learner can resume where they left off.
class TestSession {
  TestSession({
    required this.examId,
    required this.paperId,
    required this.setIndex,
    required this.signature,
    required this.total,
    required this.remainingSeconds,
    required this.savedAt,
    this.index = 0,
    this.answers = const {},
    this.marked = const [],
    this.texts = const [],
    this.choices = const [],
    this.writing = false,
  });

  final String examId;
  final String paperId;

  /// Which of the paper's sets (0-based).
  final int setIndex;

  /// Fingerprint of the set's questions. If the questions change in an app
  /// update the saved answers no longer fit, and the session is dropped.
  final String signature;

  /// Number of questions (or tasks, for a writing paper).
  final int total;

  /// Time left. The clock stops while the learner is away.
  final int remainingSeconds;
  final DateTime savedAt;

  /// The question or task the learner was on (0-based).
  final int index;

  /// Question id → chosen option (multiple-choice papers).
  final Map<String, int> answers;

  /// Question ids marked for review.
  final List<String> marked;

  /// Written answers and chosen essay topics (writing papers).
  final List<String> texts;
  final List<int> choices;
  final bool writing;

  /// One saved session per paper.
  String get key => '$examId/$paperId';

  /// Questions answered, or tasks with some text.
  int get answered =>
      writing ? texts.where((t) => t.trim().isNotEmpty).length : answers.length;

  /// Whether there is anything worth resuming.
  bool get hasProgress => answered > 0 || marked.isNotEmpty;

  Map<String, dynamic> toJson() => {
        'exam': examId,
        'paper': paperId,
        'set': setIndex,
        'sig': signature,
        'total': total,
        'left': remainingSeconds,
        'at': savedAt.toIso8601String(),
        'i': index,
        if (!writing) 'a': answers,
        if (!writing) 'm': marked,
        if (writing) 't': texts,
        if (writing) 'c': choices,
        'w': writing,
      };

  /// Throws if the data is damaged (the caller then drops this session).
  factory TestSession.fromJson(Map<String, dynamic> j) {
    final writing = j['w'] == true;
    final total = j['total'] as int;
    if (total <= 0) throw const FormatException('empty session');
    return TestSession(
      examId: j['exam'] as String,
      paperId: j['paper'] as String,
      setIndex: j['set'] as int,
      signature: j['sig'] as String,
      total: total,
      remainingSeconds: (j['left'] as int).clamp(1, 1 << 30),
      savedAt: DateTime.parse(j['at'] as String),
      index: (j['i'] as int).clamp(0, total - 1),
      answers: writing
          ? const {}
          : {
              for (final e in (j['a'] as Map).entries)
                e.key as String: e.value as int
            },
      marked: writing ? const [] : (j['m'] as List).cast<String>(),
      texts: writing ? (j['t'] as List).cast<String>() : const [],
      choices: writing ? (j['c'] as List).cast<int>() : const [],
      writing: writing,
    );
  }
}

/// A short fingerprint (FNV-1a) of the ids that make up a set.
String signatureOf(Iterable<String> ids) {
  var hash = 0x811c9dc5;
  for (final id in ids) {
    for (final unit in id.codeUnits) {
      hash = ((hash ^ unit) * 0x01000193) & 0x7fffffff;
    }
    hash = ((hash ^ 0x2c) * 0x01000193) & 0x7fffffff;
  }
  return hash.toRadixString(16);
}
