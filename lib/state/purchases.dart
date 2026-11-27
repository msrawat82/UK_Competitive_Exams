import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:in_app_purchase/in_app_purchase.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// What is free and what is paid.
///
/// Free: study notes, practice, the Daily Challenge and Sets 1–2 of every
/// paper. Paid (one-time Google Play purchases, set up in Play Console):
/// - `exam_<exam id>` (₹49): all 20 sets of every paper of that exam
/// - `all_access` (₹99): every exam
class AccessPolicy {
  static const freeSets = 2;
  static const allAccess = 'all_access';
  static const examPrice = '₹49';
  static const allAccessPrice = '₹99';

  static String examProduct(String examId) => 'exam_$examId';

  static bool isFreeSet(int setIndex) => setIndex < freeSets;
}

/// Developer options (such as unlocking every set) are shown in debug builds
/// and in builds made with `--dart-define=DEV_TOOLS=true`, which `./dev.sh
/// start` uses for the local web app. Store builds never have them.
const bool devToolsEnabled = kDebugMode || bool.fromEnvironment('DEV_TOOLS');

/// A purchase reported by the store.
class StorePurchase {
  const StorePurchase(this.productId,
      {required this.ok, this.pending = false, this.error});

  final String productId;

  /// Bought or restored and paid.
  final bool ok;
  final bool pending;
  final String? error;
}

/// The store connection; Google Play on Android, unavailable elsewhere.
abstract class BillingBackend {
  Future<bool> isAvailable();

  /// Localised prices for the given product ids (missing ids are not on sale).
  Future<Map<String, String>> prices(Set<String> productIds);

  Future<void> buy(String productId);

  Future<void> restore();

  Stream<List<StorePurchase>> get updates;
}

/// Used on the web preview and in tests: nothing can be bought.
class NoBilling implements BillingBackend {
  @override
  Future<bool> isAvailable() async => false;

  @override
  Future<Map<String, String>> prices(Set<String> productIds) async => const {};

  @override
  Future<void> buy(String productId) async {}

  @override
  Future<void> restore() async {}

  @override
  Stream<List<StorePurchase>> get updates => const Stream.empty();
}

/// Google Play Billing through the official in_app_purchase plugin.
class PlayBilling implements BillingBackend {
  final InAppPurchase _iap = InAppPurchase.instance;
  final Map<String, ProductDetails> _details = {};

  @override
  Future<bool> isAvailable() => _iap.isAvailable();

  @override
  Future<Map<String, String>> prices(Set<String> productIds) async {
    final response = await _iap.queryProductDetails(productIds);
    for (final d in response.productDetails) {
      _details[d.id] = d;
    }
    return {for (final d in response.productDetails) d.id: d.price};
  }

  @override
  Future<void> buy(String productId) async {
    var details = _details[productId];
    if (details == null) {
      await prices({productId});
      details = _details[productId];
    }
    if (details == null) {
      throw StateError('Product $productId is not available');
    }
    await _iap.buyNonConsumable(
        purchaseParam: PurchaseParam(productDetails: details));
  }

  @override
  Future<void> restore() => _iap.restorePurchases();

  @override
  Stream<List<StorePurchase>> get updates =>
      _iap.purchaseStream.asyncMap((list) async {
        final out = <StorePurchase>[];
        for (final p in list) {
          final ok = p.status == PurchaseStatus.purchased ||
              p.status == PurchaseStatus.restored;
          out.add(StorePurchase(
            p.productID,
            ok: ok,
            pending: p.status == PurchaseStatus.pending,
            error: p.status == PurchaseStatus.error
                ? (p.error?.message ?? 'error')
                : null,
          ));
          // Acknowledge the purchase so Google does not refund it after 3 days.
          if (p.pendingCompletePurchase) {
            await _iap.completePurchase(p);
          }
        }
        return out;
      });
}

/// Purchased products, saved on the device and re-checked with "Restore".
class PurchaseState extends ChangeNotifier {
  PurchaseState(this._backend,
      {this.storeTimeout = const Duration(seconds: 10)});

  /// How long to wait for Google Play before treating the store as missing.
  final Duration storeTimeout;
  bool _disposed = false;

  static const _ownedKey = 'owned_products';
  static const _devKey = 'dev_unlock_all';

