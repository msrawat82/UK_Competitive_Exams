import 'dart:math';

import 'package:flutter/material.dart';

import '../theme.dart';

import '../cloud/cloud_service.dart';
import '../data/mock_test.dart';
import '../data/models.dart';
import '../data/test_session.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/app_state.dart';
import '../state/lang_scope.dart';
import '../state/purchases.dart';
import '../widgets/scoring_widgets.dart';
import '../widgets/ui_helpers.dart';
import 'category_screen.dart';
import 'online_screens.dart';
import 'subject_screen.dart';
import 'open_test.dart';
import 'pyq_screens.dart';
import 'uttarakhand_corner.dart';
import '../widgets/fit_text.dart';

/// One exam module: four tabs, Overview, Study, Mock Tests and Past Papers
/// (the previous year papers of the exam, scored where an answer key exists).
class ExamScreen extends StatelessWidget {
  const ExamScreen({super.key, required this.exam});

  final Exam exam;

  static Widget _tab(String label) => Tab(
        height: 56,
        child: MediaQuery.withClampedTextScaling(
          maxScaleFactor: 1.3,
          child: FitText(label,
              maxSize: 14,
              maxLines: 3,
              maxHeight: 54,
              textAlign: TextAlign.center),
        ),
      );

  @override
  Widget build(BuildContext context) {
    return DefaultTabController(
      length: 4,
      child: Scaffold(
        appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: FitText(context.l(exam.shortName)),
          actions: const [PageLangToggle(), HomeButton()],
          bottom: TabBar(
            // The four tabs share the full width, Previous Years Questions at
            // the right end; a long label wraps instead of being cut off.
            labelPadding: const EdgeInsets.symmetric(horizontal: 4),
            tabs: [
              _tab(context.t('tab_overview')),
              _tab(context.t('tab_study')),
              _tab(context.t('tab_tests')),
              _tab(context.t('tab_pyq')),
            ],
          ),
        ),
        body: TabBarView(
          children: [
            _OverviewTab(exam: exam),
            _StudyTab(exam: exam),
            _TestsTab(exam: exam),
            PyqTab(exam: exam),
          ],
        ),
      ),
    );
  }
}

class _OverviewTab extends StatelessWidget {
  const _OverviewTab({required this.exam});

  final Exam exam;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
      children: [
        Text(context.l(exam.name), style: theme.textTheme.titleLarge),
        if (exam.verify) ...[
          const SizedBox(height: 12),
          Card(
            color: theme.colorScheme.tertiaryContainer,
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Row(
                children: [
                  Icon(Icons.info_outline,
                      color: theme.colorScheme.onTertiaryContainer),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      context.t('verify_banner'),
                      style: TextStyle(
                          color: theme.colorScheme.onTertiaryContainer),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
        const SizedBox(height: 8),
        _InfoRow(
            label: context.t('conducting_body'), value: context.l(exam.body)),
        _InfoRow(label: context.t('posts'), value: context.l(exam.posts)),
        _InfoRow(
            label: context.t('eligibility'),
            value: context.l(exam.eligibility)),
        if (!exam.career.isEmpty) ...[
          const SizedBox(height: 6),
          CareerPath(
              text: context.l(exam.career), color: theme.colorScheme.primary),
          Padding(
            padding: const EdgeInsets.only(top: 4, bottom: 6),
            child: Text(context.t('career_note'),
                style: theme.textTheme.bodySmall),
          ),
        ],
        _InfoRow(
            label: context.t('applicants'), value: context.l(exam.applicants)),
        if (exam.officialSite.isNotEmpty)
          _InfoRow(
              label: context.t('official_site'),
              value: exam.officialSite,
              selectable: true),
        if (AppScope.repoOf(context).officialLinks.forExam(exam.id)
            case final body?) ...[
          SectionHeader(context.t('exam_links')),
          BodyLinksCard(body: body),
        ],
        SectionHeader(context.t('exam_pattern')),
        for (final paper in exam.papers) _PaperCard(paper: paper),
        if (!exam.notes.isEmpty) ...[
          const SizedBox(height: 8),
          Text(context.l(exam.notes), style: theme.textTheme.bodyMedium),
        ],
        if (exam.syllabus.isNotEmpty) ...[
          SectionHeader(context.t('syllabus')),
          for (final item in exam.syllabus)
            Padding(
              padding: const EdgeInsets.only(bottom: 6),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('•  '),
                  Expanded(child: Text(context.l(item))),
                ],
              ),
            ),
        ],
      ],
    );
  }
}

