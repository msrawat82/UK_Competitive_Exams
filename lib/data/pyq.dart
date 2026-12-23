import 'dart:convert';

import 'package:flutter/services.dart';

import 'models.dart';

export 'figure.dart';

/// One previous-year paper as listed in assets/content/pyq/index.json.
class PyqInfo {
  const PyqInfo({
    required this.id,
    required this.exam,
    required this.year,
    required this.title,
    required this.count,
    this.minutes,
    this.skipped = 0,
    this.keyed = false,
    this.cancelled = 0,
    this.noKey = 0,
  });

  final String id;
  final String exam;
  final String year;
  final LText title;
  final int count;
  final int? minutes;

  /// Questions left out because they need a figure or could not be read.
  final int skipped;

  /// True when the paper has the official answers, so it can be scored.
  /// [count] is then the number of questions that can be scored.
  final bool keyed;

  /// Questions the commission cancelled, and questions with no answer key.
  /// Both are left out of a keyed paper.
  final int cancelled;
  final int noKey;

  static PyqInfo? fromJson(Object? json) {
    if (json is! Map) return null;
    final id = json['id'], exam = json['exam'];
    if (id is! String || exam is! String) return null;
    return PyqInfo(
      id: id,
      exam: exam,
      year: '${json['year'] ?? ''}',
      title: LText.fromJson(json['title']),
      count: (json['count'] as num?)?.toInt() ?? 0,
      minutes: (json['minutes'] as num?)?.toInt(),
      skipped: (json['skipped'] as num?)?.toInt() ?? 0,
      keyed: json['keyed'] == true,
      cancelled: (json['cancelled'] as num?)?.toInt() ?? 0,
      noKey: (json['nokey'] as num?)?.toInt() ?? 0,
    );
  }
}

/// A question as printed in the paper. [answer] is the index (0-3) of the
/// official correct option; it is null in papers that have no answer key.
class PyqQuestion {
  const PyqQuestion(this.number, this.text, this.options,
      {this.answer,
      this.translated = const {},
      this.figure,
      this.table,
      this.textAfter,
      this.optionFigures,
      this.unofficial = false});

  /// The question number in the original paper.
  final int number;
  final LText text;
  final List<LText> options;

  /// Index of the correct option, or null when the paper has no key.
  final int? answer;

  /// Languages ('en' / 'hi') whose text was translated by the app because the
  /// printed paper has the question in the other language only.
  final Set<String> translated;

  /// The figure or table printed with the question, shown under [text], and
  /// any wording that comes after it.
  final QuestionFigure? figure;
  final QuestionTable? table;
  final LText? textAfter;

  /// The figure of each option, when the options are figures (null where an
  /// option is words).
  final List<QuestionFigure?>? optionFigures;

  /// True when [answer] did not come from an answer key.
  final bool unofficial;

  /// True when the text shown in [lang] is a translation.
  bool isTranslatedFor(AppLang lang) =>
      translated.contains(lang == AppLang.hi ? 'hi' : 'en');

  static PyqQuestion? fromJson(Object? json) {
    if (json is! Map) return null;
    final n = json['n'], opts = json['options'];
    if (n is! num || opts is! List || opts.length != 4) return null;
    final text = LText.fromJson(json['q']);
    if (text.en.trim().isEmpty && text.hi.trim().isEmpty) return null;
    final a = json['a'];
    return PyqQuestion(
        n.toInt(), text, [for (final o in opts) LText.fromJson(o)],
        answer: a is int && a >= 0 && a < 4 ? a : null,
        unofficial: json['u'] == 1,
        figure: QuestionFigure.fromJson(json['fig']),
        table: QuestionTable.fromJson(json['tbl']),
        textAfter: json['q2'] == null ? null : LText.fromJson(json['q2']),
        optionFigures: json['of'] is List
            ? [for (final f in json['of'] as List) QuestionFigure.fromJson(f)]
            : null,
        translated: {
          if (json['t'] is List)
            for (final l in json['t'] as List)
              if (l == 'en' || l == 'hi') l as String
        });
  }

  /// True when this question was cancelled or has no key (see [PyqStore.load]).
  bool get hasKey => answer != null;
}

/// The result of scoring a candidate's answers against a paper's answer key.
class PyqScore {
  const PyqScore({
    required this.correct,
    required this.wrong,
    required this.unattempted,
    required this.marks,
    required this.maxMarks,
  });

