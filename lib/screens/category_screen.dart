import 'package:flutter/material.dart';

import '../theme.dart';

import '../data/models.dart';
import '../state/app_scope.dart';
import '../state/lang_scope.dart';
import '../widgets/ui_helpers.dart';
import 'exam_screen.dart';

/// One of the three exam groups shown on the home page.
class ExamGroup {
  const ExamGroup({
    required this.category,
    required this.titleKey,
    required this.descKey,
    required this.icon,
    required this.color,
    required this.color2,
  });

  final ExamCategory category;
  final String titleKey;
  final String descKey;
  final IconData icon;
  final Color color;

  /// Second colour of the tile gradient.
  final Color color2;

  LinearGradient get gradient => LinearGradient(
        begin: Alignment.topLeft,
        end: Alignment.bottomRight,
        colors: [color, color2],
      );
}

const examGroups = [
  ExamGroup(
    category: ExamCategory.state,
    titleKey: 'cat_state',
    descKey: 'cat_state_desc',
    icon: Icons.account_balance,
    color: Color(0xFF00A86B),
    color2: Color(0xFF00C2C7),
  ),
  ExamGroup(
    category: ExamCategory.defence,
    titleKey: 'cat_defence',
    descKey: 'cat_defence_desc',
    icon: Icons.military_tech,
    color: Color(0xFF4F2BE8),
    color2: Color(0xFF1F8BFF),
  ),
  ExamGroup(
    category: ExamCategory.national,
    titleKey: 'cat_national',
    descKey: 'cat_national_desc',
    icon: Icons.public,
    color: Color(0xFFFF6A00),
    color2: Color(0xFFFF2E7E),
  ),
];

/// Second level: the exams in one group.
class CategoryScreen extends StatelessWidget {
  const CategoryScreen({super.key, required this.group});

  final ExamGroup group;

  @override
  Widget build(BuildContext context) {
    final repo = AppScope.repoOf(context);
    final exams =
        repo.exams.where((e) => e.category == group.category).toList();

    return Scaffold(
      appBar: AppBar(
          flexibleSpace: const AppBarGradient(),
          title: Text(context.t(group.titleKey)),
          actions: const [PageLangToggle(), HomeButton()]),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 32),
        children: [
          Text(context.t(group.descKey),
              style: Theme.of(context).textTheme.bodyMedium),
          const SizedBox(height: 8),
          for (final exam in exams) _ExamCard(exam: exam, color: group.color),
        ],
      ),
    );
  }
}

class _ExamCard extends StatelessWidget {
  const _ExamCard({required this.exam, required this.color});

  final Exam exam;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final paper = exam.papers.first;
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 6),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () =>
            Navigator.of(context).push(appRoute(ExamScreen(exam: exam))),
        child: Padding(
          padding: const EdgeInsets.all(14),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                width: 44,
                height: 44,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  gradient: LinearGradient(
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                    colors: [color, Color.lerp(color, Colors.white, 0.35)!],
                  ),
                  boxShadow: [
                    BoxShadow(
                        color: color.withValues(alpha: 0.35),
                        blurRadius: 8,
                        offset: const Offset(0, 3))
                  ],
                ),
                child: Icon(iconFor(exam.icon), color: Colors.white, size: 22),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(context.l(exam.name),
                        style: theme.textTheme.titleSmall
                            ?.copyWith(fontWeight: FontWeight.w700)),
                    const SizedBox(height: 4),
                    Text(context.l(exam.posts),
                        style: theme.textTheme.bodySmall,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis),
                    const SizedBox(height: 8),
                    Wrap(
                      spacing: 6,
                      runSpacing: 6,
                      children: [
                        _Tag(
                            icon: Icons.school_outlined,
                            text: context.l(exam.eligibility).split(';').first),
                        _Tag(
                          icon: Icons.timer_outlined,
                          text:
                              '${paper.totalQuestions} ${context.t('questions_short')} · ${paper.durationMinutes} ${context.t('minutes_short')}',
                        ),
                      ],
                    ),
                    if (!exam.career.isEmpty) ...[
                      const SizedBox(height: 8),
                      CareerPath(text: context.l(exam.career), color: color),
                    ],
                  ],
                ),
              ),
              const Icon(Icons.chevron_right),
            ],
          ),
        ),
      ),
    );
  }
}

/// Career path drawn as steps joined by arrow icons. The content uses "→"
/// between steps and ";" between separate tracks (e.g. Patwari track; VDO track).
class CareerPath extends StatelessWidget {
  const CareerPath({super.key, required this.text, required this.color});

  final String text;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final style = Theme.of(context).textTheme.bodySmall;
    final tracks =
        text.split(';').map((t) => t.trim()).where((t) => t.isNotEmpty);

    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(8),
      decoration: BoxDecoration(
        color: color.withAlpha(22),
        borderRadius: BorderRadius.circular(8),
        border: Border(left: BorderSide(color: color, width: 3)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(Icons.trending_up, size: 16, color: color),
              const SizedBox(width: 6),
              Text(context.t('career'),
                  style: style?.copyWith(fontWeight: FontWeight.w700)),
            ],
          ),
          for (final track in tracks)
            Padding(
              padding: const EdgeInsets.only(top: 4),
              child: Wrap(
                crossAxisAlignment: WrapCrossAlignment.center,
                runSpacing: 2,
                children: [
                  for (final (i, step)
                      in track.split('→').map((s) => s.trim()).indexed) ...[
                    if (i > 0)
                      Padding(
                        padding: const EdgeInsets.symmetric(horizontal: 3),
                        child:
                            Icon(Icons.arrow_forward, size: 13, color: color),
                      ),
                    Text(step, style: style),
                  ],
                ],
              ),
            ),
        ],
      ),
    );
  }
}

class _Tag extends StatelessWidget {
  const _Tag({required this.icon, required this.text});

  final IconData icon;
  final String text;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(
          color: scheme.surfaceContainerHighest,
          borderRadius: BorderRadius.circular(8)),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 14, color: scheme.onSurfaceVariant),
          const SizedBox(width: 4),
          Flexible(
            child: Text(
              text,
              style: Theme.of(context).textTheme.labelSmall,
              overflow: TextOverflow.ellipsis,
            ),
          ),
        ],
      ),
    );
  }
}
