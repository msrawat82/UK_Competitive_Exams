import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../widgets/diagram_view.dart';
import '../widgets/notes_view.dart';
import '../widgets/ui_helpers.dart';
import 'practice_screen.dart';
import '../widgets/fit_text.dart';

/// Study notes for one subject, plus a button to practise its questions.
class SubjectScreen extends StatelessWidget {
  const SubjectScreen({super.key, required this.subject});

  final Subject subject;

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final state = AppScope.stateOf(context);
    final lang = context.lang;
    final theme = Theme.of(context);
    final questionCount = repo.questionsFor([subject.id]).length;
    final total = subject.topics.length;
    final read = state.readCount(subject.id);

    final header = barTitle(context, context.l(subject.name));
    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: header.$1,
          bottom: header.$2,
          actions: const [PageLangToggle(), HomeButton()]),
      floatingActionButton: questionCount == 0
          ? null
          : FloatingActionButton.extended(
              icon: const Icon(Icons.quiz_outlined),
              label: Text('${context.t('practice')} ($questionCount)'),
              onPressed: () => Navigator.of(context).push(
                appRoute(PracticeScreen(subject: subject)),
              ),
            ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 4, 16, 96),
        children: [
          SectionHeader(context.t('study_notes')),
          if (total == 0)
            Text(context.t('no_notes'))
          else ...[
            Text(Strings.format('n_read', lang, {'r': read, 't': total}),
                style: theme.textTheme.bodySmall),
            const SizedBox(height: 6),
            LinearProgressIndicator(
              value: read / total,
              minHeight: 6,
              borderRadius: BorderRadius.circular(3),
              color: correctColor,
              backgroundColor: theme.colorScheme.surfaceContainerHighest,
            ),
            const SizedBox(height: 8),
          ],
          for (var i = 0; i < total; i++)
            Card(
              margin: const EdgeInsets.symmetric(vertical: 5),
              child: ListTile(
                leading: state.isRead(subject.id, subject.topics[i].id)
                    ? const Icon(Icons.check_circle, color: correctColor)
                    : CircleAvatar(
                        radius: 14,
                        backgroundColor: theme.colorScheme.primaryContainer,
                        child: Text('${i + 1}',
                            style: theme.textTheme.labelMedium),
                      ),
                title: Text(context.l(subject.topics[i].title)),
                trailing: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    if (state.isTopicSaved(subject.id, subject.topics[i].id))
                      const Icon(Icons.star,
                          color: Color(0xFFFFB300), size: 20),
                    const Icon(Icons.chevron_right),
                  ],
                ),
                onTap: () => Navigator.of(context).push(
                  appRoute(TopicScreen(subject: subject, index: i)),
                ),
              ),
            ),
          if (questionCount == 0) ...[
            const SizedBox(height: 16),
            Text(context.t('no_questions')),
          ],
        ],
      ),
    );
  }
}

/// One topic's notes, with mark-as-read and previous/next navigation.
class TopicScreen extends StatelessWidget {
  const TopicScreen({super.key, required this.subject, required this.index});

  final Subject subject;
  final int index;

  void _open(BuildContext context, int newIndex) {
    Navigator.of(context).pushReplacement(
      appRoute(TopicScreen(subject: subject, index: newIndex)),
    );
  }

  @override
  Widget build(BuildContext context) {
    final state = AppScope.stateOf(context);
    final topic = subject.topics[index];
    final read = state.isRead(subject.id, topic.id);
    final hasNext = index < subject.topics.length - 1;

    final header = barTitle(context, context.l(topic.title));
    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: header.$1,
          bottom: header.$2,
          actions: [
            IconButton(
              tooltip: context.t(
                  state.isTopicSaved(subject.id, topic.id) ? 'unsave' : 'save'),
              icon: Icon(
                state.isTopicSaved(subject.id, topic.id)
                    ? Icons.star
                    : Icons.star_border,
                color: state.isTopicSaved(subject.id, topic.id)
                    ? const Color(0xFFFFC107)
                    : null,
              ),
              onPressed: () =>
                  AppScope.read(context).toggleTopicSaved(subject.id, topic.id),
            ),
            const PageLangToggle(),
            const HomeButton(),
          ]),
      body: SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 32),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              '${context.l(subject.name)} · ${index + 1}/${subject.topics.length}',
              style: Theme.of(context).textTheme.labelMedium,
            ),
            for (final d
                in AppScope.repoOf(context).diagramsFor(subject.id, topic.id))
              DiagramView(diagram: d),
            NotesView(text: context.l(topic.content)),
            const SizedBox(height: 20),
            SizedBox(
              width: double.infinity,
              child: read
                  ? OutlinedButton.icon(
                      icon: const Icon(Icons.check_circle, color: correctColor),
                      label: Text(context.t('read_done')),
                      onPressed: () =>
                          state.setRead(subject.id, topic.id, false),
                    )
                  : FilledButton.tonalIcon(
                      icon: const Icon(Icons.done),
                      label: Text(context.t('mark_read')),
                      onPressed: () =>
                          state.setRead(subject.id, topic.id, true),
                    ),
            ),
            const SizedBox(height: 8),
            Row(
              children: [
                if (index > 0)
                  Flexible(
                    child: TextButton.icon(
                      icon: const Icon(Icons.chevron_left),
                      label: Text(context.t('prev_topic'),
                          overflow: TextOverflow.ellipsis),
                      onPressed: () => _open(context, index - 1),
                    ),
                  ),
                const Spacer(),
                if (hasNext)
                  Flexible(
                    flex: 2,
                    child: FilledButton.icon(
                      icon: const Icon(Icons.chevron_right),
                      label: Text(context.t('next_topic'),
                          overflow: TextOverflow.ellipsis),
                      onPressed: () {
                        state.setRead(subject.id, topic.id, true);
                        _open(context, index + 1);
                      },
                    ),
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
