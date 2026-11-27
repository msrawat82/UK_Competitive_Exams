import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/cloud/cloud_service.dart';
import 'package:uk_learning_app/cloud/firebase_cloud.dart';
import 'package:uk_learning_app/data/content_repository.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/data/news_service.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/mock_test_screen.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/purchases.dart';
import 'package:uk_learning_app/widgets/option_tile.dart';

/// System tests that run on a real Android device or emulator:
///   flutter test integration_test/app_test.dart -d emulator-5554
///
/// They use the real screens, the real bundled content, the real on-device
/// storage and the real Android plugins. Online features are replaced by a
/// fake so that no test score is written to the live leaderboard; a separate
/// read-only test checks the real Firebase connection.
void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  Future<(ContentRepository, AppState)> boot({bool clear = true}) async {
    if (clear) {
      final prefs = await SharedPreferences.getInstance();
      await prefs.clear();
    }
    final repo = await ContentRepository.load(rootBundle);
    final state = AppState();
    await state.load();
    return (repo, state);
  }

  Future<void> start(WidgetTester tester, ContentRepository repo,
      AppState state, PurchaseState purchases) async {
    await tester.pumpWidget(
        UkLearningApp(repo: repo, state: state, purchases: purchases));
    await tester.pumpAndSettle();
  }

  Future<void> reveal(WidgetTester tester, Finder f) async {
    for (var i = 0; i < 60 && f.evaluate().isEmpty; i++) {
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -300));
      await tester.pumpAndSettle();
    }
    expect(f, findsWidgets);
    await tester.ensureVisible(f.first);
    await tester.pumpAndSettle();
  }

  Future<void> tapText(WidgetTester tester, String text) async {
    await reveal(tester, find.text(text));
    await tester.tap(find.text(text).first);
    await tester.pumpAndSettle();
  }

  testWidgets('cold start: Hindi first, switches to English and back',
      (tester) async {
    final (repo, state) = await boot();
    final purchases = PurchaseState(defaultBilling());
    await purchases.load(examIds: repo.exams.map((e) => e.id));
    await start(tester, repo, state, purchases);

    expect(state.lang, AppLang.hi);
    expect(find.text('उत्तराखंड परीक्षा साथी'), findsWidgets);
    expect(repo.exams.length, greaterThan(20));
    expect(repo.questions.length, greaterThan(11000));

    await tester.tap(find.text('English'));
    await tester.pumpAndSettle();
    expect(find.text('One app for every Uttarakhand exam'), findsOneWidget);
    state.toggleLang();
    await tester.pumpAndSettle();
    expect(state.lang, AppLang.hi);
    expect(find.text('उत्तराखंड की हर परीक्षा के लिए एक ऐप'), findsOneWidget);
  });

  testWidgets('a whole mock test on the device is saved and survives a restart',
      (tester) async {
    final (repo, state) = await boot();
    state.setLang(AppLang.en);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await start(tester, repo, state, purchases);

    await tapText(tester, 'Uttarakhand State Exams');
    await tapText(tester, 'UKSSSC Graduate Level (Group C)');
    await tapText(tester, 'Mock Tests');
    await tapText(tester, 'Start Set 1');
    expect(find.text('Q 1/100'), findsOneWidget);

    // Answer five questions with the first option, then submit.
    for (var i = 0; i < 5; i++) {
      await tester.tap(find.byType(OptionTile).first);
      await tester.pump();
      await tester.tap(find.widgetWithText(FilledButton, 'Next'));
      await tester.pumpAndSettle();
    }
    await tester.tap(find.byTooltip('Question palette'));
    await tester.pumpAndSettle();
    await tester.tap(find.descendant(
        of: find.byType(Drawer), matching: find.text('Submit')));
    await tester.pumpAndSettle();
    expect(find.textContaining('Answered: 5'), findsOneWidget);
    await tester.tap(find.descendant(
        of: find.byType(AlertDialog),
        matching: find.widgetWithText(FilledButton, 'Submit')));
    await tester.pumpAndSettle();

    expect(find.byType(ResultScreen), findsOneWidget);
    expect(state.attempts, hasLength(1));
    final a = state.attempts.first;
    expect(a.correct + a.wrong, 5);
    expect(a.unanswered, 95);
    expect(a.setIndex, 0);

    // "Restart": a new AppState reads what was saved on the device.
    final again = AppState();
    await again.load();
    expect(again.attempts, hasLength(1));
    expect(again.attempts.first.correct, a.correct);
    expect(again.mistakes.length, a.wrong);
    expect(again.seenQuestions.length, 5);
  });

  testWidgets('settings: language, developer unlock and reset', (tester) async {
    final (repo, state) = await boot();
    state.setLang(AppLang.en);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await start(tester, repo, state, purchases);

    await tester.tap(find.byTooltip('Settings & about'));
    await tester.pumpAndSettle();
    expect(find.text('Notifications'), findsOneWidget);
    await reveal(tester, find.text('Developer: unlock all sets'));
    expect(purchases.canOpenSet('utet', 19), isTrue); // debug build default
    await tester
        .tap(find.widgetWithText(SwitchListTile, 'Developer: unlock all sets'));
    await tester.pumpAndSettle();
    expect(purchases.canOpenSet('utet', 19), isFalse);
    expect(purchases.canOpenSet('utet', 1), isTrue);
  });

  testWidgets('every exam page opens on the device without errors',
      (tester) async {
    final (repo, state) = await boot();
    state.setLang(AppLang.en);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await start(tester, repo, state, purchases);
    final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
    for (final e in repo.exams) {
      nav.push(appRoute(ExamScreen(exam: e)));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull, reason: e.id);
      nav.pop();
      await tester.pumpAndSettle();
    }
    expect(tester.takeException(), isNull);
  });

  testWidgets('real Firebase: sign-in, read-only queries, notifications',
      (tester) async {
    final cloud = await FirebaseCloud.start();
    expect(cloud, isNotNull, reason: 'Firebase failed to start on the device');
    CloudService.instance = cloud!;

    // Reads only: nothing is written to the live leaderboard.
    final notices = await cloud.notices();
    expect(notices, isA<List<Notice>>());
    expect(await cloud.currentRank('integration_test__never_used__s0'), isNull);

    // Android 13+ asks for permission; the test run grants it with adb first.
    final allowed = await cloud.enableNotifications();
    expect(allowed, isTrue,
        reason: 'run: adb shell pm grant in.ukexamprep.uk_learning_app '
            'android.permission.POST_NOTIFICATIONS');
    await cloud.setTopics({'all', 'exam_utet'});
    await cloud.setTopics({}); // leave no subscriptions behind
  });

  testWidgets('the live daily news capsule downloads and is fresh',
      (tester) async {
    // Read-only. Also a canary: if the nightly job stopped, this fails after 3 days.
    final capsule = await HttpNewsService().refresh(force: true);
    expect(capsule.isEmpty, isFalse);
    final stateCount =
        capsule.state.values.fold<int>(0, (a, l) => a + l.length);
    expect(stateCount, greaterThanOrEqualTo(4));
    for (final list in [...capsule.state.values, ...capsule.national.values]) {
      for (final item in list) {
        expect(item.url, startsWith('https://'));
        expect(item.title, isNotEmpty);
      }
    }
    expect(capsule.hasDaily, isTrue, reason: 'The daily sections are missing');
    expect(capsule.whosWho.length, greaterThanOrEqualTo(2));
    expect(capsule.sections.length, 3);
    final age = DateTime.now().toUtc().difference(capsule.generatedAt);
    expect(age, lessThan(const Duration(days: 3)),
        reason:
            'The nightly news job has not published for ${age.inDays} days');
  });

  testWidgets('a partly answered test is saved, survives a restart and resumes',
      (tester) async {
    final (repo, state) = await boot();
    state.setLang(AppLang.en);
    final purchases = PurchaseState(NoBilling());
    await purchases.load();
    await start(tester, repo, state, purchases);

    await tapText(tester, 'Uttarakhand State Exams');
    await tapText(tester, 'UKSSSC Graduate Level (Group C)');
    await tapText(tester, 'Mock Tests');
    await tapText(tester, 'Start Set 1');
    for (var i = 0; i < 3; i++) {
      await tester.tap(find.byType(OptionTile).first);
      await tester.pump();
      await tester.tap(find.widgetWithText(FilledButton, 'Next'));
      await tester.pumpAndSettle();
    }
    expect(find.text('Q 4/100'), findsOneWidget);

    // Leave with "Save and leave".
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Save and leave'));
    await tester.pumpAndSettle();
    expect(find.byType(MockTestScreen), findsNothing);

    // "Restart": a new AppState reads what is on the device.
    final again = AppState();
    await again.load();
    expect(again.sessions, hasLength(1));
    expect(again.sessions.single.answers.length, 3);
    expect(again.sessions.single.index, 3);

    // The exam page highlights it and offers Resume.
    await reveal(tester, find.text('Resume Set 1'));
    await tester.tap(find.text('Resume Set 1'));
    await tester.pumpAndSettle();
    expect(find.text('Q 4/100'), findsOneWidget);
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Discard'));
    await tester.pumpAndSettle();
    expect(state.sessions, isEmpty);
  });
}
