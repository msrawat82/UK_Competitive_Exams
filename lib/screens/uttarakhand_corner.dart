import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

import '../data/extras.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/ui_helpers.dart';
import 'news_section.dart';
import 'practice_screen.dart';
import '../widgets/fit_text.dart';

/// Opens [url] in the phone's browser; shows the address if that fails.
Future<void> openOfficialLink(BuildContext context, String url) async {
  final messenger = ScaffoldMessenger.of(context);
  final lang = context.langRead;
  var ok = false;
  try {
    ok = await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication);
  } catch (_) {
    ok = false;
  }
  if (!ok) {
    messenger.showSnackBar(SnackBar(
        content: Text(Strings.format('link_failed', lang, {'u': url}))));
  }
}

IconData _iconFor(String kind) => switch (kind) {
      'notices' || 'utet' => Icons.campaign_outlined,
      'papers' => Icons.description_outlined,
      'keys' => Icons.key_outlined,
      'syllabus' => Icons.list_alt,
      'results' => Icons.emoji_events_outlined,
      'calendar' => Icons.event_outlined,
      'admit' => Icons.badge_outlined,
      'apply' => Icons.edit_note,
      'rrbs' => Icons.train_outlined,
      'archive' => Icons.inventory_2_outlined,
      _ => Icons.public,
    };

/// One recruiting body with buttons for its official pages.
class BodyLinksCard extends StatelessWidget {
  const BodyLinksCard({super.key, required this.body});

  final RecruitingBody body;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 10),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(context.l(body.name),
                style: theme.textTheme.titleSmall
                    ?.copyWith(fontWeight: FontWeight.w800)),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final l in body.links)
                  ActionChip(
                    avatar: Icon(_iconFor(l.kind),
                        size: 18, color: theme.colorScheme.primary),
                    label: Text(context.l(l.label)),
                    onPressed: () => openOfficialLink(context, l.url),
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

/// Official recruitment notifications, old papers, answer keys and syllabus
/// pages of every body whose exams the app covers.
class OfficialLinksScreen extends StatelessWidget {
  const OfficialLinksScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final links = AppScope.repoOf(context).officialLinks;
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('links_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          Card(
            color: const Color(0xFFE8F0FF),
            child: Padding(
              padding: const EdgeInsets.all(14),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Icon(Icons.verified_outlined, color: Brand.blue),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(Strings.format('links_intro', context.lang,
                        {'d': context.l(links.checked)})),
                  ),
                ],
              ),
            ),
          ),
          for (final b in links.bodies) BodyLinksCard(body: b),
          const SizedBox(height: 8),
          Text(context.t('links_note'),
              style: theme.textTheme.bodySmall
                  ?.copyWith(color: theme.colorScheme.outline)),
        ],
      ),
    );
  }
}

/// Today's headlines and the daily sections (who's who, landmark events, economy
/// & schemes, events/pilgrimage/governance), all refreshed every night, with a
/// quiz. Before the first download the bundled hand-checked copy is shown.
class CurrentAffairsScreen extends StatefulWidget {
  const CurrentAffairsScreen({super.key, this.now});

  /// For tests: the current time.
  final DateTime Function()? now;

  @override
  State<CurrentAffairsScreen> createState() => _CurrentAffairsScreenState();
}

class _CurrentAffairsScreenState extends State<CurrentAffairsScreen> {
  final NewsLoader _loader = NewsLoader();

  /// The hand-checked capsule that ships with the app, shown until the first
  /// daily copy has been downloaded.
  Widget _bundledSections(
      BuildContext context, CurrentAffairs ca, ThemeData theme) {
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      SectionHeader(context.t('news_curated')),
      Text(Strings.format('ca_intro', context.lang, {'d': context.l(ca.asOf)})),
      for (final (title, items) in ca.sections) ...[
        SectionHeader(context.l(title)),
        Card(
          child: Column(children: [
            for (final (date, text) in items)
              ListTile(
                dense: true,
                leading: Container(
                  width: 74,
                  padding:
                      const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
                  decoration: BoxDecoration(
                    color: const Color(0xFFFFF0DC),
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Text(context.l(date),
                      textAlign: TextAlign.center,
                      style: theme.textTheme.labelSmall?.copyWith(
                          fontWeight: FontWeight.w700,
                          color: const Color(0xFFB34700))),
                ),
                title: Text(context.l(text)),
              ),
          ]),
        ),
      ],
    ]);
  }

  @override
  void initState() {
    super.initState();
    _loader.load();
  }

  @override
  void dispose() {
    _loader.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final ca = repo.currentAffairs;
    final theme = Theme.of(context);
    final questions =
        repo.questions.where((q) => q.area == 'u_current').toList();

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('ca_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
        children: [
          LiveNewsSection(loader: _loader, now: widget.now),
          ListenableBuilder(
            listenable: _loader,
            builder: (context, _) {
              final live = _loader.capsule;
              if (live != null && live.hasDaily) {
                return DailyFactsSection(capsule: live);
              }
              return _bundledSections(context, ca, theme);
            },
          ),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
          child: FilledButton.icon(
            icon: const Icon(Icons.quiz_outlined),
            label: Text(Strings.format(
                'ca_quiz', context.lang, {'n': questions.length})),
            onPressed: questions.isEmpty
                ? null
                : () => Navigator.of(context).push(appRoute(
                      PracticeScreen.custom(
                        questions: List.of(questions)..shuffle(),
                        mode: PracticeMode.topic,
                        title: Strings.both('ca_title'),
                      ),
                    )),
          ),
        ),
      ),
    );
  }
}
