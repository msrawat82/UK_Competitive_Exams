import 'dart:convert';

import 'package:flutter/services.dart';

import 'models.dart';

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
  });

  final String id;
  final String exam;
  final String year;
  final LText title;
  final int count;
  final int? minutes;

  /// Questions left out because they need a figure or could not be read.
  final int skipped;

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
    );
  }
}

/// A question as printed in the paper. There is no answer: the official
/// answer keys have not been added yet.
class PyqQuestion {
  const PyqQuestion(this.number, this.text, this.options);

  /// The question number in the original paper.
  final int number;
  final LText text;
  final List<LText> options;

  static PyqQuestion? fromJson(Object? json) {
    if (json is! Map) return null;
    final n = json['n'], opts = json['options'];
    if (n is! num || opts is! List || opts.length != 4) return null;
    final text = LText.fromJson(json['q']);
    if (text.en.trim().isEmpty && text.hi.trim().isEmpty) return null;
    return PyqQuestion(
        n.toInt(), text, [for (final o in opts) LText.fromJson(o)]);
  }
}

class PyqPaper {
  const PyqPaper(this.info, this.questions);

  final PyqInfo info;
  final List<PyqQuestion> questions;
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

  Future<PyqPaper?> load(PyqInfo info) async {
    final raw = await _read('${info.id}.json');
    if (raw == null) return null;
    try {
      final json = jsonDecode(raw) as Map;
      final qs = <PyqQuestion>[
        for (final q in (json['questions'] as List? ?? const []))
          if (PyqQuestion.fromJson(q) case final PyqQuestion question) question
      ];
      return PyqPaper(info, qs);
    } catch (_) {
      return null;
    }
  }
}
