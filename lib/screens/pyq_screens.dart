import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/pyq.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/app_state.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/question_figure.dart';
import '../widgets/ui_helpers.dart';
import '../widgets/fit_text.dart';

/// How a past paper of [exam] is marked: marks for a right answer and the
/// fraction of that lost for a wrong one (taken from the exam's first paper).
({double marks, double negative}) pyqMarking(Exam? exam) {
  final paper =
      (exam == null || exam.papers.isEmpty) ? null : exam.papers.first;
  final marks = (paper == null || paper.sections.isEmpty)
      ? 1.0
      : paper.sections.first.marksPerQuestion;
  return (marks: marks, negative: paper?.negativeMarking ?? 0);
}

/// Marks without a needless ".0" (62 or 62.25).
String fmtMarks(double v) {
  final rounded = (v * 100).round() / 100;
  return rounded == rounded.roundToDouble()
      ? rounded.round().toString()
      : rounded.toString();
}

/// The Past Papers tab of an exam: its previous year papers by year, newest
/// first, or a short message when the app has none yet.
class PyqTab extends StatelessWidget {
  const PyqTab({super.key, required this.exam});

  final Exam exam;

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<PyqInfo>>(
      future: PyqStore.instance.forExam(exam.id),
      builder: (context, snap) {
        final papers = snap.data;
        if (papers == null) {
          return const Center(child: CircularProgressIndicator());
        }
        return ListView(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
          children: pyqListChildren(context, exam, papers),
        );
      },
    );
  }
}

/// The note, the marking rule, and the papers grouped by year (newest first).
List<Widget> pyqListChildren(
    BuildContext context, Exam exam, List<PyqInfo> papers) {
  final state = AppScope.stateOf(context);
  final lang = context.lang;
  final theme = Theme.of(context);
  final keyed = papers.any((p) => p.keyed);
  final marking = pyqMarking(exam);
  final years = <String, List<PyqInfo>>{};
  for (final p in papers) {
    years.putIfAbsent(p.year, () => []).add(p);
  }
  final order = years.keys.toList()..sort((a, b) => b.compareTo(a));
  return [
    if (papers.isEmpty)
      Padding(
        padding: const EdgeInsets.only(top: 24),
        child: Text(context.t('pyq_none')),
      ),
    if (papers.isNotEmpty)
      Card(
        color: theme.colorScheme.tertiaryContainer,
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(context.t('pyq_keyed_note'),
                  style:
                      TextStyle(color: theme.colorScheme.onTertiaryContainer)),
              if (keyed) ...[
                const SizedBox(height: 6),
                Text(
                  Strings.format('pyq_marking', lang, {
                    'c': fmtMarks(marking.marks),
                    'w': fmtMarks(marking.marks * marking.negative),
                  }),
                  style: TextStyle(
                      fontWeight: FontWeight.w600,
                      color: theme.colorScheme.onTertiaryContainer),
                ),
              ],
            ],
          ),
        ),
      ),
    for (final y in order) ...[
      SectionHeader(y.isEmpty ? '—' : y),
      for (final p in years[y]!) _PaperTile(exam: exam, info: p, state: state),
    ],
  ];
}

class _PaperTile extends StatelessWidget {
  const _PaperTile(
      {required this.exam, required this.info, required this.state});

  final Exam exam;
  final PyqInfo info;
  final AppState state;

