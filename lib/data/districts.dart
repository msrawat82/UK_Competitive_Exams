import 'models.dart';

/// A named item with a short note (place, fair, institution).
class NotedItem {
  const NotedItem(this.name, this.note);

  final LText name;
  final LText note;

  factory NotedItem.fromJson(Map<String, dynamic> json) =>
      NotedItem(LText.fromJson(json['name']), LText.fromJson(json['note']));
}

/// One district of Uttarakhand (assets/content/districts.json, written by
/// tool/gen/uk_districts.py).
class District {
  const District({
    required this.id,
    required this.name,
    required this.division,
    required this.stats,
    required this.places,
    required this.fairs,
    required this.institutions,
    required this.facts,
  });

  final String id;
  final LText name;

  /// 'garhwal' or 'kumaon'.
  final String division;

  /// Label → value rows (headquarters, area, census figures …).
  final List<(LText, LText)> stats;
  final List<NotedItem> places;
  final List<NotedItem> fairs;
  final List<NotedItem> institutions;
  final List<LText> facts;

  bool get isKumaon => division == 'kumaon';

  static List<NotedItem> _items(Object? list) => (list as List? ?? const [])
      .map((e) => NotedItem.fromJson(e as Map<String, dynamic>))
      .toList();

  factory District.fromJson(Map<String, dynamic> json) => District(
        id: json['id'] as String,
        name: LText.fromJson(json['name']),
        division: json['division'] as String,
        stats: [
          for (final s in json['stats'] as List)
            (
              LText.fromJson((s as Map<String, dynamic>)['label']),
              LText.fromJson(s['value'])
            ),
        ],
        places: _items(json['places']),
        fairs: _items(json['fairs']),
        institutions: _items(json['institutions']),
        facts: (json['facts'] as List).map(LText.fromJson).toList(),
      );
}

/// Outline of one district on the state map (coordinates 0–1, north up).
class DistrictShape {
  const DistrictShape(this.points, this.label);

  final List<(double, double)> points;

  /// Where to write the district's name.
  final (double, double) label;
}

/// District outlines of Uttarakhand (assets/content/uk_map.json, built by
/// tool/build_map.py from Census 2011 boundaries).
class StateMap {
  const StateMap(
      {required this.aspect, required this.source, required this.shapes});

  /// Width ÷ height.
  final double aspect;
  final String source;
  final Map<String, DistrictShape> shapes;

  static const empty = StateMap(aspect: 1, source: '', shapes: {});

  factory StateMap.fromJson(Map<String, dynamic> json) {
    (double, double) pt(Object p) {
      final l = p as List;
      return ((l[0] as num).toDouble(), (l[1] as num).toDouble());
    }

    return StateMap(
      aspect: (json['aspect'] as num).toDouble(),
      source: json['source'] as String? ?? '',
      shapes: {
        for (final e in (json['districts'] as Map<String, dynamic>).entries)
          e.key: DistrictShape(
            [for (final p in (e.value as Map)['points'] as List) pt(p)],
            pt((e.value as Map)['label'] as Object),
          ),
      },
    );
  }
}
