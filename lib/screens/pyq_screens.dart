import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/pyq.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/ui_helpers.dart';

/// Entry card on an exam's Tests tab; hidden when the exam has no past papers.
class PyqEntryCard extends StatelessWidget {
  const PyqEntryCard({super.key, required this.exam});

  final Exam exam;

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<PyqInfo>>(
      future: PyqStore.instance.forExam(exam.id),
      builder: (context, snap) {
        final papers = snap.data ?? const <PyqInfo>[];
        if (papers.isEmpty) return const SizedBox.shrink();
        return Card(
          margin: const EdgeInsets.symmetric(vertical: 8),
          clipBehavior: Clip.antiAlias,
          elevation: 3,
          child: InkWell(
            onTap: () => Navigator.of(context)
                .push(appRoute(PyqListScreen(exam: exam, papers: papers))),
            child: HighlightBanner(
              title: context.t('pyq_title'),
              subtitle: '${context.t('pyq_subtitle')} · ${papers.length}',
              icon: Icons.history_edu,
              trailing: const Icon(Icons.chevron_right, color: Colors.white),
            ),
          ),
        );
      },
    );
  }
}

class PyqListScreen extends StatelessWidget {
  const PyqListScreen({super.key, required this.exam, required this.papers});

  final Exam exam;
  final List<PyqInfo> papers;

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final lang = context.lang;
    final theme = Theme.of(context);
    final years = <String, List<PyqInfo>>{};
    for (final p in papers) {
      years.putIfAbsent(p.year, () => []).add(p);
    }
    final order = years.keys.toList()..sort((a, b) => b.compareTo(a));
    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: Text(context.t('pyq_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Text(context.l(exam.shortName), style: theme.textTheme.titleLarge),
          const SizedBox(height: 8),
          Card(
            color: theme.colorScheme.tertiaryContainer,
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Text(context.t('pyq_note'),
                  style:
                      TextStyle(color: theme.colorScheme.onTertiaryContainer)),
            ),
          ),
          for (final y in order) ...[
            SectionHeader(y.isEmpty ? '—' : y),
            for (final p in years[y]!)
              Card(
                margin: const EdgeInsets.symmetric(vertical: 4),
                child: ListTile(
                  title: Text(context.l(p.title)),
                  subtitle: Text([
                    Strings.format('pyq_count', lang, {'n': p.count}),
                    if (p.minutes != null)
                      Strings.format('pyq_minutes', lang, {'n': p.minutes!}),
                    Strings.format('pyq_answered', lang,
                        {'a': state.pyqAnswers(p.id).length, 'n': p.count}),
                  ].join(' · ')),
                  trailing: const Icon(Icons.chevron_right),
                  onTap: () => Navigator.of(context)
                      .push(appRoute(PyqPaperScreen(info: p))),
                ),
              ),
          ],
        ],
      ),
    );
  }
}

class PyqPaperScreen extends StatefulWidget {
  const PyqPaperScreen({super.key, required this.info});

  final PyqInfo info;

  @override
  State<PyqPaperScreen> createState() => _PyqPaperScreenState();
}

class _PyqPaperScreenState extends State<PyqPaperScreen> {
  late final Future<PyqPaper?> _paper = PyqStore.instance.load(widget.info);
  int _index = 0;

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<PyqPaper?>(
      future: _paper,
      builder: (context, snap) {
        final paper = snap.data;
        return Scaffold(
          appBar: AppBar(
            flexibleSpace: const AppBarGradient(),
            title: Text(context.l(widget.info.title),
                overflow: TextOverflow.ellipsis),
            actions: [
              if (paper != null && paper.questions.isNotEmpty)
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
              : paper == null || paper.questions.isEmpty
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
                    title: Text(context.l(q.options[k])),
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
            child: Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    onPressed:
                        i == 0 ? null : () => setState(() => _index = i - 1),
                    child: FittedBox(child: Text(context.t('pyq_prev'))),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: i == total - 1
                      ? FilledButton(
                          onPressed: () => _finish(context, paper),
                          child:
                              FittedBox(child: Text(context.t('pyq_finish'))),
                        )
                      : FilledButton(
                          onPressed: () => setState(() => _index = i + 1),
                          child: FittedBox(child: Text(context.t('pyq_next'))),
                        ),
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
}
