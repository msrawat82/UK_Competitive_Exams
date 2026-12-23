import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';

import '../cloud/cloud_service.dart';
import '../data/mock_test.dart';
import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/app_state.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/ui_helpers.dart';
import 'category_screen.dart';
import 'uttarakhand_corner.dart';
import '../widgets/fit_text.dart';

/// Turns job alerts on or off. Turning them on asks for permission to show
/// notifications first and stays off if it is refused.
Future<void> setJobAlerts(BuildContext context, bool on) async {
  final state = AppScope.read(context);
  final messenger = ScaffoldMessenger.of(context);
  final lang = context.langRead;
  if (on) {
    final ok = await CloudService.instance.enableNotifications();
    if (!ok) {
      messenger.showSnackBar(SnackBar(
          content: Text(Strings.get(
              kIsWeb ? 'alerts_denied_web' : 'alerts_denied', lang))));
      return;
    }
  }
  state.setAlertsOn(on);
  await syncAlertTopics(state);
}

/// Follows the notification topics that match the alert settings (Android).
Future<void> syncAlertTopics(AppState state) async {
  try {
    await CloudService.instance.setTopics(
        state.alertsOn ? alertTopics(state.followedExams) : <String>{});
  } catch (_) {
    // Retried on the next start.
  }
}

/// Asks for the name shown on leaderboards; returns null if cancelled.
Future<String?> askBoardName(BuildContext context) async {
  final lang = context.langRead;
  final controller =
      TextEditingController(text: AppScope.read(context).boardName);
  final name = await showDialog<String>(
    context: context,
    builder: (context) => AlertDialog(
      title: Text(Strings.get('board_name_title', lang)),
      content: Column(mainAxisSize: MainAxisSize.min, children: [
        Text(Strings.get('board_name_help', lang)),
        const SizedBox(height: 8),
        TextField(
          controller: controller,
          maxLength: 20,
          autofocus: true,
          decoration:
              InputDecoration(hintText: Strings.get('board_name_hint', lang)),
        ),
      ]),
      actions: [
        TextButton(
            onPressed: () => Navigator.pop(context),
            child: Text(Strings.get('cancel', lang))),
        FilledButton(
            onPressed: () => Navigator.pop(context, controller.text.trim()),
            child: Text(Strings.get('ok', lang))),
      ],
    ),
  );
  if (name != null && context.mounted) {
    AppScope.read(context).setBoardName(name);
  }
  return name;
}

/// "Your rank among everyone who took this set" on the result screen.
///
/// Opening a result only reads the leaderboard. A score is published when the
/// learner taps "Publish my score", and only for the first attempt of a set.
class RankCard extends StatefulWidget {
  const RankCard({super.key, required this.result});

  final TestResult result;

  @override
  State<RankCard> createState() => _RankCardState();
}

class _RankCardState extends State<RankCard> {
  /// Null inside the future: this learner has no score on this set yet.
  Future<RankResult?>? _rank;

  String get _board {
    final t = widget.result.test;
    return boardIdFor(t.exam.id, t.paper.id, t.setIndex);
  }

  void _show(Future<RankResult?> lookup) {
    final state = AppScope.read(context);
    final board = _board;
    setState(() {
      _rank = lookup.then((rank) {
        if (rank != null) state.saveRank(board, rank.rank, rank.total);
        return rank;
      });
    });
  }

  void _load() => _show(CloudService.instance.currentRank(_board));

  void _publish() {
    final r = widget.result;
    _show(CloudService.instance.submitScore(
      boardId: _board,
      name: _name(AppScope.read(context), AppLang.en),
      score: r.score,
      maxScore: r.maxScore,
      seconds: r.timeTakenSeconds,
    ));
  }

  String _name(AppState state, AppLang lang) => state.boardName.isEmpty
      ? Strings.get('board_default_name', lang)
      : state.boardName;

