import 'package:flutter/material.dart';

import '../data/mock_test.dart';
import '../data/models.dart';
import '../data/test_session.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../state/purchases.dart';
import '../widgets/ui_helpers.dart';
import 'mock_test_screen.dart';
import 'unlock_screen.dart';
import 'writing_screen.dart';

enum _Choice { resume, startNew, cancel }

/// "Set 3: 12 of 100 answered · 45:10 left"
String sessionProgress(BuildContext context, TestSession s) => Strings.format(
        s.writing ? 'resume_progress_w' : 'resume_progress', context.lang, {
      'a': s.answered,
      'n': s.total,
      't': formatDuration(s.remainingSeconds),
    });

/// Opens set [setIndex] of [paper]. It
///  * asks first if a different set of this paper is unfinished,
///  * sends the learner to the offer if the set is locked,
///  * continues from the saved answers when this set was started before, and
///  * starts fresh (with a note) if the saved answers no longer fit the set.
Future<void> openSet(
    BuildContext context, Exam exam, ExamPaper paper, int setIndex) async {
  final state = AppScope.read(context);
  final repo = AppScope.repoOf(context);
  final purchases = PurchaseScope.read(context);
  final messenger = ScaffoldMessenger.of(context);
  final navigator = Navigator.of(context);
  final lang = context.langRead;

  var set = setIndex;
  var saved = state.sessionFor(exam.id, paper.id);

  if (saved != null && saved.setIndex != set) {
    final other = saved;
    final choice = await showDialog<_Choice>(
      context: context,
      builder: (context) => AlertDialog(
        content: Text(Strings.format('other_unfinished', lang, {
          'a': other.setIndex + 1,
          'b': set + 1,
          'p': sessionProgress(context, other),
        })),
        actions: [
          TextButton(
              onPressed: () => Navigator.of(context).pop(_Choice.cancel),
              child: Text(Strings.get('cancel', lang))),
          TextButton(
              onPressed: () => Navigator.of(context).pop(_Choice.startNew),
              child: Text(Strings.format('start_set', lang, {'n': set + 1}))),
          FilledButton(
              onPressed: () => Navigator.of(context).pop(_Choice.resume),
              child: Text(Strings.format(
                  'resume_set', lang, {'n': other.setIndex + 1}))),
        ],
      ),
    );
    if (choice == null || choice == _Choice.cancel || !context.mounted) return;
    if (choice == _Choice.resume) {
      set = other.setIndex;
    } else {
      state.clearSession(exam.id, paper.id);
      saved = null;
    }
  }

  if (!purchases.canOpenSet(exam.id, set)) {
    final unlocked = await UnlockScreen.open(context, exam);
    if (!unlocked || !context.mounted) return;
  }

  TestSession? resume = saved != null && saved.setIndex == set ? saved : null;
  var dropped = false;

  if (paper.descriptive) {
    final sets = repo.writingSetsFor(exam, paper);
    if (sets.isEmpty) return;
    final writing = sets[set % sets.length];
    if (resume != null &&
        (!resume.writing ||
            resume.signature != WritingTestScreen.signature(writing))) {
      state.clearSession(exam.id, paper.id);
      resume = null;
      dropped = true;
    }
    navigator.push(appRoute(WritingTestScreen(
      exam: exam,
      paper: paper,
      set: writing,
      setIndex: set,
      resume: resume,
    )));
  } else {
    final test = MockTestBuilder.build(repo, exam, paper, setIndex: set);
    if (resume != null &&
        (resume.writing ||
            resume.signature !=
                signatureOf(test.allQuestions.map((q) => q.id)))) {
      state.clearSession(exam.id, paper.id);
      resume = null;
      dropped = true;
    }
    navigator.push(appRoute(MockTestScreen(test: test, resume: resume)));
  }
  if (dropped) {
    messenger.showSnackBar(
        SnackBar(content: Text(Strings.get('set_updated', lang))));
  }
}

/// Continues an unfinished test (from the home screen).
Future<void> resumeSession(BuildContext context, TestSession session) async {
  final repo = AppScope.repoOf(context);
  final exam = repo.examById(session.examId);
  if (exam == null) return;
  final paper = exam.papers.where((p) => p.id == session.paperId).firstOrNull;
  if (paper == null) {
    AppScope.read(context).clearSession(session.examId, session.paperId);
    return;
  }
  await openSet(context, exam, paper, session.setIndex);
}
