/// Content models loaded from the bundled JSON in assets/content.
library;

import 'figure.dart';

export 'figure.dart';

enum AppLang { en, hi }

/// A piece of text in English and Hindi. If one language is missing in the
/// JSON, the other is used, so Hindi-only grammar options still display.
class LText {
  const LText(this.en, this.hi);

  final String en;
  final String hi;

  static const empty = LText('', '');

  factory LText.fromJson(Object? json) {
    if (json == null) return empty;
    if (json is String) return LText(json, json);
    final map = json as Map<String, dynamic>;
    final en = map['en'] as String?;
    final hi = map['hi'] as String?;
    return LText(en ?? hi ?? '', hi ?? en ?? '');
  }

  String of(AppLang lang) => lang == AppLang.hi ? hi : en;

  bool get isEmpty => en.isEmpty && hi.isEmpty;
}

enum ExamCategory { state, defence, national }

/// Reservation category used for category-wise minimum qualifying marks.
enum ReservationCategory { ur, obc, ews, sc, st }

enum ScoringType {
  /// No fixed pass mark: rank decides (e.g. PCS Paper I).
  merit,

  /// A category-wise minimum must be reached; then rank decides.
  minMarks,

  /// Pass/fail only; marks are not added to merit (e.g. CSAT, UTET).
  qualifying,
}

/// How a paper is judged in the real exam.
class ScoringRule {
  const ScoringRule(
      {required this.type,
      required this.minPercent,
      required this.note,
      this.allPercent});

  final ScoringType type;

  /// Minimum percentage of total marks, per category (empty for merit papers
  /// and for papers with one pass mark for everyone).
  final Map<ReservationCategory, double> minPercent;

  /// One minimum for every candidate (e.g. Army Agniveer, which has no
  /// caste-based reservation). JSON key "ALL".
  final double? allPercent;
  final LText note;

  static const merit =
      ScoringRule(type: ScoringType.merit, minPercent: {}, note: LText.empty);

  factory ScoringRule.fromJson(Map<String, dynamic>? json) {
    if (json == null) return merit;
    final type = switch (json['type']) {
      'min_marks' => ScoringType.minMarks,
      'qualifying' => ScoringType.qualifying,
      _ => ScoringType.merit,
    };
    final mins = <ReservationCategory, double>{};
    double? all;
    (json['min_percent'] as Map<String, dynamic>? ?? const {})
        .forEach((key, value) {
      final percent = (value as num).toDouble();
      if (key.toUpperCase() == 'ALL') {
        all = percent;
      } else {
        mins[ReservationCategory.values.byName(key.toLowerCase())] = percent;
      }
    });
    return ScoringRule(
        type: type,
        minPercent: mins,
        allPercent: all,
        note: LText.fromJson(json['note']));
  }

  bool get hasMinimum =>
      type != ScoringType.merit &&
      (allPercent != null || minPercent.isNotEmpty);

  /// True only when the pass mark really differs by reservation category.
  bool get isCategoryWise =>
      hasMinimum && allPercent == null && minPercent.values.toSet().length > 1;

  double? percentFor(ReservationCategory category) =>
      allPercent ?? minPercent[category] ?? minPercent[ReservationCategory.ur];
}

class PaperSection {
  const PaperSection({
    required this.title,
    required this.subjects,
    required this.questions,
    required this.marksPerQuestion,
  });

  final LText title;
  final List<String> subjects;
  final int questions;
  final double marksPerQuestion;

  factory PaperSection.fromJson(
      Map<String, dynamic> json, double defaultMarks) {
    return PaperSection(
      title: LText.fromJson(json['title']),
      subjects: List<String>.from(json['subjects'] as List),
      questions: json['questions'] as int,
      marksPerQuestion:
          (json['marks_per_question'] as num?)?.toDouble() ?? defaultMarks,
    );
  }
}

class ExamPaper {
  const ExamPaper({
    required this.id,
    required this.name,
    required this.durationMinutes,
    required this.negativeMarking,
    required this.qualifying,
    required this.sections,
    required this.scoring,
    this.descriptive = false,
    this.parts = const [],
    this.fixedTotalMarks,
  });

