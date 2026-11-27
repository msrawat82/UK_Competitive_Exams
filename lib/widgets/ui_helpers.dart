import 'package:flutter/material.dart';

import '../theme.dart';

/// Icons referenced by name in the content JSON. Unknown names fall back to a
/// book icon. (A fixed map keeps icon tree-shaking working in release builds.)
const Map<String, IconData> _icons = {
  'account_balance': Icons.account_balance,
  'gavel': Icons.gavel,
  'balance': Icons.balance,
  'forest': Icons.forest,
  'school': Icons.school,
  'menu_book': Icons.menu_book,
  'keyboard': Icons.keyboard,
  'local_police': Icons.local_police,
  'shield': Icons.shield,
  'military_tech': Icons.military_tech,
  'terrain': Icons.terrain,
  'flag': Icons.flag,
  'badge': Icons.badge,
  'work': Icons.work,
  'edit_note': Icons.edit_note,
  'train': Icons.train,
  'construction': Icons.construction,
  'landscape': Icons.landscape,
  'translate': Icons.translate,
  'abc': Icons.abc,
  'history_edu': Icons.history_edu,
  'public': Icons.public,
  'currency_rupee': Icons.currency_rupee,
  'science': Icons.science,
  'psychology': Icons.psychology,
  'calculate': Icons.calculate,
  'child_care': Icons.child_care,
  'eco': Icons.eco,
  'computer': Icons.computer,
  'security': Icons.security,
  'groups': Icons.groups,
  'star': Icons.star,
  'workspace_premium': Icons.workspace_premium,
  'engineering': Icons.engineering,
  'foundation': Icons.foundation,
  'bolt': Icons.bolt,
  'memory': Icons.memory,
  'precision_manufacturing': Icons.precision_manufacturing,
  'whatshot': Icons.whatshot,
  'park': Icons.park,
};

IconData iconFor(String name) => _icons[name] ?? Icons.menu_book;

/// 125 → "02:05", 3725 → "1:02:05".
String formatDuration(int seconds) {
  final s = seconds < 0 ? 0 : seconds;
  final h = s ~/ 3600;
  final m = (s % 3600) ~/ 60;
  final sec = s % 60;
  String two(int n) => n.toString().padLeft(2, '0');
  return h > 0 ? '$h:${two(m)}:${two(sec)}' : '${two(m)}:${two(sec)}';
}

/// 12.0 → "12", 12.5 → "12.5", 12.333 → "12.33".
String formatNumber(num value) {
  if (value == value.roundToDouble()) return value.round().toString();
  return value.toStringAsFixed(2).replaceFirst(RegExp(r'0$'), '');
}

String formatDate(DateTime d) {
  String two(int n) => n.toString().padLeft(2, '0');
  return '${two(d.day)}/${two(d.month)}/${d.year} ${two(d.hour)}:${two(d.minute)}';
}

/// Fixed answer colours that read well in light and dark themes.
const correctColor = Color(0xFF2E7D32);
const wrongColor = Color(0xFFC62828);
const markedColor = Color(0xFF6A1B9A);

class SectionHeader extends StatelessWidget {
  const SectionHeader(this.text, {super.key});

  final String text;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.only(top: 20, bottom: 8),
      child: Row(
        children: [
          Container(
            width: 4,
            height: 20,
            decoration: BoxDecoration(
              color: theme.colorScheme.secondary,
              borderRadius: BorderRadius.circular(2),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: Text(
              text,
              style: theme.textTheme.titleMedium?.copyWith(
                fontWeight: FontWeight.w800,
                color: theme.colorScheme.primary,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// Language icon: Devanagari "अ" with Latin "A", sized like a Material icon.
class LangIcon extends StatelessWidget {
  const LangIcon({super.key, this.size = 24, this.color});

  final double size;
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final c = color ?? IconTheme.of(context).color;
    TextStyle style(double factor, FontWeight weight) => TextStyle(
        fontSize: size * factor, height: 1, color: c, fontWeight: weight);
    return SizedBox(
      width: size,
      height: size,
      child: Stack(
        children: [
          Positioned(
              left: 0,
              top: -size * 0.04,
              child: Text('अ', style: style(0.66, FontWeight.w700))),
          Positioned(
              right: 0,
              bottom: 0,
              child: Text('A', style: style(0.56, FontWeight.w800))),
        ],
      ),
    );
  }
}

/// A brand-gradient banner with white text, used to make a test heading
/// (a paper name, "Previous year papers") stand out from the rest of its card.
class HighlightBanner extends StatelessWidget {
  const HighlightBanner({
    super.key,
    required this.title,
    this.icon = Icons.assignment,
    this.subtitle,
    this.trailing,
  });

  final String title;
  final IconData icon;
  final String? subtitle;
  final Widget? trailing;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
      decoration: const BoxDecoration(gradient: Brand.barGradient),
      child: Row(
        children: [
          Container(
            padding: const EdgeInsets.all(6),
            decoration: BoxDecoration(
              color: Colors.white.withValues(alpha: 0.2),
              borderRadius: BorderRadius.circular(8),
            ),
            child: Icon(icon, color: Colors.white, size: 22),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(title,
                    style: theme.textTheme.titleMedium?.copyWith(
                        color: Colors.white, fontWeight: FontWeight.w800)),
                if (subtitle != null)
                  Text(subtitle!,
                      style: theme.textTheme.bodySmall?.copyWith(
                          color: Colors.white.withValues(alpha: 0.9))),
              ],
            ),
          ),
          if (trailing != null) trailing!,
        ],
      ),
    );
  }
}
