import 'package:flutter/material.dart';

import '../data/models.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../theme.dart';
import '../widgets/ui_helpers.dart';
import 'practice_screen.dart';
import 'subject_screen.dart';
import '../widgets/fit_text.dart';

/// Everything the student has starred: study topics and questions.
class SavedScreen extends StatelessWidget {
  const SavedScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final repo = AppScope.repoOf(context);
    final theme = Theme.of(context);

    final topics = <(Subject, int)>[];
    for (final key in state.savedTopics) {
      final slash = key.indexOf('/');
      final subject = repo.subjects[key.substring(0, slash)];
      if (subject == null) continue;
      final i =
          subject.topics.indexWhere((t) => t.id == key.substring(slash + 1));
      if (i >= 0) topics.add((subject, i));
    }
    final questions = [
      for (final id in state.savedQuestions)
        if (repo.questionById(id) != null) repo.questionById(id)!,
    ];

    return Scaffold(
      appBar: AppBar(
        flexibleSpace: const AppBarGradient(),
        title: FitText(context.t('saved_title')),
        actions: const [PageLangToggle(), HomeButton()],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 32),
        children: [
          SectionHeader(context.t('saved_topics')),
          if (topics.isEmpty) Text(context.t('saved_empty_topics')),
          for (final (subject, i) in topics)
            Card(
              margin: const EdgeInsets.symmetric(vertical: 4),
              child: ListTile(
                leading: const Icon(Icons.star, color: Color(0xFFFFB300)),
                title: Text(context.l(subject.topics[i].title)),
                subtitle: Text(context.l(subject.name)),
                trailing: const Icon(Icons.chevron_right),
                onTap: () => Navigator.of(context).push(
                  appRoute(TopicScreen(subject: subject, index: i)),
                ),
              ),
            ),
          SectionHeader(context.t('saved_questions')),
          if (questions.isEmpty) Text(context.t('saved_empty_questions')),
          if (questions.isNotEmpty)
            Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: Align(
                alignment: Alignment.centerLeft,
                child: FilledButton.icon(
                  icon: const Icon(Icons.play_arrow),
                  label: Text(context.t('practice_saved')),
                  onPressed: () => Navigator.of(context).push(
                    appRoute(PracticeScreen.custom(
                        questions: questions, mode: PracticeMode.saved)),
                  ),
                ),
              ),
            ),
          for (final q in questions)
            Card(
              margin: const EdgeInsets.symmetric(vertical: 4),
              child: ListTile(
                leading: const Icon(Icons.star, color: Color(0xFFFFB300)),
                title: Text(context.l(q.text),
                    maxLines: 2, overflow: TextOverflow.ellipsis),
                subtitle: Text(
                  repo.subjects[q.subject] == null
                      ? q.subject
                      : context.l(repo.subjects[q.subject]!.name),
                  style: theme.textTheme.bodySmall,
                ),
                trailing: IconButton(
                  tooltip: context.t('unsave'),
                  icon: const Icon(Icons.delete_outline),
                  onPressed: () =>
                      AppScope.read(context).toggleQuestionSaved(q.id),
                ),
              ),
            ),
        ],
      ),
    );
  }
}
