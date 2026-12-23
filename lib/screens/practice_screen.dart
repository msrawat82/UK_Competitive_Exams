import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../widgets/engagement_widgets.dart';
import '../widgets/explanation_widgets.dart';
import '../widgets/option_tile.dart';
import '../widgets/question_figure.dart';
import '../widgets/ui_helpers.dart';
import '../widgets/fit_text.dart';

enum PracticeMode { subject, daily, mistakes, saved, weak, topic }

/// Untimed practice: one question at a time with instant feedback. Also runs
/// the Daily Challenge and the "revise my mistakes" round.
class PracticeScreen extends StatefulWidget {
  const PracticeScreen({super.key, required Subject this.subject})
      : questions = null,
        title = null,
        mode = PracticeMode.subject;

  const PracticeScreen.custom(
      {super.key,
      required List<Question> this.questions,
      required this.mode,
      this.title})
      : subject = null;

  final Subject? subject;

  /// Title for [PracticeMode.topic].
  final LText? title;
  final List<Question>? questions;
  final PracticeMode mode;

  @override
  State<PracticeScreen> createState() => _PracticeScreenState();
}

class _PracticeScreenState extends State<PracticeScreen> {
  List<Question>? _questions;
  int _index = 0;
  int? _selected;
  int _correct = 0;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _questions ??= widget.questions != null
        ? List.of(widget.questions!)
        : (AppScope.repoOf(context).questionsFor([widget.subject!.id])
          ..shuffle());
  }

  void _choose(int option) {
    if (_selected != null) return;
    final question = _questions![_index];
    final isCorrect = option == question.answer;
    setState(() {
      _selected = option;
      if (isCorrect) _correct++;
    });
    final state = AppScope.read(context);
    state.recordPractice(question.subject, correct: isCorrect);
    state.recordAnswers({question.id: isCorrect});
    state.recordStat(question, isCorrect);
  }

  Future<void> _next() async {
    if (_index < _questions!.length - 1) {
      setState(() {
        _index++;
        _selected = null;
      });
      return;
    }
    final lang = context.langRead;
    if (widget.mode == PracticeMode.daily) {
      AppScope.read(context).markDailyDone();
    }
    await showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(Strings.get('practice_done', lang)),
        content: Text(Strings.format('practice_done_body', lang, {
          'c': _correct,
          'n': _questions!.length,
        })),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(),
              child: Text(Strings.get('ok', lang))),
        ],
      ),
    );
    if (mounted) Navigator.of(context).pop();
  }

  String _title(BuildContext context) => switch (widget.mode) {
        PracticeMode.daily => context.t('daily_title'),
        PracticeMode.mistakes => context.t('mistakes_title'),
        PracticeMode.saved => context.t('saved_questions'),
        PracticeMode.weak => context.t('weak_mode_title'),
        PracticeMode.topic => context.l(widget.title ?? LText.empty),
        PracticeMode.subject =>
          '${context.t('practice')}: ${context.l(widget.subject?.name ?? widget.title ?? LText.empty)}',
      };

  OptionState _stateFor(int option, Question q) {
    if (_selected == null) return OptionState.idle;
    if (option == q.answer) return OptionState.correct;
    if (option == _selected) return OptionState.wrong;
    return OptionState.idle;
  }

  @override
  Widget build(BuildContext context) {
    final questions = _questions!;
    final theme = Theme.of(context);
    final lang = context.lang;

    if (questions.isEmpty) {
      return Scaffold(
        appBar: AppBar(
            flexibleSpace: const AppBarGradient(),
            title: FitText(_title(context)),
            actions: const [PageLangToggle(), HomeButton()]),
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Text(
              context.t(widget.mode == PracticeMode.mistakes
                  ? 'mistakes_empty'
                  : 'no_questions'),
              textAlign: TextAlign.center,
            ),
          ),
        ),
      );
    }

    final q = questions[_index];
    final answered = _selected != null;
    final isCorrect = _selected == q.answer;

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        actions: const [PageLangToggle(), HomeButton()],
        title: FitText(_title(context)),
      ),
      body: Column(
        children: [
          LinearProgressIndicator(value: (_index + 1) / questions.length),
          Expanded(
            child: ListView(
              padding: const EdgeInsets.all(16),
              children: [
                Row(
                  children: [
                    Expanded(
                      child: Text(
                        Strings.format('q_of', lang,
                            {'i': _index + 1, 'n': questions.length}),
                        style: theme.textTheme.labelLarge
                            ?.copyWith(color: theme.colorScheme.outline),
                      ),
                    ),
                    SaveQuestionButton(q.id),
                  ],
                ),
                const SizedBox(height: 8),
                QuestionBody(q, style: theme.textTheme.titleMedium),
                const SizedBox(height: 12),
                for (var i = 0; i < q.options.length; i++)
                  OptionTile(
                    index: i,
                    text: context.l(q.options[i]),
                    state: _stateFor(i, q),
                    onTap: answered ? null : () => _choose(i),
                    child: optionFigure(context, q, i),
                  ),
                if (answered) ...[
                  const SizedBox(height: 12),
                  Card(
                    child: Padding(
                      padding: const EdgeInsets.all(14),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              Icon(
                                isCorrect ? Icons.check_circle : Icons.info,
                                color: isCorrect ? correctColor : wrongColor,
                              ),
                              const SizedBox(width: 8),
                              Flexible(
                                child: Text(
                                  context
                                      .t(isCorrect ? 'well_done' : 'not_quite'),
                                  style: theme.textTheme.titleSmall
                                      ?.copyWith(fontWeight: FontWeight.w700),
                                ),
                              ),
                            ],
                          ),
                          const SizedBox(height: 8),
                          ExplanationDetails(question: q, chosen: _selected),
                        ],
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
          SafeArea(
            top: false,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
              child: SizedBox(
                width: double.infinity,
                child: FilledButton(
                  onPressed: answered ? _next : null,
                  child: Text(context
                      .t(_index < questions.length - 1 ? 'next' : 'finish')),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
