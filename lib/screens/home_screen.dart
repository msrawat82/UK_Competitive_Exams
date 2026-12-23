import 'package:flutter/material.dart';

import '../data/pyq.dart';
import '../data/models.dart';
import '../data/news_service.dart';

import '../theme.dart';

import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../widgets/engagement_widgets.dart';
import '../widgets/ui_helpers.dart';
import 'news_section.dart';
import 'open_test.dart';
import 'about_screen.dart';
import 'category_screen.dart';
import 'districts_screen.dart';
import 'exam_screen.dart';
import 'progress_screen.dart';
import 'online_screens.dart';
import 'saved_screen.dart';
import 'uttarakhand_corner.dart';

/// Landing page: welcome banner, progress, and the three exam groups.
/// The exams themselves are on the second level (CategoryScreen).
class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FittedBox(
          fit: BoxFit.scaleDown,
          alignment: Alignment.centerLeft,
          child: Text(context.t('app_title'),
              style: const TextStyle(fontWeight: FontWeight.w700)),
        ),
        actions: [
          Tooltip(
            message: context.t('app_language'),
            child: TextButton.icon(
              style: TextButton.styleFrom(foregroundColor: Colors.white),
              onPressed: state.toggleLang,
              icon: const LangIcon(),
              label: Text(context.t('switch_lang')),
            ),
          ),
          IconButton(
            tooltip: context.t('about'),
            icon: const Icon(Icons.settings_outlined),
            onPressed: () =>
                Navigator.of(context).push(appRoute(const AboutScreen())),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 32),
        children: [
          _HeroBanner(
            exams: repo.exams.length,
            // practice questions plus the previous years questions in the app
            questions: repo.questions.length +
                (PyqStore.instance.loadedIndex
                        ?.fold<int>(0, (n, p) => n + p.count) ??
                    0),
            topics:
                repo.subjects.values.fold(0, (sum, s) => sum + s.topics.length),
          ),
          const SizedBox(height: 14),
          const _LastMinuteCard(),
          const SizedBox(height: 10),
          const DailyChallengeCard(),
          const SizedBox(height: 4),
          const _ProgressStrip(),
          const _ContinueCard(),
          if (AppScope.stateOf(context).mistakes.isNotEmpty)
            const MistakesTile(),
          if (AppScope.stateOf(context).savedTopics.isNotEmpty ||
              AppScope.stateOf(context).savedQuestions.isNotEmpty)
            Card(
              child: ListTile(
                leading:
                    const Icon(Icons.star, color: Color(0xFFFFB300), size: 30),
                title: Text(context.t('saved_title')),
                subtitle: Text(Strings.format('saved_n', context.lang, {
                  'n': AppScope.stateOf(context).savedTopics.length +
                      AppScope.stateOf(context).savedQuestions.length
                })),
                trailing: const Icon(Icons.chevron_right),
                onTap: () =>
                    Navigator.of(context).push(appRoute(const SavedScreen())),
              ),
            ),
          SectionHeader(context.t('choose_group')),
          for (final group in examGroups)
            _GroupTile(
                group: group,
                count: repo.exams
                    .where((e) => e.category == group.category)
                    .length),
          SectionHeader(context.t('uk_corner')),
          _CornerTile(
            icon: Icons.map_outlined,
            color: const Color(0xFF0E9F6E),
            title: context.t('districts_title'),
            subtitle: context.t('districts_sub'),
            page: const DistrictsScreen(),
          ),
          _CurrentAffairsTile(staticDate: repo.currentAffairs.asOf),
          _CornerTile(
            icon: Icons.notifications_active_outlined,
            color: const Color(0xFFD81B60),
            title: context.t('alerts_title'),
            subtitle: context.t('alerts_sub'),
            page: const AlertsScreen(),
          ),
          _CornerTile(
            icon: Icons.campaign_outlined,
            color: const Color(0xFF1F5BFF),
            title: context.t('links_title'),
            subtitle: context.t('links_sub'),
            page: const OfficialLinksScreen(),
          ),
          SectionHeader(context.t('why_title')),
          const _BenefitsSection(),
          SectionHeader(context.t('how_title')),
          const _HowItWorks(),
          const SizedBox(height: 8),
          const _TipCard(),
          const SizedBox(height: 16),
          Text(
            '${context.t('footer_disclaimer')}\n${context.t('copyright')}',
            textAlign: TextAlign.center,
            style: Theme.of(context)
                .textTheme
                .bodySmall
                ?.copyWith(color: Theme.of(context).colorScheme.outline),
          ),
        ],
      ),
    );
  }
}

