import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';

import '../cloud/browser_notifications.dart' as browser;
import '../app_version.dart';
import '../theme.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../state/purchases.dart';
import '../widgets/reset_dialog.dart';
import '../widgets/ui_helpers.dart';
import 'online_screens.dart';
import '../widgets/fit_text.dart';

/// Disclaimer and official sources. Google Play requires apps that present
/// government-related information to state they are not a government app and
/// to link the official sources.
class AboutScreen extends StatelessWidget {
  const AboutScreen({super.key});

  static const _sources = [
    ('UKSSSC', 'https://sssc.uk.gov.in'),
    ('UKPSC', 'https://psc.uk.gov.in'),
    ('UTET / UBSE', 'https://ukutet.com'),
    ('Indian Army (Agniveer)', 'https://joinindianarmy.nic.in'),
    ('ITBP', 'https://recruitment.itbpolice.nic.in'),
    ('SSB', 'https://ssbrectt.gov.in'),
    ('SSC', 'https://ssc.gov.in'),
    ('Indian Railways (RRB)', 'https://indianrailways.gov.in'),
  ];

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: FitText(context.t('about')),
          actions: const [PageLangToggle(), HomeButton()]),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 32),
        children: [
          SectionHeader(context.t('app_language')),
          Wrap(
            spacing: 8,
            children: [
              ChoiceChip(
                label: const Text('हिंदी'),
                selected: AppScope.stateOf(context).lang == AppLang.hi,
                onSelected: (_) => AppScope.read(context).setLang(AppLang.hi),
              ),
              ChoiceChip(
                label: const Text('English'),
                selected: AppScope.stateOf(context).lang == AppLang.en,
                onSelected: (_) => AppScope.read(context).setLang(AppLang.en),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Text(context.t('app_language_note'),
              style: theme.textTheme.bodySmall),
          SectionHeader(context.t('notif_title')),
          const _NotificationSettings(),
          SectionHeader(context.t('purchases')),
          Builder(builder: (context) {
            final purchases = PurchaseScope.of(context);
            final exams =
                purchases.owned.where((p) => p.startsWith('exam_')).length;
            return Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  purchases.hasAllAccess
                      ? context.t('owned_all_access')
                      : exams > 0
                          ? Strings.format(
                              'owned_n_exams', context.lang, {'n': exams})
                          : context.t('owned_none'),
                  style: theme.textTheme.bodyMedium,
                ),
                if (!purchases.storeAvailable)
                  Text(context.t('store_unavailable'),
                      style: theme.textTheme.bodySmall),
                TextButton.icon(
                  icon: const Icon(Icons.restore),
                  label: Text(context.t('restore_purchases')),
                  onPressed:
                      purchases.storeAvailable ? purchases.restore : null,
                ),
              ],
            );
          }),
          if (devToolsEnabled) ...[
            const SectionHeader('Developer'),
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              secondary: const Icon(Icons.lock_open_outlined),
              title: const Text('Developer: unlock all sets'),
              subtitle: const Text(
                  'Opens all 20 sets of every exam without buying. Only in '
                  'developer builds. Turn off to test the paywall.'),
              value: PurchaseScope.of(context).devUnlockAll,
              onChanged: PurchaseScope.read(context).setDevUnlockAll,
            ),
          ],
          SectionHeader(context.t('reset_all')),
          Text(context.t('reset_all_body'), style: theme.textTheme.bodySmall),
          const SizedBox(height: 8),
          const Align(alignment: Alignment.centerLeft, child: ResetAllButton()),
          SectionHeader(context.t('disclaimer_title')),
          Text(context.t('disclaimer'), style: theme.textTheme.bodyLarge),
          SectionHeader(context.t('content_note_title')),
          Text(context.t('content_note'), style: theme.textTheme.bodyLarge),
          SectionHeader(context.t('sources')),
          for (final (name, url) in _sources)
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(Icons.public),
              title: Text(name),
              subtitle: SelectableText(url),
            ),
          SectionHeader(context.t('copyright_title')),
          Text(context.t('property_note'), style: theme.textTheme.bodyLarge),
          const SizedBox(height: 8),
          Text(context.t('copyright'), style: theme.textTheme.bodyLarge),
          const SizedBox(height: 16),
          Text('${context.t('version')} $appVersion',
              style: theme.textTheme.bodySmall),
        ],
      ),
    );
  }
}

/// "Allow notifications": the same switch as on the Job alerts page.
class _NotificationSettings extends StatelessWidget {
  const _NotificationSettings();

  void _sendTest(BuildContext context) {
    final lang = context.langRead;
    if (browser.browserNotificationPermission != 'granted') {
      ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(Strings.get('alerts_denied_web', lang))));
      return;
    }
    browser.showBrowserNotification(
        Strings.get('app_title', lang), Strings.get('notif_test_body', lang));
  }

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final theme = Theme.of(context);
    final unsupported = kIsWeb && !browser.browserNotificationsSupported;
    final subtitle = !state.online
        ? 'notif_offline'
        : unsupported
            ? 'notif_unsupported'
            : kIsWeb
                ? 'notif_allow_web'
                : 'notif_allow_app';
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        SwitchListTile(
          contentPadding: EdgeInsets.zero,
          secondary: const Icon(Icons.notifications_active_outlined),
          title: Text(context.t('notif_allow')),
          subtitle: Text(context.t(subtitle), style: theme.textTheme.bodySmall),
          value: state.alertsOn,
          onChanged: !state.online || unsupported
              ? null
              : (on) => setJobAlerts(context, on),
        ),
        if (state.online && state.alertsOn)
          Wrap(spacing: 8, children: [
            TextButton.icon(
              icon: const Icon(Icons.checklist),
              label: Text(context.t('notif_choose_exams')),
              onPressed: () =>
                  Navigator.of(context).push(appRoute(const AlertsScreen())),
            ),
            if (kIsWeb)
              TextButton.icon(
                icon: const Icon(Icons.notifications_outlined),
                label: Text(context.t('notif_test')),
                onPressed: () => _sendTest(context),
              ),
          ]),
      ],
    );
  }
}
