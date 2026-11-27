import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/news_capsule.dart';
import '../data/news_service.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../widgets/ui_helpers.dart';
import 'uttarakhand_corner.dart';

const _monthsEn = [
  'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', //
  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
];
const _monthsHi = [
  'जन', 'फ़र', 'मार्च', 'अप्रै', 'मई', 'जून', //
  'जुला', 'अग', 'सित', 'अक्तू', 'नव', 'दिस'
];

/// "12 Nov, 1:20 PM" (English) or "12 नव, 13:20" (Hindi), in India time.
String formatIndiaTime(DateTime utc, AppLang lang) {
  final t = utc.toUtc().add(const Duration(hours: 5, minutes: 30));
  final clock = lang == AppLang.hi
      ? '${t.hour}:${t.minute.toString().padLeft(2, '0')}'
      : '${t.hour % 12 == 0 ? 12 : t.hour % 12}:${t.minute.toString().padLeft(2, '0')} ${t.hour < 12 ? 'AM' : 'PM'}';
  final month = (lang == AppLang.hi ? _monthsHi : _monthsEn)[t.month - 1];
  return '${t.day} $month, $clock';
}

String _ago(DateTime published, DateTime now, AppLang lang) {
  final d = now.difference(published);
  if (d.inMinutes < 60) {
    return Strings.format(
        'news_ago_min', lang, {'n': d.inMinutes < 1 ? 1 : d.inMinutes});
  }
  if (d.inHours < 24) {
    return Strings.format('news_ago_h', lang, {'n': d.inHours});
  }
  return Strings.format('news_ago_d', lang, {'n': d.inDays});
}

/// "12 Nov" or "12 नव." for an India date written "2026-11-12".
String formatDay(String iso, AppLang lang) {
  final d = DateTime.tryParse(iso);
  if (d == null) return iso;
  return '${d.day} ${(lang == AppLang.hi ? _monthsHi : _monthsEn)[d.month - 1]}';
}

/// Loads the capsule once for a page: the saved copy first, then a fresh one.
class NewsLoader extends ChangeNotifier {
  NewsCapsule? capsule;
  bool loading = true;
  bool failed = false;
  bool _disposed = false;

  void _update(void Function() change) {
    change();
    if (!_disposed) notifyListeners();
  }

  Future<void> load() async {
    final service = NewsService.instance;
    try {
      final saved = await service.cached();
      if (saved != null) _update(() => capsule = saved);
    } catch (_) {}
    try {
      final fresh = await service.refresh();
      _update(() => capsule = fresh);
    } catch (_) {
      _update(() => failed = true);
    }
    _update(() => loading = false);
  }

  @override
  void dispose() {
    _disposed = true;
    super.dispose();
  }
}

/// The nightly news capsule: the latest important Uttarakhand headlines and a
/// few national ones.
class LiveNewsSection extends StatefulWidget {
  const LiveNewsSection({super.key, required this.loader, this.now});

  final NewsLoader loader;

  /// For tests: the current time.
  final DateTime Function()? now;

  @override
  State<LiveNewsSection> createState() => _LiveNewsSectionState();
}

class _LiveNewsSectionState extends State<LiveNewsSection> {
  bool _moreState = false;
  bool _moreNational = false;

  DateTime _now() => (widget.now ?? DateTime.now)();

