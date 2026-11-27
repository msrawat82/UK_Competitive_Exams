import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/about_screen.dart';
import 'package:uk_learning_app/screens/category_screen.dart';
import 'package:uk_learning_app/screens/districts_screen.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/online_screens.dart';
import 'package:uk_learning_app/screens/progress_screen.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/screens/saved_screen.dart';
import 'package:uk_learning_app/screens/subject_screen.dart';
import 'package:uk_learning_app/screens/unlock_screen.dart';
import 'package:uk_learning_app/screens/uttarakhand_corner.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';

import 'test_helpers.dart';

/// Usability sweep: every screen, on small, common, tall, tablet and desktop
/// sizes, in Hindi and English, must lay out without overflow or errors.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();

  const sizes = [
    (320.0, 568.0, 'small phone'),
    (360.0, 740.0, 'common phone'),
    (412.0, 915.0, 'tall phone'),
    (800.0, 1280.0, 'tablet'),
  ];

  /// A mock result for a real set: 5 right, 3 wrong, rest blank.
  TestResult sampleResult(Exam e) {
    final t = MockTestBuilder.build(repo, e, e.papers.first);
    final qs = t.allQuestions;
    return TestResult.evaluate(
        t,
        {
          for (var i = 0; i < 5; i++) qs[i].id: qs[i].answer,
          for (var i = 5; i < 8; i++) qs[i].id: (qs[i].answer + 1) % 4,
        },
        timeTakenSeconds: 900);
  }

  /// Opens every page in [pages] at every size and language, one after
  /// another, and fails on any layout error.
  Future<void> sweepAll(
    WidgetTester tester,
    List<(String, Widget Function())> pages, {
    bool online = false,
  }) async {
    addTearDown(tester.view.reset);
    for (final (w, h, label) in sizes) {
      for (final lang in AppLang.values) {
        tester.view.physicalSize = Size(w * 2, h * 2);
        tester.view.devicePixelRatio = 2;
        final state = AppState();
        await state.load();
        state.setLang(lang);
        if (online) state.markOnline();
        await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
        await tester.pumpAndSettle();
        final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
        for (final (name, page) in pages) {
          nav.push(appRoute(page()));
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull,
              reason: '$name · $label · $lang');
          nav.pop();
          await tester.pumpAndSettle();
        }
      }
    }
  }

  group('every exam page', () {
    testWidgets('all exams', (tester) async {
      await sweepAll(tester, [
        for (final e in repo.exams) (e.id, () => ExamScreen(exam: e)),
      ]);
    });
  });

  group('result screen', () {
    testWidgets('three exams, with and without a pass mark', (tester) async {
      await sweepAll(tester, [
        for (final id in ['uksssc_graduate', 'ukpsc_upper_pcs', 'utet'])
          (
            'result $id',
            () => ResultScreen(
                result: sampleResult(repo.exams.firstWhere((e) => e.id == id)))
          ),
      ]);
    });
  });

  group('every category and subject', () {
    testWidgets('category screens', (tester) async {
      await sweepAll(tester, [
        for (final g in examGroups)
          (g.titleKey, () => CategoryScreen(group: g)),
      ]);
    });

    testWidgets('subject screens', (tester) async {
      await sweepAll(tester, [
        for (final s in repo.subjects.values)
          (s.id, () => SubjectScreen(subject: s)),
      ]);
    });

    testWidgets('a long topic in every subject', (tester) async {
      await sweepAll(tester, [
        for (final s in repo.subjects.values)
          if (s.topics.isNotEmpty)
            (
              '${s.id} topic',
              () => TopicScreen(subject: s, index: s.topics.length - 1)
            ),
      ]);
    });
  });

  group('other screens', () {
    testWidgets('settings, progress, saved', (tester) async {
      await sweepAll(tester, [
        ('settings', () => const AboutScreen()),
        ('progress', () => const ProgressScreen()),
        ('saved', () => const SavedScreen()),
      ]);
    });
    testWidgets('settings and alerts while online', (tester) async {
      await sweepAll(
          tester,
          [
            ('settings online', () => const AboutScreen()),
            ('alerts online', () => const AlertsScreen()),
          ],
          online: true);
    });
    testWidgets('districts, every district page, current affairs, links',
        (tester) async {
      await sweepAll(tester, [
        ('districts', () => const DistrictsScreen()),
        for (final d in repo.districts)
          (d.id, () => DistrictScreen(district: d)),
        ('current affairs', () => const CurrentAffairsScreen()),
        ('links', () => const OfficialLinksScreen()),
        ('alerts offline', () => const AlertsScreen()),
      ]);
    });
    testWidgets('unlock offer for every exam', (tester) async {
      await sweepAll(tester, [
        for (final e in repo.exams)
          ('unlock ${e.id}', () => UnlockScreen(exam: e)),
      ]);
    });
  });
}
