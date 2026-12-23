import 'package:flutter/material.dart';

/// Text that is not cut off: it wraps to up to [maxLines] lines and, if that is
/// still not enough room, gets smaller (down to [minSize]) until all of it shows.
class FitText extends StatelessWidget {
  const FitText(this.text,
      {super.key,
      this.style,
      this.maxSize = 20,
      this.minSize = 11,
      this.maxLines = 3,
      this.maxHeight = kToolbarHeight,
      this.textAlign = TextAlign.start});

  final String text;
  final TextStyle? style;
  final double maxSize, minSize, maxHeight;
  final int maxLines;
  final TextAlign textAlign;

  @override
  Widget build(BuildContext context) {
    var base = DefaultTextStyle.of(context).style.merge(style);
    if (base.fontFamily == null) {
      // App-bar titles name no font. Measure and draw with the theme's.
      base = base.copyWith(
          fontFamily: Theme.of(context).textTheme.titleLarge?.fontFamily);
    }
    final scaler = MediaQuery.textScalerOf(context);
    final direction = Directionality.of(context);
    return LayoutBuilder(builder: (context, box) {
      TextStyle at(double size) => base.copyWith(fontSize: size, height: 1.2);
      var size = maxSize;
      for (; size > minSize; size -= 1) {
        final painter = TextPainter(
            text: TextSpan(text: text, style: at(size)),
            textDirection: direction,
            textScaler: scaler,
            maxLines: maxLines)
          ..layout(maxWidth: box.maxWidth);
        // minIntrinsicWidth is the longest word: any narrower than that and
        // the word would be broken in two.
        final fits = !painter.didExceedMaxLines &&
            painter.height <= maxHeight &&
            painter.minIntrinsicWidth <= box.maxWidth;
        painter.dispose();
        if (fits) break;
      }
      return Text(text,
          style: at(size),
          textAlign: textAlign,
          softWrap: true,
          maxLines: maxLines,
          overflow: TextOverflow.ellipsis);
    });
  }
}

/// The title on its own line under an app bar whose buttons leave it no room.
class TitleLine extends StatelessWidget implements PreferredSizeWidget {
  const TitleLine(this.text, {super.key});

  final String text;

  static const _height = 46.0;

  @override
  Size get preferredSize => const Size.fromHeight(_height);

  @override
  Widget build(BuildContext context) => Container(
        height: _height,
        alignment: Alignment.center,
        padding: const EdgeInsets.fromLTRB(16, 0, 16, 4),
        child: MediaQuery.withClampedTextScaling(
          maxScaleFactor: 1.3,
          child: FitText(text,
              maxSize: 17,
              maxLines: 2,
              maxHeight: _height - 4,
              textAlign: TextAlign.center,
              style: const TextStyle(
                  color: Colors.white, fontWeight: FontWeight.w700)),
        ),
      );
}

/// Where an app bar with several buttons puts its title: beside them on a wide
/// screen, on its own line underneath on a phone.
(Widget?, PreferredSizeWidget?) barTitle(BuildContext context, String text) =>
    MediaQuery.sizeOf(context).width < 600
        ? (null, TitleLine(text))
        : (FitText(text), null);