  /// Whether this set had no earlier attempt, so this score may be published.
  bool _firstAttempt(AppState state) {
    final t = widget.result.test;
    return state.attempts
            .where((a) =>
                a.examId == t.exam.id &&
                a.paperId == t.paper.id &&
                a.setIndex == t.setIndex)
            .length <=
        1;
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_rank == null &&
        AppScope.stateOf(context).online &&
        !widget.result.test.isSample) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted && _rank == null) _load();
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    if (!state.online || widget.result.test.isSample) {
      return const SizedBox.shrink();
    }
    return Card(
      margin: const EdgeInsets.only(top: 10),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: FutureBuilder<RankResult?>(
          future: _rank,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) {
              return Row(children: [
                const SizedBox(
                    width: 20,
                    height: 20,
                    child: CircularProgressIndicator(strokeWidth: 2)),
                const SizedBox(width: 12),
                Expanded(child: Text(context.t('rank_loading'))),
              ]);
            }
            if (snap.hasError) {
              return Row(children: [
                const Icon(Icons.wifi_off, color: Brand.saffron),
                const SizedBox(width: 12),
                Expanded(child: Text(context.t('rank_offline'))),
                TextButton(
                    onPressed: _load, child: Text(context.t('try_again'))),
              ]);
            }
            final r = snap.data;
            if (r != null) return _ranked(context, state, r);
            return _firstAttempt(state)
                ? _ask(context, state)
                : Text(context.t('rank_retry_note'));
          },
        ),
      ),
    );
  }

  Widget _ask(BuildContext context, AppState state) {
    final theme = Theme.of(context);
    final lang = context.lang;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(context.t('rank_ask_title'),
            style: theme.textTheme.titleMedium
                ?.copyWith(fontWeight: FontWeight.w700)),
        const SizedBox(height: 6),
        Text(Strings.format('rank_ask_body', lang, {
          's': formatNumber(widget.result.score),
          'm': formatNumber(widget.result.maxScore),
          'n': _name(state, lang),
        })),
        const SizedBox(height: 10),
        Wrap(spacing: 8, runSpacing: 4, children: [
          FilledButton.icon(
            icon: const Icon(Icons.leaderboard),
            label: Text(context.t('rank_publish')),
            onPressed: _publish,
          ),
          TextButton.icon(
            icon: const Icon(Icons.badge_outlined),
            label: Text(context.t('rank_change_name')),
            onPressed: () => askBoardName(context),
          ),
        ]),
      ],
    );
  }

  Widget _ranked(BuildContext context, AppState state, RankResult r) {
    final theme = Theme.of(context);
    final lang = context.lang;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(children: [
          const Icon(Icons.leaderboard, color: Color(0xFFFFB300), size: 32),
          const SizedBox(width: 12),
          Expanded(
            child:
                Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(Strings.format('rank_of', lang, {'r': r.rank, 'n': r.total}),
                  style: theme.textTheme.titleLarge
                      ?.copyWith(fontWeight: FontWeight.w800)),
              Text(Strings.format(
                  'rank_better', lang, {'p': r.betterThanPercent})),
            ]),
          ),
        ]),
        if (!r.firstAttempt || r.myScore != widget.result.score)
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text(
                Strings.format(
                    'rank_first_only', lang, {'s': formatNumber(r.myScore)}),
                style: theme.textTheme.bodySmall),
          ),
        const SizedBox(height: 6),
        OutlinedButton.icon(
          icon: const Icon(Icons.emoji_events_outlined),
          label: Text(context.t('top_10')),
          onPressed: () => showLeaderboard(context, r),
        ),
      ],
    );
  }
}

