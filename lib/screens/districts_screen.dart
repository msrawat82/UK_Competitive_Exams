import 'package:flutter/material.dart';

import '../data/districts.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/ui_helpers.dart';
import 'practice_screen.dart';
import '../widgets/fit_text.dart';

const _garhwal = Color(0xFF1F5BFF);
const _kumaon = Color(0xFF0E9F6E);

Color _colorOf(District d) => d.isKumaon ? _kumaon : _garhwal;

/// District-wise Uttarakhand GK: a schematic map of the 13 districts and a
/// list; each opens the district's profile and quiz.
class DistrictsScreen extends StatelessWidget {
  const DistrictsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final lang = context.lang;
    final all = repo.questions.where((q) => q.district != null).toList();

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('districts_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Text(context.t('districts_intro')),
          const SizedBox(height: 12),
          Wrap(spacing: 16, runSpacing: 6, children: [
            _Legend(color: _garhwal, label: context.t('garhwal_division')),
            _Legend(color: _kumaon, label: context.t('kumaon_division')),
          ]),
          const SizedBox(height: 10),
          UttarakhandMap(
            districts: repo.districts,
            onTap: (d) => Navigator.of(context)
                .push(appRoute(DistrictScreen(district: d))),
          ),
          const SizedBox(height: 4),
          Text('${context.t('map_tap')} ${repo.stateMap.source}.',
              style: theme.textTheme.bodySmall
                  ?.copyWith(color: theme.colorScheme.outline)),
          const SizedBox(height: 12),
          FilledButton.icon(
            icon: const Icon(Icons.quiz_outlined),
            label: Text(Strings.format('district_quiz_all', lang,
                {'n': all.length > 25 ? 25 : all.length})),
            onPressed: all.isEmpty
                ? null
                : () => Navigator.of(context).push(appRoute(
                      PracticeScreen.custom(
                        questions: (List.of(all)..shuffle()).take(25).toList(),
                        mode: PracticeMode.topic,
                        title: Strings.both('districts_title'),
                      ),
                    )),
          ),
          SectionHeader(context.t('all_districts')),
          for (final d in repo.districts)
            Card(
              child: ListTile(
                leading: CircleAvatar(
                  backgroundColor: _colorOf(d).withValues(alpha: 0.15),
                  child: Icon(Icons.location_city, color: _colorOf(d)),
                ),
                title: Text(context.l(d.name),
                    style: const TextStyle(fontWeight: FontWeight.w700)),
                subtitle: Text(
                    '${context.l(d.stats.first.$1)}: ${context.l(d.stats.first.$2)} · '
                    '${Strings.format('n_questions', lang, {
                      'n': repo.districtQuestions(d.id).length
                    })}'),
                trailing: const Icon(Icons.chevron_right),
                onTap: () => Navigator.of(context)
                    .push(appRoute(DistrictScreen(district: d))),
              ),
            ),
        ],
      ),
    );
  }
}

class _Legend extends StatelessWidget {
  const _Legend({required this.color, required this.label});

  final Color color;
  final String label;

  @override
  Widget build(BuildContext context) =>
      Row(mainAxisSize: MainAxisSize.min, children: [
        Container(
            width: 14,
            height: 14,
            decoration: BoxDecoration(
                color: color, borderRadius: BorderRadius.circular(4))),
        const SizedBox(width: 6),
        Text(label),
      ]);
}

/// Map of Uttarakhand drawn from the real district outlines (Census 2011
/// boundaries). Tapping a district calls [onTap]; [highlight] emphasises one.
class UttarakhandMap extends StatelessWidget {
  const UttarakhandMap(
      {super.key, required this.districts, this.onTap, this.highlight});

  final List<District> districts;
  final void Function(District)? onTap;
  final String? highlight;

  @override
  Widget build(BuildContext context) {
    final map = AppScope.repoOf(context).stateMap;
    if (map.shapes.isEmpty) return const SizedBox.shrink();
    final names = {for (final d in districts) d.id: context.l(d.name)};
    final byId = {for (final d in districts) d.id: d};
    return LayoutBuilder(builder: (context, box) {
      final w = box.maxWidth;
      final h = w / map.aspect;
      final size = Size(w, h);
      final painter = _MapPainter(
        map: map,
        names: names,
        kumaon: {
          for (final d in districts)
            if (d.isKumaon) d.id
        },
        highlight: highlight,
        textScale: MediaQuery.textScalerOf(context).scale(1),
      );
      return GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTapUp: onTap == null
            ? null
            : (details) {
                final id = painter.hit(details.localPosition, size);
                final d = id == null ? null : byId[id];
                if (d != null) onTap!(d);
              },
        child: Semantics(
          label: names.values.join(', '),
          child: CustomPaint(size: size, painter: painter),
        ),
      );
    });
  }
}