class _InfoRow extends StatelessWidget {
  const _InfoRow(
      {required this.label, required this.value, this.selectable = false});

  final String label;
  final String value;
  final bool selectable;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(label,
              style: theme.textTheme.labelMedium
                  ?.copyWith(color: theme.colorScheme.outline)),
          const SizedBox(height: 2),
          selectable
              ? SelectableText(value, style: theme.textTheme.bodyLarge)
              : Text(value, style: theme.textTheme.bodyLarge),
        ],
      ),
    );
  }
}

class _PaperCard extends StatelessWidget {
  const _PaperCard({required this.paper});

  final ExamPaper paper;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final perWrong = paper.penaltyPerWrong;

    return Card(
      margin: const EdgeInsets.symmetric(vertical: 6),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(context.l(paper.name),
                style: theme.textTheme.titleSmall
                    ?.copyWith(fontWeight: FontWeight.w700)),
            const SizedBox(height: 8),
            Wrap(
              spacing: 6,
              runSpacing: 6,
              children: [
                if (!paper.descriptive)
                  _chip(Strings.format(
                      'n_questions', lang, {'n': paper.totalQuestions})),
                _chip(Strings.format(
                    'n_marks', lang, {'n': formatNumber(paper.totalMarks)})),
                _chip(Strings.format(
                    'n_minutes', lang, {'n': paper.durationMinutes})),
                if (paper.descriptive)
                  _chip(context.t('descriptive'))
                else
                  _chip(perWrong > 0
                      ? Strings.format(
                          'negative', lang, {'n': formatNumber(perWrong)})
                      : context.t('no_negative')),
                if (paper.qualifying) _chip(context.t('qualifying')),
              ],
            ),
            const SizedBox(height: 10),
            Table(
              columnWidths: const {
                0: FlexColumnWidth(3),
                1: FlexColumnWidth(1),
                2: FlexColumnWidth(1),
              },
              children: [
                TableRow(
                  children: [
                    _cell(context.t('section'), bold: true),
                    _cell(context.t('questions_short'), bold: true, end: true),
                    _cell(context.t('marks'), bold: true, end: true),
                  ],
                ),
                for (final s in paper.sections)
                  TableRow(
                    children: [
                      _cell(context.l(s.title)),
                      _cell('${s.questions}', end: true),
                      _cell(formatNumber(s.questions * s.marksPerQuestion),
                          end: true),
                    ],
                  ),
                for (final p in paper.parts)
                  TableRow(
                    children: [
                      _cell(context.l(p.title)),
                      _cell('', end: true),
                      _cell(formatNumber(p.marks), end: true),
                    ],
                  ),
              ],
            ),
            const Divider(height: 24),
            ScoringRuleView(paper: paper),
          ],
        ),
      ),
    );
  }

  Widget _chip(String text) => Chip(
        label: Text(text, softWrap: true, maxLines: 3),
        visualDensity: VisualDensity.compact,
        materialTapTargetSize: MaterialTapTargetSize.shrinkWrap,
      );

  Widget _cell(String text, {bool bold = false, bool end = false}) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 5),
        child: Text(
          text,
          textAlign: end ? TextAlign.end : TextAlign.start,
          style: bold ? const TextStyle(fontWeight: FontWeight.w700) : null,
        ),
      );
}

class _StudyTab extends StatelessWidget {
  const _StudyTab({required this.exam});

  final Exam exam;

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final lang = context.lang;
    final subjects = [
      for (final id in exam.subjectIds)
        if (repo.subjects[id] != null) repo.subjects[id]!,
    ];

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 4, 16, 32),
      children: [
        SectionHeader(context.t('subjects_in_exam')),
        for (final subject in subjects)
          Card(
            margin: const EdgeInsets.symmetric(vertical: 5),
            child: ListTile(
              leading: Icon(iconFor(subject.icon),
                  color: Theme.of(context).colorScheme.primary),
              title: Text(context.l(subject.name)),
              subtitle: Text(Strings.format('subject_meta', lang, {
                'r': AppScope.stateOf(context).readCount(subject.id),
                't': subject.topics.length,
                'q': repo.questionsFor([subject.id]).length,
              })),
              trailing: const Icon(Icons.chevron_right),
              onTap: () => Navigator.of(context).push(
                appRoute(SubjectScreen(subject: subject)),
              ),
            ),
          ),
      ],
    );
  }
}