/// Bottom sheet with the top 10 of a board and this learner's place.
void showLeaderboard(BuildContext context, RankResult r, {String? title}) {
  final lang = context.langRead;
  showModalBottomSheet<void>(
    context: context,
    showDragHandle: true,
    builder: (context) => SafeArea(
      child: ListView(
        shrinkWrap: true,
        padding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
        children: [
          Text(title ?? Strings.get('top_10', lang),
              style: Theme.of(context).textTheme.titleMedium),
          Text(Strings.format('rank_of', lang, {'r': r.rank, 'n': r.total}),
              style: const TextStyle(fontWeight: FontWeight.w700)),
          const SizedBox(height: 8),
          for (var i = 0; i < r.top.length; i++)
            ListTile(
              dense: true,
              tileColor: r.top[i].isMe ? const Color(0x221F5BFF) : null,
              leading: CircleAvatar(
                  radius: 14,
                  backgroundColor:
                      i < 3 ? const Color(0xFFFFC107) : const Color(0xFFE0E4F0),
                  child: Text('${i + 1}',
                      style: const TextStyle(
                          fontSize: 13, fontWeight: FontWeight.w800))),
              title: Text(r.top[i].name.isEmpty ? '—' : r.top[i].name),
              trailing: Text(
                  '${formatNumber(r.top[i].score)} · ${formatDuration(r.top[i].seconds)}'),
            ),
          const SizedBox(height: 4),
          Text(Strings.get('rank_note', lang),
              style: Theme.of(context).textTheme.bodySmall),
        ],
      ),
    ),
  );
}

/// "My ranks" for one paper: live rank on every set this learner has taken.
Future<void> showMyRanks(BuildContext context,
    {required Exam exam, required ExamPaper paper, required List<int> sets}) {
  return showModalBottomSheet<void>(
    context: context,
    showDragHandle: true,
    isScrollControlled: true,
    builder: (sheet) => SafeArea(
      child: ConstrainedBox(
        constraints:
            BoxConstraints(maxHeight: MediaQuery.of(sheet).size.height * 0.7),
        child: ListView(
          shrinkWrap: true,
          padding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
          children: [
            Text('${context.t('my_ranks')} – ${context.l(paper.name)}',
                style: Theme.of(sheet).textTheme.titleMedium),
            const SizedBox(height: 4),
            Text(context.t('rank_note'),
                style: Theme.of(sheet).textTheme.bodySmall),
            for (final i in sets)
              _SetRankTile(exam: exam, paper: paper, setIndex: i),
          ],
        ),
      ),
    ),
  );
}

class _SetRankTile extends StatefulWidget {
  const _SetRankTile(
      {required this.exam, required this.paper, required this.setIndex});

  final Exam exam;
  final ExamPaper paper;
  final int setIndex;

  @override
  State<_SetRankTile> createState() => _SetRankTileState();
}

class _SetRankTileState extends State<_SetRankTile> {
  late final String _board =
      boardIdFor(widget.exam.id, widget.paper.id, widget.setIndex);
  Future<RankResult?>? _future;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_future == null) {
      final state = AppScope.read(context);
      _future = CloudService.instance.currentRank(_board).then((r) {
        if (r != null) state.saveRank(_board, r.rank, r.total);
        return r;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final lang = context.lang;
    final saved = AppScope.stateOf(context).rankOn(_board);
    final setLabel = Strings.format('set_n', lang, {'n': widget.setIndex + 1});
    return FutureBuilder<RankResult?>(
      future: _future,
      builder: (context, snap) {
        final r = snap.data;
        final text = r != null
            ? Strings.format('rank_of', lang, {'r': r.rank, 'n': r.total})
            : saved != null
                ? Strings.format(
                    'rank_of', lang, {'r': saved.$1, 'n': saved.$2})
                : snap.connectionState == ConnectionState.done
                    ? context
                        .t(snap.hasError ? 'rank_offline_short' : 'rank_none')
                    : context.t('rank_loading');
        return ListTile(
          contentPadding: EdgeInsets.zero,
          leading: const Icon(Icons.leaderboard, color: Color(0xFFFFB300)),
          title: Text(setLabel),
          subtitle: Text(r != null
              ? '$text · ${Strings.format('rank_better', lang, {
                      'p': r.betterThanPercent
                    })}'
              : text),
          trailing: r == null ? null : const Icon(Icons.chevron_right),
          onTap: r == null
              ? null
              : () => showLeaderboard(context, r, title: setLabel),
        );
      },
    );
  }
}

