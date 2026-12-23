import 'package:flutter/material.dart';

import '../theme.dart';

import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../widgets/engagement_widgets.dart';
import '../widgets/progress_widgets.dart';
import '../widgets/reset_dialog.dart';
import '../widgets/ui_helpers.dart';
import '../widgets/fit_text.dart';

class ProgressScreen extends StatelessWidget {
  const ProgressScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final lang = context.lang;
    final theme = Theme.of(context);
    final practice = state.practice.entries
        .where((e) => repo.subjects.containsKey(e.key))
        .toList();

    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: FitText(context.t('progress')),
          actions: const [PageLangToggle(), HomeButton()]),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 32),
        children: [
          SectionHeader(context.t('badges')),
          const BadgesView(),
          const SizedBox(height: 12),
          const DailyChallengeCard(),
          const MistakesTile(),
          const WeakAreasSection(),
          const ReadinessSection(),
          SectionHeader(context.t('practice_stats')),
          if (practice.isEmpty) Text(context.t('no_practice')),
          for (final entry in practice)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 6),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Expanded(
                          child:
                              Text(context.l(repo.subjects[entry.key]!.name))),
                      Text(Strings.format('practice_stat_line', lang, {
                        'c': entry.value.correct,
                        'a': entry.value.attempted,
                      })),
                    ],
                  ),
                  const SizedBox(height: 4),
                  LinearProgressIndicator(
                    value: entry.value.accuracy,
                    minHeight: 6,
                    borderRadius: BorderRadius.circular(3),
                    color: correctColor,
                    backgroundColor: theme.colorScheme.surfaceContainerHighest,
                  ),
                ],
              ),
            ),
          SectionHeader(context.t('mock_history')),
          if (state.attempts.isEmpty) Text(context.t('no_attempts')),
          for (final a in state.attempts)
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: a.passed == null
                  ? const Icon(Icons.assignment_turned_in_outlined)
                  : Icon(
                      a.passed! ? Icons.check_circle : Icons.cancel,
                      color: a.passed! ? correctColor : wrongColor,
                    ),
              title: Text(
                repo.examById(a.examId) == null
                    ? a.examId
                    : context.l(repo.examById(a.examId)!.shortName),
              ),
              subtitle: Text('${Strings.format('set_n', lang, {
                    'n': a.setIndex + 1
                  })} · ${formatDate(a.takenAt)}'),
              trailing: Text(
                '${formatNumber(a.score)} / ${formatNumber(a.maxScore)}',
                style: theme.textTheme.titleSmall,
              ),
            ),
          const SizedBox(height: 24),
          const Center(child: ResetAllButton()),
        ],
      ),
    );
  }
}
