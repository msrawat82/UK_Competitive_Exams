import 'package:flutter/material.dart';

import '../widgets/ui_helpers.dart';

import '../data/models.dart';
import 'app_scope.dart';

/// Lets one page show a different language from the app-wide setting.
/// Every pushed page is wrapped in one (see [appRoute]); the [PageLangToggle]
/// in its app bar switches that page. A page opened from it starts in the
/// same language (exam page → mock test → result), while pages already
/// behind it keep their own setting.
class PageLangScope extends StatefulWidget {
  const PageLangScope({super.key, required this.child});

  final Widget child;

  @override
  State<PageLangScope> createState() => PageLangScopeState();
}

class PageLangScopeState extends State<PageLangScope> {
  /// Open pages, oldest first; a new page copies the language of the last.
  static final List<PageLangScopeState> _open = [];

  AppLang? _override;

  @override
  void initState() {
    super.initState();
    if (_open.isNotEmpty) _override = _open.last._override;
    _open.add(this);
  }

  @override
  void dispose() {
    _open.remove(this);
    super.dispose();
  }

  /// Show this page in [lang]; matching the app language clears the override.
  void setLang(AppLang lang) {
    final appLang = AppScope.read(context).lang;
    setState(() => _override = lang == appLang ? null : lang);
    // Keep the newest page last so pages opened next follow this one.
    _open
      ..remove(this)
      ..add(this);
  }

  @override
  Widget build(BuildContext context) =>
      PageLangInherited(lang: _override, child: widget.child);
}

class PageLangInherited extends InheritedWidget {
  const PageLangInherited(
      {super.key, required this.lang, required super.child});

  final AppLang? lang;

  @override
  bool updateShouldNotify(PageLangInherited oldWidget) =>
      oldWidget.lang != lang;
}

/// A route whose page can switch language on its own.
MaterialPageRoute<T> appRoute<T>(Widget page) =>
    MaterialPageRoute<T>(builder: (_) => PageLangScope(child: page));

/// App-bar button that returns straight to the home page.
class HomeButton extends StatelessWidget {
  const HomeButton({super.key, this.onPressed});

  /// Custom action (e.g. confirm before leaving a mock test).
  final VoidCallback? onPressed;

  static void goHome(BuildContext context) =>
      Navigator.of(context).popUntil((route) => route.isFirst);

  @override
  Widget build(BuildContext context) {
    return IconButton(
      tooltip: context.t('home'),
      icon: const Icon(Icons.home_outlined),
      onPressed: onPressed ?? () => goHome(context),
    );
  }
}

/// App-bar button that switches the current page between Hindi and English.
class PageLangToggle extends StatelessWidget {
  const PageLangToggle({super.key});

  @override
  Widget build(BuildContext context) {
    final scope = context.findAncestorStateOfType<PageLangScopeState>();
    if (scope == null) return const SizedBox.shrink();
    final lang = context.lang;
    final other = lang == AppLang.hi ? AppLang.en : AppLang.hi;
    final label = other == AppLang.en ? 'EN' : 'हिं';
    // App bars are tight: on very narrow phones show just the label, and
    // never grow with the system font size.
    final narrow = MediaQuery.sizeOf(context).width < 340;
    final color = IconTheme.of(context).color;
    return Tooltip(
      message: context.t('page_lang_tooltip'),
      child: MediaQuery.withClampedTextScaling(
        maxScaleFactor: 1.2,
        child: narrow
            ? TextButton(
                style: TextButton.styleFrom(
                    foregroundColor: color,
                    minimumSize: const Size(36, 40),
                    padding: const EdgeInsets.symmetric(horizontal: 6)),
                onPressed: () => scope.setLang(other),
                child: Text(label),
              )
            : TextButton.icon(
                style: TextButton.styleFrom(foregroundColor: color),
                onPressed: () => scope.setLang(other),
                icon: const LangIcon(size: 20),
                label: Text(label),
              ),
      ),
    );
  }
}
