import 'dart:convert';
import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

import '../widgets/diagram_view.dart';
import 'districts.dart';
import 'extras.dart';
import 'models.dart';
import 'writing.dart';

/// All exam, subject and question content, loaded once at startup from the
/// JSON files bundled in assets/content (works fully offline).
class ContentRepository {
  ContentRepository({
    required this.exams,
    required this.subjects,
    required this.questions,
    this.writingSets = const {},
    this.areaNames = const {},
    this.areaTopics = const {},
    this.districts = const [],
    this.stateMap = StateMap.empty,
    this.diagrams = const [],
    this.currentAffairs = CurrentAffairs.empty,
    this.officialLinks = OfficialLinks.empty,
  });

  /// Diagrams shown at the top of study topics.
  final List<Diagram> diagrams;

  List<Diagram> diagramsFor(String subjectId, String topicId) =>
      diagrams.where((d) => d.topic == '$subjectId/$topicId').toList();

  final CurrentAffairs currentAffairs;
  final OfficialLinks officialLinks;

  /// The 13 districts of Uttarakhand.
  final List<District> districts;

  /// District outlines for the clickable state map.
  final StateMap stateMap;

  List<Question> districtQuestions(String districtId) =>
      questions.where((q) => q.district == districtId).toList();

  /// Area id → 'subject/topic' that explains it (the "Read more" link).
  final Map<String, String> areaTopics;

  /// The study topic to read for [q], as (subject, index into its topics).
  (Subject, int)? topicFor(Question q) {
    final link = q.area == null ? null : areaTopics[q.area];
    if (link == null) return null;
    final parts = link.split('/');
    final subject = subjects[parts.first];
    if (subject == null || parts.length < 2) return null;
    final i = subject.topics.indexWhere((t) => t.id == parts[1]);
    return i < 0 ? null : (subject, i);
  }

  /// Area id → name (see tool/gen/areas.py).
  final Map<String, LText> areaNames;

  /// Writing sets of descriptive papers, keyed 'examId/paperId'.
  final Map<String, List<WritingSet>> writingSets;

  List<WritingSet> writingSetsFor(Exam exam, ExamPaper paper) =>
      writingSets['${exam.id}/${paper.id}'] ?? const [];

  final List<Exam> exams;
  final Map<String, Subject> subjects;
  final List<Question> questions;

  static const _base = 'assets/content';

  /// How many background workers share the parsing of the question bank.
  static const _workers = 4;

  static Future<ContentRepository> load(AssetBundle bundle) async {
    // Not cached: the parsed content is kept, so holding the text as well
    // would only take memory.
    Future<String?> read(String name) async {
      try {
        return await bundle.loadString('$_base/$name', cache: false);
      } catch (_) {
        return null; // An optional file that this build does not have.
      }
    }

    // Asked first, so that the web app does not request files that are not there.
    final bundled =
        (await AssetManifest.loadFromAssetBundle(bundle)).listAssets().toSet();
    Future<Uint8List?> readBytes(String name) async {
      // Not every subject has both a hand-written and a generated file.
      if (!bundled.contains('$_base/$name')) return null;
      final data = await bundle.load('$_base/$name');
      return data.buffer.asUint8List(data.offsetInBytes, data.lengthInBytes);
    }

    final examsJson = (await read('exams.json'))!;
    final subjectsJson = (await read('subjects.json'))!;
    final subjectIds = (jsonDecode(subjectsJson) as List)
        .map((s) => (s as Map<String, dynamic>)['id'] as String);

    // Each subject's questions live in questions/<subject id>.json (written by
    // hand) and questions/generated/<subject id>.json (tool/generate_questions.py).
    final questionFiles = (await Future.wait([
      for (final id in subjectIds) ...[
        readBytes('questions/$id.json'),
        readBytes('questions/generated/$id.json'),
      ]
    ]))
        .nonNulls
        .toList();

    final [
      facts,
      extraNotes,
      areas,
      districts,
      currentAffairs,
      stateMap,
      diagrams,
      links,
      writing
    ] = await Future.wait([
      for (final name in const [
        'notes_generated.json',
        'notes_extra.json',
        'areas.json',
        'districts.json',
        'current_affairs.json',
        'uk_map.json',
        'diagrams.json',
        'links.json',
        'writing.json',
      ])
        read(name)
    ]);

    return ContentRepository.fromJsonStrings(
      examsJson: examsJson,
      subjectsJson: subjectsJson,
      parsedQuestions: await _parseInParallel(questionFiles),
      factFilesJson: facts,
      extraNotesJson: extraNotes,
      writingJson: writing,
      areasJson: areas,
      districtsJson: districts,
      currentAffairsJson: currentAffairs,
      linksJson: links,
      diagramsJson: diagrams,
      stateMapJson: stateMap,
    );
  }

