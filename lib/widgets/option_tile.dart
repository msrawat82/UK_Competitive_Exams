import 'package:flutter/material.dart';

import 'ui_helpers.dart';

enum OptionState { idle, selected, correct, wrong }

/// One answer choice (A–D) in practice and mock tests.
class OptionTile extends StatelessWidget {
  const OptionTile({
    super.key,
    required this.index,
    required this.text,
    required this.state,
    this.onTap,
    this.child,
  });

  final int index;
  final String text;
  final OptionState state;
  final VoidCallback? onTap;

  /// Shown instead of [text], for an option that is a figure.
  final Widget? child;

  static const _letters = ['A', 'B', 'C', 'D', 'E', 'F'];

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final (Color background, Color border, Color badge) = switch (state) {
      OptionState.idle => (
          scheme.surface,
          scheme.outlineVariant,
          scheme.surfaceContainerHighest
        ),
      OptionState.selected => (
          scheme.primaryContainer,
          scheme.primary,
          scheme.primary
        ),
      OptionState.correct => (
          const Color(0x332E7D32),
          correctColor,
          correctColor
        ),
      OptionState.wrong => (const Color(0x33C62828), wrongColor, wrongColor),
    };
    final badgeText =
        state == OptionState.idle ? scheme.onSurface : Colors.white;
    final letter = index < _letters.length ? _letters[index] : '${index + 1}';
    final shape = RoundedRectangleBorder(
      borderRadius: BorderRadius.circular(12),
      side: BorderSide(color: border, width: state == OptionState.idle ? 1 : 2),
    );

    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 5),
      child: Material(
        color: background,
        shape: shape,
        child: InkWell(
          customBorder: shape,
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
            child: Row(
              children: [
                CircleAvatar(
                  radius: 14,
                  backgroundColor: badge,
                  child: Text(letter,
                      style: TextStyle(
                          color: badgeText, fontWeight: FontWeight.w600)),
                ),
                const SizedBox(width: 12),
                Expanded(
                    child: child ??
                        Text(text,
                            style: Theme.of(context).textTheme.bodyLarge)),
                if (state == OptionState.correct)
                  const Icon(Icons.check_circle, color: correctColor),
                if (state == OptionState.wrong)
                  const Icon(Icons.cancel, color: wrongColor),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
