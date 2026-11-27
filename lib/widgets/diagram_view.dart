import 'dart:math';

import 'package:flutter/material.dart';

import '../data/models.dart';
import '../state/app_scope.dart';

/// One labelled node of a diagram, with an optional note and children.
class DiagramItem {
  const DiagramItem(this.label, this.note, this.children);

  final LText label;
  final LText? note;
  final List<DiagramItem> children;

  factory DiagramItem.fromJson(Map<String, dynamic> json) => DiagramItem(
        LText.fromJson(json['label']),
        json['note'] == null ? null : LText.fromJson(json['note']),
        (json['children'] as List? ?? const [])
            .map((c) => DiagramItem.fromJson(c as Map<String, dynamic>))
            .toList(),
      );
}

/// A diagram drawn from data (assets/content/diagrams.json).
class Diagram {
  const Diagram({
    required this.id,
    required this.topic,
    required this.type,
    required this.title,
    required this.items,
    this.root,
    this.caption,
    this.pyramid = false,
  });

  final String id;

  /// 'subject/topic' it belongs to.
  final String topic;

  /// flow, cycle, tree, layers, timeline, nested, venn, compass.
  final String type;
  final LText title;
  final List<DiagramItem> items;
  final LText? root;
  final LText? caption;
  final bool pyramid;

  factory Diagram.fromJson(Map<String, dynamic> json) => Diagram(
        id: json['id'] as String,
        topic: json['topic'] as String,
        type: json['type'] as String,
        title: LText.fromJson(json['title']),
        items: (json['items'] as List)
            .map((i) => DiagramItem.fromJson(i as Map<String, dynamic>))
            .toList(),
        root: json['root'] == null ? null : LText.fromJson(json['root']),
        caption:
            json['caption'] == null ? null : LText.fromJson(json['caption']),
        pyramid: json['pyramid'] as bool? ?? false,
      );
}

const _palette = [
  Color(0xFF1F5BFF),
  Color(0xFF0E9F6E),
  Color(0xFFE65100),
  Color(0xFF7B3FE4),
  Color(0xFFD81B60),
  Color(0xFF00838F),
  Color(0xFF6D4C41),
  Color(0xFF3949AB),
];

Color _c(int i) => _palette[i % _palette.length];

/// Card showing [diagram] with its title and caption.
class DiagramView extends StatelessWidget {
  const DiagramView({super.key, required this.diagram});

  final Diagram diagram;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final d = diagram;
    final body = switch (d.type) {
      'flow' => _Flow(items: d.items),
      'cycle' => _Cycle(items: d.items),
      'tree' => _Tree(root: d.root, items: d.items),
      'layers' => _Layers(items: d.items, pyramid: d.pyramid),
      'timeline' => _Timeline(items: d.items),
      'nested' => _Nested(items: d.items),
      'venn' => _Venn(items: d.items),
      'compass' => _Compass(items: d.items),
      _ => const SizedBox.shrink(),
    };
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 10),
      child: Padding(
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(children: [
              Icon(Icons.schema_outlined, color: theme.colorScheme.primary),
              const SizedBox(width: 8),
              Expanded(
                child: Text(context.l(d.title),
                    style: theme.textTheme.titleSmall
                        ?.copyWith(fontWeight: FontWeight.w800)),
              ),
            ]),
            const SizedBox(height: 12),
            body,
            if (d.caption != null) ...[
              const SizedBox(height: 10),
              Text(context.l(d.caption!),
                  style: theme.textTheme.bodySmall
                      ?.copyWith(fontStyle: FontStyle.italic)),
            ],
          ],
        ),
      ),
    );
  }
}

class _Box extends StatelessWidget {
  const _Box({required this.item, required this.color});

  final DiagramItem item;
  final Color color;
  static const center = true;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
      decoration: BoxDecoration(
        color: color.withValues(alpha: 0.1),
        border: Border.all(color: color, width: 1.4),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        crossAxisAlignment:
            center ? CrossAxisAlignment.center : CrossAxisAlignment.start,
        children: [
          Text(context.l(item.label),
              textAlign: center ? TextAlign.center : TextAlign.start,
              style: theme.textTheme.bodyMedium
                  ?.copyWith(fontWeight: FontWeight.w800, color: color)),
          if (item.note != null)
            Text(context.l(item.note!),
                textAlign: center ? TextAlign.center : TextAlign.start,
                style: theme.textTheme.bodySmall),
        ],
      ),
    );
  }
}

class _Arrow extends StatelessWidget {
  const _Arrow({required this.color});

  final Color color;

  @override
  Widget build(BuildContext context) =>
      Icon(Icons.arrow_downward_rounded, color: color, size: 22);
}

