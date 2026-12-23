import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/mock_test.dart';
import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../state/purchases.dart';
import '../widgets/engagement_widgets.dart';
import '../widgets/explanation_widgets.dart';
import '../widgets/option_tile.dart';
import '../widgets/question_figure.dart';
import '../widgets/scoring_widgets.dart';
import '../widgets/ui_helpers.dart';
import 'mock_test_screen.dart';
import 'online_screens.dart';
import 'unlock_screen.dart';
import '../widgets/fit_text.dart';

class ResultScreen extends StatelessWidget {
  const ResultScreen({super.key, required this.result});

  final TestResult result;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final test = result.test;
    final readySets = MockTestBuilder.uniqueSets(
        AppScope.repoOf(context), test.exam, test.paper);

    final header = barTitle(
        context, '${context.t('result')} – ${context.l(test.exam.shortName)}');
    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: header.$1,
          bottom: header.$2,
          actions: const [PageLangToggle(), HomeButton()]),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Card(
            color: theme.colorScheme.primaryContainer,
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  Text(
                    '${context.l(test.paper.name)} · ${Strings.format('set_n', lang, {
                          'n': test.setIndex + 1
                        })}',
                    style: theme.textTheme.titleSmall,
                    textAlign: TextAlign.center,
                  ),
                  const SizedBox(height: 8),
                  Text(
                    '${formatNumber(result.score)} / ${formatNumber(result.maxScore)}',
                    style: theme.textTheme.displaySmall?.copyWith(
                      fontWeight: FontWeight.w700,
                      color: theme.colorScheme.onPrimaryContainer,
                    ),
                  ),
                  Text(context.t('score')),
                  const SizedBox(height: 16),
                  Wrap(
                    alignment: WrapAlignment.center,
                    spacing: 20,
                    runSpacing: 12,
                    children: [
                      _Stat(
                          label: context.t('correct'),
                          value: '${result.correct}',
                          color: correctColor),
                      _Stat(
                          label: context.t('wrong'),
                          value: '${result.wrong}',
                          color: wrongColor),
                      _Stat(
                          label: context.t('unanswered'),
                          value: '${result.unanswered}'),
                      _Stat(
                          label: context.t('accuracy'),
                          value: '${(result.accuracy * 100).round()}%'),
                      _Stat(
                          label: context.t('time_taken'),
                          value: formatDuration(result.timeTakenSeconds)),
                    ],
                  ),
                ],
              ),
            ),
          ),
          RankCard(result: result),
          _VerdictCard(result: result),
          if (test.isSample)
            Padding(
              padding: const EdgeInsets.only(top: 8),
              child: Text(
                Strings.format('partial_note', lang, {
                  'n': test.questionCount,
                  'total': test.paper.totalQuestions
                }),
                style: theme.textTheme.bodySmall
                    ?.copyWith(color: theme.colorScheme.outline),
              ),
            ),
          SectionHeader(context.t('section_wise')),
          Card(
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              child: Table(
                columnWidths: const {
                  0: FlexColumnWidth(3),
                  1: FlexColumnWidth(1),
                  2: FlexColumnWidth(1),
                  3: FlexColumnWidth(1.6),
                },
                children: [
                  TableRow(children: [
                    _cell(context.t('section'), bold: true),
                    _iconCell(Icons.check, correctColor),
                    _iconCell(Icons.close, wrongColor),
                    _cell(context.t('score'), bold: true, end: true),
                  ]),
                  for (final s in result.sectionScores)
                    TableRow(children: [
                      _cell(context.l(s.title)),
                      _cell('${s.correct}', end: true),
                      _cell('${s.wrong}', end: true),
                      _cell(
                          '${formatNumber(s.score)}/${formatNumber(s.maxScore)}',
                          end: true),
                    ]),
                ],
              ),
            ),
          ),
          SectionHeader(context.t('review_answers')),
          for (var i = 0; i < test.allQuestions.length; i++)
            _ReviewTile(
                number: i + 1,
                question: test.allQuestions[i],
                chosen: result.answers[test.allQuestions[i].id]),
          const SizedBox(height: 16),
          Wrap(
            spacing: 12,
            runSpacing: 10,
            alignment: WrapAlignment.center,
            children: [
              OutlinedButton.icon(
                icon: const Icon(Icons.replay),
                label: Text(Strings.format(
                    'retry_set', lang, {'n': test.setIndex + 1})),
                onPressed: () => _open(context, test.setIndex),
              ),
              if (readySets > 1)
                FilledButton.icon(
                  icon: const Icon(Icons.skip_next),
                  label: Text(Strings.format('next_set', lang,
                      {'n': (test.setIndex + 1) % readySets + 1})),
                  onPressed: () =>
                      _open(context, (test.setIndex + 1) % readySets),
                ),
              TextButton(
                onPressed: () => Navigator.of(context).pop(),
                child: Text(context.t('done')),
              ),
            ],
          ),
        ],
      ),
    );
  }

  Future<void> _open(BuildContext context, int setIndex) async {
    final repo = AppScope.repoOf(context);
    final test = result.test;
    if (!PurchaseScope.read(context).canOpenSet(test.exam.id, setIndex)) {
      final unlocked = await UnlockScreen.open(context, test.exam);
      if (!unlocked || !context.mounted) return;
    }
    Navigator.of(context).pushReplacement(appRoute(MockTestScreen(
      test: MockTestBuilder.build(repo, test.exam, test.paper,
          setIndex: setIndex),
    )));
  }

  Widget _iconCell(IconData icon, Color color) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 3),
        child: Align(
            alignment: Alignment.centerRight,
            child: Icon(icon, size: 18, color: color)),
      );

  Widget _cell(String text,
          {bool bold = false, bool end = false, Color? color}) =>
      Padding(
        padding: const EdgeInsets.symmetric(vertical: 5),
        child: Text(
          text,
          textAlign: end ? TextAlign.end : TextAlign.start,
          style: TextStyle(
              fontWeight: bold ? FontWeight.w700 : null, color: color),
        ),
      );
}

