import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/cloud/cloud_service.dart';
import 'package:uk_learning_app/cloud/notice_alerts.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/about_screen.dart';
import 'package:uk_learning_app/screens/online_screens.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/state/purchases.dart';

import 'test_helpers.dart';

/// Pretends to be Firebase: keeps boards and topics in memory.
class FakeCloud implements CloudService {
  final boards = <String, Map<String, double>>{};
  Set<String> topics = {};
  bool permission = true;

  @override
  bool get available => true;

  @override
  Future<RankResult> submitScore({
    required String boardId,
    required String name,
    required double score,
    required double maxScore,
    required int seconds,
  }) async {
    final board = boards.putIfAbsent(boardId, () => {'a': 90, 'b': 40});
    final first = !board.containsKey('me');
    board.putIfAbsent('me', () => score);
    final mine = board['me']!;
    return RankResult(
      rank: board.values.where((s) => s > mine).length + 1,
      total: board.length,
      myScore: mine,
      firstAttempt: first,
      top: [
        for (final e in board.entries)
          LeaderEntry(
              name: e.key, score: e.value, seconds: 60, isMe: e.key == 'me'),
      ],
    );
  }

  @override
  Future<RankResult?> currentRank(String boardId) async {
    final board = boards[boardId];
    if (board == null || !board.containsKey('me')) return null;
    final mine = board['me']!;
    return RankResult(
      rank: board.values.where((s) => s > mine).length + 1,
      total: board.length,
      myScore: mine,
      firstAttempt: true,
      top: [
        for (final e in board.entries)
          LeaderEntry(
              name: e.key, score: e.value, seconds: 60, isMe: e.key == 'me'),
      ],
    );
  }

  @override
  Future<List<Notice>> notices({int limit = 30}) async => [
        Notice(
          id: 'n1',
          title: const LText('UKSSSC Forest Guard 2026 notified',
              'यूकेएसएसएससी वन आरक्षी 2026 विज्ञप्ति'),
          body: const LText(
              'Apply on the official site.', 'आधिकारिक साइट पर आवेदन करें।'),
          url: 'https://sssc.uk.gov.in/recruitment-notification/',
          examIds: const ['uksssc_forest_guard'],
          date: DateTime(2026, 11, 1),
        ),
      ];

  /// Push lists here to play the live notices feed.
  final noticeFeed = StreamController<List<Notice>>.broadcast();

  @override
  Stream<List<Notice>> watchNotices({int limit = 20}) => noticeFeed.stream;

  @override
  Future<bool> enableNotifications() async => permission;

  @override
  Future<void> setTopics(Set<String> t) async => topics = Set.of(t);
}

