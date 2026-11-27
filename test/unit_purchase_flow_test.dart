import 'dart:async';

import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/state/purchases.dart';

/// A store whose behaviour each test controls.
class ScriptedBilling implements BillingBackend {
  final updatesController = StreamController<List<StorePurchase>>.broadcast();
  bool available = true;
  bool pricesThrow = false;
  bool buyThrows = false;
  bool restoreThrows = false;
  final bought = <String>[];
  int restores = 0;

  @override
  Future<bool> isAvailable() async => available;

  @override
  Future<Map<String, String>> prices(Set<String> ids) async {
    if (pricesThrow) throw StateError('no prices');
    return {for (final id in ids) id: '₹${id == 'all_access' ? 99 : 49}'};
  }

  @override
  Future<void> buy(String productId) async {
    if (buyThrows) throw StateError('store refused');
    bought.add(productId);
  }

  @override
  Future<void> restore() async {
    restores++;
    if (restoreThrows) throw StateError('restore failed');
  }

  @override
  Stream<List<StorePurchase>> get updates => updatesController.stream;

  void send(List<StorePurchase> list) => updatesController.add(list);
}

void main() {
  startupTests();
  setUp(() => SharedPreferences.setMockInitialValues({}));

  Future<(PurchaseState, ScriptedBilling)> open(
      {void Function(ScriptedBilling)? tweak}) async {
    final store = ScriptedBilling();
    tweak?.call(store);
    final p = PurchaseState(store);
    await p.load(examIds: ['utet', 'ssc_gd']);
    p.setDevUnlockAll(false); // test builds default to everything open
    return (p, store);
  }

  Future<void> settle() => Future<void>.delayed(Duration.zero);

  group('buying', () {
    test('a pending purchase keeps the screen busy and unlocks nothing',
        () async {
      final (p, store) = await open();
      await p.buy('exam_utet');
      expect(p.busy, isTrue);
      store.send([const StorePurchase('exam_utet', ok: false, pending: true)]);
      await settle();
      expect(p.busy, isTrue);
      expect(p.canOpenSet('utet', 5), isFalse);
      store.send([const StorePurchase('exam_utet', ok: true)]);
      await settle();
      expect(p.busy, isFalse);
      expect(p.canOpenSet('utet', 5), isTrue);
    });

    test('cancelling the store dialog stops the spinner and shows no error',
        () async {
      final (p, store) = await open();
      await p.buy('exam_utet');
      store.send([const StorePurchase('exam_utet', ok: false)]);
      await settle();
      expect(p.busy, isFalse);
      expect(p.lastError, isNull);
      expect(p.canOpenSet('utet', 5), isFalse);
    });

    test('a store error is reported and nothing is unlocked', () async {
      final (p, store) = await open();
      await p.buy('exam_utet');
      store.send([
        const StorePurchase('exam_utet', ok: false, error: 'card declined')
      ]);
      await settle();
      expect(p.lastError, 'card declined');
      expect(p.busy, isFalse);
      expect(p.ownsExam('utet'), isFalse);
    });

    test('buy that throws is reported and the screen is not stuck busy',
        () async {
      final (p, _) = await open(tweak: (s) => s.buyThrows = true);
      await p.buy('exam_utet');
      expect(p.lastError, contains('store refused'));
      expect(p.busy, isFalse);
    });

    test('the error from a failed try is cleared on the next try', () async {
      final (p, store) = await open(tweak: (s) => s.buyThrows = true);
      await p.buy('exam_utet');
      expect(p.lastError, isNotNull);
      store.buyThrows = false;
      await p.buy('exam_utet');
      expect(p.lastError, isNull);
    });

    test('buying the same exam twice does not duplicate or break anything',
        () async {
      final (p, store) = await open();
      store.send([const StorePurchase('exam_utet', ok: true)]);
      store.send([const StorePurchase('exam_utet', ok: true)]);
      await settle();
      expect(p.owned, {'exam_utet'});
    });
  });

  group('access rules', () {
    test('one exam pack opens only that exam; all-access opens every exam',
        () async {
      final (p, store) = await open();
      store.send([const StorePurchase('exam_utet', ok: true)]);
      await settle();
      expect(p.ownsExam('utet'), isTrue);
      expect(p.ownsExam('ssc_gd'), isFalse);
      expect(p.hasAllAccess, isFalse);
      store.send([const StorePurchase('all_access', ok: true)]);
      await settle();
      expect(p.hasAllAccess, isTrue);
      expect(p.ownsExam('ssc_gd'), isTrue);
      expect(p.ownsExam('any_future_exam'), isTrue);
    });

    test('free sets stay open without any purchase (boundary index 1/2)',
        () async {
      final (p, _) = await open();
      expect(p.canOpenSet('utet', 0), isTrue);
      expect(p.canOpenSet('utet', 1), isTrue);
      expect(p.canOpenSet('utet', 2), isFalse);
      expect(p.canOpenSet('utet', 19), isFalse);
    });

    test('an unknown product id grants nothing for any real exam', () async {
      final (p, store) = await open();
      store.send([const StorePurchase('exam_unknown', ok: true)]);
      await settle();
      expect(p.ownsExam('utet'), isFalse);
      expect(p.hasAllAccess, isFalse);
    });

    test('the developer switch opens every set and can be turned off again',
        () async {
      final store = ScriptedBilling();
      final p = PurchaseState(store);
      await p.load();
      expect(devToolsEnabled, isTrue); // tests run as a debug build
      expect(p.devUnlockAll, isTrue);
      expect(p.canOpenSet('utet', 19), isTrue);
      p.setDevUnlockAll(false);
      expect(p.canOpenSet('utet', 19), isFalse);
      p.setDevUnlockAll(true);
      expect(p.canOpenSet('utet', 19), isTrue);
    });

    test('the developer switch choice is remembered', () async {
      final store = ScriptedBilling();
      final p = PurchaseState(store);
      await p.load();
      p.setDevUnlockAll(false);
      final again = PurchaseState(ScriptedBilling());
      await again.load();
      expect(again.devUnlockAll, isFalse);
    });
  });

  group('persistence, restore and an unavailable store', () {
    test('purchases survive a restart', () async {
      final (p, store) = await open();
      store.send([const StorePurchase('all_access', ok: true)]);
      await settle();
      final again = PurchaseState(ScriptedBilling());
      await again.load();
      expect(again.hasAllAccess, isTrue);
    });

    test('restore asks the store; a failing restore is reported', () async {
      final (p, store) = await open();
      await p.restore();
      expect(store.restores, 1);
      store.restoreThrows = true;
      await p.restore();
      expect(p.lastError, contains('restore failed'));
    });

    test('a restored purchase unlocks like a new one', () async {
      final (p, store) = await open();
      await p.restore();
      store.send([const StorePurchase('exam_ssc_gd', ok: true)]);
      await settle();
      expect(p.canOpenSet('ssc_gd', 10), isTrue);
    });

    test('no store: free sets work, buying does nothing and does not crash',
        () async {
      final p = PurchaseState(NoBilling());
      await p.load(examIds: ['utet']);
      p.setDevUnlockAll(false);
      expect(p.storeAvailable, isFalse);
      expect(p.canOpenSet('utet', 1), isTrue);
      expect(p.canOpenSet('utet', 2), isFalse);
      await p.buy('exam_utet');
      await p.restore();
      expect(p.owned, isEmpty);
    });

    test('a store that fails while loading prices counts as unavailable',
        () async {
      final (p, _) = await open(tweak: (s) => s.pricesThrow = true);
      expect(p.storeAvailable, isFalse);
      expect(p.priceOf('exam_utet', 'fallback ₹49'), 'fallback ₹49');
    });

    test('a damaged saved list of purchases is ignored', () async {
      SharedPreferences.setMockInitialValues({'owned_products': 'oops'});
      final p = PurchaseState(ScriptedBilling());
      await p.load();
      expect(p.owned, isEmpty);
    });

    test('store prices replace the fallback price; missing ones keep it',
        () async {
      final (p, _) = await open();
      expect(p.priceOf('all_access', 'fallback'), '₹99');
      expect(p.priceOf('exam_missing', 'fallback'), 'fallback');
    });
  });
}

