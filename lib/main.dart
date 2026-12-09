import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'cloud/cloud_service.dart';
import 'cloud/firebase_cloud.dart';
import 'cloud/notice_alerts.dart';
import 'data/content_repository.dart';
import 'data/news_service.dart';
import 'data/pyq.dart';
import 'screens/home_screen.dart';
import 'state/app_scope.dart';
import 'state/app_state.dart';
import 'state/purchases.dart';
import 'theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final repo = await ContentRepository.load(rootBundle);
  // Read the list of past papers now, so an exam screen knows at once whether
  // it has a Past Papers tab (it is a small file).
  try {
    await PyqStore.instance.index();
  } catch (_) {}
  final state = AppState();
  await state.load();
  final purchases = PurchaseState(defaultBilling());
  // Never wait for Google Play before showing the first screen.
  await purchases.load(
      examIds: repo.exams.map((e) => e.id), waitForStore: false);
  // Web job alerts follow the settings (Android uses push notifications).
  final alerts = NoticeAlerts(state);
  state.addListener(alerts.sync);
  runApp(UkLearningApp(repo: repo, state: state, purchases: purchases));
  // Warm up the daily news capsule; the screen shows the saved copy meanwhile.
  NewsService.instance = HttpNewsService();
  NewsService.instance.refresh().then((_) {}, onError: (Object _) {});
  // Online features start after the first frame so start-up stays fast; the
  // app works fully offline if this fails or Firebase is not configured.
  final cloud = await FirebaseCloud.start();
  if (cloud != null) {
    CloudService.instance = cloud;
    state.markOnline();
    if (state.alertsOn) {
      cloud
          .setTopics(alertTopics(state.followedExams))
          .catchError((Object _) {});
    }
  }
}

class UkLearningApp extends StatelessWidget {
  UkLearningApp(
      {super.key,
      required this.repo,
      required this.state,
      PurchaseState? purchases})
      : purchases = purchases ?? PurchaseState(NoBilling());

  final ContentRepository repo;
  final AppState state;
  final PurchaseState purchases;

  @override
  Widget build(BuildContext context) {
    return AppScope(
      state: state,
      repo: repo,
      child: PurchaseScope(
        purchases: purchases,
        child: Builder(
          builder: (context) => MaterialApp(
            title: context.t('app_title'),
            debugShowCheckedModeBanner: false,
            theme: buildTheme(Brightness.light),
            darkTheme: buildTheme(Brightness.dark),
            home: const HomeScreen(),
          ),
        ),
      ),
    );
  }
}
