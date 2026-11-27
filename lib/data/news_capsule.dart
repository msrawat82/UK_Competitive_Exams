import 'dart:convert';

import 'models.dart';

/// One headline in the daily news capsule.
class NewsItem {
  const NewsItem({
    required this.title,
    required this.source,
    required this.url,
    required this.published,
    required this.category,
    required this.also,
  });

  final String title;

  /// The publisher, for example "The Hindu".
  final String source;

  /// The full story at the publisher (always https).
  final String url;
  final DateTime published;

  /// Topic key; its label comes from [NewsCapsule.categories].
  final String category;

  /// How many other publishers carried the same story.
  final int also;
}

/// One office holder in the daily "Who's who".
class WhoEntry {
  const WhoEntry({
    required this.key,
    required this.office,
    required this.name,
    required this.note,
    required this.checked,
  });

  final String key;
  final LText office;
  final LText name;
  final LText note;

  /// The India date this was last checked, "2026-11-12".
  final String checked;
}

/// One entry of a daily section. Entries made from news have text in one
/// language only (nothing is translated); hand-checked ones have both.
class FactItem {
  const FactItem({
    required this.id,
    required this.date,
    required this.label,
    required this.en,
    required this.hi,
    required this.source,
    required this.url,
  });

  final String id;

  /// "2026-11-12", used for ordering.
  final String date;

  /// Short date shown on the card, "12 Nov".
  final LText label;
  final String? en;
  final String? hi;
  final String source;

  /// The story at the publisher (https), or empty.
  final String url;

  String? textFor(AppLang lang) => lang == AppLang.hi ? hi : en;
}

/// A daily section such as "Landmark events".
class FactSection {
  const FactSection(
      {required this.key, required this.title, required this.items});

  final String key;
  final LText title;
  final List<FactItem> items;

  /// Entries for [lang] first; if fewer than [min], the other language's follow
  /// and `mixed` is true.
  ({List<FactItem> items, bool mixed}) forLang(AppLang lang, {int min = 4}) {
    final mine = [
      for (final i in items)
        if (i.textFor(lang) != null) i
    ];
    if (mine.length >= min) return (items: mine, mixed: false);
    final other = lang == AppLang.hi ? AppLang.en : AppLang.hi;
    final rest = [
      for (final i in items)
        if (i.textFor(lang) == null && i.textFor(other) != null) i
    ];
    return (items: [...mine, ...rest], mixed: rest.isNotEmpty);
  }
}

/// The daily capsule built every night from news feeds (see tool/news/).
/// Headlines are shown in the language of the publisher: nothing is translated.
class NewsCapsule {
  const NewsCapsule({
    required this.forDate,
    required this.generatedAt,
    required this.categories,
    required this.state,
    required this.national,
    this.whosWho = const [],
    this.sections = const [],
  });

  /// The India date this capsule is for, "2026-11-12".
  final String forDate;
  final DateTime generatedAt;
  final Map<String, LText> categories;
  final Map<AppLang, List<NewsItem>> state;
  final Map<AppLang, List<NewsItem>> national;

  /// Office holders, checked every night.
  final List<WhoEntry> whosWho;

  /// Landmark events, economy & schemes, events/pilgrimage/governance.
  final List<FactSection> sections;

  /// True when the file carries the daily sections.
  bool get hasDaily =>
      whosWho.isNotEmpty || sections.any((s) => s.items.isNotEmpty);

  static const _maxItems = 40;
  static const _maxFacts = 30;

  bool get isEmpty =>
      state.values.every((l) => l.isEmpty) &&
      national.values.every((l) => l.isEmpty);

  LText categoryLabel(String key) => categories[key] ?? LText(key, key);

  /// Headlines for [lang]. If fewer than [min] exist in that language, the
  /// other language's headlines follow and `mixed` is true.
  static ({List<NewsItem> items, bool mixed}) headlines(
      Map<AppLang, List<NewsItem>> by, AppLang lang,
      {int min = 4}) {
    final mine = by[lang] ?? const <NewsItem>[];
    if (mine.length >= min) return (items: mine, mixed: false);
    final other = by[lang == AppLang.hi ? AppLang.en : AppLang.hi] ?? const [];
    return (items: [...mine, ...other], mixed: other.isNotEmpty);
  }