  final String id;
  final LText name;
  final int durationMinutes;

  /// Written answers checked by examiners (no multiple-choice questions).
  final bool descriptive;

  /// Parts of a descriptive paper with their marks.
  final List<PaperPart> parts;
  final double? fixedTotalMarks;

  /// Fraction of a question's marks deducted for a wrong answer (0.25 = 1/4).
  final double negativeMarking;
  final bool qualifying;
  final List<PaperSection> sections;
  final ScoringRule scoring;

  factory ExamPaper.fromJson(Map<String, dynamic> json) {
    final defaultMarks = (json['marks_per_question'] as num?)?.toDouble() ?? 1;
    return ExamPaper(
      id: json['id'] as String,
      name: LText.fromJson(json['name']),
      durationMinutes: json['duration_minutes'] as int,
      negativeMarking: (json['negative_marking'] as num?)?.toDouble() ?? 0,
      qualifying: json['qualifying'] as bool? ?? false,
      sections: (json['sections'] as List)
          .map((s) =>
              PaperSection.fromJson(s as Map<String, dynamic>, defaultMarks))
          .toList(),
      scoring: ScoringRule.fromJson(json['scoring'] as Map<String, dynamic>?),
      descriptive: json['kind'] == 'descriptive',
      parts: [
        for (final p in json['parts'] as List? ?? const [])
          PaperPart(LText.fromJson((p as Map<String, dynamic>)['title']),
              (p['marks'] as num).toDouble()),
      ],
      fixedTotalMarks: (json['total_marks'] as num?)?.toDouble(),
    );
  }

  /// Marks lost per wrong answer, e.g. 0.5 for a 2-mark question at 1/4.
  double get penaltyPerWrong =>
      sections.isEmpty ? 0 : sections.first.marksPerQuestion * negativeMarking;

  int get totalQuestions => sections.fold(0, (sum, s) => sum + s.questions);

  double get totalMarks =>
      fixedTotalMarks ??
      sections.fold(0.0, (sum, s) => sum + s.questions * s.marksPerQuestion);
}

class PaperPart {
  const PaperPart(this.title, this.marks);

  final LText title;
  final double marks;
}

class Exam {
  const Exam({
    required this.id,
    required this.category,
    required this.icon,
    required this.name,
    required this.shortName,
    required this.body,
    required this.posts,
    required this.eligibility,
    required this.applicants,
    required this.officialSite,
    required this.verify,
    required this.notes,
    required this.papers,
    required this.syllabus,
    required this.career,
  });

  /// Typical promotion path after selection.
  final LText career;

  final String id;
  final ExamCategory category;
  final String icon;
  final LText name;
  final LText shortName;
  final LText body;
  final LText posts;
  final LText eligibility;
  final LText applicants;
  final String officialSite;

  /// True when the pattern should be confirmed against the latest notification.
  final bool verify;
  final LText notes;
  final List<ExamPaper> papers;
  final List<LText> syllabus;

  factory Exam.fromJson(Map<String, dynamic> json) {
    return Exam(
      id: json['id'] as String,
      category: ExamCategory.values.byName(json['category'] as String),
      icon: json['icon'] as String? ?? 'school',
      name: LText.fromJson(json['name']),
      shortName: LText.fromJson(json['short_name'] ?? json['name']),
      body: LText.fromJson(json['body']),
      posts: LText.fromJson(json['posts']),
      eligibility: LText.fromJson(json['eligibility']),
      applicants: LText.fromJson(json['applicants']),
      officialSite: json['official_site'] as String? ?? '',
      verify: json['verify'] as bool? ?? false,
      notes: LText.fromJson(json['notes']),
      papers: (json['papers'] as List)
          .map((p) => ExamPaper.fromJson(p as Map<String, dynamic>))
          .toList(),
      syllabus:
          (json['syllabus'] as List? ?? const []).map(LText.fromJson).toList(),
      career: LText.fromJson(json['career']),
    );
  }