  @override
  Widget build(BuildContext context) {
    final lang = context.lang;
    final theme = Theme.of(context);
    final best = state.pyqBest(info.id);
    final answered = state.pyqAnswers(info.id).length;
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 4),
      child: ListTile(
        leading: Icon(
            info.keyed ? Icons.fact_check_outlined : Icons.history_edu,
            color: theme.colorScheme.primary),
        title: Text(context.l(info.title)),
        subtitle: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text([
              Strings.format('pyq_count', lang, {'n': info.count}),
              if (info.minutes != null)
                Strings.format('pyq_minutes', lang, {'n': info.minutes!}),
              if (best == null)
                Strings.format(
                    'pyq_answered', lang, {'a': answered, 'n': info.count}),
            ].join(' · ')),
            if (best != null)
              Text(
                Strings.format('pyq_best', lang, {
                  'm': fmtMarks(best.marks),
                  't': fmtMarks(best.maxMarks),
                }),
                style: const TextStyle(
                    fontWeight: FontWeight.w700, color: correctColor),
              ),
          ],
        ),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => Navigator.of(context)
            .push(appRoute(PyqPaperScreen(info: info, exam: exam))),
      ),
    );
  }
}

class PyqPaperScreen extends StatefulWidget {
  const PyqPaperScreen({super.key, required this.info, this.exam});

  final PyqInfo info;

  /// The exam, for its marking rule; without it a right answer is 1 mark and a
  /// wrong one costs nothing.
  final Exam? exam;

  @override
  State<PyqPaperScreen> createState() => _PyqPaperScreenState();
}

class _PyqPaperScreenState extends State<PyqPaperScreen> {
  late final Future<PyqPaper?> _paper = PyqStore.instance.load(widget.info);
  int _index = 0;