  /// Reads the capsule file. Items that are damaged (no title, a link that is
  /// not https, an unreadable time) are skipped; a file that is not a capsule
  /// at all throws [FormatException].
  static NewsCapsule parse(String text) {
    final Object? root = jsonDecode(text);
    if (root is! Map<String, dynamic>) {
      throw const FormatException('The news file is not an object');
    }
    final generated =
        DateTime.tryParse('${root['generated_at']}')?.toUtc() ?? DateTime(2000);
    final cats = <String, LText>{};
    final rawCats = root['categories'];
    if (rawCats is Map) {
      rawCats.forEach((k, v) {
        if (k is String && v is Map) cats[k] = LText.fromJson(v);
      });
    }

    List<NewsItem> items(Object? raw) {
      final out = <NewsItem>[];
      if (raw is! List) return out;
      for (final r in raw) {
        if (r is! Map) continue;
        final title = '${r['title'] ?? ''}'.trim();
        final url = '${r['url'] ?? ''}'.trim();
        final uri = Uri.tryParse(url);
        final when = DateTime.tryParse('${r['published']}');
        if (title.isEmpty ||
            title.length > 300 ||
            uri == null ||
            uri.scheme != 'https' ||
            uri.host.isEmpty ||
            when == null) {
          continue;
        }
        final also = r['also'];
        out.add(NewsItem(
          title: title,
          source: '${r['source'] ?? ''}'.trim(),
          url: url,
          published: when.toUtc(),
          category: '${r['category'] ?? ''}',
          also: also is int && also > 0 ? also : 0,
        ));
        if (out.length == _maxItems) break;
      }
      return out;
    }

    Map<AppLang, List<NewsItem>> scope(Object? raw) {
      final m = raw is Map ? raw : const {};
      return {
        AppLang.hi: items(m['hi']),
        AppLang.en: items(m['en']),
      };
    }

    String? clean(Object? v) {
      final t = '${v ?? ''}'.trim();
      return t.isEmpty || t.length > 400 ? null : t;
    }

    final who = <WhoEntry>[];
    final rawWho = root['whos_who'];
    if (rawWho is List) {
      for (final w in rawWho) {
        if (w is! Map || w['office'] is! Map || w['name'] is! Map) continue;
        final name = LText.fromJson(w['name']);
        if (name.isEmpty) continue;
        who.add(WhoEntry(
          key: '${w['key'] ?? ''}',
          office: LText.fromJson(w['office']),
          name: name,
          note: LText.fromJson(w['note']),
          checked: '${w['checked'] ?? ''}',
        ));
      }
    }

    final facts = <FactSection>[];
    final rawSections = root['sections'];
    if (rawSections is Map) {
      for (final key in const ['landmark', 'economy', 'events']) {
        final sec = rawSections[key];
        if (sec is! Map) continue;
        final out = <FactItem>[];
        final rawItems = sec['items'];
        if (rawItems is List) {
          for (final i in rawItems) {
            if (i is! Map) continue;
            final t = i['text'];
            final en = t is Map ? clean(t['en']) : null;
            final hi = t is Map ? clean(t['hi']) : null;
            if (en == null && hi == null) continue;
            final link = '${i['url'] ?? ''}'.trim();
            final uri = Uri.tryParse(link);
            final safe =
                uri != null && uri.scheme == 'https' && uri.host.isNotEmpty;
            out.add(FactItem(
              id: '${i['id'] ?? out.length}',
              date: '${i['date'] ?? ''}',
              label: LText.fromJson(i['label']),
              en: en,
              hi: hi,
              source: '${i['source'] ?? ''}'.trim(),
              url: safe ? link : '',
            ));
            if (out.length == _maxFacts) break;
          }
        }
        facts.add(FactSection(
            key: key, title: LText.fromJson(sec['title']), items: out));
      }
    }

    return NewsCapsule(
      forDate: '${root['for_date'] ?? ''}',
      whosWho: who,
      sections: facts,
      generatedAt: generated,
      categories: cats,
      state: scope(root['state']),
      national: scope(root['national']),
    );
  }
}
