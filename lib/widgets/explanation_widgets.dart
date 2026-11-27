import 'package:flutter/material.dart';

import '../data/models.dart';
import '../l10n/strings.dart';
import '../screens/subject_screen.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';

/// The explanation of a question, why the wrong options are wrong, and a
/// "Read more" link to the study topic that covers it.
///
/// With [allWrong] every wrong option that has a reason is listed (answer
/// review); otherwise only the option the learner picked (practice).
class ExplanationDetails extends StatelessWidget {
  const ExplanationDetails({
    super.key,
    required this.question,
    this.chosen,
    this.allWrong = false,
    this.label = false,
  });

  final Question question;
  final int? chosen;
  final bool allWrong;

  /// Prefix the explanation with "Explanation:".
  final bool label;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lang = context.lang;
    final q = question;
    final reasons = <int>[
      for (var i = 0; i < q.options.length; i++)
        if (q.whyNot(i) != null && (allWrong || i == chosen)) i,
    ];
    final link = AppScope.repoOf(context).topicFor(q);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        if (!q.explanation.isEmpty)
          Text(label
              ? '${context.t('explanation')}: ${context.l(q.explanation)}'
              : context.l(q.explanation)),
        for (final i in reasons) ...[
          const SizedBox(height: 8),
          Container(
            width: double.infinity,
            padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
            decoration: BoxDecoration(
              color: const Color(0x14E53935),
              borderRadius: BorderRadius.circular(10),
              border: Border.all(color: const Color(0x33E53935)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  Strings.format(
                      'why_not', lang, {'o': context.l(q.options[i])}),
                  style: theme.textTheme.labelLarge
                      ?.copyWith(fontWeight: FontWeight.w700),
                ),
                const SizedBox(height: 2),
                Text(context.l(q.whyNot(i)!)),
              ],
            ),
          ),
        ],
        if (link != null)
          Align(
            alignment: Alignment.centerLeft,
            child: TextButton.icon(
              style: TextButton.styleFrom(padding: EdgeInsets.zero),
              icon: const Icon(Icons.menu_book_outlined, size: 18),
              label: Text(
                Strings.format('read_more', lang,
                    {'t': context.l(link.$1.topics[link.$2].title)}),
                maxLines: 2,
                overflow: TextOverflow.ellipsis,
              ),
              onPressed: () => Navigator.of(context).push(
                  appRoute(TopicScreen(subject: link.$1, index: link.$2))),
            ),
          ),
      ],
    );
  }
}
