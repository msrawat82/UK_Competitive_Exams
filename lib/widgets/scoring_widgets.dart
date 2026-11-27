import 'package:flutter/material.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import 'ui_helpers.dart';

String categoryLabel(BuildContext context, ReservationCategory category) =>
    context.t('cat_${category.name}');

/// Chips to choose the student's reservation category. The choice is saved
/// and used for category-wise minimum marks everywhere in the app.
class CategoryPicker extends StatelessWidget {
  const CategoryPicker({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(context.t('your_category'),
            style: Theme.of(context).textTheme.labelLarge),
        const SizedBox(height: 6),
        Wrap(
          spacing: 6,
          runSpacing: 6,
          children: [
            for (final c in ReservationCategory.values)
              ChoiceChip(
                label: Text(categoryLabel(context, c)),
                selected: state.category == c,
                onSelected: (_) => state.setCategory(c),
              ),
          ],
        ),
      ],
    );
  }
}

/// Explains a paper's real marking scheme and qualifying rule.
class ScoringRuleView extends StatelessWidget {
  const ScoringRuleView({super.key, required this.paper});

  final ExamPaper paper;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final rule = paper.scoring;
    final marks =
        paper.sections.isEmpty ? 1.0 : paper.sections.first.marksPerQuestion;
    final penalty = paper.penaltyPerWrong;

    final title = switch (rule.type) {
      ScoringType.merit => context.t('type_merit'),
      ScoringType.minMarks => context.t('type_min'),
      ScoringType.qualifying => context.t('type_qualifying'),
    };

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(context.t('how_scored'),
            style: theme.textTheme.labelLarge
                ?.copyWith(fontWeight: FontWeight.w700)),
        const SizedBox(height: 4),
        Text(penalty > 0
            ? Strings.format('marking_line', lang,
                {'c': formatNumber(marks), 'w': formatNumber(penalty)})
            : Strings.format(
                'marking_line_no_neg', lang, {'c': formatNumber(marks)})),
        const SizedBox(height: 8),
        Text(title, style: theme.textTheme.labelLarge),
        if (rule.hasMinimum && !rule.isCategoryWise) ...[
          const SizedBox(height: 4),
          Chip(
            visualDensity: VisualDensity.compact,
            materialTapTargetSize: MaterialTapTargetSize.shrinkWrap,
            label: Text(
              '${context.t('all_candidates')}: ${formatNumber(rule.percentFor(ReservationCategory.ur)!)}% '
              '(${formatNumber(paper.totalMarks * rule.percentFor(ReservationCategory.ur)! / 100)})',
            ),
          ),
        ],
        if (rule.isCategoryWise) ...[
          const SizedBox(height: 4),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: [
              for (final c in ReservationCategory.values)
                if (rule.minPercent.containsKey(c))
                  Chip(
                    visualDensity: VisualDensity.compact,
                    materialTapTargetSize: MaterialTapTargetSize.shrinkWrap,
                    label: Text(
                      '${categoryLabel(context, c)}: ${formatNumber(rule.minPercent[c]!)}% '
                      '(${formatNumber(paper.totalMarks * rule.minPercent[c]! / 100)})',
                    ),
                  ),
            ],
          ),
        ],
        if (!rule.note.isEmpty) ...[
          const SizedBox(height: 6),
          Text(context.l(rule.note), style: theme.textTheme.bodySmall),
        ],
      ],
    );
  }
}