  Exam? _exam(BuildContext context) =>
      widget.exam ?? AppScope.repoOf(context).examById(widget.info.exam);

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<PyqPaper?>(
      future: _paper,
      builder: (context, snap) {
        final paper = snap.data;
        final ready = paper != null && paper.questions.isNotEmpty;
        final header = barTitle(context, context.l(widget.info.title));
        return Scaffold(
          appBar: AppBar(
            flexibleSpace: const AppBarGradient(),
            title: header.$1,
            bottom: header.$2,
            actions: [
              if (ready && widget.info.keyed)
                IconButton(
                  tooltip: context.t('pyq_see_score'),
                  icon: const Icon(Icons.task_alt),
                  onPressed: () => _finish(context, paper),
                ),
              if (ready)
                IconButton(
                  tooltip: context.t('pyq_jump'),
                  icon: const Icon(Icons.grid_view),
                  onPressed: () => _jump(context, paper),
                ),
              const PageLangToggle(),
            ],
          ),
          body: snap.connectionState != ConnectionState.done
              ? const Center(child: CircularProgressIndicator())
              : !ready
                  ? Center(
                      child: Padding(
                      padding: const EdgeInsets.all(24),
                      child: Text(context.t('pyq_load_error')),
                    ))
                  : _body(context, paper),
        );
      },
    );
  }

  Widget _body(BuildContext context, PyqPaper paper) {
    final state = AppScope.stateOf(context);
    final lang = context.lang;
    final theme = Theme.of(context);
    final total = paper.questions.length;
    final i = _index.clamp(0, total - 1);
    final q = paper.questions[i];
    final answers = state.pyqAnswers(paper.info.id);
    final chosen = answers[q.number];
    return Column(
      children: [
        LinearProgressIndicator(value: answers.length / total),
        Expanded(
          child: ListView(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
            children: [
              Row(
                children: [
                  Expanded(
                    child: Text(
                        Strings.format(
                            'pyq_q_of', lang, {'i': i + 1, 'n': total}),
                        style: theme.textTheme.labelLarge),
                  ),
                  Text(Strings.format('pyq_original_no', lang, {'n': q.number}),
                      style: theme.textTheme.labelMedium
                          ?.copyWith(color: theme.colorScheme.outline)),
                ],
              ),
              const SizedBox(height: 10),
              Text(context.l(q.text), style: theme.textTheme.titleMedium),
              if (q.isTranslatedFor(context.lang)) _translatedNote(context),
              ..._underQuestion(context, q, theme.textTheme.titleMedium),
              const SizedBox(height: 12),
              for (var k = 0; k < 4; k++)
                Card(
                  margin: const EdgeInsets.symmetric(vertical: 4),
                  color:
                      chosen == k ? theme.colorScheme.primaryContainer : null,
                  child: ListTile(
                    leading: CircleAvatar(
                      radius: 14,
                      backgroundColor: chosen == k
                          ? theme.colorScheme.primary
                          : theme.colorScheme.surfaceContainerHighest,
                      child: Text('abcd'[k],
                          style: TextStyle(
                              color: chosen == k
                                  ? theme.colorScheme.onPrimary
                                  : theme.colorScheme.onSurface)),
                    ),
                    title: _optionContent(context, q, k),
                    onTap: () => state.setPyqAnswer(
                        paper.info.id, q.number, chosen == k ? null : k),
                  ),
                ),
              if (chosen != null)
                Align(
                  alignment: Alignment.centerLeft,
                  child: TextButton(
                    onPressed: () =>
                        state.setPyqAnswer(paper.info.id, q.number, null),
                    child: Text(context.t('pyq_clear_choice')),
                  ),
                ),
            ],
          ),
        ),
        SafeArea(
          top: false,
          child: Padding(
            padding: const EdgeInsets.fromLTRB(12, 4, 12, 8),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                if (paper.info.keyed && i != total - 1)
                  SizedBox(
                    width: double.infinity,
                    child: TextButton.icon(
                      icon: const Icon(Icons.task_alt),
                      onPressed: () => _finish(context, paper),
                      label: Text(context.t('pyq_see_score')),
                    ),
                  ),
                Row(
                  children: [
                    Expanded(
                      child: OutlinedButton(
                        onPressed: i == 0
                            ? null
                            : () => setState(() => _index = i - 1),
                        child: FittedBox(child: Text(context.t('pyq_prev'))),
                      ),
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: i == total - 1
                          ? FilledButton(
                              onPressed: () => _finish(context, paper),
                              child: FittedBox(
                                  child: Text(context.t(paper.info.keyed
                                      ? 'pyq_see_score'
                                      : 'pyq_finish'))),
                            )
                          : FilledButton(
                              onPressed: () => setState(() => _index = i + 1),
                              child:
                                  FittedBox(child: Text(context.t('pyq_next'))),
                            ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }

  Future<void> _jump(BuildContext context, PyqPaper paper) async {
    final answers = AppScope.read(context).pyqAnswers(paper.info.id);
    final picked = await showModalBottomSheet<int>(
      context: context,
      showDragHandle: true,
      builder: (context) => SafeArea(
        child: GridView.extent(
          maxCrossAxisExtent: 56,
          padding: const EdgeInsets.all(12),
          mainAxisSpacing: 8,
          crossAxisSpacing: 8,
          shrinkWrap: true,
          children: [
            for (var k = 0; k < paper.questions.length; k++)
              InkWell(
                borderRadius: BorderRadius.circular(8),
                onTap: () => Navigator.of(context).pop(k),
                child: Container(
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(8),
                    color: answers.containsKey(paper.questions[k].number)
                        ? correctColor.withValues(alpha: 0.25)
                        : null,
                    border: Border.all(
                        color: k == _index
                            ? Theme.of(context).colorScheme.primary
                            : Theme.of(context).colorScheme.outlineVariant),
                  ),
                  child: Text('${k + 1}'),
                ),
              ),
          ],
        ),
      ),
    );
    if (picked != null && mounted) setState(() => _index = picked);
  }

  Future<void> _finish(BuildContext context, PyqPaper paper) async {
    if (paper.info.keyed) return _finishScored(context, paper);
    final state = AppScope.read(context);
    final lang = context.langRead;
    final answered = state.pyqAnswers(paper.info.id).length;
    final clear = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(Strings.get('pyq_done_title', lang)),
        content: Text(Strings.format('pyq_done_body', lang,
            {'a': answered, 'n': paper.questions.length})),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(context).pop(true),
            child: Text(Strings.get('pyq_restart', lang)),
          ),
          FilledButton(
            onPressed: () => Navigator.of(context).pop(false),
            child: Text(MaterialLocalizations.of(context).okButtonLabel),
          ),
        ],
      ),
    );
    if (!context.mounted) return;
    if (clear == true) {
      state.clearPyq(paper.info.id);
      setState(() => _index = 0);
    } else {
      Navigator.of(context).pop();
    }
  }

  /// Asks to confirm, scores the answers against the key, saves the score and
  /// opens the result.
  Future<void> _finishScored(BuildContext context, PyqPaper paper) async {
    final state = AppScope.read(context);
    final lang = context.langRead;
    final exam = _exam(context);
    final answers = state.pyqAnswers(paper.info.id);
    final go = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(Strings.get('pyq_confirm_title', lang)),
        content: Text(Strings.format('pyq_confirm_body', lang,
            {'a': answers.length, 'n': paper.questions.length})),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(context).pop(false),
            child: Text(Strings.get('pyq_keep_going', lang)),
          ),
          FilledButton(
            onPressed: () => Navigator.of(context).pop(true),
            child: Text(Strings.get('pyq_see_score', lang)),
          ),
        ],
      ),
    );
    if (go != true || !context.mounted) return;
    final marking = pyqMarking(exam);
    final score = paper.score(answers,
        marksPerQuestion: marking.marks, negativeFraction: marking.negative);
    state.recordPyqScore(paper.info.id, score);
    final next = await Navigator.of(context).push<_AfterResult>(appRoute(
        PyqResultScreen(
            paper: paper, answers: answers, score: score, exam: exam)));
    if (!context.mounted) return;
    switch (next) {
      case _AfterResult.again:
        state.clearPyq(paper.info.id);
        setState(() => _index = 0);
      case _AfterResult.close:
        Navigator.of(context).pop();
      case null:
        break;
    }
  }
}

