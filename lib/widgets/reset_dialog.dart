import 'package:flutter/material.dart';

import '../l10n/strings.dart';
import '../state/app_scope.dart';
import 'ui_helpers.dart';

/// Asks before wiping all saved progress, then confirms with a snackbar.
Future<void> confirmResetAll(BuildContext context) async {
  final lang = context.langRead;
  final state = AppScope.read(context);
  final messenger = ScaffoldMessenger.of(context);
  final ok = await showDialog<bool>(
    context: context,
    builder: (context) => AlertDialog(
      scrollable: true,
      title: Text(Strings.get('reset_all', lang)),
      content: Text(Strings.get('reset_all_body', lang)),
      actions: [
        TextButton(
            onPressed: () => Navigator.of(context).pop(false),
            child: Text(Strings.get('cancel', lang))),
        FilledButton(
          style: FilledButton.styleFrom(backgroundColor: wrongColor),
          onPressed: () => Navigator.of(context).pop(true),
          child: Text(Strings.get('reset', lang)),
        ),
      ],
    ),
  );
  if (ok != true) return;
  state.resetAll();
  messenger
      .showSnackBar(SnackBar(content: Text(Strings.get('reset_done', lang))));
}

class ResetAllButton extends StatelessWidget {
  const ResetAllButton({super.key});

  @override
  Widget build(BuildContext context) => OutlinedButton.icon(
        style: OutlinedButton.styleFrom(foregroundColor: wrongColor),
        icon: const Icon(Icons.restart_alt),
        label: Text(context.t('reset_all')),
        onPressed: () => confirmResetAll(context),
      );
}
