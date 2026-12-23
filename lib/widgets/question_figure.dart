import 'dart:math';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';

import '../data/models.dart';
import '../state/app_scope.dart';

/// A question's figure, drawn in the theme's colours and scaled to the width it
/// is given (never more than [maxScale] times its own size).
class FigureView extends StatelessWidget {
  const FigureView(this.figure, {super.key, this.maxScale = 1.5});

  final QuestionFigure figure;
  final double maxScale;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    return LayoutBuilder(builder: (context, box) {
      final scale = min(maxScale, box.maxWidth / figure.width);
      return CustomPaint(
        size: Size(figure.width * scale, figure.height * scale),
        painter: _FigurePainter(
          figure: figure,
          scale: scale,
          hindi: lang == AppLang.hi,
          ink: theme.colorScheme.onSurface,
          accent: theme.colorScheme.primary,
          paper: theme.colorScheme.surface,
          textStyle: theme.textTheme.bodyLarge ?? const TextStyle(),
        ),
      );
    });
  }
}

class _FigurePainter extends CustomPainter {
  _FigurePainter({
    required this.figure,
    required this.scale,
    required this.hindi,
    required this.ink,
    required this.accent,
    required this.paper,
    required this.textStyle,
    // On the web a letter's font can arrive after the first paint.
  }) : super(repaint: PaintingBinding.instance.systemFonts);

  final QuestionFigure figure;
  final double scale;
  final bool hindi;
  final Color ink, accent, paper;
  final TextStyle textStyle;

  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(scale);
    for (final shape in figure.shapes) {
      _draw(canvas, shape);
    }
  }

  Paint get _line => Paint()
    ..color = ink
    ..style = PaintingStyle.stroke
    ..strokeWidth = figure.stroke
    ..strokeCap = StrokeCap.round
    ..strokeJoin = StrokeJoin.round;

  Paint get _fill => Paint()..color = ink;

  static double _n(Object? v) => (v as num).toDouble();

  Path _path(List<Object?> s, {required bool close}) {
    final path = Path()..moveTo(_n(s[1]), _n(s[2]));
    for (var i = 3; i + 1 < s.length; i += 2) {
      path.lineTo(_n(s[i]), _n(s[i + 1]));
    }
    if (close) path.close();
    return path;
  }

  Path _outline(List<Object?> s) => s[0] == 'c'
      ? (Path()
        ..addOval(Rect.fromCircle(
            center: Offset(_n(s[1]), _n(s[2])), radius: _n(s[3]))))
      : _path(s, close: true);

  void _draw(Canvas canvas, List<Object?> s) {
    switch (s[0]) {
      case 'l':
        canvas.drawPath(_path(s, close: false), _line);
      case 'p':
        canvas.drawPath(_path(s, close: true), _line);
      case 'c':
        canvas.drawCircle(Offset(_n(s[1]), _n(s[2])), _n(s[3]), _line);
      case 'd':
        canvas.drawCircle(Offset(_n(s[1]), _n(s[2])), _n(s[3]), _fill);
      case 'o':
        final centre = Offset(_n(s[1]), _n(s[2]));
        canvas.drawCircle(centre, _n(s[3]), Paint()..color = paper);
        canvas.drawCircle(centre, _n(s[3]), _line);
      case 'e':
        canvas.save();
        canvas.translate(_n(s[1]), _n(s[2]));
        canvas.rotate(_n(s[5]) * pi / 180);
        canvas.drawOval(
            Rect.fromCenter(
                center: Offset.zero, width: _n(s[3]) * 2, height: _n(s[4]) * 2),
            _fill);
        canvas.restore();
      case 'a':
        final from = Offset(_n(s[1]), _n(s[2]));
        final to = Offset(_n(s[3]), _n(s[4]));
        canvas.drawLine(from, to, _line);
        final back = (from - to).direction;
        for (final turn in const [-0.45, 0.45]) {
          canvas.drawLine(to, to + Offset.fromDirection(back + turn, 8), _line);
        }
      case 'b':
        final path = Path()..moveTo(_n(s[1]), _n(s[2]));
        for (var i = 3; i + 5 < s.length; i += 6) {
          path.cubicTo(_n(s[i]), _n(s[i + 1]), _n(s[i + 2]), _n(s[i + 3]),
              _n(s[i + 4]), _n(s[i + 5]));
        }
        canvas.drawPath(path, _line);
      case 'h':
        canvas.save();
        for (final clip in s[3] as List) {
          canvas.clipPath(_outline((clip as List).cast<Object?>()));
        }
        canvas.translate(figure.width / 2, figure.height / 2);
        canvas.rotate(_n(s[1]) * pi / 180);
        final reach = figure.width + figure.height;
        final gap = _n(s[2]);
        for (var y = -reach; y <= reach; y += gap) {
          canvas.drawLine(Offset(-reach, y), Offset(reach, y),
              _line..strokeWidth = figure.stroke * 0.7);
        }
        canvas.restore();
      case 't':
        _text(canvas, s);
    }
  }

  void _text(Canvas canvas, List<Object?> s) {
    final value = s[3];
    final text =
        value is Map ? '${value[hindi ? 'hi' : 'en']}' : value.toString();
    final wanted = text == '?';
    final painter = TextPainter(
      text: TextSpan(
        text: text,
        style: textStyle.copyWith(
          fontSize: _n(s[4]),
          height: 1.2,
          letterSpacing: 0,
          color: wanted ? accent : ink,
          fontWeight: wanted ? FontWeight.w800 : FontWeight.w500,
        ),
      ),
      textDirection: ui.TextDirection.ltr,
    )..layout();
    final left = switch (s[5]) {
      'l' => 0.0,
      'r' => -painter.width,
      _ => -painter.width / 2,
    };
    canvas.save();
    canvas.translate(_n(s[1]), _n(s[2]));
    canvas.scale(_n(s[6]), _n(s[7]));
    painter.paint(canvas, Offset(left, -painter.height / 2));
    canvas.restore();
    painter.dispose();
  }

  @override
  bool shouldRepaint(_FigurePainter old) =>
      old.figure != figure ||
      old.scale != scale ||
      old.hindi != hindi ||
      old.ink != ink;
}