/// A store that never answers (Google Play stuck, offline, or missing).
class HangingBilling extends ScriptedBilling {
  @override
  Future<bool> isAvailable() => Completer<bool>().future;
}

void startupTests() {
  group('start-up never waits for the store', () {
    test('load(waitForStore: false) returns at once even if the store hangs',
        () async {
      SharedPreferences.setMockInitialValues({});
      final p = PurchaseState(HangingBilling());
      await p.load(examIds: ['utet'], waitForStore: false).timeout(
          const Duration(seconds: 2),
          onTimeout: () => fail('start-up waited for the store'));
      expect(p.storeAvailable, isFalse);
      expect(p.canOpenSet('utet', 1), isTrue); // free sets work meanwhile
    });

    test('even when waiting, a stuck store gives up after the timeout',
        () async {
      SharedPreferences.setMockInitialValues({});
      final p = PurchaseState(HangingBilling(),
          storeTimeout: const Duration(milliseconds: 50));
      await p.load(examIds: ['utet']).timeout(const Duration(seconds: 2),
          onTimeout: () => fail('load never finished'));
      expect(p.storeAvailable, isFalse);
    });

    test('a store that answers late is picked up and listeners are told',
        () async {
      SharedPreferences.setMockInitialValues({});
      final store = ScriptedBilling();
      final p = PurchaseState(store);
      var told = 0;
      p.addListener(() => told++);
      await p.load(examIds: ['utet'], waitForStore: false);
      await Future<void>.delayed(const Duration(milliseconds: 20));
      expect(p.storeAvailable, isTrue);
      expect(p.priceOf('all_access', '?'), '₹99');
      expect(told, greaterThan(0));
    });
  });
}