  /// Parses the question files on several cores at once (on the web, one after
  /// another) and returns their questions in the order of the files.
  static Future<List<Question>> _parseInParallel(List<Uint8List> files) async {
    // Deal the files out by size, biggest first, to the least loaded worker.
    final bySize = List.generate(files.length, (i) => i)
      ..sort((a, b) => files[b].length.compareTo(files[a].length));
    final shares = List.generate(_workers, (_) => <int>[]);
    final load = List.filled(_workers, 0);
    for (final i in bySize) {
      final w = load.indexOf(load.reduce(min));
      shares[w].add(i);
      load[w] += files[i].length;
    }
    final parsed = await Future.wait([
      for (final share in shares)
        compute(_parseQuestions, [for (final i in share) files[i]])
    ]);
    final byFile = List<List<Question>>.filled(files.length, const []);
    for (var w = 0; w < _workers; w++) {
      for (var k = 0; k < shares[w].length; k++) {
        byFile[shares[w][k]] = parsed[w][k];
      }
    }
    return [for (final questions in byFile) ...questions];
  }

  static List<List<Question>> _parseQuestions(List<Uint8List> files) {
    // Reads straight from the bytes, without first making one huge string.
    final reader = utf8.decoder.fuse(json.decoder);
    return [
      for (final file in files)
        [
          for (final q in reader.convert(file) as List)
            Question.fromJson(q as Map<String, dynamic>)
        ]
    ];
  }

