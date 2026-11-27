import 'package:flutter/material.dart';

import '../data/adaptive.dart';
import '../l10n/strings.dart';
import '../screens/practice_screen.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import 'ui_helpers.dart';

Color _accuracyColor(double v) => v >= 0.75
    ? correctColor
    : v >= 0.5
        ? const Color(0xFFFF8F00)
        : wrongColor;

/// Weakest study areas with a button for adaptive practice.
class WeakAreasSection extends StatelessWidget {
  const WeakAreasSection({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final weak = weakestAreas(state).take(6).toList();

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        SectionHeader(context.t('weak_title')),
        Text(context.t(weak.isEmpty ? 'weak_none' : 'weak_sub'),
            style: theme.textTheme.bodySmall),
        const SizedBox(height: 8),
        for (final r in weak)
          Card(
            margin: const EdgeInsets.symmetric(vertical: 4),
            child: InkWell(
              borderRadius: BorderRadius.circular(16),
              onTap: () {
                final qs = questionsOf(repo, r)..shuffle();
                Navigator.of(context).push(appRoute(
                  PracticeScreen.custom(
                      questions: qs.take(15).toList(), mode: PracticeMode.weak),
                ));
              },
              child: Padding(
                padding: const EdgeInsets.all(12),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Expanded(
                          child: Text(context.l(r.label(repo)),
                              style: theme.textTheme.titleSmall
                                  ?.copyWith(fontWeight: FontWeight.w700)),
                        ),
                        Text('${(r.accuracy * 100).round()}%',
                            style: theme.textTheme.titleSmall?.copyWith(
                                color: _accuracyColor(r.accuracy),
                                fontWeight: FontWeight.w800)),
                      ],
                    ),
                    const SizedBox(height: 6),
                    LinearProgressIndicator(
                      value: r.accuracy,
                      minHeight: 7,
                      borderRadius: BorderRadius.circular(4),
                      color: _accuracyColor(r.accuracy),
                      backgroundColor:
                          theme.colorScheme.surfaceContainerHighest,
                    ),
                    const SizedBox(height: 4),
                    Text(
                        Strings.format('area_correct', context.lang,
                            {'c': r.correct, 'a': r.attempted}),
                        style: theme.textTheme.bodySmall),
                  ],
                ),
              ),
            ),
          ),
        if (weak.isNotEmpty) ...[
          const SizedBox(height: 8),
          FilledButton.icon(
            icon: const Icon(Icons.auto_graph),
            label: Text(context.t('weak_practise')),
            onPressed: () {
              final qs = adaptiveQuestions(repo, state);
              if (qs.isEmpty) return;
              Navigator.of(context).push(appRoute(PracticeScreen.custom(
                  questions: qs, mode: PracticeMode.weak)));
            },
          ),
          Padding(
            padding: const EdgeInsets.only(top: 4),
            child: Text(context.t('weak_practise_sub'),
                style: theme.textTheme.bodySmall),
          ),
        ],
      ],
    );
  }
}

/// Accuracy and notes coverage for the exams the student has practised.
class ReadinessSection extends StatelessWidget {
  const ReadinessSection({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final rows = readiness(repo, state).take(6).toList();

    Widget bar(String label, double v, Color color) => Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Row(
            children: [
              SizedBox(
                  width: 92,
                  child: Text(label, style: theme.textTheme.bodySmall)),
              Expanded(
                child: LinearProgressIndicator(
                  value: v,
                  minHeight: 7,
                  borderRadius: BorderRadius.circular(4),
                  color: color,
                  backgroundColor: theme.colorScheme.surfaceContainerHighest,
                ),
              ),
              SizedBox(
                width: 44,
                child: Text('${(v * 100).round()}%',
                    textAlign: TextAlign.end,
                    style: theme.textTheme.labelLarge),
              ),
            ],
          ),
        );

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        SectionHeader(context.t('ready_title')),
        Text(context.t(rows.isEmpty ? 'ready_none' : 'ready_note'),
            style: theme.textTheme.bodySmall),
        for (final r in rows)
          Card(
            margin: const EdgeInsets.symmetric(vertical: 4),
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(context.l(r.exam.shortName),
                      style: theme.textTheme.titleSmall
                          ?.copyWith(fontWeight: FontWeight.w700)),
                  bar(context.t('ready_accuracy'), r.accuracy,
                      _accuracyColor(r.accuracy)),
                  bar(context.t('ready_notes'), r.coverage,
                      Theme.of(context).colorScheme.primary),
                ],
              ),
            ),
          ),
      ],
    );
  }
}
