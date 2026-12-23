import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../state/purchases.dart';
import '../widgets/ui_helpers.dart';
import '../widgets/fit_text.dart';

/// Offer screen for Sets 3–20: one exam (₹49) or all exams (₹99).
/// Pops with `true` once the exam is unlocked.
class UnlockScreen extends StatefulWidget {
  const UnlockScreen({super.key, required this.exam});

  final Exam exam;

  /// Opens the offer and returns whether the exam is now unlocked.
  static Future<bool> open(BuildContext context, Exam exam) async {
    final result = await Navigator.of(context)
        .push<bool>(appRoute(UnlockScreen(exam: exam)));
    return result ?? false;
  }

  @override
  State<UnlockScreen> createState() => _UnlockScreenState();
}

class _UnlockScreenState extends State<UnlockScreen> {
  PurchaseState? _purchases;
  bool _closed = false;
  String? _shownError;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final purchases = PurchaseScope.of(context);
    if (!identical(purchases, _purchases)) {
      _purchases?.removeListener(_onChange);
      _purchases = purchases..addListener(_onChange);
    }
  }

  @override
  void dispose() {
    _purchases?.removeListener(_onChange);
    super.dispose();
  }

  void _onChange() {
    final purchases = _purchases!;
    if (!mounted || _closed) return;
    final lang = context.langRead;
    final messenger = ScaffoldMessenger.of(context);
    if (purchases.ownsExam(widget.exam.id)) {
      _closed = true;
      messenger.showSnackBar(
          SnackBar(content: Text(Strings.get('unlocked_msg', lang))));
      Navigator.of(context).pop(true);
    } else if (purchases.lastError != null &&
        purchases.lastError != _shownError) {
      _shownError = purchases.lastError;
      messenger.showSnackBar(SnackBar(
        content: Text(Strings.format(
            'purchase_failed', lang, {'e': purchases.lastError!})),
      ));
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final purchases = PurchaseScope.of(context);
    final repo = AppScope.repoOf(context);
    final examProduct = AccessPolicy.examProduct(widget.exam.id);

    Widget benefit(IconData icon, String key) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 5),
          child: Row(
            children: [
              Icon(icon, color: correctColor, size: 22),
              const SizedBox(width: 10),
              Expanded(
                  child:
                      Text(context.t(key), style: theme.textTheme.bodyLarge)),
            ],
          ),
        );

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('unlock_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
        children: [
          const Center(
            child: CircleAvatar(
              radius: 34,
              backgroundColor: Color(0xFFFFC107),
              child:
                  Icon(Icons.workspace_premium, color: Colors.white, size: 40),
            ),
          ),
          const SizedBox(height: 12),
          Text(context.t('unlock_title'),
              textAlign: TextAlign.center,
              style: theme.textTheme.headlineSmall),
          const SizedBox(height: 6),
          Text(context.t('unlock_sub'),
              textAlign: TextAlign.center, style: theme.textTheme.bodyMedium),
          const SizedBox(height: 16),
          benefit(Icons.layers, 'unlock_b1'),
          benefit(Icons.fact_check_outlined, 'unlock_b2'),
          benefit(Icons.all_inclusive, 'unlock_b3'),
          benefit(Icons.menu_book_outlined, 'unlock_b4'),
          const SizedBox(height: 16),
          _OfferCard(
            title: context.t('buy_exam_title'),
            subtitle: Strings.format('buy_exam_sub', lang,
                {'exam': context.l(widget.exam.shortName)}),
            price: purchases.priceOf(examProduct, AccessPolicy.examPrice),
            highlighted: false,
            enabled: purchases.storeAvailable && !purchases.busy,
            onBuy: () => purchases.buy(examProduct),
          ),
          const SizedBox(height: 10),
          _OfferCard(
            title: context.t('buy_all_title'),
            subtitle:
                Strings.format('buy_all_sub', lang, {'n': repo.exams.length}),
            price: purchases.priceOf(
                AccessPolicy.allAccess, AccessPolicy.allAccessPrice),
            highlighted: true,
            badge: context.t('best_value'),
            enabled: purchases.storeAvailable && !purchases.busy,
            onBuy: () => purchases.buy(AccessPolicy.allAccess),
          ),
          if (purchases.busy)
            const Padding(
                padding: EdgeInsets.only(top: 16),
                child: LinearProgressIndicator()),
          if (!purchases.storeAvailable)
            Padding(
              padding: const EdgeInsets.only(top: 16),
              child: Text(
                context.t('store_unavailable'),
                textAlign: TextAlign.center,
                style: theme.textTheme.bodySmall
                    ?.copyWith(color: theme.colorScheme.outline),
              ),
            ),
          const SizedBox(height: 8),
          Center(
            child: TextButton.icon(
              icon: const Icon(Icons.restore),
              label: Text(context.t('restore_purchases')),
              onPressed: purchases.storeAvailable ? purchases.restore : null,
            ),
          ),
        ],
      ),
    );
  }
}

class _OfferCard extends StatelessWidget {
  const _OfferCard({
    required this.title,
    required this.subtitle,
    required this.price,
    required this.highlighted,
    required this.enabled,
    required this.onBuy,
    this.badge,
  });

  final String title;
  final String subtitle;
  final String price;
  final bool highlighted;
  final bool enabled;
  final VoidCallback onBuy;
  final String? badge;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    return Card(
      elevation: highlighted ? 3 : 1,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(
            color: highlighted ? scheme.primary : scheme.outlineVariant,
            width: highlighted ? 2 : 1),
      ),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Expanded(
                    child: Text(title,
                        style: theme.textTheme.titleMedium
                            ?.copyWith(fontWeight: FontWeight.w700))),
                if (badge != null)
                  Container(
                    padding:
                        const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                    decoration: BoxDecoration(
                        color: scheme.primary,
                        borderRadius: BorderRadius.circular(10)),
                    child: Text(badge!,
                        style: TextStyle(
                            color: scheme.onPrimary,
                            fontSize: 12,
                            fontWeight: FontWeight.w600)),
                  ),
              ],
            ),
            const SizedBox(height: 4),
            Text(subtitle, style: theme.textTheme.bodyMedium),
            const SizedBox(height: 10),
            Row(
              children: [
                Text(price,
                    style: theme.textTheme.headlineSmall
                        ?.copyWith(fontWeight: FontWeight.w800)),
                const SizedBox(width: 12),
                Expanded(
                  child: Align(
                    alignment: Alignment.centerRight,
                    child: highlighted
                        ? FilledButton(
                            onPressed: enabled ? onBuy : null,
                            child: Text(
                                Strings.format(
                                    'buy_for', context.lang, {'p': price}),
                                textAlign: TextAlign.center),
                          )
                        : OutlinedButton(
                            onPressed: enabled ? onBuy : null,
                            child: Text(
                                Strings.format(
                                    'buy_for', context.lang, {'p': price}),
                                textAlign: TextAlign.center),
                          ),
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
