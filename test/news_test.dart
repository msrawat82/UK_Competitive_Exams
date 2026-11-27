import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:uk_learning_app/data/models.dart';
import 'package:uk_learning_app/data/news_capsule.dart';
import 'package:uk_learning_app/data/news_service.dart';
import 'package:uk_learning_app/main.dart';
import 'package:uk_learning_app/screens/news_section.dart';
import 'package:uk_learning_app/screens/uttarakhand_corner.dart';
import 'package:uk_learning_app/state/app_state.dart';
import 'package:uk_learning_app/state/lang_scope.dart';

import 'test_helpers.dart';

Map<String, dynamic> item(String title,
        {String source = 'The Hindu',
        String url = 'https://example.com/a',
        String published = '2026-11-12T01:00+05:30',
        String category = 'governance',
        int also = 0}) =>
    {
      'title': title,
      'source': source,
      'url': url,
      'published': published,
      'category': category,
      'also': also,
    };

String capsuleJson({
  List<Map<String, dynamic>>? stateHi,
  List<Map<String, dynamic>>? stateEn,
  List<Map<String, dynamic>>? natHi,
  List<Map<String, dynamic>>? natEn,
  String generated = '2026-11-12T00:01:07+05:30',
  Map<String, dynamic>? extra,
}) =>
    jsonEncode({
      ...?extra,
      'version': 1,
      'generated_at': generated,
      'for_date': '2026-11-12',
      'categories': {
        'governance': {'en': 'Governance & schemes', 'hi': 'शासन व योजनाएँ'},
        'admin': {'en': 'Administration', 'hi': 'प्रशासन'},
      },
      'state': {
        'hi': stateHi ??
            [item('उत्तराखंड में 30 अफसरों के तबादले', category: 'admin')],
        'en': stateEn ??
            [item('Uttarakhand transfers 30 officers', category: 'admin')],
      },
      'national': {
        'hi': natHi ??
            [item('कैबिनेट ने दी मंजूरी', url: 'https://example.com/n1')],
        'en': natEn ??
            [
              item('Union Cabinet approves scheme',
                  url: 'https://example.com/n2')
            ],
      },
    });

/// A news service whose answer each test decides.
class FakeNews implements NewsService {
  NewsCapsule? saved;
  NewsCapsule? fresh;
  bool fails = false;
  Completer<NewsCapsule>? hold;
  int refreshes = 0;

  @override
  Future<NewsCapsule?> cached() async => saved;

  @override
  Future<NewsCapsule> refresh({bool force = false}) async {
    refreshes++;
    if (hold != null) return hold!.future;
    if (fails) throw StateError('offline');
    return fresh!;
  }
}