class _HeroBanner extends StatelessWidget {
  const _HeroBanner(
      {required this.exams, required this.questions, required this.topics});

  final int exams;
  final int questions;
  final int topics;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    // [big] marks what sets the app apart, so that it is seen first.
    Widget pill(Object icon, String text, {bool big = false}) => Container(
          padding: EdgeInsets.symmetric(
              horizontal: big ? 14 : 10, vertical: big ? 8 : 6),
          decoration: BoxDecoration(
            color: const Color(0x4D0B1636),
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: const Color(0x40FFFFFF)),
          ),
          child: Row(mainAxisSize: MainAxisSize.min, children: [
            icon is IconData
                ? Icon(icon, size: 16, color: Colors.white)
                : LangIcon(size: big ? 22 : 17, color: Colors.white),
            const SizedBox(width: 6),
            Flexible(
              child: Text(text,
                  style: TextStyle(
                      color: Colors.white,
                      fontSize: big ? 18 : null,
                      fontWeight: big ? FontWeight.w800 : FontWeight.w600)),
            ),
          ]),
        );

    final words = _heroContent(context, theme, pill);
    return ClipRRect(
      borderRadius: BorderRadius.circular(20),
      child: DecoratedBox(
        decoration: const BoxDecoration(gradient: _sky),
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: LayoutBuilder(builder: (context, box) {
            // Side by side where there is room: the logo with its motto down
            // the left, the words beside it.
            if (box.maxWidth >= 640) {
              final side = (box.maxWidth * 0.28).clamp(165.0, 330.0);
              return Row(
                children: [
                  SizedBox(width: side, child: const _LogoWithMotto()),
                  const SizedBox(width: 20),
                  Expanded(child: words),
                ],
              );
            }
            // On a phone the logo and motto sit above the words.
            return Column(
              children: [
                const SizedBox(width: 180, child: _LogoWithMotto()),
                const SizedBox(height: 16),
                words,
              ],
            );
          }),
        ),
      ),
    );
  }

  /// The banner's deep navy, darker at the top.
  static const _sky = LinearGradient(
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
    colors: [Color(0xFF0B1F4D), Color(0xFF16337D)],
  );

  Widget _heroContent(BuildContext context, ThemeData theme,
      Widget Function(Object, String, {bool big}) pill) {
    final lang = context.lang;
    return Column(
      children: [
        Text(
          context.t('hero_greeting'),
          textAlign: TextAlign.center,
          style: theme.textTheme.titleMedium?.copyWith(
              color: Colors.white, fontSize: 20, fontWeight: FontWeight.w800),
        ),
        const SizedBox(height: 10),
        Text(
          context.t('hero_title'),
          textAlign: TextAlign.center,
          style: theme.textTheme.headlineSmall
              ?.copyWith(color: Colors.white, fontWeight: FontWeight.w800),
        ),
        const SizedBox(height: 6),
        Text(context.t('hero_made_for'),
            textAlign: TextAlign.center,
            style: theme.textTheme.bodyMedium?.copyWith(color: Colors.white)),
        const SizedBox(height: 4),
        Text(context.t('hero_contents'),
            textAlign: TextAlign.center,
            style: theme.textTheme.bodyMedium?.copyWith(color: Colors.white70)),
        const SizedBox(height: 4),
        Text(context.t('hero_promise'),
            textAlign: TextAlign.center,
            style: theme.textTheme.bodyMedium
                ?.copyWith(color: Colors.white, fontWeight: FontWeight.w800)),
        const SizedBox(height: 14),
        // What sets the app apart comes first, on a line of its own.
        pill('lang', context.t('hero_bilingual'), big: true),
        const SizedBox(height: 10),
        _HeroCounts([
          (
            Icons.assignment_outlined,
            Strings.format('hero_exams', lang, {'n': exams})
          ),
          (
            Icons.quiz_outlined,
            Strings.format('hero_questions', lang, {'n': questions})
          ),
          (
            Icons.menu_book_outlined,
            Strings.format('hero_topics', lang, {'n': topics})
          ),
        ], pill: pill),
      ],
    );
  }
}

/// The three counts, always on one line: as pills where there is room, else as
/// three boxes of one width and height with the icon on top.
class _HeroCounts extends StatelessWidget {
  const _HeroCounts(this.counts, {required this.pill});