  final BillingBackend _backend;
  final Set<String> _owned = {};
  final Map<String, String> _prices = {};
  StreamSubscription<List<StorePurchase>>? _sub;
  SharedPreferences? _prefs;

  bool storeAvailable = false;
  bool busy = false;
  String? lastError;

  Set<String> get owned => Set.unmodifiable(_owned);

  bool get hasAllAccess => _owned.contains(AccessPolicy.allAccess);

  bool ownsExam(String examId) =>
      hasAllAccess || _owned.contains(AccessPolicy.examProduct(examId));

  /// Developer builds only (see [devToolsEnabled]): open every set without
  /// buying. On by default in debug builds, off in the local web app.
  bool devUnlockAll = kDebugMode;

  void setDevUnlockAll(bool value) {
    if (!devToolsEnabled || value == devUnlockAll) return;
    devUnlockAll = value;
    _prefs?.setBool(_devKey, value);
    notifyListeners();
  }

  bool canOpenSet(String examId, int setIndex) =>
      (devToolsEnabled && devUnlockAll) ||
      AccessPolicy.isFreeSet(setIndex) ||
      ownsExam(examId);

  String priceOf(String productId, String fallback) =>
      _prices[productId] ?? fallback;

  /// Reads what was bought from the device, then connects to the store.
  /// The app passes `waitForStore: false` so the first screen never waits for
  /// Google Play, which can be slow, offline or missing; prices and the Buy
  /// buttons appear when the store answers.
  Future<void> load(
      {Iterable<String> examIds = const [], bool waitForStore = true}) async {
    try {
      _prefs = await SharedPreferences.getInstance();
      _owned.addAll(_prefs!.getStringList(_ownedKey) ?? const []);
      if (devToolsEnabled) {
        devUnlockAll = _prefs!.getBool(_devKey) ?? kDebugMode;
      }
    } catch (_) {
      // Storage unavailable.
    }
    try {
      _sub = _backend.updates.listen(_onUpdates);
    } catch (_) {
      // No purchase updates without a store.
    }
    final store = _connectStore(examIds);
    if (waitForStore) await store;
  }

  Future<void> _connectStore(Iterable<String> examIds) async {
    try {
      storeAvailable = await _backend.isAvailable().timeout(storeTimeout);
      if (storeAvailable) {
        _prices.addAll(await _backend.prices({
          AccessPolicy.allAccess,
          for (final id in examIds) AccessPolicy.examProduct(id),
        }).timeout(storeTimeout));
      }
    } catch (_) {
      storeAvailable = false;
    }
    if (!_disposed) notifyListeners();
  }

  void _onUpdates(List<StorePurchase> purchases) {
    var changed = false;
    for (final p in purchases) {
      if (p.ok) changed = _owned.add(p.productId) || changed;
      if (p.error != null) lastError = p.error;
    }
    busy = purchases.any((p) => p.pending);
    if (changed) _save();
    notifyListeners();
  }

  Future<void> buy(String productId) async {
    lastError = null;
    busy = true;
    notifyListeners();
    try {
      await _backend.buy(productId);
    } catch (e) {
      lastError = '$e';
      busy = false;
      notifyListeners();
    }
  }

  Future<void> restore() async {
    lastError = null;
    try {
      await _backend.restore();
    } catch (e) {
      lastError = '$e';
      notifyListeners();
    }
  }

  /// For tests and for granting access by hand.
  @visibleForTesting
  void grant(String productId) {
    if (_owned.add(productId)) {
      _save();
      notifyListeners();
    }
  }

  void _save() => _prefs?.setStringList(_ownedKey, _owned.toList());

  @override
  void dispose() {
    _disposed = true;
    _sub?.cancel();
    super.dispose();
  }
}

/// Makes [PurchaseState] available to every screen.
class PurchaseScope extends InheritedNotifier<PurchaseState> {
  const PurchaseScope(
      {super.key, required PurchaseState purchases, required super.child})
      : super(notifier: purchases);

  static PurchaseState of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<PurchaseScope>()!.notifier!;

  static PurchaseState read(BuildContext context) =>
      context.getInheritedWidgetOfExactType<PurchaseScope>()!.notifier!;
}

/// Picks Google Play on Android phones and [NoBilling] elsewhere.
BillingBackend defaultBilling() =>
    !kIsWeb && defaultTargetPlatform == TargetPlatform.android
        ? PlayBilling()
        : NoBilling();
