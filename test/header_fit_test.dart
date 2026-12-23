import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/category_screen.dart';
import 'package:uk_learning_app/screens/exam_screen.dart';
import 'package:uk_learning_app/screens/mock_test_screen.dart';
import 'package:uk_learning_app/screens/result_screen.dart';
import 'package:uk_learning_app/screens/subject_screen.dart';
import 'package:uk_learning_app/screens/unlock_screen.dart';
import 'package:uk_learning_app/screens/uttarakhand_corner.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/widgets/fit_text.dart';

import 'test_helpers.dart';

/// Titles and tab labels show in full on the smallest phone with large text.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();

  // The built-in test font draws every letter as a wide square, so widths are
  // measured with a real font that has both English and Hindi letters.
  final font = File('/System/Library/Fonts/Supplemental/Arial Unicode.ttf');
  setUpAll(() async {
    if (!font.existsSync()) {
      return;
    }
    final bytes = ByteData.sublistView(font.readAsBytesSync());
    await (FontLoader('Roboto')..addFont(Future.value(bytes))).load();
  });

  testWidgets('no title or tab is cut off', (tester) async {
    addTearDown(tester.view.reset);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
    tester.view.physicalSize = const Size(640, 1136);
    tester.view.devicePixelRatio = 2;
    tester.platformDispatcher.textScaleFactorTestValue = 1.3;

    final pages = <(String, Widget Function())>[
      for (final e in repo.exams) (e.id, () => ExamScreen(exam: e)),
      for (final g in examGroups) (g.titleKey, () => CategoryScreen(group: g)),
      for (final s in repo.subjects.values) ...[
        (s.id, () => SubjectScreen(subject: s)),
        for (var i = 0; i < s.topics.length; i++)
          ('${s.id} $i', () => TopicScreen(subject: s, index: i)),
      ],
      for (final e in repo.exams)
        ('unlock ${e.id}', () => UnlockScreen(exam: e)),
      for (final e in repo.exams.where((e) => !e.papers.first.descriptive)) ...[
        (
          'mock ${e.id}',
          () => MockTestScreen(
              test: MockTestBuilder.build(repo, e, e.papers.first, setIndex: 1))
        ),
        (
          'result ${e.id}',
          () => ResultScreen(
              result: TestResult.evaluate(
                  MockTestBuilder.build(repo, e, e.papers.first), const {},
                  timeTakenSeconds: 60))
        ),
      ],
      ('current affairs', () => const CurrentAffairsScreen()),
      ('links', () => const OfficialLinksScreen()),
    ];

    final cut = <String>[];
    for (final lang in AppLang.values) {
      final state = AppState();
      await state.load();
      state.setLang(lang);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
      for (final (name, page) in pages) {
        nav.push(appRoute(page()));
        await tester.pump();
        await tester.pump(const Duration(seconds: 1));
        for (final title in find.byType(FitText).evaluate()) {
          final paragraph = tester.renderObject<RenderParagraph>(find
              .descendant(
                  of: find.byWidget(title.widget),
                  matching: find.byType(RichText))
              .first);
          if (paragraph.didExceedMaxLines) {
            cut.add(
                '$name $lang: ${(title.widget as FitText).text} | w=${paragraph.constraints.maxWidth} h=${paragraph.size.height} size=${paragraph.text.style?.fontSize}');
          }
        }
        final error = tester.takeException();
        if (error != null) {
          cut.add(
              '$name $lang: ${error is FlutterError ? error.toStringDeep() : error}');
        }
        // Replace rather than pop: a mock test asks before it is left.
        nav.popUntil((r) => r.isFirst);
        await tester.pump();
        await tester.pump(const Duration(seconds: 1));
      }
    }
    expect(cut, isEmpty, reason: cut.join('\n'));
  }, skip: !font.existsSync());
}
