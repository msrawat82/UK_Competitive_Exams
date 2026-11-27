import 'package:flutter/material.dart';

import '../data/achievements.dart';
import '../l10n/strings.dart';
import '../screens/practice_screen.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import 'ui_helpers.dart';

/// Daily Challenge card with the current streak.
class DailyChallengeCard extends StatelessWidget {
  const DailyChallengeCard({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final done = state.dailyDoneToday;
    final streak = state.streak;
    const accent = Color(0xFFE65100);

    return Card(
      clipBehavior: Clip.antiAlias,
      child: Container(
        decoration: const BoxDecoration(
          gradient:
              LinearGradient(colors: [Color(0xFFFFF3E0), Color(0xFFFFE0B2)]),
        ),
        padding: const EdgeInsets.all(14),
        child: Row(
          children: [
            Column(
              children: [
                const Icon(Icons.local_fire_department,
                    color: accent, size: 34),
                Text('$streak',
                    style: theme.textTheme.titleLarge
                        ?.copyWith(color: accent, fontWeight: FontWeight.w800)),
              ],
            ),
            const SizedBox(width: 14),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(context.t('daily_title'),
                      style: theme.textTheme.titleMedium?.copyWith(
                          fontWeight: FontWeight.w700, color: Colors.black87)),
                  const SizedBox(height: 2),
                  Text(
                    context.t(done ? 'daily_done_sub' : 'daily_sub'),
                    style: theme.textTheme.bodySmall
                        ?.copyWith(color: Colors.black87),
                  ),
                  if (streak > 0)
                    Text(
                        Strings.format(
                            'streak_days', context.lang, {'n': streak}),
                        style: theme.textTheme.labelMedium?.copyWith(
                            color: accent, fontWeight: FontWeight.w700)),
                ],
              ),
            ),
            const SizedBox(width: 8),
            FilledButton(
              style: FilledButton.styleFrom(
                  backgroundColor: done ? Colors.grey.shade600 : accent),
              onPressed: () =>
                  Navigator.of(context).push(appRoute(PracticeScreen.custom(
                questions: repo.dailyQuestions(DateTime.now()),
                mode: PracticeMode.daily,
              ))),
              child: Text(context.t(done ? 'play_again' : 'start')),
            ),
          ],
        ),
      ),
    );
  }
}

/// Opens a practice round of the questions answered wrongly.
class MistakesTile extends StatelessWidget {
  const MistakesTile({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final ids = state.mistakes;
    return Card(
      child: ListTile(
        leading:
            const Icon(Icons.replay_circle_filled, color: wrongColor, size: 32),
        title: Text(context.t('mistakes_title')),
        subtitle: Text(ids.isEmpty
            ? context.t('mistakes_empty')
            : Strings.format('mistakes_sub', context.lang, {'n': ids.length})),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => Navigator.of(context).push(appRoute(PracticeScreen.custom(
          questions: [
            for (final id in ids.take(30))
              if (repo.questionById(id) != null) repo.questionById(id)!,
          ],
          mode: PracticeMode.mistakes,
        ))),
      ),
    );
  }
}

/// Grid of earned and locked badges.
class BadgesView extends StatelessWidget {
  const BadgesView({super.key, this.compact = false});

  /// Only earned badges in one row (home page).
  final bool compact;

  @override
  Widget build(BuildContext context) {
    final all = achievementsFor(AppScope.stateOf(context));
    final theme = Theme.of(context);
    final earned = all.where((a) => a.earned).length;
    final shown = compact ? all.where((a) => a.earned).toList() : all;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
            Strings.format(
                'badges_earned', context.lang, {'n': earned, 't': all.length}),
            style: theme.textTheme.bodySmall),
        const SizedBox(height: 8),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            for (final a in shown)
              Tooltip(
                message: context.t('${a.key}_d'),
                child: SizedBox(
                  width: 76,
                  child: Column(
                    children: [
                      CircleAvatar(
                        radius: 24,
                        backgroundColor: a.earned
                            ? const Color(0xFFFFC107)
                            : theme.colorScheme.surfaceContainerHighest,
                        child: Icon(a.icon,
                            color: a.earned
                                ? Colors.white
                                : theme.colorScheme.outline),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        context.t(a.key),
                        textAlign: TextAlign.center,
                        maxLines: 2,
                        style: theme.textTheme.labelSmall?.copyWith(
                          color: a.earned ? null : theme.colorScheme.outline,
                        ),
                      ),
                      if (!compact)
                        Text(
                          context.t('${a.key}_d'),
                          textAlign: TextAlign.center,
                          maxLines: 3,
                          style: theme.textTheme.labelSmall?.copyWith(
                              fontSize: 9, color: theme.colorScheme.outline),
                        ),
                    ],
                  ),
                ),
              ),
          ],
        ),
      ],
    );
  }
}

/// Star button that saves or un-saves a question.
class SaveQuestionButton extends StatelessWidget {
  const SaveQuestionButton(this.questionId, {super.key, this.color});

  final String questionId;
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final saved = state.isQuestionSaved(questionId);
    return IconButton(
      tooltip: context.t(saved ? 'unsave' : 'save'),
      icon: Icon(saved ? Icons.star : Icons.star_border,
          color: saved ? const Color(0xFFFFB300) : color),
      onPressed: () => AppScope.read(context).toggleQuestionSaved(questionId),
    );
  }
}