class _TestsTab extends StatelessWidget {
  const _TestsTab({required this.exam});

  final Exam exam;

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final attempts = state.attemptsFor(exam.id);

    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
      children: [
        if (exam.hasCategoryRules) ...[
          const CategoryPicker(),
          const SizedBox(height: 8),
        ],
        for (final paper in exam.papers)
          _PaperTestsCard(exam: exam, paper: paper),
        SectionHeader(context.t('previous_attempts')),
        if (attempts.isEmpty) Text(context.t('no_attempts')),
        for (final a in attempts.take(20))
          ListTile(
            contentPadding: EdgeInsets.zero,
            leading: a.passed == null
                ? const Icon(Icons.assignment_turned_in_outlined)
                : Icon(
                    a.passed! ? Icons.check_circle : Icons.cancel,
                    color: a.passed! ? correctColor : wrongColor,
                  ),
            title: Text(
                '${context.t('score')}: ${formatNumber(a.score)} / ${formatNumber(a.maxScore)}'),
            subtitle: Text(
              '${_paperName(context, a.paperId)} · '
              '${Strings.format('set_n', context.lang, {
                    'n': a.setIndex + 1
                  })} · ${formatDate(a.takenAt)}'
              '${_rankText(context, state, a)}',
            ),
          ),
        if (attempts.isNotEmpty) ...[
          const SizedBox(height: 12),
          Center(
            child: TextButton.icon(
              icon: const Icon(Icons.restart_alt),
              label: Text(context.t('reset_exam')),
              onPressed: () => _confirmReset(context),
            ),
          ),
        ],
      ],
    );
  }

  Future<void> _confirmReset(BuildContext context) async {
    final lang = context.langRead;
    final state = AppScope.read(context);
    final messenger = ScaffoldMessenger.of(context);
    final ok = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        scrollable: true,
        title: Text(Strings.get('reset_exam', lang)),
        content: Text(Strings.get('reset_exam_body', lang)),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(false),
              child: Text(Strings.get('cancel', lang))),
          FilledButton(
            style: FilledButton.styleFrom(backgroundColor: wrongColor),
            onPressed: () => Navigator.of(context).pop(true),
            child: Text(Strings.get('reset', lang)),
          ),
        ],
      ),
    );
    if (ok != true) return;
    state.resetExam(exam.id);
    messenger
        .showSnackBar(SnackBar(content: Text(Strings.get('reset_done', lang))));
  }

  String _rankText(BuildContext context, AppState state, Attempt a) {
    final r = state.rankOn(boardIdFor(a.examId, a.paperId, a.setIndex));
    return r == null
        ? ''
        : ' · ${Strings.format('rank_short', context.lang, {
                'r': r.$1,
                'n': r.$2
              })}';
  }

  String _paperName(BuildContext context, String paperId) {
    for (final p in exam.papers) {
      if (p.id == paperId) return context.l(p.name);
    }
    return paperId;
  }
}

/// One paper: start the next set, or pick any of the 20 sets.
class _PaperTestsCard extends StatelessWidget {
  const _PaperTestsCard({required this.exam, required this.paper});

  final Exam exam;
  final ExamPaper paper;

  Future<void> _start(BuildContext context, int setIndex) =>
      openSet(context, exam, paper, setIndex);