class _MapPainter extends CustomPainter {
  _MapPainter({
    required this.map,
    required this.names,
    required this.kumaon,
    required this.highlight,
    required this.textScale,
  });

  final StateMap map;
  final Map<String, String> names;
  final Set<String> kumaon;
  final String? highlight;
  final double textScale;

  static const _inset = 6.0;

  /// Shade index per district so that neighbours differ.
  static const _shade = {
    'uttarkashi': 0,
    'chamoli': 1,
    'tehri': 1,
    'dehradun': 2,
    'rudraprayag': 2,
    'pauri': 0,
    'haridwar': 1,
    'pithoragarh': 0,
    'bageshwar': 1,
    'almora': 2,
    'champawat': 1,
    'nainital': 0,
    'usnagar': 2,
  };

  Path _path(DistrictShape s, Size size) {
    final w = size.width - 2 * _inset, h = size.height - 2 * _inset;
    final path = Path();
    for (var i = 0; i < s.points.length; i++) {
      final (x, y) = s.points[i];
      final p = Offset(_inset + x * w, _inset + y * h);
      i == 0 ? path.moveTo(p.dx, p.dy) : path.lineTo(p.dx, p.dy);
    }
    return path..close();
  }

  /// District under [p], if any.
  String? hit(Offset p, Size size) {
    for (final e in map.shapes.entries) {
      if (_path(e.value, size).contains(p)) return e.key;
    }
    return null;
  }

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width - 2 * _inset, h = size.height - 2 * _inset;
    for (final e in map.shapes.entries) {
      final isKumaon = kumaon.contains(e.key);
      final base = isKumaon ? _kumaon : _garhwal;
      // Neighbouring districts get different shades.
      final shade = Color.lerp(
          base, Colors.white, const [0.0, 0.2, 0.36][_shade[e.key] ?? 0])!;
      final dim = highlight != null && highlight != e.key;
      final path = _path(e.value, size);
      if (highlight == e.key) {
        canvas.drawShadow(path, Colors.black, 4, false);
      }
      canvas.drawPath(
          path, Paint()..color = dim ? shade.withValues(alpha: 0.28) : shade);
      canvas.drawPath(
          path,
          Paint()
            ..color = Colors.white
            ..style = PaintingStyle.stroke
            ..strokeWidth = 1.4
            ..strokeJoin = StrokeJoin.round);
    }
    // Names on top of all shapes.
    final fontSize = (size.width / 34).clamp(8.0, 13.0);
    for (final e in map.shapes.entries) {
      final name = names[e.key];
      if (name == null) continue;
      final (lx, ly) = e.value.label;
      final dim = highlight != null && highlight != e.key;
      final tp = TextPainter(
        text: TextSpan(
          text: name.replaceFirst(' ', '\n'),
          style: TextStyle(
            color: dim ? const Color(0xFF1E2C66) : Colors.white,
            fontSize: fontSize,
            height: 1.05,
            fontWeight: FontWeight.w800,
            shadows: dim
                ? null
                : const [Shadow(color: Color(0x99000000), blurRadius: 2)],
          ),
        ),
        textAlign: TextAlign.center,
        textDirection: TextDirection.ltr,
        textScaler: TextScaler.linear(textScale.clamp(1.0, 1.2)),
      )..layout(maxWidth: size.width * 0.3);
      final c = Offset(_inset + lx * w, _inset + ly * h) + _nudge(e.key, size);
      tp.paint(canvas, c - Offset(tp.width / 2, tp.height / 2));
    }
    // North arrow.
    final n = Offset(size.width - 18, 22);
    final arrow = Paint()..color = const Color(0xFF1E2C66);
    canvas.drawPath(
        Path()
          ..moveTo(n.dx, n.dy - 12)
          ..lineTo(n.dx - 6, n.dy + 4)
          ..lineTo(n.dx, n.dy)
          ..lineTo(n.dx + 6, n.dy + 4)
          ..close(),
        arrow);
    final tn = TextPainter(
      text: const TextSpan(
          text: 'N',
          style: TextStyle(
              color: Color(0xFF1E2C66),
              fontWeight: FontWeight.w800,
              fontSize: 11)),
      textDirection: TextDirection.ltr,
    )..layout();
    tn.paint(canvas, n + Offset(-tn.width / 2, 6));
  }

  /// Small label shifts where the centroid sits awkwardly.
  Offset _nudge(String id, Size size) => switch (id) {
        'haridwar' => Offset(0, -size.height * 0.01),
        _ => Offset.zero,
      };

  @override
  bool shouldRepaint(covariant _MapPainter old) =>
      old.highlight != highlight || old.names != names;
}