void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  tearDown(() => CloudService.instance = NoCloud());
  final repo = loadRepoFromDisk();

  Future<AppState> open(WidgetTester tester, Widget page,
      {bool online = true, AppState? state}) async {
    tester.view.physicalSize = const Size(400 * 3, 900 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    if (state == null) {
      state = AppState();
      await state.load();
      state.setLang(AppLang.en);
    }
    if (online) state.markOnline();
    // A new key so that reopening starts from a clean navigator.
    await tester
        .pumpWidget(UkLearningApp(key: UniqueKey(), repo: repo, state: state));
    await tester.pumpAndSettle();
    tester
        .state<NavigatorState>(find.byType(Navigator).first)
        .push(appRoute(page));
    await tester.pumpAndSettle();
    return state;
  }

  TestResult result(int correct) {
    final exam = repo.exams.firstWhere((e) => e.id == 'ssc_gd');
    final mock = MockTestBuilder.build(repo, exam, exam.papers.first);
    final qs = mock.allQuestions;
    return TestResult.evaluate(
        mock,
        {
          for (var i = 0; i < correct; i++) qs[i].id: qs[i].answer,
        },
        timeTakenSeconds: 600);
  }

  Future<void> publish(WidgetTester tester) async {
    await tester.scrollUntilVisible(find.text('Publish my score'), 200);
    await tester.pumpAndSettle();
    await tester.tap(find.text('Publish my score'));
    await tester.pumpAndSettle();
  }

  testWidgets('nothing is published until the learner agrees', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    await open(tester, ResultScreen(result: result(30)));
    await tester.scrollUntilVisible(find.byType(RankCard), 200);
    await tester.pumpAndSettle();
    expect(find.textContaining('Publish your score'), findsOneWidget);
    expect(find.textContaining('Rank '), findsNothing);
    expect(fake.boards.values.any((b) => b.containsKey('me')), isFalse);
  });

  testWidgets('result screen shows the rank and the top 10', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    // SSC GD: 2 marks a question, so 30 correct = 60 (board has 90 and 40).
    await open(tester, ResultScreen(result: result(30)));
    await publish(tester);
    // The card sits above the button that was tapped: bring it back into view.
    await tester
        .ensureVisible(find.textContaining('Rank 2 of 3', skipOffstage: false));
    await tester.pumpAndSettle();
    expect(find.textContaining('Rank 2 of 3'), findsOneWidget);
    expect(find.textContaining('better than 50%'), findsOneWidget);
    await tester.ensureVisible(find.text('Top 10'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Top 10'));
    await tester.pumpAndSettle();
    expect(find.text('me'), findsOneWidget);
  });

  testWidgets('the rank is remembered for the set', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    final state = await open(tester, ResultScreen(result: result(30)));
    await publish(tester);
    expect(state.rankOn(boardIdFor('ssc_gd', 'cbe', 0)), (2, 3));
  });

  testWidgets('a retry keeps the first score on the board', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    await open(tester, ResultScreen(result: result(50)));
    await publish(tester);
    await open(tester, ResultScreen(result: result(5)));
    await tester.scrollUntilVisible(find.byType(RankCard), 200);
    await tester.pumpAndSettle();
    expect(find.textContaining('first attempt'), findsOneWidget);
    expect(find.text('Publish my score'), findsNothing);
  });

  testWidgets('a second attempt cannot be published', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    final state = await open(tester, ResultScreen(result: result(5)));
    final second = result(50);
    state
      ..addAttempt(Attempt.fromResult(result(5), state.category))
      ..addAttempt(Attempt.fromResult(second, state.category));
    await open(tester, ResultScreen(result: second), state: state);
    await tester.scrollUntilVisible(find.byType(RankCard), 200);
    await tester.pumpAndSettle();
    expect(find.textContaining('Only your first attempt'), findsOneWidget);
    expect(find.text('Publish my score'), findsNothing);
  });

  testWidgets('no rank card when online features are off', (tester) async {
    await open(tester, ResultScreen(result: result(50)), online: false);
    expect(find.textContaining('Rank '), findsNothing);
  });

  testWidgets('alerts: turn on, follow an exam, see notices', (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    final state = await open(tester, const AlertsScreen());
    await tester.tap(find.byType(Switch));
    await tester.pumpAndSettle();
    expect(state.alertsOn, isTrue);
    expect(fake.topics, {'all'});
    final chip = find.widgetWithText(FilterChip, 'Forest Guard');
    await tester.scrollUntilVisible(chip, 200);
    await tester.tap(chip);
    await tester.pumpAndSettle();
    expect(state.followedExams, {'uksssc_forest_guard'});
    expect(fake.topics, {'all', 'exam_uksssc_forest_guard'});
    final notice = find.text('UKSSSC Forest Guard 2026 notified');
    await tester.scrollUntilVisible(notice, 200);
    expect(notice, findsOneWidget);
  });

  testWidgets('alerts stay off when notifications are refused', (tester) async {
    final fake = FakeCloud()..permission = false;
    CloudService.instance = fake;
    final state = await open(tester, const AlertsScreen());
    await tester.tap(find.byType(Switch));
    await tester.pumpAndSettle();
    expect(state.alertsOn, isFalse);
  });

  Notice notice(String id, List<String> exams) => Notice(
        id: id,
        title: LText('Title $id', 'शीर्षक $id'),
        body: const LText('Body', 'विवरण'),
        url: '',
        examIds: exams,
        date: DateTime(2026, 11, 1),
      );

  test('web alerts: only new notices for followed exams', () async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    final state = AppState();
    await state.load();
    state
      ..setLang(AppLang.en)
      ..markOnline()
      ..setAlertsOn(true)
      ..toggleFollow('utet');
    final shown = <String>[];
    final alerts = NoticeAlerts(state,
        enabled: true, show: (title, body, {url}) => shown.add(title));
    alerts.sync();
    expect(alerts.watching, isTrue);

    // Notices that existed before alerts were on are not news.
    fake.noticeFeed.add([
      notice('n2', ['utet']),
      notice('n1', [])
    ]);
    await pumpEventQueue();
    expect(shown, isEmpty);

    // New: one for a followed exam, one for another exam, one for everyone.
    fake.noticeFeed.add([
      notice('n5', []),
      notice('n4', ['ssc_gd']),
      notice('n3', ['utet']),
      notice('n2', ['utet']),
      notice('n1', []),
    ]);
    await pumpEventQueue();
    expect(shown, ['Title n3', 'Title n5']);

    // Nothing twice.
    fake.noticeFeed.add([
      notice('n5', []),
      notice('n3', ['utet'])
    ]);
    await pumpEventQueue();
    expect(shown, hasLength(2));

    state.setAlertsOn(false);
    alerts.sync();
    expect(alerts.watching, isFalse);
    alerts.dispose();
  });

  test('web alerts are not used on Android', () async {
    final state = AppState();
    await state.load();
    state
      ..markOnline()
      ..setAlertsOn(true);
    final alerts = NoticeAlerts(state, enabled: false);
    alerts.sync();
    expect(alerts.watching, isFalse);
  });

  testWidgets('settings: allow notifications and developer unlock',
      (tester) async {
    final fake = FakeCloud();
    CloudService.instance = fake;
    final state = await open(tester, const AboutScreen());
    expect(find.text('Settings & about'), findsOneWidget);

    final allow = find.widgetWithText(SwitchListTile, 'Allow notifications');
    expect(allow, findsOneWidget);
    await tester.tap(allow);
    await tester.pumpAndSettle();
    expect(state.alertsOn, isTrue);
    expect(fake.topics, {'all'});
    expect(find.text('Choose exams'), findsOneWidget);

    final dev =
        find.widgetWithText(SwitchListTile, 'Developer: unlock all sets');
    await tester.scrollUntilVisible(dev, 200);
    final purchases =
        PurchaseScope.read(tester.element(find.byType(AboutScreen)));
    expect(purchases.canOpenSet('utet', 19), isTrue);
    await tester.tap(dev);
    await tester.pumpAndSettle();
    expect(purchases.canOpenSet('utet', 19), isFalse);
    expect(purchases.canOpenSet('utet', 0), isTrue);
  });

  testWidgets('settings: notifications need internet', (tester) async {
    await open(tester, const AboutScreen(), online: false);
    final allow = tester.widget<SwitchListTile>(
        find.widgetWithText(SwitchListTile, 'Allow notifications'));
    expect(allow.onChanged, isNull);
    expect(find.textContaining('Needs internet'), findsOneWidget);
  });
}