  Future<void> _discard(BuildContext context, TestSession saved) async {
    final lang = context.langRead;
    final state = AppScope.read(context);
    final ok = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        content: Text(
            Strings.format('discard_ask', lang, {'n': saved.setIndex + 1})),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(false),
              child: Text(Strings.get('cancel', lang))),
          FilledButton(
              onPressed: () => Navigator.of(context).pop(true),
              child: Text(Strings.get('resume_discard', lang))),
        ],
      ),
    );
    if (ok == true) state.clearSession(exam.id, paper.id);
  }

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final state = AppScope.stateOf(context);
    final lang = context.lang;
    final theme = Theme.of(context);
    final writing =
        paper.descriptive ? repo.writingSetsFor(exam, paper) : const [];
    final available = paper.descriptive
        ? writing.length
        : MockTestBuilder.availableCount(repo, paper);
    // Only sets whose questions never appear in another set are offered.
    final setCount = paper.descriptive
        ? max(1, writing.length)
        : MockTestBuilder.uniqueSets(repo, exam, paper);
    final totalSets = paper.descriptive ? setCount : MockTestBuilder.setCount;
    final saved = state.sessionFor(exam.id, paper.id);
    final resumable = saved != null && saved.setIndex < setCount;
    // One highlighted card per paper: the unfinished set if there is one,
    // otherwise the set suggested next.
    final next =
        resumable ? saved.setIndex : state.nextSet(exam.id, paper.id, setCount);
    final best = state.bestBySet(exam.id, paper.id);
    final purchases = PurchaseScope.of(context);
    final owned = purchases.ownsExam(exam.id);

    return Card(
      margin: const EdgeInsets.symmetric(vertical: 8),
      clipBehavior: Clip.antiAlias,
      elevation: 3,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          HighlightBanner(
            title: context.l(paper.name),
            icon: paper.descriptive ? Icons.edit_note : Icons.quiz,
          ),
          Padding(
            padding: const EdgeInsets.all(14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  '${paper.descriptive ? context.t('writing_paper') : Strings.format('n_questions', lang, {
                          'n': paper.totalQuestions
                        })} · '
                  '${Strings.format('n_minutes', lang, {
                        'n': paper.durationMinutes
                      })} · '
                  '${Strings.format('sets_of', lang, {'n': setCount})}',
                ),
                if (paper.descriptive) ...[
                  const SizedBox(height: 6),
                  Text(context.t('writing_note'),
                      style: theme.textTheme.bodySmall
                          ?.copyWith(color: theme.colorScheme.outline)),
                ],
                if (!paper.descriptive && available < paper.totalQuestions) ...[
                  const SizedBox(height: 6),
                  Text(
                    Strings.format('sample_note', lang,
                        {'n': available, 'total': paper.totalQuestions}),
                    style: theme.textTheme.bodySmall
                        ?.copyWith(color: theme.colorScheme.outline),
                  ),
                ],
                const SizedBox(height: 6),
                owned
                    ? Row(children: [
                        const Icon(Icons.verified,
                            size: 16, color: correctColor),
                        const SizedBox(width: 4),
                        Text(context.t('unlocked_badge'),
                            style: theme.textTheme.labelMedium
                                ?.copyWith(color: correctColor)),
                      ])
                    : Text(
                        setCount <= AccessPolicy.freeSets
                            ? context.t('free_sets_all')
                            : setCount == AccessPolicy.freeSets + 1
                                ? context.t('free_sets_third')
                                : Strings.format(
                                    'free_sets_note', lang, {'n': setCount}),
                        style: theme.textTheme.labelMedium
                            ?.copyWith(color: theme.colorScheme.primary)),
                const SizedBox(height: 10),
                if (resumable) ...[
                  FilledButton.icon(
                    icon: const Icon(Icons.play_circle_fill),
                    label: Text(Strings.format(
                        'resume_set', lang, {'n': saved.setIndex + 1})),
                    onPressed: () => _start(context, saved.setIndex),
                  ),
                  const SizedBox(height: 4),
                  Row(children: [
                    Expanded(
                      child: Text(sessionProgress(context, saved),
                          style: theme.textTheme.bodySmall
                              ?.copyWith(color: const Color(0xFFB34700))),
                    ),
                    TextButton(
                        onPressed: () => _discard(context, saved),
                        child: Text(context.t('resume_discard'))),
                  ]),
                ] else
                  FilledButton.icon(
                    icon: Icon(purchases.canOpenSet(exam.id, next)
                        ? Icons.play_arrow
                        : Icons.lock_outline),
                    label: Text(
                        Strings.format('start_set', lang, {'n': next + 1})),
                    onPressed:
                        available == 0 ? null : () => _start(context, next),
                  ),
                if (available > 0) ...[
                  const SizedBox(height: 12),
                  Text(context.t('choose_set'),
                      style: theme.textTheme.labelLarge),
                  const SizedBox(height: 6),
                  Wrap(
                    spacing: 6,
                    runSpacing: 6,
                    children: [
                      for (var i = 0; i < setCount; i++)
                        _SetChip(
                          number: i + 1,
                          best: best[i],
                          rank: state.rankOn(boardIdFor(exam.id, paper.id, i)),
                          isNext: !resumable && i == next,
                          progress: resumable && i == saved.setIndex
                              ? sessionProgress(context, saved)
                              : null,
                          locked: !purchases.canOpenSet(exam.id, i),
                          onTap: () => _start(context, i),
                        ),
                      for (var i = setCount; i < totalSets; i++)
                        _SoonChip(number: i + 1),
                    ],
                  ),
                  const SizedBox(height: 8),
                  if (!paper.descriptive)
                    Text(
                      setCount >= totalSets
                          ? context.t('all_sets_unique')
                          : Strings.format('sets_ready_note', lang,
                              {'u': setCount, 't': totalSets}),
                      style: theme.textTheme.bodySmall
                          ?.copyWith(color: theme.colorScheme.outline),
                    ),
                  if (!paper.descriptive && state.online && best.isNotEmpty)
                    Align(
                      alignment: Alignment.centerLeft,
                      child: TextButton.icon(
                        style: TextButton.styleFrom(padding: EdgeInsets.zero),
                        icon: const Icon(Icons.leaderboard,
                            color: Color(0xFFFFB300)),
                        label: Text(context.t('my_ranks')),
                        onPressed: () => showMyRanks(context,
                            exam: exam,
                            paper: paper,
                            sets: best.keys.toList()..sort()),
                      ),
                    ),
                ],
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// A set that is not ready yet: its questions are still being written.
class _SoonChip extends StatelessWidget {
  const _SoonChip({required this.number});