enum _AfterResult { again, close }

/// The marks, the right/wrong/not-attempted counts and a review of every
/// question with its correct answer.
class PyqResultScreen extends StatefulWidget {
  const PyqResultScreen({
    super.key,
    required this.paper,
    required this.answers,
    required this.score,
    this.exam,
  });

  final PyqPaper paper;
  final Map<int, int> answers;
  final PyqScore score;
  final Exam? exam;

  @override
  State<PyqResultScreen> createState() => _PyqResultScreenState();
}

enum _Filter { all, wrong, skipped }

class _PyqResultScreenState extends State<PyqResultScreen> {
  _Filter _filter = _Filter.all;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final s = widget.score;
    final marking = pyqMarking(widget.exam);
    final shown = [
      for (final q in widget.paper.questions)
        if (_matches(q)) q
    ];
    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('pyq_result_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Text(context.l(widget.paper.info.title),
              style: theme.textTheme.titleMedium),
          Text(widget.paper.info.year, style: theme.textTheme.labelLarge),
          const SizedBox(height: 8),
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  Text(context.t('pyq_marks'),
                      style: theme.textTheme.labelLarge),
                  Text(
                    Strings.format('pyq_marks_of', lang, {
                      'm': fmtMarks(s.marks),
                      't': fmtMarks(s.maxMarks),
                    }),
                    textAlign: TextAlign.center,
                    style: theme.textTheme.headlineMedium
                        ?.copyWith(fontWeight: FontWeight.w800),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    Strings.format('pyq_accuracy', lang,
                        {'p': (s.accuracy * 100).round()}),
                    style: theme.textTheme.bodyMedium,
                  ),
                  const SizedBox(height: 12),
                  Wrap(
                    alignment: WrapAlignment.center,
                    spacing: 8,
                    runSpacing: 8,
                    children: [
                      _stat(context.t('pyq_correct'), s.correct, correctColor),
                      _stat(context.t('pyq_wrong'), s.wrong, wrongColor),
                      _stat(context.t('pyq_unattempted'), s.unattempted,
                          theme.colorScheme.outline),
                    ],
                  ),
                  const SizedBox(height: 10),
                  Text(
                    Strings.format('pyq_marking', lang, {
                      'c': fmtMarks(marking.marks),
                      'w': fmtMarks(marking.marks * marking.negative),
                    }),
                    textAlign: TextAlign.center,
                    style: theme.textTheme.bodySmall,
                  ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 8),
          Row(
            children: [
              Expanded(
                child: FilledButton.icon(
                  onPressed: () =>
                      Navigator.of(context).pop(_AfterResult.again),
                  icon: const Icon(Icons.replay),
                  label: FittedBox(child: Text(context.t('pyq_try_again'))),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: OutlinedButton(
                  onPressed: () =>
                      Navigator.of(context).pop(_AfterResult.close),
                  child: FittedBox(child: Text(context.t('pyq_all_papers'))),
                ),
              ),
            ],
          ),
          SectionHeader(context.t('pyq_review')),
          Wrap(
            spacing: 8,
            children: [
              for (final (f, key) in const [
                (_Filter.all, 'pyq_filter_all'),
                (_Filter.wrong, 'pyq_filter_wrong'),
                (_Filter.skipped, 'pyq_filter_skipped'),
              ])
                ChoiceChip(
                  label: Text(context.t(key)),
                  selected: _filter == f,
                  onSelected: (_) => setState(() => _filter = f),
                ),
            ],
          ),
          const SizedBox(height: 8),
          if (shown.isEmpty) Text(context.t('pyq_nothing_here')),
          for (final q in shown)
            _ReviewTile(q: q, chosen: widget.answers[q.number]),
        ],
      ),
    );
  }

  bool _matches(PyqQuestion q) {
    final chosen = widget.answers[q.number];
    return switch (_filter) {
      _Filter.all => true,
      _Filter.wrong => chosen != null && chosen != q.answer,
      _Filter.skipped => chosen == null,
    };
  }

  Widget _stat(String label, int n, Color color) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
        decoration: BoxDecoration(
          color: color.withValues(alpha: 0.12),
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: color.withValues(alpha: 0.5)),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('$n',
                style: TextStyle(
                    fontSize: 20, fontWeight: FontWeight.w800, color: color)),
            Text(label, style: TextStyle(color: color)),
          ],
        ),
      );
}

