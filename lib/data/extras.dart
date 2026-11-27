import 'models.dart';

/// The curated current-affairs capsule (assets/content/current_affairs.json).
class CurrentAffairs {
  const CurrentAffairs({required this.asOf, required this.sections});

  final LText asOf;
  final List<(LText, List<(LText, LText)>)> sections;

  static const empty = CurrentAffairs(asOf: LText.empty, sections: []);

  factory CurrentAffairs.fromJson(Map<String, dynamic> json) => CurrentAffairs(
        asOf: LText.fromJson(json['as_of']),
        sections: [
          for (final s in json['sections'] as List)
            (
              LText.fromJson((s as Map<String, dynamic>)['title']),
              [
                for (final i in s['items'] as List)
                  (
                    LText.fromJson((i as Map<String, dynamic>)['date']),
                    LText.fromJson(i['text'])
                  ),
              ]
            ),
        ],
      );
}

class OfficialLink {
  const OfficialLink(this.label, this.kind, this.url);

  final LText label;

  /// notices, papers, keys, syllabus, results, calendar, admit, apply, home …
  final String kind;
  final String url;
}

/// A recruiting body and its official pages (assets/content/links.json).
class RecruitingBody {
  const RecruitingBody(
      {required this.id,
      required this.name,
      required this.examIds,
      required this.links});

  final String id;
  final LText name;
  final List<String> examIds;
  final List<OfficialLink> links;

  factory RecruitingBody.fromJson(Map<String, dynamic> json) => RecruitingBody(
        id: json['id'] as String,
        name: LText.fromJson(json['name']),
        examIds: (json['exams'] as List).cast<String>(),
        links: [
          for (final l in json['links'] as List)
            OfficialLink(LText.fromJson((l as Map<String, dynamic>)['label']),
                l['kind'] as String, l['url'] as String),
        ],
      );
}

class OfficialLinks {
  const OfficialLinks({required this.checked, required this.bodies});

  final LText checked;
  final List<RecruitingBody> bodies;

  static const empty = OfficialLinks(checked: LText.empty, bodies: []);

  RecruitingBody? forExam(String examId) {
    for (final b in bodies) {
      if (b.examIds.contains(examId)) return b;
    }
    return null;
  }

  factory OfficialLinks.fromJson(Map<String, dynamic> json) => OfficialLinks(
        checked: LText.fromJson(json['checked']),
        bodies: (json['bodies'] as List)
            .map((b) => RecruitingBody.fromJson(b as Map<String, dynamic>))
            .toList(),
      );
}
