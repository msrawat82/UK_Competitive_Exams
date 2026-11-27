import 'package:flutter/material.dart';

import '../state/app_state.dart';

/// A badge shown on the home and progress pages.
class Achievement {
  const Achievement(this.key, this.icon, this.earned);

  /// String key; its description uses the same key plus `_d`.
  final String key;
  final IconData icon;
  final bool earned;
}

List<Achievement> achievementsFor(AppState state) {
  final attempts = state.attempts;
  final setsPerPaper = <String, Set<int>>{};
  for (final a in attempts) {
    setsPerPaper
        .putIfAbsent('${a.examId}/${a.paperId}', () => {})
        .add(a.setIndex);
  }
  final longest = state.longestStreak;
  return [
    Achievement('badge_first_test', Icons.flag, attempts.isNotEmpty),
    Achievement('badge_five_sets', Icons.layers,
        setsPerPaper.values.any((s) => s.length >= 5)),
    Achievement(
        'badge_passed', Icons.verified, attempts.any((a) => a.passed == true)),
    Achievement('badge_score80', Icons.emoji_events,
        attempts.any((a) => a.maxScore > 0 && a.score / a.maxScore >= 0.8)),
    Achievement('badge_streak3', Icons.local_fire_department, longest >= 3),
    Achievement('badge_streak7', Icons.military_tech, longest >= 7),
    Achievement('badge_reader', Icons.menu_book, state.readTotal >= 25),
    Achievement(
        'badge_practice', Icons.fitness_center, state.practiceTotal >= 200),
  ];
}