class _Flow extends StatelessWidget {
  const _Flow({required this.items});

  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) => Column(children: [
        for (var i = 0; i < items.length; i++) ...[
          if (i > 0) _Arrow(color: _c(i - 1)),
          _Box(item: items[i], color: _c(i)),
        ],
      ]);
}

class _Tree extends StatelessWidget {
  const _Tree({required this.root, required this.items});

  final LText? root;
  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Column(children: [
      if (root != null) ...[
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
          decoration: BoxDecoration(
            color: theme.colorScheme.primary,
            borderRadius: BorderRadius.circular(12),
          ),
          child: Text(context.l(root!),
              textAlign: TextAlign.center,
              style: theme.textTheme.bodyMedium
                  ?.copyWith(color: Colors.white, fontWeight: FontWeight.w800)),
        ),
        _Arrow(color: theme.colorScheme.primary),
      ],
      LayoutBuilder(builder: (context, box) {
        final cols = box.maxWidth > 520 ? items.length.clamp(1, 3) : 1;
        final w = (box.maxWidth - (cols - 1) * 8) / cols;
        return Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            for (var i = 0; i < items.length; i++)
              SizedBox(
                width: w,
                child: Container(
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(
                    color: _c(i).withValues(alpha: 0.08),
                    border: Border.all(color: _c(i), width: 1.4),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(context.l(items[i].label),
                          style: theme.textTheme.bodyMedium?.copyWith(
                              fontWeight: FontWeight.w800, color: _c(i))),
                      for (final c in items[i].children)
                        Padding(
                          padding: const EdgeInsets.only(top: 3),
                          child: Row(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Padding(
                                padding: const EdgeInsets.only(top: 6),
                                child: Container(
                                    width: 6,
                                    height: 6,
                                    decoration: BoxDecoration(
                                        color: _c(i), shape: BoxShape.circle)),
                              ),
                              const SizedBox(width: 6),
                              Expanded(
                                  child: Text(context.l(c.label),
                                      style: theme.textTheme.bodySmall)),
                            ],
                          ),
                        ),
                    ],
                  ),
                ),
              ),
          ],
        );
      }),
    ]);
  }
}

class _Layers extends StatelessWidget {
  const _Layers({required this.items, required this.pyramid});

  final List<DiagramItem> items;
  final bool pyramid;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final n = items.length;
    return Column(children: [
      for (var i = 0; i < n; i++)
        FractionallySizedBox(
          widthFactor: pyramid ? 0.45 + 0.55 * (i + 1) / n : 1,
          child: Container(
            margin: const EdgeInsets.only(bottom: 3),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
            decoration: BoxDecoration(
              color: Color.lerp(const Color(0xFF8EC5FF),
                  const Color(0xFF1F3C88), n == 1 ? 0 : i / (n - 1)),
              borderRadius: BorderRadius.circular(pyramid ? 6 : 10),
            ),
            child: Column(children: [
              Text(context.l(items[i].label),
                  textAlign: TextAlign.center,
                  style: theme.textTheme.bodyMedium?.copyWith(
                      color: Colors.white, fontWeight: FontWeight.w800)),
              if (items[i].note != null)
                Text(context.l(items[i].note!),
                    textAlign: TextAlign.center,
                    style: theme.textTheme.bodySmall
                        ?.copyWith(color: Colors.white)),
            ]),
          ),
        ),
    ]);
  }
}

class _Timeline extends StatelessWidget {
  const _Timeline({required this.items});

  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Column(children: [
      for (var i = 0; i < items.length; i++)
        IntrinsicHeight(
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              SizedBox(
                width: 92,
                child: Padding(
                  padding: const EdgeInsets.only(top: 2),
                  child: Text(context.l(items[i].label),
                      textAlign: TextAlign.right,
                      style: theme.textTheme.labelLarge?.copyWith(
                          fontWeight: FontWeight.w800, color: _c(i))),
                ),
              ),
              SizedBox(
                width: 28,
                child: Stack(alignment: Alignment.topCenter, children: [
                  Positioned.fill(
                    top: i == 0 ? 8 : 0,
                    bottom: i == items.length - 1 ? null : 0,
                    child: Center(
                        child: Container(
                            width: 2, color: theme.colorScheme.outlineVariant)),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(top: 4),
                    child: Container(
                      width: 12,
                      height: 12,
                      decoration: BoxDecoration(
                          color: _c(i),
                          shape: BoxShape.circle,
                          border: Border.all(color: Colors.white, width: 2)),
                    ),
                  ),
                ]),
              ),
              Expanded(
                child: Padding(
                  padding: const EdgeInsets.only(bottom: 12),
                  child: Text(
                      items[i].note == null ? '' : context.l(items[i].note!)),
                ),
              ),
            ],
          ),
        ),
    ]);
  }
}