  final int number;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Tooltip(
      message: context.t('set_soon'),
      child: Container(
        width: 54,
        padding: const EdgeInsets.symmetric(vertical: 6),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(10),
          border: Border.all(color: scheme.outline.withValues(alpha: 0.35)),
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('$number',
                style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: scheme.outline.withValues(alpha: 0.6))),
            Icon(Icons.schedule,
                size: 13, color: scheme.outline.withValues(alpha: 0.6)),
          ],
        ),
      ),
    );
  }
}

class _SetChip extends StatelessWidget {
  const _SetChip(
      {required this.number,
      required this.best,
      this.rank,
      required this.isNext,
      this.progress,
      required this.locked,
      required this.onTap});

  final int number;
  final Attempt? best;

  /// Last known (rank, total) on this set's leaderboard.
  final (int, int)? rank;
  final bool isNext;

  /// Set when this set is unfinished, e.g. "12 of 100 answered · 45:10 left".
  final String? progress;
  final bool locked;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final taken = best != null;
    final percent = taken && best!.maxScore > 0
        ? (best!.score / best!.maxScore * 100).round()
        : null;
    final passed = best?.passed;
    final color = !taken
        ? scheme.surfaceContainerHighest
        : passed == false
            ? wrongColor.withValues(alpha: 0.15)
            : correctColor.withValues(alpha: 0.15);
    final inProgress = progress != null;
    const orange = Color(0xFFE65100);
    return Tooltip(
      message: inProgress
          ? Strings.format('in_progress_tip', context.lang, {'p': progress!})
          : taken
              ? Strings.format('best_in_set', context.lang, {
                    's':
                        '${formatNumber(best!.score)}/${formatNumber(best!.maxScore)}'
                  }) +
                  (rank == null
                      ? ''
                      : ' · ${Strings.format('rank_short', context.lang, {
                              'r': rank!.$1,
                              'n': rank!.$2
                            })}')
              : Strings.format('set_n', context.lang, {'n': number}),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(10),
        child: Container(
          width: 54,
          padding: const EdgeInsets.symmetric(vertical: 6),
          decoration: BoxDecoration(
            color: inProgress ? const Color(0xFFFFE8D1) : color,
            borderRadius: BorderRadius.circular(10),
            border: Border.all(
                color: inProgress
                    ? orange
                    : isNext
                        ? scheme.primary
                        : Colors.transparent,
                width: 2),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text('$number',
                  style: const TextStyle(fontWeight: FontWeight.w700)),
              if (inProgress)
                const Icon(Icons.play_circle_fill, size: 14, color: orange)
              else if (locked)
                Icon(Icons.lock_outline,
                    size: 13, color: scheme.onSurfaceVariant)
              else
                Text(
                  percent == null ? '–' : '$percent%',
                  style:
                      TextStyle(fontSize: 11, color: scheme.onSurfaceVariant),
                ),
              if (rank != null)
                Text('#${rank!.$1}',
                    style: const TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        color: Color(0xFFB37400))),
            ],
          ),
        ),
      ),
    );
  }
}