  factory ContentRepository.fromJsonStrings({
    required String examsJson,
    required String subjectsJson,
    List<String> questionFiles = const [],
    List<Question> parsedQuestions = const [],
    String? factFilesJson,
    String? extraNotesJson,
    String? writingJson,
    String? areasJson,
    String? districtsJson,
    String? currentAffairsJson,
    String? linksJson,
    String? diagramsJson,
    String? stateMapJson,
  }) {
    final exams = (jsonDecode(examsJson) as List)
        .map((e) => Exam.fromJson(e as Map<String, dynamic>))
        .toList();
    // Fact-file topics (tables from tool/generate_questions.py) go after the
    // hand-written notes of each subject.
    final factFiles = factFilesJson == null
        ? const <String, dynamic>{}
        : jsonDecode(factFilesJson) as Map<String, dynamic>;
    // Detailed notes (assets/content/notes_extra.json) follow the core notes.
    final extraNotes = extraNotesJson == null
        ? const <String, dynamic>{}
        : jsonDecode(extraNotesJson) as Map<String, dynamic>;
    final subjectList = (jsonDecode(subjectsJson) as List).map((s) {
      final map = Map<String, dynamic>.from(s as Map<String, dynamic>);
      final detailed = extraNotes[map['id']] as List?;
      if (detailed != null) {
        map['topics'] = [...(map['topics'] as List? ?? const []), ...detailed];
      }
      final extra = factFiles[map['id']] as List?;
      if (extra != null) {
        map['topics'] = [...(map['topics'] as List? ?? const []), ...extra];
      }
      return Subject.fromJson(map);
    });
    final questions = <Question>[
      ...parsedQuestions,
      for (final file in questionFiles)
        ...(jsonDecode(file) as List)
            .map((q) => Question.fromJson(q as Map<String, dynamic>)),
    ];
    return ContentRepository(
      exams: exams,
      subjects: {for (final s in subjectList) s.id: s},
      questions: questions,
      areaNames: areasJson == null
          ? const {}
          : {
              for (final e
                  in (jsonDecode(areasJson) as Map<String, dynamic>).entries)
                e.key: LText.fromJson(e.value),
            },
      stateMap: stateMapJson == null
          ? StateMap.empty
          : StateMap.fromJson(jsonDecode(stateMapJson) as Map<String, dynamic>),
      diagrams: diagramsJson == null
          ? const []
          : (jsonDecode(diagramsJson) as List)
              .map((d) => Diagram.fromJson(d as Map<String, dynamic>))
              .toList(),
      currentAffairs: currentAffairsJson == null
          ? CurrentAffairs.empty
          : CurrentAffairs.fromJson(
              jsonDecode(currentAffairsJson) as Map<String, dynamic>),
      officialLinks: linksJson == null
          ? OfficialLinks.empty
          : OfficialLinks.fromJson(
              jsonDecode(linksJson) as Map<String, dynamic>),
      districts: districtsJson == null
          ? const []
          : (jsonDecode(districtsJson) as List)
              .map((d) => District.fromJson(d as Map<String, dynamic>))
              .toList(),
      areaTopics: areasJson == null
          ? const {}
          : {
              for (final e
                  in (jsonDecode(areasJson) as Map<String, dynamic>).entries)
                if ((e.value as Map)['topic'] is String)
                  e.key: (e.value as Map)['topic'] as String,
            },
      writingSets: writingJson == null
          ? const {}
          : parseWritingSets(jsonDecode(writingJson) as Map<String, dynamic>),
    );
  }

  /// The questions of these subjects that can be practised (those kept for one
  /// paper's mock tests are left out).
  List<Question> questionsFor(Iterable<String> subjectIds) {
    final ids = subjectIds.toSet();
    return questions
        .where((q) => !q.mockOnly && ids.contains(q.subject))
        .toList();
  }

  /// The questions of these subjects reserved for the mock tests of [paper],
  /// given as 'examId/paperId'.
  List<Question> questionsReservedFor(
      String paper, Iterable<String> subjectIds) {
    final ids = subjectIds.toSet();
    return questions
        .where((q) => q.mock == paper && ids.contains(q.subject))
        .toList();
  }

  late final Map<String, Question> _byId = {for (final q in questions) q.id: q};

  Question? questionById(String id) => _byId[id];

  /// The day's challenge: [count] questions from different subjects, the
  /// same for everyone on that date and different on the next.
  List<Question> dailyQuestions(DateTime day, {int count = 10}) {
    if (questions.isEmpty) return const [];
    final seed = day.year * 10000 + day.month * 100 + day.day;
    final rng = Random(seed);
    final bySubject = <String, List<Question>>{};
    for (final q in questions) {
      if (!q.mockOnly) bySubject.putIfAbsent(q.subject, () => []).add(q);
    }
    for (final pool in bySubject.values) {
      pool.sort((a, b) => a.id.compareTo(b.id));
    }
    final subjectIds = bySubject.keys.toList()..sort();
    subjectIds.shuffle(rng);
    final picked = <Question>[];
    var round = 0;
    while (picked.length < count && round < count) {
      for (final id in subjectIds) {
        if (picked.length >= count) break;
        final pool = bySubject[id]!;
        final q = pool[rng.nextInt(pool.length)];
        if (!picked.contains(q)) picked.add(q);
      }
      round++;
    }
    return picked;
  }

  Exam? examById(String id) {
    for (final exam in exams) {
      if (exam.id == id) return exam;
    }
    return null;
  }
}