  final int correct;
  final int wrong;
  final int unattempted;

  /// Marks after the negative marking; can be below zero.
  final double marks;
  final double maxMarks;

  int get total => correct + wrong + unattempted;
  int get attempted => correct + wrong;

  /// Share of attempted questions that were right (0 when none were attempted).
  double get accuracy => attempted == 0 ? 0 : correct / attempted;

  /// Marks as a share of the maximum (0 when nothing can be scored).
  double get percent => maxMarks <= 0 ? 0 : marks / maxMarks * 100;

  Map<String, Object> toJson() => {
        'c': correct,
        'w': wrong,
        'u': unattempted,
        'm': marks,
        't': maxMarks,
      };

  static PyqScore? fromJson(Object? json) {
    if (json is! Map) return null;
    final c = json['c'],
        w = json['w'],
        u = json['u'],
        m = json['m'],
        t = json['t'];
    if (c is! num || w is! num || u is! num || m is! num || t is! num) {
      return null;
    }
    return PyqScore(
        correct: c.toInt(),
        wrong: w.toInt(),
        unattempted: u.toInt(),
        marks: m.toDouble(),
        maxMarks: t.toDouble());
  }
}

class PyqPaper {
  const PyqPaper(this.info, this.questions);

  final PyqInfo info;
  final List<PyqQuestion> questions;

  /// Scores [answers] (question number -> chosen option index) against the key.
  /// Each right answer earns [marksPerQuestion]; each wrong one loses
  /// [marksPerQuestion] x [negativeFraction] (0.25 = a quarter). Questions with
  /// no key are never counted.
  PyqScore score(Map<int, int> answers,
      {double marksPerQuestion = 1, double negativeFraction = 0}) {
    var correct = 0, wrong = 0, unattempted = 0;
    for (final q in questions) {
      final key = q.answer;
      if (key == null) continue;
      final chosen = answers[q.number];
      if (chosen == null) {
        unattempted++;
      } else if (chosen == key) {
        correct++;
      } else {
        wrong++;
      }
    }
    final marks = correct * marksPerQuestion -
        wrong * marksPerQuestion * negativeFraction;
    return PyqScore(
        correct: correct,
        wrong: wrong,
        unattempted: unattempted,
        marks: marks,
        maxMarks: (correct + wrong + unattempted) * marksPerQuestion);
  }
}

/// Loads past papers from the app's assets, only when they are opened.
class PyqStore {
  PyqStore(this._bundle, {this.base = 'assets/content/pyq'});

  /// A store that serves the given JSON documents (for tests).
  PyqStore.fromData(Map<String, String> files)
      : _bundle = null,
        _files = files,
        base = '';

  static PyqStore instance = PyqStore(rootBundle);

  final AssetBundle? _bundle;
  Map<String, String>? _files;
  final String base;
  List<PyqInfo>? _index;

  Future<String?> _read(String name) async {
    if (_files != null) return _files![name];
    try {
      return await _bundle!.loadString('$base/$name');
    } catch (_) {
      return null;
    }
  }

  /// Every paper, newest first within each exam. Empty if none are bundled.
  Future<List<PyqInfo>> index() async {
    if (_index != null) return _index!;
    final raw = await _read('index.json');
    final out = <PyqInfo>[];
    if (raw != null) {
      try {
        for (final item in jsonDecode(raw) as List) {
          final info = PyqInfo.fromJson(item);
          if (info != null && info.count > 0) out.add(info);
        }
      } catch (_) {}
    }
    return _index = out;
  }

  Future<List<PyqInfo>> forExam(String examId) async =>
      (await index()).where((p) => p.exam == examId).toList();

  /// The index if it has been read already (null before that). Lets a screen
  /// decide at once whether an exam has scored papers.
  List<PyqInfo>? get loadedIndex => _index;

  Future<PyqPaper?> load(PyqInfo info) async {
    final raw = await _read('${info.id}.json');
    if (raw == null) return null;
    try {
      final json = jsonDecode(raw) as Map;
      final qs = <PyqQuestion>[
        for (final q in (json['questions'] as List? ?? const []))
          if (PyqQuestion.fromJson(q) case final PyqQuestion question)
            // A keyed paper leaves out cancelled questions and ones with no key.
            if (!info.keyed || question.hasKey) question
      ];
      return PyqPaper(info, qs);
    } catch (_) {
      return null;
    }
  }
}
