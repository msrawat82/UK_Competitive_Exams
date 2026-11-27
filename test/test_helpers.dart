import 'dart:io';

import 'package:uk_learning_app/data/content_repository.dart';

/// Loads the real bundled content from disk (tests run from the project root).
ContentRepository loadRepoFromDisk() {
  final questionFiles = Directory('assets/content/questions')
      .listSync(recursive: true)
      .whereType<File>()
      .where((f) => f.path.endsWith('.json'))
      .map((f) => f.readAsStringSync())
      .toList();
  return ContentRepository.fromJsonStrings(
    examsJson: File('assets/content/exams.json').readAsStringSync(),
    subjectsJson: File('assets/content/subjects.json').readAsStringSync(),
    questionFiles: questionFiles,
    factFilesJson: File('assets/content/notes_generated.json').existsSync()
        ? File('assets/content/notes_generated.json').readAsStringSync()
        : null,
    extraNotesJson: File('assets/content/notes_extra.json').existsSync()
        ? File('assets/content/notes_extra.json').readAsStringSync()
        : null,
    areasJson: File('assets/content/areas.json').existsSync()
        ? File('assets/content/areas.json').readAsStringSync()
        : null,
    districtsJson: _read('assets/content/districts.json'),
    currentAffairsJson: _read('assets/content/current_affairs.json'),
    linksJson: _read('assets/content/links.json'),
    diagramsJson: _read('assets/content/diagrams.json'),
    stateMapJson: _read('assets/content/uk_map.json'),
    writingJson: File('assets/content/writing.json').existsSync()
        ? File('assets/content/writing.json').readAsStringSync()
        : null,
  );
}

String? _read(String path) =>
    File(path).existsSync() ? File(path).readAsStringSync() : null;
