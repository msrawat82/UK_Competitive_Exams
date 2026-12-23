/// Figures and tables that questions print with their words.
library;

import 'models.dart';

/// A figure drawn by the app. Each shape is a list whose first item names it;
/// see tool/pyq/drawing.py, which writes them.
class QuestionFigure {
  const QuestionFigure(this.width, this.height, this.stroke, this.shapes);

  final double width, height, stroke;
  final List<List<Object?>> shapes;

  static QuestionFigure? fromJson(Object? json) {
    if (json is! Map) return null;
    final w = json['w'], h = json['h'], d = json['d'];
    if (w is! num || h is! num || w <= 0 || h <= 0 || d is! List) return null;
    return QuestionFigure(
        w.toDouble(), h.toDouble(), (json['s'] as num?)?.toDouble() ?? 1.6, [
      for (final shape in d)
        if (shape is List && shape.isNotEmpty) shape.cast<Object?>()
    ]);
  }
}

/// A table printed with a question.
class QuestionTable {
  const QuestionTable(this.rows, {this.headRows = 0, this.caption});

  final List<List<LText>> rows;
  final int headRows;
  final LText? caption;

  static QuestionTable? fromJson(Object? json) {
    if (json is! Map || json['r'] is! List) return null;
    return QuestionTable([
      for (final row in json['r'] as List)
        if (row is List) [for (final cell in row) LText.fromJson(cell)]
    ],
        headRows: (json['h'] as num?)?.toInt() ?? 0,
        caption: json['c'] == null ? null : LText.fromJson(json['c']));
  }
}
