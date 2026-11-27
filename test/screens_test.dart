import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/districts_screen.dart';
import 'package:uk_learning_app/screens/subject_screen.dart';
import 'package:uk_learning_app/screens/uttarakhand_corner.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';
import 'package:uk_learning_app/widgets/diagram_view.dart';

import 'test_helpers.dart';

/// Renders the new screens and every diagram on a small phone, in both
/// languages; any layout overflow fails the test.
void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  final repo = loadRepoFromDisk();

  Future<void> show(WidgetTester tester, Widget page, AppLang lang) async {
    tester.view.physicalSize = const Size(360 * 3, 740 * 3);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final state = AppState();
    await state.load();
    state.setLang(lang);
    await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
    await tester.pumpAndSettle();
    final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
    nav.push(appRoute(page));
    await tester.pumpAndSettle();
  }

  for (final lang in AppLang.values) {
    testWidgets('district screens render ($lang)', (tester) async {
      await show(tester, const DistrictsScreen(), lang);
      expect(find.byType(UttarakhandMap), findsOneWidget);
      for (final d in repo.districts) {
        await show(tester, DistrictScreen(district: d), lang);
      }
    });

    testWidgets('tapping a district on the map opens it ($lang)',
        (tester) async {
      await show(tester, const DistrictsScreen(), lang);
      final box = tester.renderObject<RenderBox>(find
          .descendant(
              of: find.byType(UttarakhandMap),
              matching: find.byType(CustomPaint))
          .first);
      final (lx, ly) = repo.stateMap.shapes['chamoli']!.label;
      const inset = 6.0;
      final p = box.localToGlobal(Offset(
          inset + lx * (box.size.width - 2 * inset),
          inset + ly * (box.size.height - 2 * inset)));
      await tester.tapAt(p);
      await tester.pumpAndSettle();
      expect(find.byType(DistrictScreen), findsOneWidget);
      final shown = tester.widget<DistrictScreen>(find.byType(DistrictScreen));
      expect(shown.district.id, 'chamoli');
    });

    testWidgets('on a district page, tapping another district opens it ($lang)',
        (tester) async {
      await show(tester, const DistrictsScreen(), lang);
      final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
      nav.push(appRoute(DistrictScreen(
          district: repo.districts.firstWhere((d) => d.id == 'chamoli'))));
      await tester.pumpAndSettle();
      Future<void> tapDistrict(String id) async {
        final box = tester.renderObject<RenderBox>(find
            .descendant(
                of: find.byType(UttarakhandMap).last,
                matching: find.byType(CustomPaint))
            .first);
        final (lx, ly) = repo.stateMap.shapes[id]!.label;
        const inset = 6.0;
        await tester.tapAt(box.localToGlobal(Offset(
            inset + lx * (box.size.width - 2 * inset),
            inset + ly * (box.size.height - 2 * inset))));
        await tester.pumpAndSettle();
      }

      // Tapping the district already shown keeps the page.
      await tapDistrict('chamoli');
      expect(
          tester
              .widget<DistrictScreen>(find.byType(DistrictScreen))
              .district
              .id,
          'chamoli');
      // Tapping another district replaces the page with that district.
      await tapDistrict('almora');
      expect(find.byType(DistrictScreen), findsOneWidget);
      expect(
          tester
              .widget<DistrictScreen>(find.byType(DistrictScreen))
              .district
              .id,
          'almora');
      // Back goes to the district list, not to the district seen before.
      nav.pop();
      await tester.pumpAndSettle();
      expect(find.byType(DistrictScreen), findsNothing);
      expect(find.byType(DistrictsScreen), findsOneWidget);
    });

    testWidgets('current affairs and links render ($lang)', (tester) async {
      await show(tester, const CurrentAffairsScreen(), lang);
      await show(tester, const OfficialLinksScreen(), lang);
      expect(find.byType(BodyLinksCard), findsWidgets);
    });

    testWidgets('every diagram renders in its topic ($lang)', (tester) async {
      final seen = <String>{};
      for (final d in repo.diagrams) {
        final parts = d.topic.split('/');
        if (!seen.add(d.topic)) continue;
        final subject = repo.subjects[parts[0]]!;
        final i = subject.topics.indexWhere((t) => t.id == parts[1]);
        await show(tester, TopicScreen(subject: subject, index: i), lang);
        expect(find.byType(DiagramView), findsWidgets, reason: d.topic);
      }
    });
  }
}
