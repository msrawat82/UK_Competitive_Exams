import 'package:flutter/material.dart';

/// Renders the light markdown used in study notes:
/// '## ' headings, '### ' sub-headings, '- ' bullets, '> ' tip boxes,
/// '| a | b |' tables, blank lines and **bold** text.
class NotesView extends StatelessWidget {
  const NotesView({super.key, required this.text});

  final String text;

  static final _separatorCell = RegExp(r'^:?-{2,}:?$');

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final body = theme.textTheme.bodyLarge?.copyWith(height: 1.5);
    final children = <Widget>[];
    final lines = text.split('\n');

    var i = 0;
    while (i < lines.length) {
      final line = lines[i].trimRight();

      if (line.startsWith('|')) {
        final rows = <List<String>>[];
        while (i < lines.length && lines[i].trimRight().startsWith('|')) {
          final cells = _splitRow(lines[i]);
          if (!cells.every(_separatorCell.hasMatch)) rows.add(cells);
          i++;
        }
        children.add(_NotesTable(rows: rows, style: body));
        continue;
      }

      if (line.startsWith('## ')) {
        children.add(Padding(
          padding: const EdgeInsets.only(top: 18, bottom: 6),
          child: Text(
            line.substring(3),
            style: theme.textTheme.titleMedium?.copyWith(
              fontWeight: FontWeight.w700,
              color: theme.colorScheme.primary,
            ),
          ),
        ));
      } else if (line.startsWith('### ')) {
        children.add(Padding(
          padding: const EdgeInsets.only(top: 10, bottom: 4),
          child: Text(line.substring(4),
              style: theme.textTheme.titleSmall
                  ?.copyWith(fontWeight: FontWeight.w700)),
        ));
      } else if (line.startsWith('> ')) {
        children.add(Container(
          width: double.infinity,
          margin: const EdgeInsets.symmetric(vertical: 6),
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: theme.colorScheme.tertiaryContainer,
            borderRadius: BorderRadius.circular(10),
          ),
          child: Text.rich(_rich(
            line.substring(2),
            body?.copyWith(color: theme.colorScheme.onTertiaryContainer),
          )),
        ));
      } else if (line.startsWith('- ')) {
        children.add(Padding(
          padding: const EdgeInsets.only(bottom: 6),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('•  ', style: body),
              Expanded(child: Text.rich(_rich(line.substring(2), body))),
            ],
          ),
        ));
      } else if (line.isEmpty) {
        children.add(const SizedBox(height: 6));
      } else {
        children.add(Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Text.rich(_rich(line, body)),
        ));
      }
      i++;
    }
    return Column(
        crossAxisAlignment: CrossAxisAlignment.start, children: children);
  }

  static List<String> _splitRow(String line) {
    final cells = line.trim().split('|').map((c) => c.trim()).toList();
    if (cells.isNotEmpty && cells.first.isEmpty) cells.removeAt(0);
    if (cells.isNotEmpty && cells.last.isEmpty) cells.removeLast();
    return cells;
  }

  /// Splits on '**' so every odd segment is bold.
  static TextSpan _rich(String line, TextStyle? style) {
    final parts = line.split('**');
    return TextSpan(
      style: style,
      children: [
        for (var i = 0; i < parts.length; i++)
          TextSpan(
            text: parts[i],
            style:
                i.isOdd ? const TextStyle(fontWeight: FontWeight.w700) : null,
          ),
      ],
    );
  }
}

/// A simple bordered table; the first row is the header.
class _NotesTable extends StatelessWidget {
  const _NotesTable({required this.rows, required this.style});

  final List<List<String>> rows;
  final TextStyle? style;

  @override
  Widget build(BuildContext context) {
    if (rows.isEmpty) return const SizedBox.shrink();
    final scheme = Theme.of(context).colorScheme;
    final columns = rows.fold<int>(0, (m, r) => r.length > m ? r.length : m);
    final cellStyle =
        style?.copyWith(fontSize: (style?.fontSize ?? 16) - 1, height: 1.35);

    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Table(
        border: TableBorder.all(
            color: scheme.outlineVariant,
            borderRadius: BorderRadius.circular(8)),
        defaultVerticalAlignment: TableCellVerticalAlignment.top,
        children: [
          for (var r = 0; r < rows.length; r++)
            TableRow(
              decoration: r == 0
                  ? BoxDecoration(color: scheme.surfaceContainerHighest)
                  : null,
              children: [
                for (var c = 0; c < columns; c++)
                  Padding(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 8, vertical: 6),
                    child: Text.rich(NotesView._rich(
                      c < rows[r].length ? rows[r][c] : '',
                      r == 0
                          ? cellStyle?.copyWith(fontWeight: FontWeight.w700)
                          : cellStyle,
                    )),
                  ),
              ],
            ),
        ],
      ),
    );
  }
}
