import 'models.dart';

/// One essay topic offered in a choice question, with its model outline.
class WritingChoice {
  const WritingChoice(this.topic, this.model);

  final LText topic;
  final LText model;
}

/// A written question of a descriptive paper (UPSC CAPF Paper II).
class WritingTask {
  const WritingTask({
    required this.id,
    required this.kind,
    required this.part,
    required this.marks,
    required this.words,
    required this.title,
    required this.prompt,
    required this.model,
    required this.checklist,
    required this.choices,
  });

  final String id;

  /// essay, argument, report, precis, comprehension or language.
  final String kind;
  final String part;
  final double marks;

  /// Suggested length in words (0 = no limit).
  final int words;
  final LText title;
  final LText prompt;
  final LText model;
  final List<LText> checklist;

  /// Essay topics to choose from (empty for other tasks).
  final List<WritingChoice> choices;

  factory WritingTask.fromJson(Map<String, dynamic> json) => WritingTask(
        id: json['id'] as String,
        kind: json['kind'] as String,
        part: json['part'] as String? ?? '',
        marks: (json['marks'] as num).toDouble(),
        words: json['words'] as int? ?? 0,
        title: LText.fromJson(json['title']),
        prompt: LText.fromJson(json['prompt']),
        model: LText.fromJson(json['model']),
        checklist: [
          for (final c in json['checklist'] as List? ?? const [])
            LText.fromJson(c)
        ],
        choices: [
          for (final c in json['choices'] as List? ?? const [])
            WritingChoice(LText.fromJson((c as Map<String, dynamic>)['topic']),
                LText.fromJson(c['model'])),
        ],
      );
}

class WritingSet {
  const WritingSet(this.number, this.tasks);

  final int number;
  final List<WritingTask> tasks;

  double get maxMarks => tasks.fold(0.0, (sum, t) => sum + t.marks);
}

/// Parses writing.json: {"examId/paperId": {"sets": [...]}}.
Map<String, List<WritingSet>> parseWritingSets(Map<String, dynamic> json) => {
      for (final entry in json.entries)
        entry.key: [
          for (final s in (entry.value as Map<String, dynamic>)['sets'] as List)
            WritingSet(
              (s as Map<String, dynamic>)['set'] as int,
              [
                for (final t in s['tasks'] as List)
                  WritingTask.fromJson(t as Map<String, dynamic>)
              ],
            ),
        ],
    };

int countWords(String text) =>
    text.trim().isEmpty ? 0 : text.trim().split(RegExp(r'\s+')).length;