/// A table printed with a question. The first [QuestionTable.headRows] rows are
/// headings, and a cell holding only "?" is coloured.
class QuestionTableView extends StatelessWidget {
  const QuestionTableView(this.table, {super.key});

  final QuestionTable table;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    final lang = context.lang;
    final columns = table.rows.fold(0, (n, row) => max(n, row.length));
    final narrow = columns > 3;
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        if (table.caption != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 4),
            child: Text(table.caption!.of(lang),
                style: theme.textTheme.labelLarge),
          ),
        FittedBox(
          fit: BoxFit.scaleDown,
          child: Table(
            defaultColumnWidth: const IntrinsicColumnWidth(),
            defaultVerticalAlignment: TableCellVerticalAlignment.middle,
            border: TableBorder.all(
                color: scheme.outline,
                width: 1.2,
                borderRadius: BorderRadius.circular(8)),
            children: [
              for (var i = 0; i < table.rows.length; i++)
                TableRow(
                  decoration: i < table.headRows
                      ? BoxDecoration(color: scheme.surfaceContainerHighest)
                      : null,
                  children: [
                    for (var k = 0; k < columns; k++)
                      _cell(
                          context,
                          k < table.rows[i].length
                              ? table.rows[i][k].of(lang)
                              : '',
                          head: i < table.headRows,
                          narrow: narrow),
                  ],
                ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _cell(BuildContext context, String text,
      {required bool head, required bool narrow}) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    final wanted = text == '?';
    final style = head
        ? theme.textTheme.labelLarge?.copyWith(fontWeight: FontWeight.w700)
        : narrow
            ? theme.textTheme.titleMedium
            : theme.textTheme.titleLarge;
    return Container(
      color: wanted ? scheme.primaryContainer : null,
      constraints: BoxConstraints(
          minWidth: narrow ? 36 : 72,
          maxWidth: narrow ? 104 : 160,
          minHeight: narrow ? 36 : 48),
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 6),
      child: Center(
        widthFactor: 1,
        heightFactor: 1,
        child: Text(text,
            textAlign: TextAlign.center,
            style: style?.copyWith(
                color: wanted ? scheme.onPrimaryContainer : null)),
      ),
    );
  }
}

/// The words of a mock test or practice question, with its figure or table.
class QuestionBody extends StatelessWidget {
  const QuestionBody(this.question, {super.key, this.style});

  final Question question;
  final TextStyle? style;

  @override
  Widget build(BuildContext context) {
    final figure = question.figure, table = question.table;
    final text = Text(question.text.of(context.lang), style: style);
    if (figure == null && table == null) return text;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        text,
        if (figure != null)
          Padding(
            padding: const EdgeInsets.only(top: 16),
            child: Center(child: FigureView(figure)),
          ),
        if (table != null)
          Padding(
            padding: const EdgeInsets.only(top: 16),
            child: Center(child: QuestionTableView(table)),
          ),
      ],
    );
  }
}

/// The figure of option [index], or null when the option is words.
Widget? optionFigure(BuildContext context, Question question, int index) {
  final figure = question.optionFigures?[index];
  if (figure == null) return null;
  return Align(
    alignment: Alignment.centerLeft,
    child: Semantics(
      label: question.options[index].of(context.lang),
      child: FigureView(figure, maxScale: 1.2),
    ),
  );
}
