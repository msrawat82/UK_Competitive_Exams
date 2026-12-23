import 'dart:async';

import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/purchases.dart';

import 'test_helpers.dart';

/// A store that completes every purchase at once.
class FakeBilling implements BillingBackend {
  final _updates = StreamController<List<StorePurchase>>.broadcast();
  final bought = <String>[];

  @override
  Future<bool> isAvailable() async => true;

  @override
  Future<Map<String, String>> prices(Set<String> productIds) async => {
        for (final id in productIds)
          id: id == AccessPolicy.allAccess ? '₹99.00' : '₹49.00',
      };

  @override
  Future<void> buy(String productId) async {
    bought.add(productId);
    _updates.add([StorePurchase(productId, ok: true)]);
  }

  @override
  Future<void> restore() async {}

  @override
  Stream<List<StorePurchase>> get updates => _updates.stream;
}

void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));

  test('Sets 1–2 are free; an exam pack or all access unlocks the rest',
      () async {
    final purchases = PurchaseState(FakeBilling());
    await purchases.load(examIds: ['utet', 'ssc_gd']);
    purchases.setDevUnlockAll(false);
    expect(purchases.storeAvailable, isTrue);
    expect(purchases.priceOf(AccessPolicy.allAccess, '?'), '₹99.00');

    expect(purchases.canOpenSet('utet', 0), isTrue);
    expect(purchases.canOpenSet('utet', 1), isTrue);
    expect(purchases.canOpenSet('utet', 2), isFalse);

    await purchases.buy(AccessPolicy.examProduct('utet'));
    await Future<void>.delayed(Duration.zero);
    expect(purchases.canOpenSet('utet', 19), isTrue);
    expect(purchases.canOpenSet('ssc_gd', 2), isFalse);

    await purchases.buy(AccessPolicy.allAccess);
    await Future<void>.delayed(Duration.zero);
    expect(purchases.canOpenSet('ssc_gd', 19), isTrue);

    // Saved on the device.
    final again = PurchaseState(NoBilling());
    await again.load();
    expect(again.hasAllAccess, isTrue);

    // Test builds can open every set without buying; off to test the paywall.
    SharedPreferences.setMockInitialValues({});
    final dev = PurchaseState(NoBilling());
    await dev.load();
    expect(dev.devUnlockAll, isTrue);
    expect(dev.canOpenSet('utet', 19), isTrue);
    dev.setDevUnlockAll(false);
    expect(dev.canOpenSet('utet', 19), isFalse);
  });

  test('without a store nothing can be bought', () async {
    final purchases = PurchaseState(NoBilling());
    await purchases.load(examIds: ['utet']);
    purchases.setDevUnlockAll(false);
    expect(purchases.storeAvailable, isFalse);
    expect(
        purchases.priceOf(
            AccessPolicy.examProduct('utet'), AccessPolicy.examPrice),
        '₹49');
    expect(purchases.canOpenSet('utet', 2), isFalse);
  });

  testWidgets('a locked set opens the offer; buying unlocks it',
      (tester) async {
    final state = AppState();
    await state.load();
    state.toggleLang(); // English
    final billing = FakeBilling();
    final purchases = PurchaseState(billing);
    await purchases.load(examIds: ['uksssc_graduate']);
    purchases.setDevUnlockAll(false);
    await tester.pumpWidget(UkLearningApp(
        repo: loadRepoFromDisk(), state: state, purchases: purchases));
    await tester.pumpAndSettle();

    Future<void> tapText(String text) async {
      await tester.scrollUntilVisible(find.text(text), 300);
      await tester.pumpAndSettle();
      await tester.tap(find.text(text));
      await tester.pumpAndSettle();
    }

    await tapText('Uttarakhand State Exams');
    await tapText('UKSSSC Graduate Level (Group C)');
    await tester.tap(find.text('Mock Tests'));
    await tester.pumpAndSettle();
    expect(
        find.text('Sets 1–2 free · Sets 3–20 need unlocking'), findsOneWidget);

    await tester.tap(find.byTooltip('Set 3'));
    await tester.pumpAndSettle();
    expect(find.text('Unlock all sets for this exam'), findsWidgets);
    expect(find.text('Buy for ₹49.00'), findsOneWidget);
    // The second offer can start below the fold of the test window.
    expect(find.text('Buy for ₹99.00', skipOffstage: false), findsOneWidget);

    await tester.tap(find.text('Buy for ₹49.00'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(billing.bought, ['exam_uksssc_graduate']);
    expect(purchases.ownsExam('uksssc_graduate'), isTrue);
    await tester.pump(const Duration(seconds: 1));
    // The offer closes and Set 3 starts.
    expect(find.textContaining('Set 3'), findsWidgets);
    expect(find.text('Q 1/100'), findsOneWidget);
  });
}