  /// True when the capsule is more than two days old.
  bool _stale(NewsCapsule c) =>
      _now().toUtc().difference(c.generatedAt) > const Duration(days: 2);

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
        listenable: widget.loader, builder: (context, _) => _content(context));
  }

  Widget _content(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final capsule = widget.loader.capsule;
    final loading = widget.loader.loading;
    final failed = widget.loader.failed;

    final children = <Widget>[
      Row(children: [
        Expanded(child: SectionHeader(context.t('news_head'))),
        if (loading)
          const SizedBox(
              width: 18,
              height: 18,
              child: CircularProgressIndicator(strokeWidth: 2)),
      ]),
    ];

    if (capsule == null) {
      children.add(_note(
          context,
          loading
              ? context.t('news_loading')
              : failed
                  ? context.t('news_offline')
                  : context.t('news_none'),
          icon: loading ? Icons.hourglass_empty : Icons.wifi_off));
    } else {
      children.add(Text(
        Strings.format('news_updated', lang,
            {'t': formatIndiaTime(capsule.generatedAt, lang)}),
        style: theme.textTheme.bodySmall,
      ));
      if (_stale(capsule)) {
        children.add(_note(
            context,
            Strings.format('news_stale', lang,
                {'d': formatIndiaTime(capsule.generatedAt, lang)}),
            icon: Icons.history));
      }
      final state = NewsCapsule.headlines(capsule.state, lang);
      final national = NewsCapsule.headlines(capsule.national, lang, min: 2);
      if (state.mixed || national.mixed) {
        children.add(
            _note(context, context.t('news_mixed'), icon: Icons.translate));
      }
      children.addAll(_group(context, capsule, context.t('news_state'),
          state.items, _moreState, 6, (v) => setState(() => _moreState = v)));
      children.addAll(_group(
          context,
          capsule,
          context.t('news_india'),
          national.items,
          _moreNational,
          3,
          (v) => setState(() => _moreNational = v)));
      if (state.items.isEmpty && national.items.isEmpty) {
        children.add(
            _note(context, context.t('news_none'), icon: Icons.info_outline));
      }
    }

    children
      ..add(const SizedBox(height: 8))
      ..add(Text(context.t('news_disclaimer'),
          style: theme.textTheme.bodySmall
              ?.copyWith(color: theme.colorScheme.outline)));

    return Column(
        crossAxisAlignment: CrossAxisAlignment.start, children: children);
  }

  Widget _note(BuildContext context, String text, {required IconData icon}) =>
      infoNote(context, text, icon);

  List<Widget> _group(
      BuildContext context,
      NewsCapsule capsule,
      String title,
      List<NewsItem> items,
      bool expanded,
      int initial,
      void Function(bool) set) {
    if (items.isEmpty) return const [];
    final theme = Theme.of(context);
    final shown = expanded ? items : items.take(initial).toList();
    return [
      Padding(
        padding: const EdgeInsets.only(top: 12, bottom: 2),
        child: Text(title,
            style: theme.textTheme.titleSmall
                ?.copyWith(fontWeight: FontWeight.w800)),
      ),
      Card(
        child: Column(children: [
          for (final item in shown) _tile(context, capsule, item),
        ]),
      ),
      if (items.length > initial)
        Align(
          alignment: Alignment.centerLeft,
          child: TextButton(
            onPressed: () => set(!expanded),
            child: Text(expanded
                ? context.t('news_less')
                : Strings.format(
                    'news_more', context.lang, {'n': items.length - initial})),
          ),
        ),
    ];
  }

  Widget _tile(BuildContext context, NewsCapsule capsule, NewsItem item) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final meta = [
      context.l(capsule.categoryLabel(item.category)),
      if (item.source.isNotEmpty) item.source,
      _ago(item.published, _now().toUtc(), lang),
      if (item.also > 0) Strings.format('news_also', lang, {'n': item.also}),
    ].join(' · ');
    return Tooltip(
      message: context.t('news_read'),
      child: ListTile(
        dense: true,
        isThreeLine: true,
        title: Text(item.title, maxLines: 4, overflow: TextOverflow.ellipsis),
        subtitle: Text(meta,
            maxLines: 2,
            overflow: TextOverflow.ellipsis,
            style: theme.textTheme.bodySmall),
        trailing: const Icon(Icons.open_in_new, size: 18),
        onTap: () => openOfficialLink(context, item.url),
      ),
    );
  }
}

/// A small boxed message with an icon.
Widget infoNote(BuildContext context, String text, IconData icon) {
  return Padding(
    padding: const EdgeInsets.only(top: 8),
    child: Card(
      color: Theme.of(context).colorScheme.surfaceContainerHighest,
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Icon(icon, size: 20),
          const SizedBox(width: 10),
          Expanded(child: Text(text)),
        ]),
      ),
    ),
  );
}

/// Who's who, landmark events, economy & schemes, and events/pilgrimage/
/// governance: checked every night, with the last items kept when nothing is new.
class DailyFactsSection extends StatelessWidget {
  const DailyFactsSection({super.key, required this.capsule});

  final NewsCapsule capsule;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final sections = [
      for (final s in capsule.sections)
        if (s.items.isNotEmpty) (s, s.forLang(lang))
    ];
    final mixed = sections.any((e) => e.$2.mixed);

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      const SizedBox(height: 12),
      Text(
          Strings.format('ca_live_intro', lang,
              {'t': formatIndiaTime(capsule.generatedAt, lang)}),
          style: theme.textTheme.bodyMedium),
      if (mixed) infoNote(context, context.t('news_mixed'), Icons.translate),
      if (capsule.whosWho.isNotEmpty) ...[
        SectionHeader(context.t('ca_who')),
        Card(
          child: Column(children: [
            for (final w in capsule.whosWho)
              ListTile(
                dense: true,
                isThreeLine: true,
                leading: const Icon(Icons.account_balance_outlined),
                title: Text(context.l(w.name),
                    style: const TextStyle(fontWeight: FontWeight.w700)),
                subtitle: Text(
                    [
                      context.l(w.office),
                      if (!w.note.isEmpty) context.l(w.note),
                      if (w.checked.isNotEmpty)
                        Strings.format('ca_checked', lang,
                            {'d': formatDay(w.checked, lang)}),
                    ].join(' · '),
                    style: theme.textTheme.bodySmall),
              ),
          ]),
        ),
      ],
      for (final (section, view) in sections) ...[
        SectionHeader(context.l(section.title)),
        Card(
          child: Column(children: [
            for (final item in view.items) _FactTile(item: item),
          ]),
        ),
      ],
    ]);
  }
}

class _FactTile extends StatelessWidget {
  const _FactTile({required this.item});

  final FactItem item;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final text = item.textFor(lang) ??
        item.textFor(lang == AppLang.hi ? AppLang.en : AppLang.hi) ??
        '';
    final tappable = item.url.isNotEmpty;
    return ListTile(
      dense: true,
      leading: Container(
        width: 74,
        padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
        decoration: BoxDecoration(
          color: const Color(0xFFFFF0DC),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Text(context.l(item.label),
            textAlign: TextAlign.center,
            style: theme.textTheme.labelSmall?.copyWith(
                fontWeight: FontWeight.w700, color: const Color(0xFFB34700))),
      ),
      title: Text(text),
      subtitle: item.source.isEmpty
          ? null
          : Text(item.source, style: theme.textTheme.bodySmall),
      trailing: tappable ? const Icon(Icons.open_in_new, size: 18) : null,
      onTap: tappable ? () => openOfficialLink(context, item.url) : null,
    );
  }
}