/// One district: key figures, places, fairs, institutions, most-asked facts
/// and a quiz.
class DistrictScreen extends StatelessWidget {
  const DistrictScreen({super.key, required this.district});

  final District district;

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final lang = context.lang;
    final d = district;
    final questions = repo.districtQuestions(d.id);
    final color = _colorOf(d);

    Widget items(String title, IconData icon, List<NotedItem> list) => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            SectionHeader(title),
            Card(
              child: Column(children: [
                for (final it in list)
                  ListTile(
                    dense: true,
                    leading: Icon(icon, color: color),
                    title: Text(context.l(it.name),
                        style: const TextStyle(fontWeight: FontWeight.w700)),
                    subtitle: Text(context.l(it.note)),
                  ),
              ]),
            ),
          ],
        );

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.l(d.name)),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
        children: [
          // Tapping another district opens it in place of this page, so Back
          // still returns to the district list instead of every district seen.
          UttarakhandMap(
            districts: repo.districts,
            highlight: d.id,
            onTap: (other) {
              if (other.id == d.id) return;
              Navigator.of(context)
                  .pushReplacement(appRoute(DistrictScreen(district: other)));
            },
          ),
          const SizedBox(height: 4),
          Text(context.t('map_tap_other'),
              style: theme.textTheme.bodySmall
                  ?.copyWith(color: theme.colorScheme.outline)),
          const SizedBox(height: 12),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Table(
                columnWidths: const {0: IntrinsicColumnWidth()},
                defaultVerticalAlignment: TableCellVerticalAlignment.top,
                children: [
                  for (final (label, value) in d.stats)
                    TableRow(children: [
                      Padding(
                        padding: const EdgeInsets.fromLTRB(0, 4, 12, 4),
                        child: Text(context.l(label),
                            style: theme.textTheme.bodyMedium
                                ?.copyWith(fontWeight: FontWeight.w700)),
                      ),
                      Padding(
                        padding: const EdgeInsets.symmetric(vertical: 4),
                        child: Text(context.l(value)),
                      ),
                    ]),
                ],
              ),
            ),
          ),
          SectionHeader(context.t('most_asked')),
          Card(
            color: const Color(0xFFFFF4E0),
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  for (final f in d.facts)
                    Padding(
                      padding: const EdgeInsets.symmetric(vertical: 3),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Padding(
                            padding: EdgeInsets.only(top: 2),
                            child: Icon(Icons.bolt,
                                size: 18, color: Color(0xFFE65100)),
                          ),
                          const SizedBox(width: 6),
                          Expanded(child: Text(context.l(f))),
                        ],
                      ),
                    ),
                ],
              ),
            ),
          ),
          if (d.places.isNotEmpty)
            items(context.t('places_temples'), Icons.place_outlined, d.places),
          if (d.fairs.isNotEmpty)
            items(context.t('fairs_festivals'), Icons.celebration_outlined,
                d.fairs),
          if (d.institutions.isNotEmpty)
            items(context.t('institutions'), Icons.account_balance_outlined,
                d.institutions),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
          child: FilledButton.icon(
            icon: const Icon(Icons.quiz_outlined),
            label: Text(
                Strings.format('district_quiz', lang, {'n': questions.length})),
            onPressed: questions.isEmpty
                ? null
                : () => Navigator.of(context).push(appRoute(
                      PracticeScreen.custom(
                        questions: List.of(questions)..shuffle(),
                        mode: PracticeMode.topic,
                        title: d.name,
                      ),
                    )),
          ),
        ),
      ),
    );
  }
}
