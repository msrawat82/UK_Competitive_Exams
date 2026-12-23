import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:uk_learning_app/data/mock_test.dart';
import 'package:uk_learning_app/data/models.dart';

import 'test_helpers.dart';

/// Data-quality tests over everything bundled with the app: every question,
/// note, link and district. A mock test is only as good as its questions.
void main() {
  final repo = loadRepoFromDisk();
  final devanagari = RegExp(r'[ऀ-ॿ]');

  String norm(String s) =>
      s.toLowerCase().replaceAll(RegExp(r'\s+'), ' ').trim();

  // Two questions may share their words and differ only in what is drawn.
  String drawing(Question q) => [
        for (final f in [q.figure, ...?q.optionFigures])
          if (f != null) '${f.shapes}',
        if (q.table != null)
          '${[
            for (final r in q.table!.rows)
              for (final c in r) c.en
          ]}',
      ].join();

  group('every question', () {
    test('has a unique id', () {
      final seen = <String>{};
      final dupes = <String>[];
      for (final q in repo.questions) {
        if (!seen.add(q.id)) dupes.add(q.id);
      }
      expect(dupes, isEmpty);
    });

    test('has 4 distinct non-empty options and a valid answer index', () {
      final bad = <String>[];
      for (final q in repo.questions) {
        if (q.options.length != 4) {
          bad.add('${q.id}: ${q.options.length} options');
        }
        if (q.answer < 0 || q.answer >= q.options.length) {
          bad.add('${q.id}: answer ${q.answer} out of range');
        }
        final en = q.options.map((o) => norm(o.en)).toList();
        final hi = q.options.map((o) => norm(o.hi)).toList();
        if (en.any((o) => o.isEmpty) || hi.any((o) => o.isEmpty)) {
          bad.add('${q.id}: empty option');
        }
        if (en.toSet().length != en.length) {
          bad.add('${q.id}: repeated English option');
        }
        if (hi.toSet().length != hi.length) {
          bad.add('${q.id}: repeated Hindi option');
        }
      }
      expect(bad, isEmpty, reason: bad.take(15).join('\n'));
    });

    test('has text, options and an explanation in both languages', () {
      final bad = <String>[];
      for (final q in repo.questions) {
        for (final (label, t) in [
          ('question', q.text),
          ('explanation', q.explanation),
        ]) {
          if (t.en.trim().isEmpty) bad.add('${q.id}: $label has no English');
          if (t.hi.trim().isEmpty) bad.add('${q.id}: $label has no Hindi');
        }
      }
      expect(bad, isEmpty, reason: bad.take(15).join('\n'));
    });

    test('Hindi text really is Hindi (Devanagari) when the English is prose',
        () {
      final bad = <String>[];
      for (final q in repo.questions) {
        final en = q.text.en;
        final hi = q.text.hi;
        final prose =
            RegExp(r'[A-Za-z]{4,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}').hasMatch(en);
        if (prose && !devanagari.hasMatch(hi) && hi.trim() == en.trim()) {
          // English-language questions (grammar, vocabulary) are meant to be
          // the same in both languages.
          if (q.subject != 'english') bad.add('${q.id} [${q.subject}] $hi');
        }
      }
      expect(bad.length, lessThan(repo.questions.length * 0.02),
          reason: '${bad.length} untranslated: ${bad.take(8).join('\n')}');
    });

    test('has no leftover template markers or stray whitespace', () {
      final marker = RegExp(
          r'\{[a-z_]+\}|TODO|FIXME|lorem ipsum|\bnan\b|\bNaN\b|\bnull\b|\bundefined\b|%s|\$\{');
      final bad = <String>[];
      void check(String id, String where, String text) {
        if (marker.hasMatch(text)) bad.add('$id $where has a marker: $text');
        if (text != text.trim()) bad.add('$id $where has edge spaces');
        if (text.contains('  ')) bad.add('$id $where has a double space');
      }

      for (final q in repo.questions) {
        for (final l in [q.text.en, q.text.hi]) {
          check(q.id, 'question', l);
        }
        for (final o in q.options) {
          check(q.id, 'option', o.en);
          check(q.id, 'option', o.hi);
        }
        check(q.id, 'explanation', q.explanation.en);
        check(q.id, 'explanation', q.explanation.hi);
      }
      expect(bad, isEmpty, reason: '${bad.length}: ${bad.take(12).join('\n')}');
    });

    test('questions are neither tiny nor huge', () {
      final bad = <String>[];
      for (final q in repo.questions) {
        final n = q.text.en.length;
        if (n < 5 || n > 700) bad.add('${q.id}: ${q.text.en.length} chars');
        for (final o in q.options) {
          if (o.en.length > 250) bad.add('${q.id}: option of ${o.en.length}');
        }
      }
      expect(bad, isEmpty, reason: bad.take(10).join('\n'));
    });

    test('the same question never appears twice with different ids', () {
      final byText = <String, String>{};
      final dupes = <String>[];
      for (final q in repo.questions) {
        final key = '${q.subject}|${norm(q.text.en)}|'
            '${norm(q.options[q.answer].en)}|${drawing(q)}';
        final prev = byText[key];
        if (prev != null) {
          dupes.add('$prev = ${q.id}: ${q.text.en}');
        } else {
          byText[key] = q.id;
        }
      }
      expect(dupes, isEmpty,
          reason: '${dupes.length}: ${dupes.take(8).join('\n')}');
    });

    test('no wrong option is also a correct answer of the same question text',
        () {
      // "Which folk dance belongs to Punjab?" has two right answers (Bhangra,
      // Giddha). A question must never offer one as a wrong option for the
      // other, or a learner who picks it is marked wrong.
      final correct = <String, Set<String>>{};
      for (final q in repo.questions) {
        correct
            .putIfAbsent(
                '${q.subject}|${norm(q.text.en)}|${drawing(q)}', () => {})
            .add(norm(q.options[q.answer].en));
      }
      final bad = <String>[];
      for (final q in repo.questions) {
        final all = correct['${q.subject}|${norm(q.text.en)}|${drawing(q)}']!;
        for (var i = 0; i < q.options.length; i++) {
          if (i != q.answer && all.contains(norm(q.options[i].en))) {
            bad.add(
                '${q.id}: "${q.options[i].en}" is also right for: ${q.text.en}');
          }
        }
      }
      expect(bad, isEmpty, reason: '${bad.length}\n${bad.take(8).join('\n')}');
    });

    test('the correct answer is spread over A, B, C and D (no giveaway)', () {
      final counts = List.filled(4, 0);
      for (final q in repo.questions) {
        counts[q.answer]++;
      }
      for (final c in counts) {
        final share = c / repo.questions.length;
        expect(share, inInclusiveRange(0.20, 0.30), reason: '$counts');
      }
    });

    test('the answer position is balanced inside every subject', () {
      final bySubject = <String, List<int>>{};
      for (final q in repo.questions) {
        bySubject.putIfAbsent(q.subject, () => List.filled(4, 0))[q.answer]++;
      }
      bySubject.forEach((subject, counts) {
        final total = counts.reduce((a, b) => a + b);
        if (total < 100) return;
        for (final c in counts) {
          expect(c / total, inInclusiveRange(0.15, 0.35),
              reason: '$subject $counts');
        }
      });
    });

    test('the longest option is not always the right one', () {
      var longest = 0, n = 0;
      for (final q in repo.questions) {
        final lengths = q.options.map((o) => o.en.length).toList();
        final max = lengths.reduce((a, b) => a > b ? a : b);
        if (lengths.where((l) => l == max).length == 1) {
          n++;
          if (lengths[q.answer] == max) longest++;
        }
      }
      // Chance is about 25%; a strong skew would be an exam-taking trick.
      expect(longest / n, lessThan(0.40));
    });

    test('"why wrong" lines up with the options and never explains the answer',
        () {
      final bad = <String>[];
      for (final q in repo.questions) {
        final w = q.why;
        if (w == null) continue;
        if (w.length != q.options.length) bad.add('${q.id}: why length');
        if (q.answer < w.length && w[q.answer] != null) {
          bad.add('${q.id}: a reason given for the correct option');
        }
      }
      expect(bad, isEmpty, reason: bad.take(10).join('\n'));
    });

    test('belongs to a known subject, and to a known area when it has one', () {
      final bad = <String>[];
      for (final q in repo.questions) {
        if (!repo.subjects.containsKey(q.subject)) {
          bad.add('${q.id}: unknown subject ${q.subject}');
        }
        if (q.area != null && repo.areaNames[q.area] == null) {
          bad.add('${q.id}: unknown area ${q.area}');
        }
      }
      expect(bad, isEmpty, reason: bad.take(10).join('\n'));
    });

    test('the correct option is not obviously wrong by its own explanation',
        () {
      // The explanation of a numeric question normally mentions the answer.
      final bad = <String>[];
      for (final q in repo.questions) {
        final answer = norm(q.options[q.answer].en);
        final expl = norm(q.explanation.en);
        final numeric = RegExp(r'^-?\d+(\.\d+)?$').hasMatch(answer);
        if (numeric && !expl.contains(answer) && expl.isNotEmpty) {
          final others = q.options
              .where((o) => norm(o.en) != answer)
              .map((o) => norm(o.en))
              .where((o) => RegExp(r'^-?\d+(\.\d+)?$').hasMatch(o));
          // Flag only when the explanation names a *different* option value.
          if (others.any((o) =>
                  RegExp('(^|[^\\d.])${RegExp.escape(o)}([^\\d.]|\$)')
                      .hasMatch(expl)) &&
              !expl.contains(answer)) {
            bad.add(
                '${q.id}: answer $answer but explanation says: ${q.explanation.en}');
          }
        }
      }
      expect(bad.length, lessThan(25),
          reason: '${bad.length}\n${bad.take(8).join('\n')}');
    });
  });

  group('engineering and forest officer exams', () {
    test('engineering papers: 180 questions, 2 marks, a quarter mark off', () {
      for (final id in ['ukpsc_ae', 'ukpsc_je']) {
        final e = repo.exams.firstWhere((x) => x.id == id);
        final technical =
            e.papers.where((p) => p.sections.first.questions == 180);
        expect(technical.length, 6, reason: '$id needs 3 branches × 2 papers');
        for (final p in technical) {
          expect(p.negativeMarking, 0.25);
          expect(p.durationMinutes, 180);
          expect(p.sections.first.marksPerQuestion, 2);
        }
      }
    });

    test('the two papers of a branch use different question pools', () {
      final e = repo.exams.firstWhere((x) => x.id == 'ukpsc_ae');
      for (final branch in ['civil', 'electrical', 'mechanical']) {
        final one = e.papers.firstWhere((p) => p.id == '${branch}_p1');
        final two = e.papers.firstWhere((p) => p.id == '${branch}_p2');
        expect(
            one.sections.first.subjects
                .toSet()
                .intersection(two.sections.first.subjects.toSet()),
            isEmpty,
            reason: '$branch papers must not draw from the same subject');
      }
    });

    test('Forest Range Officer prelims is 150 questions in 2 hours', () {
      final p = repo.exams.firstWhere((x) => x.id == 'ukpsc_fro').papers.single;
      expect(p.totalQuestions, 150);
      expect(p.durationMinutes, 120);
      expect(p.negativeMarking, 0.25);
    });
  });

  group('patterns and formats from the past papers', () {
    List<int> split(String exam) => repo.exams
        .firstWhere((e) => e.id == exam)
        .papers
        .first
        .sections
        .map((s) => s.questions)
        .toList();

    test('UKSSSC papers follow Hindi 20, GS 40, Uttarakhand 40', () {
      for (final id in [
        'uksssc_graduate',
        'uksssc_forest_guard',
        'uk_police_constable'
      ]) {
        expect(split(id), [20, 40, 40], reason: id);
      }
      expect(split('uksssc_inter_group_c'), [75, 25]);
    });

    test('Sub-Inspector has two papers of 300 and 100 questions', () {
      final si = repo.exams.firstWhere((e) => e.id == 'uk_police_si');
      expect(si.papers.map((p) => p.totalQuestions).toList(), [300, 100]);
    });

    test('exam-style formats exist in the question bank', () {
      int count(String needle) =>
          repo.questions.where((q) => q.text.en.contains(needle)).length;
      expect(count('Which of the statements given above'), greaterThan(150));
      expect(count('Match List-I'), greaterThan(150));
      expect(count('Arrange the following'), greaterThan(80));
      expect(count('Assertion (A)'), greaterThan(20));
      expect(count(' NOT '), greaterThan(30));
    });

    test('every subject carries a real share of exam-style questions', () {
      // Multi-statement, match-the-list, ordering, "which is NOT",
      // assertion-reason, conclusions and sentence checks (English or Hindi).
      final style = RegExp(
          r'Consider the following|Statements?:|Assertion|Match List|'
          r'Arrange the following|\bNOT\b|Conclusions?:|Assumptions?:|'
          r'Courses of action|निम्नलिखित (कथनों|वाक्यों|वर्तनियों|सूत्रों)|'
          r'सुमेलित|व्यवस्थित कीजिए|नहीं (है|हैं|होता|होती|बना)\?|अभिकथन|कथन:');
      const minimum = {
        'uk_gk': 0.2,
        'gs_history': 0.2,
        'gs_polity': 0.2,
        'gs_geography': 0.2,
        'gs_economy': 0.2,
        'science': 0.2,
        'environment': 0.2,
        'pedagogy': 0.25,
        'computer': 0.25,
        'defence': 0.25,
        'hindi': 0.2,
        'maths': 0.2,
        'reasoning': 0.15,
        'english': 0.1,
        'civil_theory': 0.15,
        'civil_works': 0.15,
        'elec_core': 0.15,
        'elec_systems': 0.15,
        'mech_core': 0.15,
        'mech_thermal': 0.15,
      };
      minimum.forEach((subject, share) {
        // Figure questions are a format of their own, so the share is taken
        // among the questions asked in words.
        final all = repo.questions
            .where((q) => q.subject == subject && !q.hasFigure)
            .toList();
        final styled = all.where((q) => style.hasMatch(q.text.en)).length;
        expect(styled / all.length, greaterThanOrEqualTo(share),
            reason: '$subject: $styled of ${all.length} are exam-style');
      });
    });
  });

  group('mock tests across the whole app', () {
    // Engineering exams have two full sets per technical paper so far and the
    // Sub-Inspector Hindi/science sections fewer than 20; the
    // other sets open as questions are added (the exam page says "X of 20
    // sets are ready"). Remove an exam from this list once it reaches 20.
    const growing = {'ukpsc_ae', 'ukpsc_je', 'uk_police_si'};

    test('every paper has 20 non-repeating sets of the full length', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          if (p.descriptive) continue;
          final sets = MockTestBuilder.uniqueSets(repo, e, p);
          if (growing.contains(e.id)) {
            expect(sets, greaterThanOrEqualTo(2),
                reason: '${e.id}/${p.id} has fewer than 2 sets');
            expect(MockTestBuilder.availableCount(repo, p), p.totalQuestions,
                reason: '${e.id}/${p.id} first set is not full length');
          } else {
            expect(sets, MockTestBuilder.setCount,
                reason: '${e.id}/${p.id} offers fewer than 20 unique sets');
          }
        }
      }
    });

    test('no question is shared between any two sets of a paper', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          if (p.descriptive) continue;
          final owner = <String, int>{};
          // Only the sets the app offers (sets beyond them are "coming soon").
          final offered = MockTestBuilder.uniqueSets(repo, e, p);
          for (var s = 0; s < offered; s++) {
            final t = MockTestBuilder.build(repo, e, p, setIndex: s);
            for (final q in t.allQuestions) {
              final prev = owner[q.id];
              expect(prev, isNull,
                  reason: '${e.id}/${p.id}: ${q.id} is in sets $prev and $s');
              owner[q.id] = s;
            }
          }
        }
      }
    });

    test('a section only contains questions of its own subjects', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          if (p.descriptive) continue;
          final t = MockTestBuilder.build(repo, e, p, setIndex: 3);
          for (var i = 0; i < t.sections.length; i++) {
            final allowed = p.sections[i].subjects.toSet();
            for (final q in t.sections[i].questions) {
              expect(allowed.contains(q.subject), isTrue,
                  reason: '${e.id}/${p.id} section $i has ${q.subject}');
            }
          }
        }
      }
    });

    test('every set has a mix of correct-answer positions', () {
      for (final e in repo.exams) {
        for (final p in e.papers) {
          if (p.descriptive) continue;
          final t = MockTestBuilder.build(repo, e, p, setIndex: 0);
          if (t.questionCount < 40) continue;
          final counts = List.filled(4, 0);
          for (final q in t.allQuestions) {
            counts[q.answer]++;
          }
          for (final c in counts) {
            expect(c / t.questionCount, inInclusiveRange(0.10, 0.40),
                reason: '${e.id}/${p.id} $counts');
          }
        }
      }
    });
  });

  group('exams, notes, districts and links', () {
    test('every exam has the fields the screens need, in both languages', () {
      for (final e in repo.exams) {
        for (final (label, t) in [
          ('name', e.name),
          ('shortName', e.shortName),
          ('body', e.body),
          ('eligibility', e.eligibility),
        ]) {
          expect(t.en.trim(), isNotEmpty, reason: '${e.id} $label (en)');
          expect(t.hi.trim(), isNotEmpty, reason: '${e.id} $label (hi)');
        }
        expect(e.papers, isNotEmpty, reason: e.id);
        for (final p in e.papers) {
          expect(p.durationMinutes, greaterThan(0), reason: '${e.id}/${p.id}');
          expect(p.negativeMarking, inInclusiveRange(0, 1),
              reason: '${e.id}/${p.id}');
          expect(p.totalMarks, greaterThan(0), reason: '${e.id}/${p.id}');
        }
      }
    });

    test('exam ids and paper ids are unique', () {
      final ids = repo.exams.map((e) => e.id).toList();
      expect(ids.toSet().length, ids.length);
      for (final e in repo.exams) {
        final p = e.papers.map((p) => p.id).toList();
        expect(p.toSet().length, p.length, reason: e.id);
      }
    });

    test('every note topic has a title and content in both languages', () {
      final bad = <String>[];
      for (final s in repo.subjects.values) {
        final seen = <String>{};
        for (final t in s.topics) {
          if (!seen.add(t.id)) bad.add('${s.id}/${t.id}: duplicate topic id');
          if (t.title.en.trim().isEmpty || t.title.hi.trim().isEmpty) {
            bad.add('${s.id}/${t.id}: title');
          }
          if (t.content.en.trim().isEmpty || t.content.hi.trim().isEmpty) {
            bad.add('${s.id}/${t.id}: content');
          }
        }
      }
      expect(bad, isEmpty, reason: bad.take(10).join('\n'));
    });

    test('every web link is https and well formed', () {
      final urls = <String>{};
      for (final e in repo.exams) {
        urls.add(e.officialSite);
      }
      for (final f in Directory('assets/content')
          .listSync(recursive: true)
          .whereType<File>()
          .where((f) => f.path.endsWith('links.json'))) {
        urls.addAll(RegExp(r'https?://[^"\s]+')
            .allMatches(f.readAsStringSync())
            .map((m) => m.group(0)!));
      }
      final bad = <String>[];
      for (final u in urls) {
        if (u.isEmpty) continue;
        final uri = Uri.tryParse(u);
        if (uri == null || uri.scheme != 'https' || uri.host.isEmpty) {
          bad.add(u);
        }
      }
      expect(bad, isEmpty);
    });

    test('every bundled JSON file parses', () {
      final bad = <String>[];
      for (final f in Directory('assets')
          .listSync(recursive: true)
          .whereType<File>()
          .where((f) => f.path.endsWith('.json'))) {
        try {
          jsonDecode(f.readAsStringSync());
        } catch (e) {
          bad.add('${f.path}: $e');
        }
      }
      expect(bad, isEmpty);
    });

    test('the app never uses "UK" to mean Uttarakhand in visible text', () {
      // "UKSSSC", "UKPSC" and "UTET" are real names. A bare "UK" is not.
      final uk = RegExp(r'\bUK\b');
      final hits = <String>[];
      for (final f in [
        File('lib/l10n/strings.dart'),
        ...Directory('assets/content')
            .listSync(recursive: true)
            .whereType<File>()
            .where((f) => f.path.endsWith('.json')),
      ]) {
        final text = f.readAsStringSync();
        for (final m in uk.allMatches(text)) {
          final around = text.substring((m.start - 40).clamp(0, text.length),
              (m.end + 40).clamp(0, text.length));
          hits.add('${f.path}: …${around.replaceAll('\n', ' ')}…');
        }
      }
      // Any remaining use must be about the United Kingdom.
      final bad = hits.where((h) => !RegExp(
              r'United Kingdom|Britain|British|London|England|Scotland|Wales|Parliament|Brexit|UK-|UK\.|UK,|UK \(|the UK|in UK|of UK|UK is|UK has|UK and|UK to|UK Parl',
              caseSensitive: false)
          .hasMatch(h));
      expect(bad, isEmpty, reason: bad.take(10).join('\n'));
    });

    test('the assistant\'s name appears nowhere in the project', () {
      final name = RegExp('clau${'de'}', caseSensitive: false);
      final hits = <String>[];
      for (final dir in [
        'lib',
        'assets',
        'test',
        'tool',
        'web',
        'android/app/src'
      ]) {
        if (!Directory(dir).existsSync()) continue;
        for (final f
            in Directory(dir).listSync(recursive: true).whereType<File>()) {
          if (f.path.endsWith('.png') ||
              f.path.endsWith('.jpg') ||
              f.path.endsWith('.webp') ||
              f.path.endsWith('.ttf') ||
              f.path.endsWith('.otf')) {
            continue;
          }
          try {
            if (name.hasMatch(f.readAsStringSync())) hits.add(f.path);
          } catch (_) {}
        }
      }
      expect(hits, isEmpty);
    });
  });
}
