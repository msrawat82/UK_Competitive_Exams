# Old home banner: Garhwal Himalaya at sunrise

This folder keeps the home-screen banner used up to version 0.1.3+8, before it was replaced by the
"appointment letter with an ALWAYS READY! stamp" banner.

- `old_banner_art.png`: the old banner's artwork (mountains, temples, river, sunrise).
- `home_screen_with_himalaya_banner.dart.txt`: a full copy of `lib/screens/home_screen.dart` as it was,
  including the old hero text (`hero_title` was "One app for every Uttarakhand exam").
- The painter itself is still in the project at `lib/widgets/himalaya_painter.dart` (`HimalayaArt`). It is not
  used on any screen now, so it costs nothing at run time.

To bring it back:

1. In `lib/screens/home_screen.dart`, in `_HeroBanner.build`, put `HimalayaArt(mountainHeight: 238)` behind the
   words and add `const SizedBox(height: 213)` at the end of `_heroContent` (the old code in this folder shows how).
2. Set `hero_title` in `lib/l10n/strings.dart` back to "One app for every Uttarakhand exam" /
   "उत्तराखंड की हर परीक्षा के लिए एक ऐप", and update the two tests that look for that text.