/// Pass/fail under the exam's real rule for the chosen category.
class _VerdictCard extends StatelessWidget {
  const _VerdictCard({required this.result});

  final TestResult result;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final state = AppScope.stateOf(context);
    final lang = context.lang;
    final verdict = result.verdictFor(state.category);
    final passed = verdict.passed;

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (passed == null)
              Row(
                children: [
                  Icon(Icons.leaderboard_outlined,
                      color: theme.colorScheme.primary),
                  const SizedBox(width: 10),
                  Expanded(
                      child: Text(context.t('merit_result'),
                          style: theme.textTheme.titleSmall)),
                ],
              )
            else ...[
              Row(
                children: [
                  Icon(passed ? Icons.check_circle : Icons.cancel,
                      color: passed ? correctColor : wrongColor, size: 28),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      context.t(passed ? 'qualified' : 'not_qualified'),
                      style: theme.textTheme.titleLarge?.copyWith(
                        fontWeight: FontWeight.w700,
                        color: passed ? correctColor : wrongColor,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 6),
              Text(Strings.format(
                  verdict.rule.isCategoryWise
                      ? 'needed_marks'
                      : 'needed_marks_all',
                  lang,
                  {
                    'm': formatNumber(verdict.requiredMarks!),
                    't': formatNumber(result.maxScore),
                    'p': formatNumber(verdict.percent!),
                    'cat': categoryLabel(context, state.category),
                  })),
              Text(Strings.format(
                  passed ? 'margin_above' : 'margin_below', lang, {
                'm':
                    formatNumber((result.score - verdict.requiredMarks!).abs()),
              })),
            ],
            if (verdict.rule.isCategoryWise) ...[
              const SizedBox(height: 12),
              const CategoryPicker(),
            ],
            if (!verdict.rule.note.isEmpty) ...[
              const SizedBox(height: 10),
              Text(context.l(verdict.rule.note),
                  style: theme.textTheme.bodySmall),
            ],
          ],
        ),
      ),
    );
  }
}

class _Stat extends StatelessWidget {
  const _Stat({required this.label, required this.value, this.color});

  final String label;
  final String value;
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Text(value,
            style: theme.textTheme.titleLarge
                ?.copyWith(fontWeight: FontWeight.w700, color: color)),
        Text(label, style: theme.textTheme.bodySmall),
      ],
    );
  }
}

class _ReviewTile extends StatelessWidget {
  const _ReviewTile(
      {required this.number, required this.question, required this.chosen});

  final int number;
  final Question question;
  final int? chosen;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final (IconData icon, Color color) = chosen == null
        ? (Icons.remove_circle_outline, theme.colorScheme.outline)
        : chosen == question.answer
            ? (Icons.check_circle, correctColor)
            : (Icons.cancel, wrongColor);

    return Card(
      margin: const EdgeInsets.symmetric(vertical: 4),
      child: ExpansionTile(
        leading: Icon(icon, color: color),
        title: Text('$number. ${context.l(question.text)}',
            maxLines: 2, overflow: TextOverflow.ellipsis),
        childrenPadding: const EdgeInsets.fromLTRB(16, 0, 16, 14),
        expandedCrossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Expanded(
                  child:
                      QuestionBody(question, style: theme.textTheme.bodyLarge)),
              SaveQuestionButton(question.id),
            ],
          ),
          const SizedBox(height: 8),
          // Options that are figures are shown, not just named.
          if (question.optionFigures != null)
            for (var i = 0; i < question.options.length; i++)
              OptionTile(
                index: i,
                text: context.l(question.options[i]),
                state: i == question.answer
                    ? OptionState.correct
                    : i == chosen
                        ? OptionState.wrong
                        : OptionState.idle,
                child: optionFigure(context, question, i),
              ),
          Text(
            '${context.t('your_answer')}: '
            '${chosen == null ? context.t('not_attempted') : context.l(question.options[chosen!])}',
            style: TextStyle(
                color: chosen == null
                    ? null
                    : (chosen == question.answer ? correctColor : wrongColor)),
          ),
          Text(
            '${context.t('correct_answer')}: ${context.l(question.options[question.answer])}',
            style: const TextStyle(
                color: correctColor, fontWeight: FontWeight.w600),
          ),
          const SizedBox(height: 8),
          ExplanationDetails(
              question: question, chosen: chosen, allWrong: true, label: true),
        ],
      ),
    );
  }
}