class _Nested extends StatelessWidget {
  const _Nested({required this.items});

  final List<DiagramItem> items;

  Widget _level(BuildContext context, int i) {
    final theme = Theme.of(context);
    final item = items[i];
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(10, 6, 10, 10),
      decoration: BoxDecoration(
        color: _c(i).withValues(alpha: 0.08),
        border: Border.all(color: _c(i), width: 1.6),
        borderRadius: BorderRadius.circular(18),
      ),
      child: Column(children: [
        Text(context.l(item.label),
            textAlign: TextAlign.center,
            style: theme.textTheme.bodyMedium
                ?.copyWith(fontWeight: FontWeight.w800, color: _c(i))),
        if (item.note != null)
          Text(context.l(item.note!),
              textAlign: TextAlign.center, style: theme.textTheme.bodySmall),
        if (i + 1 < items.length) ...[
          const SizedBox(height: 6),
          _level(context, i + 1),
        ],
      ]),
    );
  }

  @override
  Widget build(BuildContext context) =>
      items.isEmpty ? const SizedBox.shrink() : _level(context, 0);
}

class _Cycle extends StatelessWidget {
  const _Cycle({required this.items});

  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return LayoutBuilder(builder: (context, box) {
      final size = min(box.maxWidth, 360.0);
      final n = items.length;
      final r = size * 0.36;
      final boxW = size * (n > 4 ? 0.36 : 0.42);
      final center = Offset(size / 2, size / 2);
      Offset at(int i) {
        final a = -pi / 2 + 2 * pi * i / n;
        return center + Offset(cos(a) * r, sin(a) * r);
      }

      return Center(
        child: SizedBox(
          width: size,
          height: size,
          child: Stack(children: [
            Positioned.fill(
              child: CustomPaint(
                  painter: _RingPainter(
                      n: n,
                      radius: r,
                      color: theme.colorScheme.primary.withValues(alpha: 0.6))),
            ),
            for (var i = 0; i < n; i++)
              Positioned(
                left: at(i).dx - boxW / 2,
                top: at(i).dy - 26,
                width: boxW,
                child: Container(
                  padding:
                      const EdgeInsets.symmetric(horizontal: 6, vertical: 5),
                  decoration: BoxDecoration(
                    color: theme.cardColor,
                    border: Border.all(color: _c(i), width: 1.4),
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: Column(mainAxisSize: MainAxisSize.min, children: [
                    Text(context.l(items[i].label),
                        textAlign: TextAlign.center,
                        style: theme.textTheme.labelLarge?.copyWith(
                            fontWeight: FontWeight.w800, color: _c(i))),
                    if (items[i].note != null)
                      Text(context.l(items[i].note!),
                          textAlign: TextAlign.center,
                          maxLines: 3,
                          overflow: TextOverflow.ellipsis,
                          style: theme.textTheme.bodySmall
                              ?.copyWith(fontSize: 11, height: 1.2)),
                  ]),
                ),
              ),
          ]),
        ),
      );
    });
  }
}

/// Ring with a clockwise arrowhead between each pair of nodes.
class _RingPainter extends CustomPainter {
  _RingPainter({required this.n, required this.radius, required this.color});

  final int n;
  final double radius;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final paint = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.2;
    canvas.drawCircle(c, radius, paint);
    for (var i = 0; i < n; i++) {
      final a = -pi / 2 + 2 * pi * (i + 0.5) / n;
      final p = c + Offset(cos(a) * radius, sin(a) * radius);
      final dir = a + pi / 2; // tangent, clockwise
      const s = 9.0;
      final tip = p + Offset(cos(dir) * s, sin(dir) * s);
      final l = p + Offset(cos(dir + 2.5) * s, sin(dir + 2.5) * s);
      final rr = p + Offset(cos(dir - 2.5) * s, sin(dir - 2.5) * s);
      canvas.drawPath(
          Path()
            ..moveTo(tip.dx, tip.dy)
            ..lineTo(l.dx, l.dy)
            ..lineTo(rr.dx, rr.dy)
            ..close(),
          Paint()..color = color);
    }
  }

  @override
  bool shouldRepaint(covariant _RingPainter old) =>
      old.n != n || old.radius != radius || old.color != color;
}