  final List<(IconData, String)> counts;
  final Widget Function(Object, String, {bool big}) pill;

  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, box) {
        if (box.maxWidth >= MediaQuery.textScalerOf(context).scale(460)) {
          // Shrinks a little, rather than overflow, if a wide font needs it.
          return FittedBox(
            fit: BoxFit.scaleDown,
            child: Row(
              children: [
                for (final (i, (icon, text)) in counts.indexed) ...[
                  if (i > 0) const SizedBox(width: 8),
                  pill(icon, text),
                ],
              ],
            ),
          );
        }
        return IntrinsicHeight(
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              for (final (i, (icon, text)) in counts.indexed) ...[
                if (i > 0) const SizedBox(width: 8),
                Expanded(
                  child: Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 4, vertical: 8),
                    decoration: BoxDecoration(
                      color: const Color(0x4D0B1636),
                      borderRadius: BorderRadius.circular(14),
                      border: Border.all(color: const Color(0x40FFFFFF)),
                    ),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(icon, size: 18, color: Colors.white),
                        const SizedBox(height: 4),
                        Text(text,
                            textAlign: TextAlign.center,
                            style: const TextStyle(
                                color: Colors.white,
                                fontWeight: FontWeight.w600)),
                      ],
                    ),
                  ),
                ),
              ],
            ],
          ),
        );
      });
}

/// The app's logo, as large as the space it is given.
class _Logo extends StatelessWidget {
  const _Logo();

  @override
  Widget build(BuildContext context) => Image.asset('assets/branding/logo.png',
      width: double.infinity,
      fit: BoxFit.fitWidth,
      excludeFromSemantics: true,
      filterQuality: FilterQuality.medium);
}

/// The logo with the app's motto under it.
class _LogoWithMotto extends StatelessWidget {
  const _LogoWithMotto();

  @override
  Widget build(BuildContext context) => Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          const _Logo(),
          // Shrinks to the logo's width rather than break onto two lines.
          FittedBox(
            fit: BoxFit.scaleDown,
            child: Text(
              context.t('banner_motto'),
              style: Theme.of(context).textTheme.titleLarge?.copyWith(
                  color: const Color(0xFFFFD59E),
                  fontWeight: FontWeight.w800,
                  // Spaced capitals in English; spacing would break up Hindi.
                  letterSpacing: context.lang == AppLang.en ? 1.5 : 0),
            ),
          ),
        ],
      );
}

/// "Why this app?" – benefit cards in a responsive grid.
class _BenefitsSection extends StatelessWidget {
  const _BenefitsSection();

  static const _benefits = [
    (Icons.fact_check_outlined, Color(0xFF00A86B), 'ben_real'),
    (Icons.landscape_outlined, Color(0xFF1F8BFF), 'ben_uk'),
    (null, Color(0xFF4F2BE8), 'ben_lang'),
    (Icons.wifi_off_outlined, Color(0xFFB620E0), 'ben_offline'),
    (Icons.menu_book_outlined, Color(0xFFFF6A00), 'ben_notes'),
    (Icons.insights_outlined, Color(0xFFFF2E7E), 'ben_progress'),
  ];

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return LayoutBuilder(builder: (context, constraints) {
      final columns = constraints.maxWidth > 560 ? 3 : 2;
      final width = (constraints.maxWidth - 10 * (columns - 1)) / columns;
      return Wrap(
        spacing: 10,
        runSpacing: 10,
        children: [
          for (final (icon, color, key) in _benefits)
            SizedBox(
              width: width,
              child: Card(
                margin: EdgeInsets.zero,
                child: Padding(
                  padding: const EdgeInsets.all(14),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Container(
                        padding: const EdgeInsets.all(8),
                        decoration: BoxDecoration(
                            color: color.withAlpha(35),
                            borderRadius: BorderRadius.circular(12)),
                        child: icon == null
                            ? LangIcon(color: color)
                            : Icon(icon, color: color),
                      ),
                      const SizedBox(height: 10),
                      Text(context.t('${key}_title'),
                          style: key == 'ben_offline'
                              ? theme.textTheme.titleLarge
                                  ?.copyWith(fontWeight: FontWeight.w800)
                              : theme.textTheme.titleSmall
                                  ?.copyWith(fontWeight: FontWeight.w700)),
                      const SizedBox(height: 4),
                      Text(context.t('${key}_text'),
                          style: theme.textTheme.bodySmall),
                    ],
                  ),
                ),
              ),
            ),
        ],
      );
    });
  }
}

