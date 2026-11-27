import 'package:flutter/material.dart';

/// Brand colours: Himalayan blue with saffron and emerald accents.
class Brand {
  static const blue = Color(0xFF1F5BFF);
  static const indigo = Color(0xFF3B1FD1);
  static const sky = Color(0xFF00A3FF);
  static const saffron = Color(0xFFFF8A00);
  static const emerald = Color(0xFF00B37E);
  static const pink = Color(0xFFFF3D7F);

  /// App-bar gradient.
  static const barGradient = LinearGradient(
    begin: Alignment.centerLeft,
    end: Alignment.centerRight,
    colors: [indigo, blue, sky],
  );
}

/// Paints the brand gradient behind an AppBar (use as `flexibleSpace`).
class AppBarGradient extends StatelessWidget {
  const AppBarGradient({super.key});

  @override
  Widget build(BuildContext context) => const DecoratedBox(
      decoration: BoxDecoration(gradient: Brand.barGradient));
}

ThemeData buildTheme(Brightness brightness) {
  final light = brightness == Brightness.light;
  final scheme = ColorScheme.fromSeed(
    seedColor: Brand.blue,
    brightness: brightness,
    dynamicSchemeVariant: DynamicSchemeVariant.vibrant,
  ).copyWith(
    primary: light ? Brand.blue : const Color(0xFF8DB0FF),
    onPrimary: light ? Colors.white : const Color(0xFF001A57),
    secondary: Brand.saffron,
    onSecondary: Colors.white,
    tertiary: Brand.emerald,
    onTertiary: Colors.white,
    secondaryContainer:
        light ? const Color(0xFFFFE6C4) : const Color(0xFF5A3300),
    onSecondaryContainer:
        light ? const Color(0xFF5C2E00) : const Color(0xFFFFDDB3),
    tertiaryContainer:
        light ? const Color(0xFFCDF6E4) : const Color(0xFF00422B),
    onTertiaryContainer:
        light ? const Color(0xFF00422B) : const Color(0xFFB6F2D6),
    surface: light ? const Color(0xFFF0F1F4) : const Color(0xFF0D1325),
    // Dark navy text on light screens so everything is easy to read.
    onSurface: light ? const Color(0xFF0A1442) : const Color(0xFFF1F4FF),
    onSurfaceVariant: light ? const Color(0xFF1E2C66) : const Color(0xFFD5DBF5),
    outline: light ? const Color(0xFF3A4780) : const Color(0xFFB4BDE6),
  );
  final cardColor = light ? Colors.white : const Color(0xFF172036);

  return ThemeData(
    colorScheme: scheme,
    useMaterial3: true,
    scaffoldBackgroundColor: scheme.surface,
    textTheme: Typography.material2021()
        .black
        .apply(
          bodyColor: scheme.onSurface,
          displayColor: scheme.onSurface,
        )
        .copyWith(
          // Small text (captions, hints) is a touch darker than body text.
          bodySmall: TextStyle(
              color: scheme.onSurfaceVariant, fontWeight: FontWeight.w500),
          labelSmall: TextStyle(
              color: scheme.onSurfaceVariant, fontWeight: FontWeight.w600),
          labelMedium: TextStyle(
              color: scheme.onSurfaceVariant, fontWeight: FontWeight.w600),
        ),
    appBarTheme: const AppBarTheme(
      backgroundColor: Brand.blue,
      foregroundColor: Colors.white,
      surfaceTintColor: Colors.transparent,
      elevation: 0,
      scrolledUnderElevation: 0,
      titleTextStyle: TextStyle(
          color: Colors.white, fontSize: 20, fontWeight: FontWeight.w700),
    ),
    tabBarTheme: const TabBarThemeData(
      labelColor: Colors.white,
      unselectedLabelColor: Color(0xCCFFFFFF),
      indicatorColor: Brand.saffron,
      indicatorSize: TabBarIndicatorSize.tab,
      dividerColor: Colors.transparent,
      labelStyle: TextStyle(fontWeight: FontWeight.w700),
    ),
    cardTheme: CardThemeData(
      color: cardColor,
      surfaceTintColor: Colors.transparent,
      elevation: 2,
      shadowColor: Brand.blue.withValues(alpha: 0.18),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(
          color: light
              ? const Color(0xFF1F5BFF).withValues(alpha: 0.35)
              : const Color(0xFF8DB0FF).withValues(alpha: 0.35),
          width: 1.2,
        ),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 12),
        textStyle: const TextStyle(fontWeight: FontWeight.w700),
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
        side: BorderSide(color: scheme.primary, width: 1.4),
      ),
    ),
    chipTheme: ChipThemeData(
      backgroundColor: scheme.primary.withValues(alpha: light ? 0.14 : 0.2),
      side: BorderSide.none,
      labelStyle: TextStyle(color: scheme.primary, fontWeight: FontWeight.w600),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
    ),
    progressIndicatorTheme:
        const ProgressIndicatorThemeData(color: Brand.saffron),
    dividerTheme:
        DividerThemeData(color: scheme.primary.withValues(alpha: 0.12)),
  );
}