class _Venn extends StatelessWidget {
  const _Venn({required this.items});

  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Wrap(
      alignment: WrapAlignment.spaceEvenly,
      spacing: 12,
      runSpacing: 12,
      children: [
        for (final it in items)
          SizedBox(
            width: 140,
            child: Column(children: [
              SizedBox(
                width: 140,
                height: 92,
                child: CustomPaint(
                    painter: _VennPainter(it.note?.en ?? 'overlap')),
              ),
              const SizedBox(height: 4),
              Text(context.l(it.label),
                  textAlign: TextAlign.center,
                  style: theme.textTheme.bodyMedium
                      ?.copyWith(fontWeight: FontWeight.w700)),
            ]),
          ),
      ],
    );
  }
}

class _VennPainter extends CustomPainter {
  _VennPainter(this.relation);

  /// inside, overlap or apart.
  final String relation;

  @override
  void paint(Canvas canvas, Size size) {
    const a = Color(0xFF1F5BFF), b = Color(0xFFE65100);
    final cy = size.height / 2;
    void circle(Offset c, double r, Color color, String label, Offset at) {
      canvas.drawCircle(c, r, Paint()..color = color.withValues(alpha: 0.18));
      canvas.drawCircle(
          c,
          r,
          Paint()
            ..color = color
            ..style = PaintingStyle.stroke
            ..strokeWidth = 2);
      final tp = TextPainter(
        text: TextSpan(
            text: label,
            style: TextStyle(
                color: color, fontWeight: FontWeight.w800, fontSize: 15)),
        textDirection: TextDirection.ltr,
      )..layout();
      tp.paint(canvas, at - Offset(tp.width / 2, tp.height / 2));
    }

    final w = size.width;
    switch (relation) {
      case 'inside':
        circle(Offset(w / 2, cy), 42, b, 'B', Offset(w / 2 + 28, cy - 22));
        circle(
            Offset(w / 2 - 8, cy + 6), 20, a, 'A', Offset(w / 2 - 8, cy + 6));
      case 'apart':
        circle(Offset(w / 2 - 36, cy), 28, a, 'A', Offset(w / 2 - 36, cy));
        circle(Offset(w / 2 + 36, cy), 28, b, 'B', Offset(w / 2 + 36, cy));
      default:
        circle(Offset(w / 2 - 20, cy), 32, a, 'A', Offset(w / 2 - 34, cy));
        circle(Offset(w / 2 + 20, cy), 32, b, 'B', Offset(w / 2 + 34, cy));
    }
  }

  @override
  bool shouldRepaint(covariant _VennPainter old) => old.relation != relation;
}

class _Compass extends StatelessWidget {
  const _Compass({required this.items});

  final List<DiagramItem> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final hi = context.lang == AppLang.hi;
    return Column(children: [
      SizedBox(
        width: 220,
        height: 220,
        child: CustomPaint(
          painter: _CompassPainter(
            labels: hi
                ? const ['उ', 'उ.पू.', 'पू', 'द.पू.', 'द', 'द.प.', 'प', 'उ.प.']
                : const ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'],
            color: theme.colorScheme.primary,
            textColor: theme.colorScheme.onSurface,
          ),
        ),
      ),
      const SizedBox(height: 8),
      for (var i = 0; i < items.length; i++)
        Padding(
          padding: const EdgeInsets.only(top: 4),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(Icons.turn_right, size: 18, color: _c(i)),
            const SizedBox(width: 6),
            Expanded(child: Text(context.l(items[i].label))),
          ]),
        ),
    ]);
  }
}

class _CompassPainter extends CustomPainter {
  _CompassPainter(
      {required this.labels, required this.color, required this.textColor});

  final List<String> labels;
  final Color color;
  final Color textColor;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.shortestSide / 2 - 22;
    canvas.drawCircle(
        c,
        r,
        Paint()
          ..color = color.withValues(alpha: 0.35)
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1.5);
    for (var i = 0; i < 8; i++) {
      final a = -pi / 2 + i * pi / 4;
      final main = i.isEven;
      final end = c + Offset(cos(a), sin(a)) * (main ? r : r * 0.7);
      canvas.drawLine(
          c,
          end,
          Paint()
            ..color = main ? color : color.withValues(alpha: 0.5)
            ..strokeWidth = main ? 2.4 : 1.4);
      final tp = TextPainter(
        text: TextSpan(
            text: labels[i],
            style: TextStyle(
                color: main ? color : textColor,
                fontWeight: main ? FontWeight.w800 : FontWeight.w600,
                fontSize: main ? 16 : 12)),
        textDirection: TextDirection.ltr,
      )..layout();
      final p = c + Offset(cos(a), sin(a)) * (r + 12);
      tp.paint(canvas, p - Offset(tp.width / 2, tp.height / 2));
    }
    canvas.drawCircle(c, 4, Paint()..color = color);
  }

  @override
  bool shouldRepaint(covariant _CompassPainter old) =>
      old.labels != labels || old.color != color;
}