/// Three numbered steps: choose, study, test.
class _HowItWorks extends StatelessWidget {
  const _HowItWorks();

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final steps = [
      (Icons.touch_app_outlined, 'step1'),
      (Icons.auto_stories_outlined, 'step2'),
      (Icons.emoji_events_outlined, 'step3'),
    ];
    return Card(
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 16, horizontal: 8),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            for (var i = 0; i < steps.length; i++) ...[
              Expanded(
                child: Column(
                  children: [
                    Stack(
                      clipBehavior: Clip.none,
                      children: [
                        CircleAvatar(
                          radius: 24,
                          backgroundColor: theme.colorScheme.primaryContainer,
                          child: Icon(steps[i].$1,
                              color: theme.colorScheme.onPrimaryContainer),
                        ),
                        Positioned(
                          right: -4,
                          top: -4,
                          child: CircleAvatar(
                            radius: 10,
                            backgroundColor: theme.colorScheme.primary,
                            child: Text('${i + 1}',
                                style: TextStyle(
                                    fontSize: 11,
                                    color: theme.colorScheme.onPrimary,
                                    fontWeight: FontWeight.w700)),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 8),
                    Text(context.t('${steps[i].$2}_title'),
                        textAlign: TextAlign.center,
                        style: theme.textTheme.labelLarge
                            ?.copyWith(fontWeight: FontWeight.w700)),
                    const SizedBox(height: 2),
                    Text(context.t('${steps[i].$2}_text'),
                        textAlign: TextAlign.center,
                        style: theme.textTheme.bodySmall),
                  ],
                ),
              ),
              if (i < steps.length - 1)
                Padding(
                  padding: const EdgeInsets.only(top: 14),
                  child: Icon(Icons.arrow_forward,
                      size: 18, color: theme.colorScheme.outline),
                ),
            ],
          ],
        ),
      ),
    );
  }
}