void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));
  tearDown(() => NewsService.instance = NoNews());

  group('reading the capsule file', () {
    test('a good file is read in full', () {
      final c = NewsCapsule.parse(capsuleJson());
      expect(c.forDate, '2026-11-12');
      expect(c.generatedAt, DateTime.utc(2026, 11, 11, 18, 31, 7));
      expect(c.state[AppLang.hi]!.single.title, contains('तबादले'));
      expect(c.state[AppLang.en]!.single.category, 'admin');
      expect(c.categoryLabel('admin').hi, 'प्रशासन');
      expect(c.isEmpty, isFalse);
    });

    test('an unknown topic still has a label', () {
      expect(NewsCapsule.parse(capsuleJson()).categoryLabel('zzz').en, 'zzz');
    });

    test('damaged items are skipped, good ones kept', () {
      final c = NewsCapsule.parse(capsuleJson(stateEn: [
        item('Good headline about the state'),
        item('', url: 'https://example.com/b'), // no title
        item('Insecure link', url: 'http://example.com/c'), // not https
        item('Odd link', url: 'javascript:alert(1)'),
        item('Bad time', url: 'https://example.com/d', published: 'yesterday'),
        item('No host', url: 'https://'),
        item('x' * 400, url: 'https://example.com/e'), // far too long
      ]));
      expect(c.state[AppLang.en]!.map((i) => i.title),
          ['Good headline about the state']);
    });

    test('lists are capped at 40 items', () {
      final many = [
        for (var i = 0; i < 80; i++)
          item('Headline number $i', url: 'https://example.com/$i')
      ];
      expect(NewsCapsule.parse(capsuleJson(stateEn: many)).state[AppLang.en],
          hasLength(40));
    });

    test('missing parts give empty lists, not errors', () {
      final c =
          NewsCapsule.parse('{"generated_at":"2026-11-12T00:01:00+05:30"}');
      expect(c.isEmpty, isTrue);
      expect(c.state[AppLang.hi], isEmpty);
      expect(c.categories, isEmpty);
    });

    test('a file that is not a capsule is refused', () {
      expect(() => NewsCapsule.parse('[]'), throwsFormatException);
      expect(() => NewsCapsule.parse('not json'), throwsFormatException);
      expect(() => NewsCapsule.parse('"text"'), throwsFormatException);
    });

    test(
        'the other language fills in when too few headlines exist (boundary 3/4)',
        () {
      final c = NewsCapsule.parse(capsuleJson(
        stateHi: [
          for (var i = 0; i < 3; i++)
            item('हिंदी सुर्खी $i', url: 'https://example.com/h$i')
        ],
        stateEn: [
          for (var i = 0; i < 5; i++)
            item('English headline $i', url: 'https://example.com/e$i')
        ],
      ));
      final few = NewsCapsule.headlines(c.state, AppLang.hi);
      expect(few.mixed, isTrue);
      expect(few.items, hasLength(8));
      expect(few.items.first.title, startsWith('हिंदी')); // own language first
      final enough = NewsCapsule.headlines(c.state, AppLang.en);
      expect(enough.mixed, isFalse);
      expect(enough.items, hasLength(5));
      final four = NewsCapsule.parse(capsuleJson(stateHi: [
        for (var i = 0; i < 4; i++)
          item('हिंदी सुर्खी $i', url: 'https://example.com/f$i')
      ]));
      expect(NewsCapsule.headlines(four.state, AppLang.hi).mixed, isFalse);
    });
  });

  group('downloading and saving', () {
    var calls = 0;
    var now = DateTime(2026, 11, 12, 10);
    MockClient client(http.Response Function() answer) =>
        MockClient((request) async {
          calls++;
          return answer();
        });
    http.Response ok([String? body]) =>
        http.Response.bytes(utf8.encode(body ?? capsuleJson()), 200);

    setUp(() {
      calls = 0;
      now = DateTime(2026, 11, 12, 10);
    });

    HttpNewsService service(MockClient c) => HttpNewsService(
        client: c, now: () => now, minGap: const Duration(minutes: 30));

    test('downloads, saves and returns the capsule (Hindi text intact)',
        () async {
      final s = service(client(ok));
      final c = await s.refresh();
      expect(c.state[AppLang.hi]!.first.title, contains('उत्तराखंड'));
      expect(calls, 1);
      expect((await s.cached())!.forDate, '2026-11-12');
    });

    test('within 30 minutes the saved copy is used, no new download', () async {
      final s = service(client(ok));
      await s.refresh();
      now = now.add(const Duration(minutes: 29));
      await s.refresh();
      expect(calls, 1);
      now = now.add(const Duration(minutes: 2)); // 31 minutes in total
      await s.refresh();
      expect(calls, 2);
    });

    test('force always downloads', () async {
      final s = service(client(ok));
      await s.refresh();
      await s.refresh(force: true);
      expect(calls, 2);
    });

    test('a server error keeps the saved copy and reports the failure',
        () async {
      final good = service(client(ok));
      await good.refresh();
      now = now.add(const Duration(hours: 5));
      final bad = service(client(() => http.Response('oops', 500)));
      await expectLater(bad.refresh(), throwsA(isA<http.ClientException>()));
      expect((await bad.cached())!.forDate, '2026-11-12');
    });

    test('no internet keeps the saved copy', () async {
      await service(client(ok)).refresh();
      now = now.add(const Duration(hours: 5));
      final offline = service(
          MockClient((_) async => throw http.ClientException('no route')));
      await expectLater(
          offline.refresh(), throwsA(isA<http.ClientException>()));
      expect(await offline.cached(), isNotNull);
    });

    test('a slow server is given up on after the timeout', () async {
      final s = HttpNewsService(
          client: MockClient((_) => Completer<http.Response>().future),
          timeout: const Duration(milliseconds: 50));
      await expectLater(s.refresh(), throwsA(isA<TimeoutException>()));
    });

    test('a file that is not a capsule never replaces the saved one', () async {
      await service(client(ok)).refresh();
      now = now.add(const Duration(hours: 5));
      final junk =
          service(client(() => http.Response('<html>login page</html>', 200)));
      await expectLater(junk.refresh(), throwsA(isA<FormatException>()));
      expect((await junk.cached())!.forDate, '2026-11-12');
    });

    test('a capsule with no headlines at all is refused', () async {
      final empty = capsuleJson(stateHi: [], stateEn: [], natHi: [], natEn: []);
      await expectLater(service(client(() => ok(empty))).refresh(),
          throwsA(isA<FormatException>()));
    });

    test('a damaged saved copy is treated as nothing saved', () async {
      SharedPreferences.setMockInitialValues({'news_capsule_json': '{broken'});
      expect(await service(client(ok)).cached(), isNull);
      SharedPreferences.setMockInitialValues({'news_capsule_json': 5});
      expect(await service(client(ok)).cached(), isNull);
    });

    test('with no service, nothing is saved and refresh reports it', () async {
      expect(await NoNews().cached(), isNull);
      await expectLater(NoNews().refresh(), throwsStateError);
    });

    test('times are shown in India time, in both languages', () {
      final t = DateTime.utc(2026, 11, 12, 7, 50); // 1:20 PM in India
      expect(formatIndiaTime(t, AppLang.en), '12 Nov, 1:20 PM');
      expect(formatIndiaTime(t, AppLang.hi), '12 नव, 13:20');
      expect(formatIndiaTime(DateTime.utc(2026, 11, 11, 18, 31), AppLang.en),
          '12 Nov, 12:01 AM');
      expect(formatIndiaTime(DateTime.utc(2026, 11, 12, 6, 31), AppLang.en),
          '12 Nov, 12:01 PM');
    });
  });

  group('the headlines on screen', () {
    final repo = loadRepoFromDisk();
    final clock = DateTime.utc(2026, 11, 12, 8);

    Future<FakeNews> show(WidgetTester tester,
        {NewsCapsule? saved,
        NewsCapsule? fresh,
        bool fails = false,
        AppLang lang = AppLang.en,
        double width = 400,
        Completer<NewsCapsule>? hold}) async {
      tester.view.physicalSize = Size(width * 3, 900 * 3);
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      final fake = FakeNews()
        ..saved = saved
        ..fresh = fresh
        ..fails = fails
        ..hold = hold;
      NewsService.instance = fake;
      final state = AppState();
      await state.load();
      state.setLang(lang);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      final loader = NewsLoader()..load();
      addTearDown(loader.dispose);
      tester.state<NavigatorState>(find.byType(Navigator).first).push(appRoute(
              Scaffold(
                  body: ListView(children: [
            LiveNewsSection(loader: loader, now: () => clock)
          ]))));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 50));
      return fake;
    }

    NewsCapsule capsule([String? json]) =>
        NewsCapsule.parse(json ?? capsuleJson());

    testWidgets('English: headlines, topic, publisher and age', (tester) async {
      await show(tester, fresh: capsule());
      await tester.pumpAndSettle();
      expect(find.text("Today's headlines"), findsOneWidget);
      expect(find.text('Uttarakhand transfers 30 officers'), findsOneWidget);
      expect(find.textContaining('Administration · The Hindu · 12 h ago'),
          findsWidgets);
      expect(find.text('Union Cabinet approves scheme'), findsOneWidget);
      expect(find.textContaining('Updated 12 Nov, 12:01 AM'), findsOneWidget);
      expect(find.textContaining('not checked by this app'), findsOneWidget);
    });

    testWidgets('Hindi: the Hindi headlines come first', (tester) async {
      await show(tester, fresh: capsule(), lang: AppLang.hi);
      await tester.pumpAndSettle();
      expect(find.text('आज की सुर्खियाँ'), findsOneWidget);
      expect(find.text('उत्तराखंड में 30 अफसरों के तबादले'), findsOneWidget);
      expect(find.textContaining('प्रशासन'), findsWidgets);
      expect(find.textContaining('12 घंटे पहले'), findsWidgets);
    });

    testWidgets('the saved copy shows at once while the new one loads',
        (tester) async {
      final hold = Completer<NewsCapsule>();
      await show(tester, saved: capsule(), hold: hold);
      expect(find.text('Uttarakhand transfers 30 officers'), findsOneWidget);
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      hold.complete(capsule());
      await tester.pumpAndSettle();
      expect(find.byType(CircularProgressIndicator), findsNothing);
    });

    testWidgets('while loading with nothing saved, a loading message shows',
        (tester) async {
      final hold = Completer<NewsCapsule>();
      await show(tester, hold: hold);
      expect(find.text('Loading the latest headlines…'), findsOneWidget);
      hold.completeError(StateError('x'));
      await tester.pumpAndSettle();
    });

    testWidgets('offline with nothing saved explains and keeps the page usable',
        (tester) async {
      await show(tester, fails: true);
      await tester.pumpAndSettle();
      expect(find.textContaining('Could not load the latest headlines'),
          findsOneWidget);
    });

    testWidgets('offline with a saved copy still shows the headlines',
        (tester) async {
      await show(tester, saved: capsule(), fails: true);
      await tester.pumpAndSettle();
      expect(find.text('Uttarakhand transfers 30 officers'), findsOneWidget);
    });

    testWidgets('a capsule older than 2 days says so (boundary)',
        (tester) async {
      final old = capsule(capsuleJson(generated: '2026-11-09T00:01:00+05:30'));
      await show(tester, saved: old, fails: true);
      await tester.pumpAndSettle();
      expect(find.textContaining('These headlines are from 9 Nov'),
          findsOneWidget);
      final recent =
          capsule(capsuleJson(generated: '2026-11-11T00:01:00+05:30'));
      await show(tester, saved: recent, fails: true);
      await tester.pumpAndSettle();
      expect(find.textContaining('These headlines are from'), findsNothing);
    });

    testWidgets(
        'few headlines in this language: both languages shown, with a note',
        (tester) async {
      final c = capsule(capsuleJson(stateHi: [item('इकलौती हिंदी सुर्खी')]));
      await show(tester, fresh: c, lang: AppLang.hi);
      await tester.pumpAndSettle();
      expect(find.textContaining('दोनों भाषाओं'), findsOneWidget);
      expect(find.text('Uttarakhand transfers 30 officers'), findsOneWidget);
    });

    testWidgets('a long list shows the first few and expands', (tester) async {
      final many = [
        for (var i = 0; i < 9; i++)
          item('Long list headline $i', url: 'https://example.com/$i')
      ];
      await show(tester, fresh: capsule(capsuleJson(stateEn: many)));
      await tester.pumpAndSettle();
      expect(find.textContaining('Long list headline'), findsNWidgets(6));
      await tester.ensureVisible(find.text('Show 3 more'));
      await tester.tap(find.text('Show 3 more'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Long list headline'), findsNWidgets(9));
      await tester.ensureVisible(find.text('Show fewer'));
      await tester.tap(find.text('Show fewer'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Long list headline'), findsNWidgets(6));
    });

    testWidgets('stories carried by several publishers say so', (tester) async {
      await show(tester,
          fresh: capsule(capsuleJson(
              stateEn: [item('Big story covered widely', also: 8)])));
      await tester.pumpAndSettle();
      expect(find.textContaining('also in 8 more'), findsOneWidget);
    });

    testWidgets(
        'the whole page has no overflow on small phones, in both languages',
        (tester) async {
      final long = [
        for (var i = 0; i < 8; i++)
          item(
              'A very long headline about a state decision that goes on and on for several lines number $i '
              'with many words to test wrapping',
              url: 'https://example.com/long$i',
              source: 'Publisher with a long name $i',
              also: i)
      ];
      for (final lang in AppLang.values) {
        for (final w in [320.0, 360.0, 412.0]) {
          await show(tester,
              fresh: capsule(capsuleJson(stateEn: long, stateHi: long)),
              lang: lang,
              width: w);
          await tester.pumpAndSettle();
          expect(tester.takeException(), isNull, reason: '$lang $w');
        }
      }
    });

    testWidgets(
        'the real current-affairs page puts the headlines above the curated notes',
        (tester) async {
      tester.view.physicalSize = const Size(400 * 3, 900 * 3);
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      NewsService.instance = FakeNews()..fresh = capsule();
      final state = AppState();
      await state.load();
      state.setLang(AppLang.en);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      tester
          .state<NavigatorState>(find.byType(Navigator).first)
          .push(appRoute(const CurrentAffairsScreen()));
      await tester.pumpAndSettle();
      final head = tester.getTopLeft(find.text("Today's headlines")).dy;
      expect(head, lessThan(500));
      await tester.scrollUntilVisible(find.text('Curated notes and quiz'), 300);
      expect(find.text('Curated notes and quiz'), findsOneWidget);
      expect(find.byIcon(Icons.quiz_outlined),
          findsOneWidget); // the quiz is still there
    });
  });

  Map<String, dynamic> daily({bool hindiOnly = false}) => {
        'whos_who': [
          {
            'key': 'governor',
            'office': {'en': 'Governor', 'hi': 'राज्यपाल'},
            'name': {'en': 'Dr. Dhal Singh Bisen', 'hi': 'डॉ. ढाल सिंह बिसेन'},
            'note': {
              'en': 'Took charge on 19 October 2026',
              'hi': '19 अक्टूबर 2026 को कार्यभार'
            },
            'checked': '2026-11-12',
          },
          {
            'key': 'chief_secretary',
            'office': {'en': 'Chief Secretary', 'hi': 'मुख्य सचिव'},
            'name': {'en': 'Radha Raturi', 'hi': 'Radha Raturi'},
            'note': {
              'en': 'From news reports',
              'hi': 'समाचार रिपोर्टों के अनुसार'
            },
            'checked': '2026-11-12',
          },
        ],
        'sections': {
          'landmark': {
            'title': {'en': 'Landmark events', 'hi': 'प्रमुख घटनाएँ'},
            'items': [
              {
                'id': 'a1',
                'date': '2025-01-27',
                'label': {'en': '27 Jan 2025', 'hi': '27 जन. 2025'},
                'text': {
                  'en': 'Uniform Civil Code came into force.',
                  'hi': 'समान नागरिक संहिता लागू हुई।'
                },
              },
            ],
          },
          'economy': {
            'title': {
              'en': 'Economy & schemes',
              'hi': 'अर्थव्यवस्था एवं योजनाएँ'
            },
            'items': [
              {
                'id': 'b1',
                'date': '2026-11-11',
                'label': {'en': '11 Nov', 'hi': '11 नव.'},
                'text': hindiOnly
                    ? {'hi': 'आपदा प्रभावितों को राहत राशि बढ़ी'}
                    : {'en': 'Disaster compensation doubled to Rs 8 lakh'},
                'source': 'India Today',
                'url': 'https://example.com/story',
              },
              {
                'id': 'b2',
                'date': '2026-07-01',
                'label': {'en': '1 Jul', 'hi': '1 जुल.'},
                'text': {
                  'en':
                      'Minority Education Authority replaced the Madrasa Board.',
                  'hi': 'अल्पसंख्यक शिक्षा प्राधिकरण ने मदरसा बोर्ड की जगह ली।'
                },
              },
            ],
          },
          'events': {
            'title': {
              'en': 'Events, pilgrimage & governance',
              'hi': 'घटनाएँ, तीर्थाटन एवं शासन'
            },
            'items': [
              {
                'id': 'c1',
                'date': '2026-11-11',
                'label': {'en': '11 Nov', 'hi': '11 नव.'},
                'text': {'en': 'Kedarnath Dham portals closed for winter'},
                'source': 'Pioneer Edge',
                'url': 'http://insecure.example.com/x',
              },
            ],
          },
        },
      };

  group('the daily sections in the file', () {
    test('who\'s who and the three sections are read', () {
      final c = NewsCapsule.parse(capsuleJson(extra: daily()));
      expect(c.hasDaily, isTrue);
      expect(c.whosWho.map((w) => w.key), ['governor', 'chief_secretary']);
      expect(c.whosWho.first.name.hi, 'डॉ. ढाल सिंह बिसेन');
      expect(c.whosWho.first.checked, '2026-11-12');
      expect(c.sections.map((s) => s.key), ['landmark', 'economy', 'events']);
      expect(c.sections[1].items.first.source, 'India Today');
    });

    test('a file from before the daily sections still loads', () {
      final c = NewsCapsule.parse(capsuleJson());
      expect(c.hasDaily, isFalse);
      expect(c.whosWho, isEmpty);
      expect(c.sections, isEmpty);
    });

    test('only https links are kept on entries', () {
      final c = NewsCapsule.parse(capsuleJson(extra: daily()));
      expect(c.sections[1].items.first.url, 'https://example.com/story');
      expect(c.sections[2].items.first.url, ''); // http link dropped
    });

    test('damaged entries are skipped, good ones kept', () {
      final c = NewsCapsule.parse(capsuleJson(extra: {
        'whos_who': [
          {
            'key': 'x',
            'office': 'oops',
            'name': {'en': 'A B'}
          },
          {
            'key': 'y',
            'office': {'en': 'Governor'},
            'name': {'en': ''}
          },
          'nonsense',
          {
            'key': 'ok',
            'office': {'en': 'Governor'},
            'name': {'en': 'Real Name'},
            'checked': '2026-11-12'
          },
        ],
        'sections': {
          'landmark': {
            'title': {'en': 'Landmark events'},
            'items': [
              {'id': '1', 'text': {}},
              {'id': '2', 'text': 'plain string'},
              {
                'id': '3',
                'text': {'en': 'x' * 500}
              },
              {
                'id': '4',
                'text': {'en': 'Kept entry'},
                'label': {'en': '1 Jan'}
              },
            ],
          },
          'unknown': {
            'title': {'en': 'Ignored'},
            'items': []
          },
        },
      }));
      expect(c.whosWho.map((w) => w.key), ['ok']);
      expect(c.sections.single.items.single.en, 'Kept entry');
    });

    test('entries for the other language fill in when too few (boundary 3/4)',
        () {
      final c = NewsCapsule.parse(capsuleJson(extra: daily()));
      final eco = c.sections[1];
      final en = eco.forLang(AppLang.en, min: 2);
      expect(en.mixed, isFalse);
      final hi = eco.forLang(AppLang.hi, min: 2);
      expect(
          hi.items.map((i) => i.id), ['b2', 'b1']); // Hindi first, then English
      expect(hi.mixed, isTrue);
      expect(eco.forLang(AppLang.hi, min: 1).mixed, isFalse);
    });
  });

  group('the daily sections on screen', () {
    final repo = loadRepoFromDisk();
    final clock = DateTime.utc(2026, 11, 12, 8);

    Future<void> open(WidgetTester tester, NewsCapsule? saved,
        {AppLang lang = AppLang.en,
        double width = 400,
        bool fails = false}) async {
      tester.view.physicalSize = Size(width * 3, 900 * 3);
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      NewsService.instance = FakeNews()
        ..saved = saved
        ..fresh = saved
        ..fails = fails;
      final state = AppState();
      await state.load();
      state.setLang(lang);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      tester
          .state<NavigatorState>(find.byType(Navigator).first)
          .push(appRoute(CurrentAffairsScreen(now: () => clock)));
      await tester.pumpAndSettle();
    }

    Future<void> reveal(WidgetTester tester, Finder f) async {
      await tester.scrollUntilVisible(f, 300);
      await tester.pumpAndSettle();
    }

    testWidgets(
        'English: who\'s who and the sections, with no year in the headings',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())));
      await reveal(tester, find.text("Who's who"));
      expect(find.text('Dr. Dhal Singh Bisen'), findsOneWidget);
      expect(
          find.textContaining(
              'Governor · Took charge on 19 October 2026 · checked 12 Nov'),
          findsOneWidget);
      for (final heading in [
        'Landmark events',
        'Economy & schemes',
        'Events, pilgrimage & governance'
      ]) {
        await reveal(tester, find.text(heading));
        expect(find.text(heading), findsOneWidget);
      }
      // no heading carries a year in brackets or after "of"
      expect(find.textContaining(RegExp(r'\(20\d\d\)')), findsNothing);
      expect(find.textContaining('Landmark events of'), findsNothing);
    });

    testWidgets(
        'the page says when it was last checked and that old items stay',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())));
      await reveal(
          tester, find.textContaining('Last checked 12 Nov, 12:01 AM'));
      expect(
          find.textContaining('When there is nothing new, the last items stay'),
          findsOneWidget);
    });

    testWidgets('this year\'s items show no year, older ones keep it',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())));
      await reveal(tester, find.text('27 Jan 2025'));
      expect(find.text('27 Jan 2025'), findsOneWidget);
      await reveal(tester, find.text('11 Nov').first);
      expect(find.text('11 Nov'), findsWidgets);
    });

    testWidgets('Hindi: Hindi headings, labels and text', (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())),
          lang: AppLang.hi);
      await reveal(tester, find.text('कौन क्या है'));
      expect(find.text('डॉ. ढाल सिंह बिसेन'), findsOneWidget);
      await reveal(tester, find.text('अर्थव्यवस्था एवं योजनाएँ'));
      await reveal(tester, find.text('घटनाएँ, तीर्थाटन एवं शासन'));
      expect(find.textContaining('जाँचा'), findsWidgets);
    });

    testWidgets(
        'an entry that exists in one language only still shows in the other',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())),
          lang: AppLang.hi);
      await reveal(
          tester, find.text('Kedarnath Dham portals closed for winter'));
      expect(find.text('Kedarnath Dham portals closed for winter'),
          findsOneWidget);
    });

    testWidgets('a name without a Hindi spelling shows in English script',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())),
          lang: AppLang.hi);
      await reveal(tester, find.text('Radha Raturi'));
      expect(find.text('Radha Raturi'), findsOneWidget);
    });

    testWidgets(
        'a capsule from before the daily sections shows the bundled notes',
        (tester) async {
      await open(tester, NewsCapsule.parse(capsuleJson()));
      await reveal(tester, find.text('Curated notes and quiz'));
      expect(find.text("Who's who"), findsOneWidget); // bundled copy
    });

    testWidgets('offline with nothing saved shows the bundled notes',
        (tester) async {
      await open(tester, null, fails: true);
      await reveal(tester, find.text('Curated notes and quiz'));
      expect(find.textContaining('Up to 10 November 2026'),
          findsNothing); // intro is below, but never a "today" claim
    });

    testWidgets('no overflow on small phones with the daily sections',
        (tester) async {
      for (final lang in AppLang.values) {
        for (final w in [320.0, 360.0]) {
          await open(tester, NewsCapsule.parse(capsuleJson(extra: daily())),
              lang: lang, width: w);
          for (var i = 0; i < 6; i++) {
            await tester.drag(
                find.byType(Scrollable).first, const Offset(0, -500));
            await tester.pumpAndSettle();
          }
          expect(tester.takeException(), isNull, reason: '$lang $w');
        }
      }
    });

    testWidgets('the home tile shows when the capsule was last checked',
        (tester) async {
      tester.view.physicalSize = const Size(400 * 3, 900 * 3);
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      NewsService.instance = FakeNews()
        ..saved = NewsCapsule.parse(capsuleJson(extra: daily()))
        ..fails = true;
      final state = AppState();
      await state.load();
      state.setLang(AppLang.en);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(
          find.text('Current affairs capsule'), 300);
      expect(find.text('Checked 12 Nov, 12:01 AM'), findsOneWidget);
    });

    testWidgets('without a saved capsule the home tile shows the bundled date',
        (tester) async {
      tester.view.physicalSize = const Size(400 * 3, 900 * 3);
      tester.view.devicePixelRatio = 3;
      addTearDown(tester.view.reset);
      NewsService.instance = NoNews();
      final state = AppState();
      await state.load();
      state.setLang(AppLang.en);
      await tester.pumpWidget(UkLearningApp(repo: repo, state: state));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(
          find.text('Current affairs capsule'), 300);
      expect(find.textContaining('Up to'), findsOneWidget);
    });
  });
}