/// Job alerts: follow exams, turn notifications on, read the latest notices.
class AlertsScreen extends StatefulWidget {
  const AlertsScreen({super.key});

  @override
  State<AlertsScreen> createState() => _AlertsScreenState();
}

class _AlertsScreenState extends State<AlertsScreen> {
  Future<List<Notice>>? _notices;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _notices ??= CloudService.instance.notices();
  }

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final lang = context.lang;

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('alerts_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Text(context.t('alerts_intro')),
          if (!state.online)
            Card(
              color: const Color(0xFFFFF4E0),
              child: Padding(
                padding: const EdgeInsets.all(14),
                child: Text(context.t('alerts_unavailable')),
              ),
            )
          else ...[
            Card(
              child: SwitchListTile(
                secondary: const Icon(Icons.notifications_active_outlined),
                title: Text(context.t('alerts_switch')),
                subtitle: Text(context.t('alerts_switch_sub')),
                value: state.alertsOn,
                onChanged: (on) => setJobAlerts(context, on),
              ),
            ),
            SectionHeader(context.t('alerts_follow')),
            for (final group in examGroups) ...[
              Padding(
                padding: const EdgeInsets.only(top: 6, bottom: 4),
                child: Text(context.t(group.titleKey),
                    style: theme.textTheme.labelLarge
                        ?.copyWith(fontWeight: FontWeight.w700)),
              ),
              Wrap(spacing: 6, runSpacing: 6, children: [
                for (final e
                    in repo.exams.where((e) => e.category == group.category))
                  FilterChip(
                    label: Text(context.l(e.shortName)),
                    selected: state.followedExams.contains(e.id),
                    onSelected: (_) {
                      state.toggleFollow(e.id);
                      syncAlertTopics(state);
                    },
                  ),
              ]),
            ],
            SectionHeader(context.t('alerts_latest')),
            FutureBuilder<List<Notice>>(
              future: _notices,
              builder: (context, snap) {
                if (snap.connectionState != ConnectionState.done) {
                  return const Padding(
                      padding: EdgeInsets.all(16),
                      child: Center(child: CircularProgressIndicator()));
                }
                if (snap.hasError) {
                  return Text(context.t('alerts_offline'));
                }
                final list = snap.data!;
                if (list.isEmpty) return Text(context.t('alerts_none'));
                final followed = state.followedExams;
                return Column(children: [
                  for (final n in list)
                    Card(
                      color: n.examIds.any(followed.contains)
                          ? const Color(0xFFE8F0FF)
                          : null,
                      child: Padding(
                        padding: const EdgeInsets.fromLTRB(14, 12, 14, 8),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(context.l(n.title),
                                style: theme.textTheme.titleSmall
                                    ?.copyWith(fontWeight: FontWeight.w800)),
                            Text(
                                '${n.date.day.toString().padLeft(2, '0')}-${n.date.month.toString().padLeft(2, '0')}-${n.date.year}',
                                style: theme.textTheme.bodySmall),
                            const SizedBox(height: 4),
                            Text(context.l(n.body)),
                            if (n.url.startsWith('https://'))
                              TextButton.icon(
                                style: TextButton.styleFrom(
                                    padding: EdgeInsets.zero),
                                icon: const Icon(Icons.open_in_new, size: 18),
                                label: Text(context.t('open_official')),
                                onPressed: () =>
                                    openOfficialLink(context, n.url),
                              ),
                          ],
                        ),
                      ),
                    ),
                ]);
              },
            ),
          ],
          const SizedBox(height: 12),
          Text(Strings.format('alerts_note', lang, {}),
              style: theme.textTheme.bodySmall
                  ?.copyWith(color: theme.colorScheme.outline)),
        ],
      ),
    );
  }
}
