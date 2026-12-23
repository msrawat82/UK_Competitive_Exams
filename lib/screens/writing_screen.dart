import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/models.dart';
import '../data/test_session.dart';
import '../data/writing.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/app_state.dart';
import '../state/lang_scope.dart';
import '../widgets/ui_helpers.dart';
import '../widgets/fit_text.dart';

/// Timed practice for a descriptive paper: one written task at a time with
/// a word counter. Finishing opens the model answers for self-marking.
class WritingTestScreen extends StatefulWidget {
  const WritingTestScreen(
      {super.key,
      required this.exam,
      required this.paper,
      required this.set,
      required this.setIndex,
      this.resume});

  final Exam exam;
  final ExamPaper paper;
  final WritingSet set;
  final int setIndex;

  /// Saved progress to continue from (same set), or null to start fresh.
  final TestSession? resume;

  /// The fingerprint that tells whether a saved session still fits this set.
  static String signature(WritingSet set) =>
      signatureOf(set.tasks.map((t) => t.id));

  @override
  State<WritingTestScreen> createState() => _WritingTestScreenState();
}

class _WritingTestScreenState extends State<WritingTestScreen>
    with WidgetsBindingObserver {
  late final List<TextEditingController> _controllers =
      List.generate(widget.set.tasks.length, (_) => TextEditingController());
  late final List<int> _choice = List.filled(widget.set.tasks.length, 0);
  late int _remaining = widget.paper.durationMinutes * 60;
  int _index = 0;
  Timer? _timer;

  /// Changes every second, so that only the clock is redrawn and not the
  /// whole writing page.
  final _clock = ValueNotifier<int>(0);
  bool _finished = false;
  int _ticks = 0;
  Timer? _typingTimer;
  late final AppState _app;

  @override
  void initState() {
    super.initState();
    _app = AppScope.read(context);
    WidgetsBinding.instance.addObserver(this);
    final saved = widget.resume;
    if (saved != null && saved.writing) {
      for (var i = 0; i < _controllers.length && i < saved.texts.length; i++) {
        _controllers[i].text = saved.texts[i];
      }
      for (var i = 0; i < _choice.length && i < saved.choices.length; i++) {
        _choice[i] = saved.choices[i]
            .clamp(0, max(0, widget.set.tasks[i].choices.length - 1));
      }
      _index = saved.index.clamp(0, widget.set.tasks.length - 1);
      _remaining =
          saved.remainingSeconds.clamp(1, widget.paper.durationMinutes * 60);
    }
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (!mounted || _finished) return;
      _remaining--;
      _clock.value++;
      if (_remaining <= 0) {
        _finish();
      } else if (++_ticks % 10 == 0) {
        _persist(); // typing is saved every few seconds
      }
    });
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state != AppLifecycleState.resumed) _persist();
  }

  /// Saves the typed answers, chosen topics, position and time left.
  void _persist() {
    if (_finished) return;
    _app.saveSession(TestSession(
      examId: widget.exam.id,
      paperId: widget.paper.id,
      setIndex: widget.setIndex,
      signature: WritingTestScreen.signature(widget.set),
      total: widget.set.tasks.length,
      remainingSeconds: max(1, _remaining),
      savedAt: DateTime.now(),
      index: _index,
      texts: [for (final c in _controllers) c.text],
      choices: List.of(_choice),
      writing: true,
    ));
  }

  /// Saves a moment after the learner stops typing (not on every key).
  void _saveSoon() {
    _typingTimer?.cancel();
    _typingTimer = Timer(const Duration(seconds: 2), _persist);
  }

  void _forgetSession() => _app.clearSession(widget.exam.id, widget.paper.id);

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _typingTimer?.cancel();
    _timer?.cancel();
    _clock.dispose();
    for (final c in _controllers) {
      c.dispose();
    }
    super.dispose();
  }

  void _finish() {
    if (_finished) return;
    _finished = true;
    _typingTimer?.cancel();
    _timer?.cancel();
    _forgetSession();
    // Close a dialog that may be open (such as "Leave?") so the review
    // replaces this screen, not the dialog.
    final navigator = Navigator.of(context);
    final myRoute = ModalRoute.of(context);
    if (myRoute != null) navigator.popUntil((route) => route == myRoute);
    navigator.pushReplacement(appRoute(WritingReviewScreen(
      exam: widget.exam,
      paper: widget.paper,
      set: widget.set,
      setIndex: widget.setIndex,
      answers: [for (final c in _controllers) c.text],
      choices: List.of(_choice),
      timeTakenSeconds:
          widget.paper.durationMinutes * 60 - max<int>(0, _remaining),
    )));
  }

  Future<void> _confirmLeave({bool toHome = false}) async {
    final lang = context.langRead;
    final hasProgress = _controllers.any((c) => c.text.trim().isNotEmpty);
    final choice = await showDialog<String>(
      context: context,
      builder: (context) => AlertDialog(
        content:
            Text(Strings.get(hasProgress ? 'exit_save' : 'exit_nothing', lang)),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop('stay'),
              child: Text(Strings.get('stay', lang))),
          if (hasProgress)
            TextButton(
                onPressed: () => Navigator.of(context).pop('discard'),
                child: Text(Strings.get('resume_discard', lang))),
          FilledButton(
              onPressed: () =>
                  Navigator.of(context).pop(hasProgress ? 'save' : 'discard'),
              child: Text(
                  Strings.get(hasProgress ? 'save_leave' : 'leave', lang))),
        ],
      ),
    );
    if (choice == null || choice == 'stay' || !mounted) return;
    if (choice == 'save') {
      _persist();
    } else {
      _forgetSession();
    }
    _finished = true;
    _typingTimer?.cancel();
    _timer?.cancel();
    toHome ? HomeButton.goHome(context) : Navigator.of(context).pop();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final tasks = widget.set.tasks;
    final task = tasks[_index];
    final controller = _controllers[_index];
    final words = countWords(controller.text);

    final header = barTitle(
        context,
        '${context.l(widget.exam.shortName)} · ${Strings.format('set_n', lang, {
              'n': widget.setIndex + 1
            })}');
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _confirmLeave();
      },
      child: Scaffold(
        appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: header.$1,
          bottom: header.$2,
          actions: [
            const PageLangToggle(),
            HomeButton(onPressed: () => _confirmLeave(toHome: true)),
            Center(
              child: MediaQuery.withClampedTextScaling(
                maxScaleFactor: 1.2,
                child: ValueListenableBuilder<int>(
                  valueListenable: _clock,
                  builder: (context, _, __) {
                    final lowTime = _remaining <= 300;
                    return Container(
                      margin: const EdgeInsets.only(right: 8),
                      padding: const EdgeInsets.symmetric(
                          horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        color: lowTime
                            ? wrongColor
                            : theme.colorScheme.secondaryContainer,
                        borderRadius: BorderRadius.circular(16),
                      ),
                      child: Text(
                        formatDuration(max(0, _remaining)),
                        style: TextStyle(
                          fontWeight: FontWeight.w600,
                          fontFeatures: const [FontFeature.tabularFigures()],
                          color: lowTime
                              ? Colors.white
                              : theme.colorScheme.onSecondaryContainer,
                        ),
                      ),
                    );
                  },
                ),
              ),
            ),
          ],
        ),
        body: Column(
          children: [
            LinearProgressIndicator(value: (_index + 1) / tasks.length),
            Expanded(
              child: ListView(
                padding: const EdgeInsets.all(16),
                children: [
                  Row(
                    children: [
                      Expanded(
                          child: Text(context.l(task.title),
                              style: theme.textTheme.titleMedium)),
                      Chip(
                        label: Text(Strings.format(
                            'n_marks', lang, {'n': formatNumber(task.marks)})),
                        visualDensity: VisualDensity.compact,
                      ),
                    ],
                  ),
                  Text(
                      Strings.format(
                          'task_n', lang, {'n': _index + 1, 't': tasks.length}),
                      style: theme.textTheme.bodySmall),
                  const SizedBox(height: 10),
                  Text(context.l(task.prompt),
                      style: theme.textTheme.bodyLarge?.copyWith(height: 1.45)),
                  if (task.choices.isNotEmpty) ...[
                    const SizedBox(height: 8),
                    for (var i = 0; i < task.choices.length; i++)
                      Card(
                        margin: const EdgeInsets.symmetric(vertical: 3),
                        color: _choice[_index] == i
                            ? theme.colorScheme.primaryContainer
                            : null,
                        child: ListTile(
                          dense: true,
                          leading: Icon(
                            _choice[_index] == i
                                ? Icons.radio_button_checked
                                : Icons.radio_button_unchecked,
                            color: theme.colorScheme.primary,
                          ),
                          title: Text(context.l(task.choices[i].topic)),
                          onTap: () => setState(() => _choice[_index] = i),
                        ),
                      ),
                  ],
                  const SizedBox(height: 12),
                  TextField(
                    controller: controller,
                    minLines: 8,
                    maxLines: null,
                    keyboardType: TextInputType.multiline,
                    onChanged: (_) {
                      setState(() {});
                      _saveSoon();
                    },
                    decoration: InputDecoration(
                      hintText: context.t('write_here'),
                      border: const OutlineInputBorder(),
                      alignLabelWithHint: true,
                    ),
                  ),
                  const SizedBox(height: 6),
                  Row(
                    children: [
                      Text(Strings.format('words_n', lang, {'n': words}),
                          style: theme.textTheme.labelLarge),
                      const SizedBox(width: 12),
                      Expanded(
                        child: task.words > 0
                            ? Text(
                                Strings.format(
                                    'word_limit', lang, {'n': task.words}),
                                textAlign: TextAlign.end,
                                style: theme.textTheme.bodySmall)
                            : const SizedBox.shrink(),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(8, 4, 8, 8),
                child: Row(
                  children: [
                    OutlinedButton(
                      onPressed: _index > 0
                          ? () {
                              setState(() => _index--);
                              _persist();
                            }
                          : null,
                      child: Text(context.t('prev')),
                    ),
                    const SizedBox(width: 8),
                    // The last button's label is long ("Finish & see model
                    // answers"): it may wrap instead of running off screen.
                    Expanded(
                      child: Align(
                        alignment: Alignment.centerRight,
                        child: _index < tasks.length - 1
                            ? FilledButton(
                                onPressed: () {
                                  setState(() => _index++);
                                  _persist();
                                },
                                child: Text(context.t('next')))
                            : FilledButton(
                                onPressed: _finish,
                                child: Text(context.t('finish_writing'),
                                    textAlign: TextAlign.center,
                                    maxLines: 2,
                                    overflow: TextOverflow.ellipsis)),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Shows each answer beside the model answer; the student ticks the
/// checklist and sets marks, then saves the total as an attempt.
class WritingReviewScreen extends StatefulWidget {
  const WritingReviewScreen({
    super.key,
    required this.exam,
    required this.paper,
    required this.set,
    required this.setIndex,
    required this.answers,
    required this.choices,
    required this.timeTakenSeconds,
  });

  final Exam exam;
  final ExamPaper paper;
  final WritingSet set;
  final int setIndex;
  final List<String> answers;
  final List<int> choices;
  final int timeTakenSeconds;

  @override
  State<WritingReviewScreen> createState() => _WritingReviewScreenState();
}

class _WritingReviewScreenState extends State<WritingReviewScreen> {
  late final List<Set<int>> _ticked =
      List.generate(widget.set.tasks.length, (_) => <int>{});
  late final List<double?> _marks = List.filled(widget.set.tasks.length, null);
  bool _saved = false;

  double _marksFor(int i) {
    final task = widget.set.tasks[i];
    if (_marks[i] != null) return _marks[i]!;
    if (widget.answers[i].trim().isEmpty || task.checklist.isEmpty) return 0;
    return (task.marks * _ticked[i].length / task.checklist.length)
        .roundToDouble();
  }

  double get _total => [
        for (var i = 0; i < widget.set.tasks.length; i++) _marksFor(i)
      ].fold(0.0, (a, b) => a + b);

  void _save() {
    final state = AppScope.read(context);
    final lang = context.langRead;
    state.addAttempt(Attempt(
      examId: widget.exam.id,
      paperId: widget.paper.id,
      score: _total,
      maxScore: widget.set.maxMarks,
      correct: 0,
      wrong: 0,
      unanswered: widget.answers.where((a) => a.trim().isEmpty).length,
      takenAt: DateTime.now(),
      timeTakenSeconds: widget.timeTakenSeconds,
      setIndex: widget.setIndex,
    ));
    setState(() => _saved = true);
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(
      content: Text(
          '${Strings.get('self_score', lang)}: ${formatNumber(_total)} / ${formatNumber(widget.set.maxMarks)}'),
    ));
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final tasks = widget.set.tasks;

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(
            '${context.t('result')} · ${Strings.format('set_n', lang, {
              'n': widget.setIndex + 1
            })}'),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Card(
            color: theme.colorScheme.primaryContainer,
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  Text(context.l(widget.paper.name),
                      style: theme.textTheme.titleSmall,
                      textAlign: TextAlign.center),
                  const SizedBox(height: 6),
                  Text(
                    '${formatNumber(_total)} / ${formatNumber(widget.set.maxMarks)}',
                    style: theme.textTheme.displaySmall
                        ?.copyWith(fontWeight: FontWeight.w700),
                  ),
                  Text(context.t('self_score')),
                  const SizedBox(height: 8),
                  Text(context.t('writing_note'),
                      style: theme.textTheme.bodySmall,
                      textAlign: TextAlign.center),
                ],
              ),
            ),
          ),
          for (var i = 0; i < tasks.length; i++) _taskCard(context, i),
          const SizedBox(height: 12),
          Wrap(
            alignment: WrapAlignment.center,
            spacing: 12,
            runSpacing: 8,
            children: [
              FilledButton.icon(
                icon: Icon(_saved ? Icons.check : Icons.save_outlined),
                label: Text(context.t('save_score')),
                onPressed: _saved ? null : _save,
              ),
              OutlinedButton(
                  onPressed: () => Navigator.of(context).pop(),
                  child: Text(context.t('done'))),
            ],
          ),
        ],
      ),
    );
  }

  Widget _taskCard(BuildContext context, int i) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final task = widget.set.tasks[i];
    final answer = widget.answers[i].trim();
    final model = task.choices.isEmpty
        ? task.model
        : task.choices[widget.choices[i]].model;
    final marks = _marksFor(i);

    return Card(
      margin: const EdgeInsets.only(top: 12),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(context.l(task.title),
                style: theme.textTheme.titleSmall
                    ?.copyWith(fontWeight: FontWeight.w700)),
            if (task.choices.isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(top: 4),
                child: Text(context.l(task.choices[widget.choices[i]].topic),
                    style: theme.textTheme.bodyMedium),
              ),
            const SizedBox(height: 8),
            ExpansionTile(
              tilePadding: EdgeInsets.zero,
              title: Text(
                  '${context.t('your_answer')} (${Strings.format('words_n', lang, {
                    'n': countWords(answer)
                  })})'),
              children: [
                Align(
                  alignment: Alignment.centerLeft,
                  child: Text(answer.isEmpty ? '–' : answer),
                ),
              ],
            ),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                color: correctColor.withValues(alpha: 0.08),
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: correctColor.withValues(alpha: 0.3)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(context.t('model_answer'),
                      style: theme.textTheme.labelLarge
                          ?.copyWith(color: correctColor)),
                  const SizedBox(height: 4),
                  Text(context.l(model), style: const TextStyle(height: 1.4)),
                ],
              ),
            ),
            if (task.checklist.isNotEmpty) ...[
              const SizedBox(height: 8),
              Text(context.t('checklist'), style: theme.textTheme.labelLarge),
              for (var c = 0; c < task.checklist.length; c++)
                CheckboxListTile(
                  dense: true,
                  contentPadding: EdgeInsets.zero,
                  controlAffinity: ListTileControlAffinity.leading,
                  value: _ticked[i].contains(c),
                  title: Text(context.l(task.checklist[c])),
                  onChanged: _saved
                      ? null
                      : (v) => setState(() {
                            v == true
                                ? _ticked[i].add(c)
                                : _ticked[i].remove(c);
                            _marks[i] = null;
                          }),
                ),
            ],
            Row(
              children: [
                Text('${formatNumber(marks)} / ${formatNumber(task.marks)}',
                    style: theme.textTheme.titleSmall),
                Expanded(
                  child: Slider(
                    value: marks.clamp(0, task.marks),
                    max: task.marks,
                    divisions: task.marks.round(),
                    label: formatNumber(marks),
                    onChanged: _saved
                        ? null
                        : (v) => setState(() => _marks[i] = v.roundToDouble()),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