/// The question as printed, for questions that need their figure. A tap opens it
/// full screen, where it can be zoomed. The note under it says when the answer
/// is not from an answer key.
/// What the paper prints under the first line of a question: its figure or
/// table, the rest of the wording, and where the answer came from.
List<Widget> _underQuestion(
        BuildContext context, PyqQuestion q, TextStyle? style) =>
    [
      if (q.figure != null)
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 12),
          child: Center(child: FigureView(q.figure!)),
        ),
      if (q.table != null)
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 12),
          child: Center(child: QuestionTableView(q.table!)),
        ),
      if (q.textAfter != null)
        Padding(
          padding: const EdgeInsets.only(bottom: 4),
          child: Text(context.l(q.textAfter!), style: style),
        ),
      if (q.unofficial) _unofficialNote(context),
    ];

/// An option: its figure when it is one, otherwise its words.
Widget _optionContent(BuildContext context, PyqQuestion q, int k) {
  final figure = q.optionFigures?[k];
  return figure == null
      ? Text(context.l(q.options[k]))
      : Align(
          alignment: Alignment.centerLeft,
          child: Semantics(
            label: context.l(q.options[k]),
            child: FigureView(figure, maxScale: 1.2),
          ),
        );
}

Widget _unofficialNote(BuildContext context) {
  final theme = Theme.of(context);
  return Padding(
    padding: const EdgeInsets.only(top: 4),
    child: Text(context.t('pyq_unofficial'),
        style: theme.textTheme.bodySmall?.copyWith(
            fontStyle: FontStyle.italic,
            fontWeight: FontWeight.w700,
            color: theme.colorScheme.outline)),
  );
}

/// A question picture on its own screen, to zoom into. On an upright screen a
/// wide picture is turned sideways, so its text comes out about twice as large.
class _FullPicture extends StatefulWidget {
  const _FullPicture({required this.image});