  /// True if any paper has category-wise (reservation) pass marks.
  bool get hasCategoryRules => papers.any((p) => p.scoring.isCategoryWise);

  /// Subject ids used by this exam, in the order they first appear.
  List<String> get subjectIds {
    final seen = <String>{};
    final ordered = <String>[];
    for (final paper in papers) {
      for (final section in paper.sections) {
        for (final id in section.subjects) {
          if (seen.add(id)) ordered.add(id);
        }
      }
    }
    return ordered;
  }
}

class Topic {
  const Topic({required this.id, required this.title, required this.content});

  final String id;
  final LText title;

  /// Light markdown: '## ' headings, '- ' bullets and **bold**.
  final LText content;

  factory Topic.fromJson(Map<String, dynamic> json) => Topic(
        id: json['id'] as String,
        title: LText.fromJson(json['title']),
        content: LText.fromJson(json['content']),
      );
}

class Subject {
  const Subject(
      {required this.id,
      required this.name,
      required this.icon,
      required this.topics});

  final String id;
  final LText name;
  final String icon;
  final List<Topic> topics;

  factory Subject.fromJson(Map<String, dynamic> json) => Subject(
        id: json['id'] as String,
        name: LText.fromJson(json['name']),
        icon: json['icon'] as String? ?? 'menu_book',
        topics: (json['topics'] as List? ?? const [])
            .map((t) => Topic.fromJson(t as Map<String, dynamic>))
            .toList(),
      );
}

class Question {
  const Question({
    required this.id,
    required this.subject,
    required this.difficulty,
    required this.text,
    required this.options,
    required this.answer,
    required this.explanation,
    this.area,
    this.why,
    this.district,
    this.figure,
    this.table,
    this.optionFigures,
    this.mock,
    this.mockOnly = false,
  });

  /// The one paper ('examId/paperId') whose mock tests ask this question; null
  /// for questions that any paper may ask. Figure questions have it, so that
  /// no two exams' mock tests show the same one.
  final String? mock;

  /// True for a question kept for those mock tests, out of practice.
  final bool mockOnly;

  /// District id for district-wise Uttarakhand GK questions.
  final String? district;

  final String id;
  final String subject;

  /// Finer study area (e.g. 'm_percentage'); null for older questions.
  final String? area;
  final int difficulty;
  final LText text;
  final List<LText> options;

  /// Index into [options] of the correct answer.
  final int answer;
  final LText explanation;

  /// The figure or table shown under [text].
  final QuestionFigure? figure;
  final QuestionTable? table;

  /// The figure of each option, when the options are figures. [options] then
  /// holds their names ("Figure A").
  final List<QuestionFigure?>? optionFigures;

  /// True when the question cannot be answered from its words alone.
  bool get hasFigure =>
      figure != null || table != null || optionFigures != null;

  /// Per option: why that option is wrong (null for the answer or unknown).
  final List<LText?>? why;

  /// Why option [i] is wrong, if known.
  LText? whyNot(int i) {
    final w = why;
    if (w == null || i < 0 || i >= w.length || i == answer) return null;
    return w[i];
  }

  factory Question.fromJson(Map<String, dynamic> json) => Question(
        id: json['id'] as String,
        subject: json['subject'] as String,
        difficulty: json['difficulty'] as int? ?? 1,
        text: LText.fromJson(json['q']),
        options: (json['options'] as List).map(LText.fromJson).toList(),
        answer: json['answer'] as int,
        explanation: LText.fromJson(json['explanation']),
        area: json['area'] as String?,
        district: json['district'] as String?,
        figure: QuestionFigure.fromJson(json['fig']),
        table: QuestionTable.fromJson(json['tbl']),
        optionFigures: json['of'] is List
            ? [for (final f in json['of'] as List) QuestionFigure.fromJson(f)]
            : null,
        mock: json['mock'] as String?,
        mockOnly: json['mockOnly'] as bool? ?? false,
        why: (json['why'] as List?)
            ?.map((w) => w == null ? null : LText.fromJson(w))
            .toList(),
      );
}
