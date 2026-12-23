import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/mock_test.dart';
import '../data/test_session.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../state/app_state.dart';
import '../widgets/engagement_widgets.dart';
import '../widgets/option_tile.dart';
import '../widgets/question_figure.dart';
import '../widgets/ui_helpers.dart';
import 'result_screen.dart';
import '../widgets/fit_text.dart';

/// Timed, exam-style test with a question palette, mark-for-review and
/// negative marking applied on submit.
/// What the learner chose in the "leave the test" box.
enum _Leave { stay, save, discard }

class MockTestScreen extends StatefulWidget {
  const MockTestScreen({super.key, required this.test, this.resume});

  final MockTest test;

  /// Saved progress to continue from (same set), or null to start fresh.
  final TestSession? resume;

  @override
  State<MockTestScreen> createState() => _MockTestScreenState();
}

class _MockTestScreenState extends State<MockTestScreen>
    with WidgetsBindingObserver {
  final _scaffoldKey = GlobalKey<ScaffoldState>();
  final Map<String, int> _answers = {};
  final Set<String> _marked = {};
  int _index = 0;
  late int _remaining = widget.test.durationSeconds;
  Timer? _timer;

  /// Changes every second, so that only the clock is redrawn and not the
  /// whole question page.
  final _clock = ValueNotifier<int>(0);
  bool _submitted = false;

  /// Set once the learner has left or submitted: nothing more is saved.
  bool _closed = false;
  int _ticks = 0;
  late final AppState _app;

  @override
  void initState() {
    super.initState();
    _app = AppScope.read(context);
    WidgetsBinding.instance.addObserver(this);
    final saved = widget.resume;
    if (saved != null) {
      final ids = {for (final q in widget.test.allQuestions) q.id};
      _answers.addAll({
        for (final e in saved.answers.entries)
          if (ids.contains(e.key)) e.key: e.value
      });
      _marked.addAll(saved.marked.where(ids.contains));
      _index = saved.index.clamp(0, max(0, widget.test.questionCount - 1));
      _remaining = saved.remainingSeconds.clamp(1, widget.test.durationSeconds);
    }
    if (widget.test.questionCount > 0) {
      _timer = Timer.periodic(const Duration(seconds: 1), (_) => _tick());
    }
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _timer?.cancel();
    _clock.dispose();
    super.dispose();
  }

  /// The phone switches app, locks, or the system may close the app: save now.
  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state != AppLifecycleState.resumed) _persist();
  }

  /// Saves the answers, marks, position and time left so the test can be
  /// resumed, even if the app is closed from the recent-apps list.
  void _persist() {
    if (_closed || _submitted || widget.test.questionCount == 0) return;
    final test = widget.test;
    _app.saveSession(TestSession(
      examId: test.exam.id,
      paperId: test.paper.id,
      setIndex: test.setIndex,
      signature: signatureOf(test.allQuestions.map((q) => q.id)),
      total: test.questionCount,
      remainingSeconds: max(1, _remaining),
      savedAt: DateTime.now(),
      index: _index,
      answers: Map.of(_answers),
      marked: _marked.toList(),
    ));
  }

  void _forgetSession() =>
      _app.clearSession(widget.test.exam.id, widget.test.paper.id);

  void _tick() {
    if (!mounted || _submitted) return;
    _remaining--;
    _clock.value++;
    if (_remaining <= 0) {
      _submit(timeUp: true);
    } else if (++_ticks % 15 == 0) {
      _persist(); // keeps the saved time left close to the real one
    }
  }

  void _submit({bool timeUp = false}) {
    if (_submitted) return;
    _submitted = true;
    _timer?.cancel();
    _forgetSession();

    final state = AppScope.read(context);
    final lang = context.langRead;
    final messenger = ScaffoldMessenger.of(context);
    final navigator = Navigator.of(context);
    final myRoute = ModalRoute.of(context);
    final taken = widget.test.durationSeconds - max<int>(0, _remaining);
    final result = TestResult.evaluate(widget.test, Map.of(_answers),
        timeTakenSeconds: taken);
    state.addAttempt(Attempt.fromResult(result, state.category));
    for (final q in widget.test.allQuestions) {
      if (_answers.containsKey(q.id)) {
        state.recordStat(q, _answers[q.id] == q.answer);
      }
    }
    state.recordAnswers({
      for (final q in widget.test.allQuestions)
        if (_answers.containsKey(q.id)) q.id: _answers[q.id] == q.answer,
    });

    // If time ran out while a dialog (such as "Submit the test?") is open,
    // close it first so the result replaces this test, not the dialog.
    if (myRoute != null) navigator.popUntil((route) => route == myRoute);
    navigator.pushReplacement(appRoute(ResultScreen(result: result)));
    if (timeUp) {
      messenger
          .showSnackBar(SnackBar(content: Text(Strings.get('time_up', lang))));
    }
  }

  Future<void> _confirmSubmit() async {
    final lang = context.langRead;
    final total = widget.test.questionCount;
    final ok = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(Strings.get('submit_confirm', lang)),
        content: Text(Strings.format('submit_confirm_body', lang, {
          'a': _answers.length,
          'u': total - _answers.length,
          'm': _marked.length,
        })),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(false),
              child: Text(Strings.get('cancel', lang))),
          FilledButton(
              onPressed: () => Navigator.of(context).pop(true),
              child: Text(Strings.get('submit', lang))),
        ],
      ),
    );
    if (ok == true && mounted) _submit();
  }

  Future<void> _confirmLeave({bool toHome = false}) async {
    final lang = context.langRead;
    final hasProgress = _answers.isNotEmpty || _marked.isNotEmpty;
    final choice = await showDialog<_Leave>(
      context: context,
      builder: (context) => AlertDialog(
        content:
            Text(Strings.get(hasProgress ? 'exit_save' : 'exit_nothing', lang)),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(_Leave.stay),
              child: Text(Strings.get('stay', lang))),
          if (hasProgress)
            TextButton(
                onPressed: () => Navigator.of(context).pop(_Leave.discard),
                child: Text(Strings.get('resume_discard', lang))),
          FilledButton(
              onPressed: () => Navigator.of(context)
                  .pop(hasProgress ? _Leave.save : _Leave.discard),
              child: Text(
                  Strings.get(hasProgress ? 'save_leave' : 'leave', lang))),
        ],
      ),
    );
    if (choice == null || choice == _Leave.stay || !mounted) return;
    if (choice == _Leave.save) {
      _persist();
    } else {
      _forgetSession();
    }
    _closed = true;
    _timer?.cancel();
    if (toHome) {
      HomeButton.goHome(context);
    } else {
      Navigator.of(context).pop();
    }
  }

  void _goTo(int index) {
    setState(() => _index = index);
    _persist();
  }

  @override
  Widget build(BuildContext context) {
    final test = widget.test;
    final theme = Theme.of(context);
    final lang = context.lang;

    if (test.questionCount == 0) {
      return Scaffold(
        appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
        ),
        body: Center(child: Text(context.t('no_questions'))),
      );
    }

    final q = test.allQuestions[_index];
    final section = test.sectionAt(_index);
    final isLast = _index == test.questionCount - 1;

    final header = barTitle(
        context,
        '${context.l(test.exam.shortName)} · ${Strings.format('set_n', lang, {
              'n': test.setIndex + 1
            })}');
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _confirmLeave();
      },
      child: Scaffold(
        key: _scaffoldKey,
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
                    final lowTime = _remaining <= 60;
                    return Container(
                      padding: const EdgeInsets.symmetric(
                          horizontal: 10, vertical: 4),
                      decoration: BoxDecoration(
                        color: lowTime
                            ? wrongColor
                            : theme.colorScheme.secondaryContainer,
                        borderRadius: BorderRadius.circular(16),
                      ),
                      child: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Icon(Icons.timer_outlined,
                              size: 18,
                              color: lowTime
                                  ? Colors.white
                                  : theme.colorScheme.onSecondaryContainer),
                          const SizedBox(width: 4),
                          Text(
                            formatDuration(_remaining),
                            style: TextStyle(
                              fontFeatures: const [
                                FontFeature.tabularFigures()
                              ],
                              fontWeight: FontWeight.w600,
                              color: lowTime
                                  ? Colors.white
                                  : theme.colorScheme.onSecondaryContainer,
                            ),
                          ),
                        ],
                      ),
                    );
                  },
                ),
              ),
            ),
            IconButton(
              tooltip: context.t('palette'),
              icon: const Icon(Icons.grid_view),
              onPressed: () => _scaffoldKey.currentState?.openEndDrawer(),
            ),
          ],
        ),
        endDrawer: Drawer(child: SafeArea(child: _Palette(state: this))),
        body: Column(
          children: [
            LinearProgressIndicator(
                value: _answers.length / test.questionCount),
            Expanded(
              child: ListView(
                padding: const EdgeInsets.all(16),
                children: [
                  Row(
                    children: [
                      Flexible(
                        child: Chip(
                          label: Text(context.l(section.title),
                              softWrap: true, maxLines: 3),
                          visualDensity: VisualDensity.compact,
                        ),
                      ),
                      const SizedBox(width: 8),
                      Text(
                        Strings.format('q_of', lang,
                            {'i': _index + 1, 'n': test.questionCount}),
                        style: theme.textTheme.labelLarge,
                      ),
                    ],
                  ),
                  const SizedBox(height: 10),
                  QuestionBody(q, style: theme.textTheme.titleMedium),
                  const SizedBox(height: 12),
                  for (var i = 0; i < q.options.length; i++)
                    OptionTile(
                      index: i,
                      text: context.l(q.options[i]),
                      state: _answers[q.id] == i
                          ? OptionState.selected
                          : OptionState.idle,
                      onTap: () {
                        setState(() => _answers[q.id] = i);
                        _persist();
                      },
                      child: optionFigure(context, q, i),
                    ),
                ],
              ),
            ),
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(8, 4, 8, 8),
                child: MediaQuery.withClampedTextScaling(
                  maxScaleFactor: 1.3,
                  child: Row(
                    children: [
                      OutlinedButton(
                        onPressed: _index > 0 ? () => _goTo(_index - 1) : null,
                        child: Text(context.t('prev')),
                      ),
                      // The three small actions shrink on narrow phones instead
                      // of pushing the Previous / Next buttons off the screen.
                      Expanded(
                        child: FittedBox(
                          fit: BoxFit.scaleDown,
                          child: Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              IconButton(
                                tooltip: context.t('mark_review'),
                                icon: Icon(
                                  _marked.contains(q.id)
                                      ? Icons.bookmark
                                      : Icons.bookmark_border,
                                  color: _marked.contains(q.id)
                                      ? markedColor
                                      : null,
                                ),
                                onPressed: () {
                                  setState(() {
                                    if (!_marked.remove(q.id)) {
                                      _marked.add(q.id);
                                    }
                                  });
                                  _persist();
                                },
                              ),
                              SaveQuestionButton(q.id),
                              IconButton(
                                tooltip: context.t('clear'),
                                icon: const Icon(Icons.backspace_outlined),
                                onPressed: _answers.containsKey(q.id)
                                    ? () {
                                        setState(() => _answers.remove(q.id));
                                        _persist();
                                      }
                                    : null,
                              ),
                            ],
                          ),
                        ),
                      ),
                      FilledButton(
                        onPressed:
                            isLast ? _confirmSubmit : () => _goTo(_index + 1),
                        child: Text(context.t(isLast ? 'submit' : 'next')),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _Palette extends StatelessWidget {
  const _Palette({required this.state});

  final _MockTestScreenState state;

  @override
  Widget build(BuildContext context) {
    final test = state.widget.test;
    final theme = Theme.of(context);
    var offset = 0;

    final sectionWidgets = <Widget>[];
    for (final section in test.sections) {
      final start = offset;
      offset += section.questions.length;
      sectionWidgets.add(Padding(
        padding: const EdgeInsets.only(top: 14, bottom: 6),
        child:
            Text(context.l(section.title), style: theme.textTheme.titleSmall),
      ));
      sectionWidgets.add(Wrap(
        spacing: 8,
        runSpacing: 8,
        children: [
          for (var i = 0; i < section.questions.length; i++)
            _PaletteButton(
              number: start + i + 1,
              answered: state._answers.containsKey(section.questions[i].id),
              marked: state._marked.contains(section.questions[i].id),
              current: state._index == start + i,
              onTap: () {
                state._goTo(start + i);
                Navigator.of(context).pop();
              },
            ),
        ],
      ));
    }

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 4),
          child: Text(context.t('palette'), style: theme.textTheme.titleLarge),
        ),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          child: Wrap(
            spacing: 12,
            runSpacing: 4,
            children: [
              _legend(correctColor, context.t('answered')),
              _legend(theme.colorScheme.surfaceContainerHighest,
                  context.t('not_answered')),
              _legend(markedColor, context.t('marked')),
            ],
          ),
        ),
        Expanded(
          child: SingleChildScrollView(
            padding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
            child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: sectionWidgets),
          ),
        ),
        Padding(
          padding: const EdgeInsets.all(16),
          child: SizedBox(
            width: double.infinity,
            child: FilledButton(
              onPressed: () {
                Navigator.of(context).pop();
                state._confirmSubmit();
              },
              child: Text(context.t('submit')),
            ),
          ),
        ),
      ],
    );
  }

  Widget _legend(Color color, String label) => Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
              width: 14,
              height: 14,
              decoration: BoxDecoration(color: color, shape: BoxShape.circle)),
          const SizedBox(width: 4),
          Text(label),
        ],
      );
}

class _PaletteButton extends StatelessWidget {
  const _PaletteButton({
    required this.number,
    required this.answered,
    required this.marked,
    required this.current,
    required this.onTap,
  });

  final int number;
  final bool answered;
  final bool marked;
  final bool current;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final background = marked
        ? markedColor
        : answered
            ? correctColor
            : scheme.surfaceContainerHighest;
    final foreground = (marked || answered) ? Colors.white : scheme.onSurface;
    return InkWell(
      onTap: onTap,
      customBorder: const CircleBorder(),
      child: Container(
        width: 40,
        height: 40,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          color: background,
          shape: BoxShape.circle,
          border: current ? Border.all(color: scheme.primary, width: 3) : null,
        ),
        child: Text('$number',
            style: TextStyle(color: foreground, fontWeight: FontWeight.w600)),
      ),
    );
  }
}