  final Image image;

  @override
  State<_FullPicture> createState() => _FullPictureState();
}

class _FullPictureState extends State<_FullPicture> {
  bool _wide = false;
  ImageStream? _stream;
  late final _listener = ImageStreamListener((info, _) {
    final wide = info.image.width > info.image.height * 1.3;
    if (mounted && wide != _wide) setState(() => _wide = wide);
  }, onError: (_, __) {});

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _stream?.removeListener(_listener);
    _stream = widget.image.image.resolve(createLocalImageConfiguration(context))
      ..addListener(_listener);
  }

  @override
  void dispose() {
    _stream?.removeListener(_listener);
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final size = MediaQuery.sizeOf(context);
    final turn = _wide && size.height > size.width;
    return Stack(
      children: [
        Positioned.fill(
          child: InteractiveViewer(
            maxScale: 6,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(8, 48, 8, 8),
              child: Center(
                child:
                    RotatedBox(quarterTurns: turn ? 1 : 0, child: widget.image),
              ),
            ),
          ),
        ),
        const Positioned(
          top: 4,
          right: 4,
          child: CloseButton(color: Colors.black),
        ),
      ],
    );
  }
}

/// A small note under a question whose text in the shown language was translated.
Widget _translatedNote(BuildContext context) {
  final theme = Theme.of(context);
  final key =
      context.lang == AppLang.hi ? 'pyq_translated_hi' : 'pyq_translated_en';
  return Padding(
    padding: const EdgeInsets.only(top: 6),
    child: Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Icon(Icons.translate, size: 14, color: theme.colorScheme.outline),
        const SizedBox(width: 6),
        Expanded(
          child: Text(context.t(key),
              style: theme.textTheme.bodySmall?.copyWith(
                  fontStyle: FontStyle.italic,
                  color: theme.colorScheme.outline)),
        ),
      ],
    ),
  );
}

class _ReviewTile extends StatelessWidget {
  const _ReviewTile({required this.q, required this.chosen});

  final PyqQuestion q;
  final int? chosen;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 6),
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Expanded(
                  child: Text(
                      Strings.format('pyq_original_no', lang, {'n': q.number}),
                      style: theme.textTheme.labelMedium
                          ?.copyWith(color: theme.colorScheme.outline)),
                ),
                if (chosen == null)
                  Text(context.t('pyq_unattempted'),
                      style: theme.textTheme.labelMedium
                          ?.copyWith(color: theme.colorScheme.outline)),
              ],
            ),
            const SizedBox(height: 6),
            Text(context.l(q.text), style: theme.textTheme.titleSmall),
            if (q.isTranslatedFor(context.lang)) _translatedNote(context),
            ..._underQuestion(context, q, theme.textTheme.titleSmall),
            const SizedBox(height: 8),
            for (var k = 0; k < 4; k++) _option(context, k),
          ],
        ),
      ),
    );
  }

  Widget _option(BuildContext context, int k) {
    final theme = Theme.of(context);
    final isKey = q.answer == k;
    final isWrongPick = chosen == k && !isKey;
    final color = isKey
        ? correctColor
        : isWrongPick
            ? wrongColor
            : null;
    return Container(
      margin: const EdgeInsets.symmetric(vertical: 3),
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
      decoration: BoxDecoration(
        color: color?.withValues(alpha: 0.12),
        borderRadius: BorderRadius.circular(8),
        border: Border.all(
            color: color ?? theme.colorScheme.outlineVariant,
            width: color == null ? 1 : 1.5),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('${'abcd'[k]}. ',
              style: TextStyle(fontWeight: FontWeight.w700, color: color)),
          Expanded(child: _optionContent(context, q, k)),
          if (isKey)
            const Icon(Icons.check_circle, size: 18, color: correctColor)
          else if (isWrongPick)
            const Icon(Icons.cancel, size: 18, color: wrongColor),
        ],
      ),
    );
  }
}
