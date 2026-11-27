import 'package:flutter/widgets.dart';

import '../data/content_repository.dart';
import '../data/models.dart';
import '../l10n/strings.dart';
import 'app_state.dart';
import 'lang_scope.dart';

/// Makes [AppState] and [ContentRepository] available to every screen.
/// Widgets that read the state rebuild when it changes (e.g. language toggle).
class AppScope extends InheritedNotifier<AppState> {
  const AppScope(
      {super.key,
      required AppState state,
      required this.repo,
      required super.child})
      : super(notifier: state);

  final ContentRepository repo;

  static AppScope _find(BuildContext context, {required bool listen}) {
    final scope = listen
        ? context.dependOnInheritedWidgetOfExactType<AppScope>()
        : context.getInheritedWidgetOfExactType<AppScope>();
    assert(scope != null, 'AppScope is missing above this widget');
    return scope!;
  }

  /// Use inside build methods: rebuilds the widget when the state changes.
  static AppState stateOf(BuildContext context) =>
      _find(context, listen: true).notifier!;

  /// Use inside callbacks: reads the state without subscribing.
  static AppState read(BuildContext context) =>
      _find(context, listen: false).notifier!;

  static ContentRepository repoOf(BuildContext context) =>
      _find(context, listen: false).repo;
}

extension L10nContext on BuildContext {
  /// The page's language: its own override if set, otherwise the app language.
  /// Use inside build methods.
  AppLang get lang {
    final appLang = AppScope.stateOf(this).lang;
    return dependOnInheritedWidgetOfExactType<PageLangInherited>()?.lang ??
        appLang;
  }

  /// Same as [lang] but without subscribing; use inside callbacks.
  AppLang get langRead =>
      getInheritedWidgetOfExactType<PageLangInherited>()?.lang ??
      AppScope.read(this).lang;

  /// Translated UI string for [key].
  String t(String key) => Strings.get(key, lang);

  /// Localised content text.
  String l(LText text) => text.of(lang);
}