/// Positioning card: last-minute quick reference, preparation guide and mocks.
class _LastMinuteCard extends StatelessWidget {
  const _LastMinuteCard();

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    const white = Colors.white;
    Widget pill(IconData icon, String key) => Container(
          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
          decoration: BoxDecoration(
            color: white.withValues(alpha: 0.22),
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: white.withValues(alpha: 0.45)),
          ),
          child: Row(mainAxisSize: MainAxisSize.min, children: [
            Icon(icon, size: 16, color: white),
            const SizedBox(width: 6),
            Flexible(
              child: Text(context.t(key),
                  style: const TextStyle(
                      color: white,
                      fontWeight: FontWeight.w700,
                      fontSize: 12.5)),
            ),
          ]),
        );

    return DecoratedBox(
      decoration: BoxDecoration(
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [Color(0xFFFF6A00), Color(0xFFE6197C)],
        ),
        borderRadius: BorderRadius.circular(18),
        boxShadow: [
          BoxShadow(
              color: const Color(0xFFFF6A00).withValues(alpha: 0.35),
              blurRadius: 12,
              offset: const Offset(0, 5)),
        ],
      ),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                const Icon(Icons.bolt, color: white, size: 26),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(context.t('last_title'),
                      style: theme.textTheme.titleMedium?.copyWith(
                          color: white, fontWeight: FontWeight.w800)),
                ),
              ],
            ),
            const SizedBox(height: 6),
            Text(context.t('last_sub'),
                style: theme.textTheme.bodyMedium
                    ?.copyWith(color: white.withValues(alpha: 0.95))),
            const SizedBox(height: 12),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                pill(Icons.flash_on, 'last_p1'),
                pill(Icons.assignment_turned_in, 'last_p2'),
                pill(Icons.replay_circle_filled, 'last_p3'),
                pill(Icons.timer, 'last_p4'),
              ],
            ),
            const SizedBox(height: 12),
            Container(
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                color: white,
                borderRadius: BorderRadius.circular(12),
              ),
              child: Row(
                children: [
                  const Icon(Icons.event_available,
                      color: Color(0xFFE6197C), size: 20),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(context.t('last_plan'),
                        style: theme.textTheme.bodySmall?.copyWith(
                            color: const Color(0xFF0A1442),
                            fontWeight: FontWeight.w700)),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Mock tests taken, topics read and practice accuracy; opens My progress.
class _ProgressStrip extends StatelessWidget {
  const _ProgressStrip();

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);
    final totalTopics =
        repo.subjects.values.fold(0, (sum, s) => sum + s.topics.length);
    final readTopics =
        repo.subjects.keys.fold(0, (sum, id) => sum + state.readCount(id));
    final attempted =
        state.practice.values.fold(0, (sum, p) => sum + p.attempted);
    final correct = state.practice.values.fold(0, (sum, p) => sum + p.correct);
    final accuracy =
        attempted == 0 ? '–' : '${(correct * 100 / attempted).round()}%';

    Widget tile(IconData icon, String value, String label, Color color) =>
        Expanded(
          child: Column(
            children: [
              Icon(icon, color: color),
              const SizedBox(height: 4),
              Text(value,
                  style: theme.textTheme.titleLarge
                      ?.copyWith(fontWeight: FontWeight.w700)),
              Text(label,
                  textAlign: TextAlign.center,
                  style: theme.textTheme.bodySmall),
            ],
          ),
        );

    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () =>
            Navigator.of(context).push(appRoute(const ProgressScreen())),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 8),
          child: Column(
            children: [
              Row(
                children: [
                  const SizedBox(width: 8),
                  Text(context.t('progress'),
                      style: theme.textTheme.titleSmall
                          ?.copyWith(fontWeight: FontWeight.w700)),
                  const Spacer(),
                  const Icon(Icons.chevron_right),
                ],
              ),
              const SizedBox(height: 10),
              Row(
                children: [
                  tile(
                      Icons.assignment_turned_in_outlined,
                      '${state.attempts.length}',
                      context.t('stat_mocks'),
                      const Color(0xFF1565C0)),
                  tile(Icons.menu_book_outlined, '$readTopics/$totalTopics',
                      context.t('stat_topics'), correctColor),
                  tile(Icons.track_changes, accuracy,
                      context.t('stat_accuracy'), const Color(0xFFEF6C00)),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Shortcuts at the top of the home screen. Unfinished tests come first (one
/// per paper, up to three, most recently saved first) and open straight back
/// where the learner left off. With none unfinished, a shortcut to the exam of
/// the most recent mock test is shown instead.
class _ContinueCard extends StatelessWidget {
  const _ContinueCard();

  static const _maxShown = 3;

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);

    final cards = <Widget>[];
    for (final s in state.sessions) {
      final exam = repo.examById(s.examId);
      if (exam == null) continue;
      cards.add(Card(
        color: const Color(0xFFFFE8D1),
        child: ListTile(
          leading: const Icon(Icons.play_circle_fill,
              size: 36, color: Color(0xFFE65100)),
          title: Text(
              Strings.format('resume_card', context.lang,
                  {'e': context.l(exam.shortName), 'n': s.setIndex + 1}),
              style: theme.textTheme.titleSmall
                  ?.copyWith(fontWeight: FontWeight.w800)),
          subtitle: Text(sessionProgress(context, s)),
          trailing: const Icon(Icons.chevron_right),
          onTap: () => resumeSession(context, s),
        ),
      ));
      if (cards.length == _maxShown) break;
    }
    if (cards.isNotEmpty) return Column(children: cards);

    if (state.attempts.isEmpty) return const SizedBox.shrink();
    final last = state.attempts.first;
    final exam = repo.examById(last.examId);
    if (exam == null) return const SizedBox.shrink();

    return Card(
      color: theme.colorScheme.secondaryContainer,
      child: ListTile(
        leading: const Icon(Icons.play_circle_fill, size: 36),
        title: Text('${context.t('continue')}: ${context.l(exam.shortName)}'),
        subtitle: Text(Strings.format('last_score', context.lang, {
          's': formatNumber(last.score),
          't': formatNumber(last.maxScore),
        })),
        trailing: const Icon(Icons.chevron_right),
        onTap: () =>
            Navigator.of(context).push(appRoute(ExamScreen(exam: exam))),
      ),
    );
  }
}

/// The Current affairs tile. It says when the daily capsule was last checked
/// (from the copy saved on the phone), or the bundled date before that.
class _CurrentAffairsTile extends StatefulWidget {
  const _CurrentAffairsTile({required this.staticDate});

  final LText staticDate;

  @override
  State<_CurrentAffairsTile> createState() => _CurrentAffairsTileState();
}

class _CurrentAffairsTileState extends State<_CurrentAffairsTile> {
  DateTime? _checked;

  @override
  void initState() {
    super.initState();
    NewsService.instance.cached().then((c) {
      if (mounted && c != null) setState(() => _checked = c.generatedAt);
    }, onError: (Object _) {});
  }

  @override
  Widget build(BuildContext context) {
    final lang = context.lang;
    final checked = _checked;
    return _CornerTile(
      icon: Icons.newspaper_outlined,
      color: const Color(0xFFE65100),
      title: context.t('ca_title'),
      subtitle: checked != null
          ? Strings.format(
              'ca_sub_live', lang, {'d': formatIndiaTime(checked, lang)})
          : Strings.format('ca_sub', lang, {'d': context.l(widget.staticDate)}),
      page: const CurrentAffairsScreen(),
    );
  }
}

class _CornerTile extends StatelessWidget {
  const _CornerTile({
    required this.icon,
    required this.color,
    required this.title,
    required this.subtitle,
    required this.page,
  });

  final IconData icon;
  final Color color;
  final String title;
  final String subtitle;
  final Widget page;

  @override
  Widget build(BuildContext context) => Card(
        child: ListTile(
          leading: Container(
            width: 46,
            height: 46,
            decoration: BoxDecoration(
              color: color.withValues(alpha: 0.13),
              borderRadius: BorderRadius.circular(12),
            ),
            child: Icon(icon, color: color, size: 26),
          ),
          title:
              Text(title, style: const TextStyle(fontWeight: FontWeight.w700)),
          subtitle: Text(subtitle),
          trailing: const Icon(Icons.chevron_right),
          onTap: () => Navigator.of(context).push(appRoute(page)),
        ),
      );
}

class _GroupTile extends StatelessWidget {
  const _GroupTile({required this.group, required this.count});

  final ExamGroup group;
  final int count;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    const white = Colors.white;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: group.gradient,
          borderRadius: BorderRadius.circular(18),
          boxShadow: [
            BoxShadow(
                color: group.color.withValues(alpha: 0.35),
                blurRadius: 12,
                offset: const Offset(0, 5)),
          ],
        ),
        child: Material(
          color: Colors.transparent,
          borderRadius: BorderRadius.circular(18),
          clipBehavior: Clip.antiAlias,
          child: InkWell(
            onTap: () => Navigator.of(context)
                .push(appRoute(CategoryScreen(group: group))),
            child: Stack(
              children: [
                // Large faded icon as a watermark.
                Positioned(
                  right: -12,
                  bottom: -18,
                  child: Icon(group.icon,
                      size: 110, color: white.withValues(alpha: 0.13)),
                ),
                Padding(
                  padding: const EdgeInsets.all(16),
                  child: Row(
                    children: [
                      Container(
                        width: 56,
                        height: 56,
                        decoration: BoxDecoration(
                          color: white.withValues(alpha: 0.22),
                          borderRadius: BorderRadius.circular(16),
                          border:
                              Border.all(color: white.withValues(alpha: 0.4)),
                        ),
                        child: Icon(group.icon, color: white, size: 30),
                      ),
                      const SizedBox(width: 14),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(context.t(group.titleKey),
                                style: theme.textTheme.titleMedium?.copyWith(
                                    color: white, fontWeight: FontWeight.w800)),
                            const SizedBox(height: 2),
                            Text(context.t(group.descKey),
                                style: theme.textTheme.bodySmall?.copyWith(
                                    color: white.withValues(alpha: 0.92))),
                            const SizedBox(height: 8),
                            Container(
                              padding: const EdgeInsets.symmetric(
                                  horizontal: 10, vertical: 3),
                              decoration: BoxDecoration(
                                color: white,
                                borderRadius: BorderRadius.circular(12),
                              ),
                              child: Text(
                                Strings.format(
                                    'n_exams', context.lang, {'n': count}),
                                style: theme.textTheme.labelMedium?.copyWith(
                                    color: group.color,
                                    fontWeight: FontWeight.w800),
                              ),
                            ),
                          ],
                        ),
                      ),
                      const Icon(Icons.chevron_right, color: white),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// A study tip that changes every day.
class _TipCard extends StatelessWidget {
  const _TipCard();

  static const _tipCount = 6;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final tip = context.t('tip_${DateTime.now().day % _tipCount}');
    return Card(
      color: theme.colorScheme.tertiaryContainer,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(Icons.lightbulb_outline,
                color: theme.colorScheme.onTertiaryContainer),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(context.t('tip_title'),
                      style: theme.textTheme.titleSmall?.copyWith(
                        fontWeight: FontWeight.w700,
                        color: theme.colorScheme.onTertiaryContainer,
                      )),
                  const SizedBox(height: 4),
                  Text(tip,
                      style: TextStyle(
                          color: theme.colorScheme.onTertiaryContainer)),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
