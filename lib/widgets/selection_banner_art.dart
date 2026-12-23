import 'dart:math';

import 'package:flutter/material.dart';

import '../state/app_scope.dart';
import '../theme.dart';

/// Home banner art: an appointment letter with an "Always prepared!" stamp on a deep
/// navy sky, with a few specks of confetti. It fills the bottom [height] pixels
/// of the banner and leaves the top clear for the white text.
class SelectionBannerArt extends StatelessWidget {
  const SelectionBannerArt({super.key, this.height = 170});

  final double height;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(builder: (context, box) {
      final geo = _LetterGeometry(box.biggest, height);
      return Stack(
        fit: StackFit.expand,
        children: [
          CustomPaint(painter: _SelectionPainter(geo)),
          Positioned(
            left: geo.stampCenter.dx - geo.stampSize.width / 2,
            top: geo.stampCenter.dy - geo.stampSize.height / 2,
            width: geo.stampSize.width,
            height: geo.stampSize.height,
            child: Transform.rotate(
              angle: -14 * pi / 180,
              child: _Stamp(text: context.t('banner_stamp')),
            ),
          ),
        ],
      );
    });
  }
}

/// Where everything sits, shared by the painter and the stamp widget.
class _LetterGeometry {
  _LetterGeometry(this.size, double artHeight) {
    final w = size.width;
    final h = size.height;
    final artTop = h - artHeight;
    letterH = artHeight - 28;
    letterW = min(letterH * 0.86, w * 0.42);
    center = Offset(w / 2, artTop + artHeight / 2 + 4);
    stampSize = Size(letterW * 0.84, letterH * 0.24);
    // The stamp sits at the bottom centre of the letter. The letter is turned 4 degrees about its
    // centre, so the point below the centre is turned with it.
    const turn = 4 * pi / 180;
    final down = letterH * 0.24;
    stampCenter = center + Offset(-down * sin(turn), down * cos(turn));
  }

  final Size size;
  late final double letterW;
  late final double letterH;
  late final Offset center;
  late final Size stampSize;
  late final Offset stampCenter;

  Rect get letterRect =>
      Rect.fromCenter(center: Offset.zero, width: letterW, height: letterH);
}

class _SelectionPainter extends CustomPainter {
  _SelectionPainter(this.geo);

  final _LetterGeometry geo;

  static const _navyTop = Color(0xFF0B1F4D);
  static const _navyBottom = Color(0xFF16337D);

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;

    // Sky.
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = const LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [_navyTop, _navyBottom],
        ).createShader(Offset.zero & size),
    );

    // Soft glow behind the letter.
    canvas.drawCircle(
      geo.center,
      geo.letterH * 0.78,
      Paint()
        ..shader = RadialGradient(colors: [
          Brand.sky.withValues(alpha: 0.30),
          Brand.sky.withValues(alpha: 0),
        ]).createShader(
            Rect.fromCircle(center: geo.center, radius: geo.letterH * 0.78)),
    );

    _confetti(canvas, w, h);
    _badge(canvas, w);
    _letter(canvas);
  }

  void _confetti(Canvas canvas, double w, double h) {
    final rng = Random(11);
    const colors = [
      Brand.saffron,
      Brand.emerald,
      Color(0xFF8DB0FF),
      Color(0xFFFFD59E),
      Colors.white,
    ];
    final top = h - (geo.letterH + 28);
    for (var i = 0; i < 26; i++) {
      final x = rng.nextDouble() * w;
      final y = top + rng.nextDouble() * (h - top);
      // Keep the middle clear for the letter.
      if ((x - geo.center.dx).abs() < geo.letterW * 0.62 &&
          y > geo.center.dy - geo.letterH * 0.6) {
        continue;
      }
      final paint = Paint()
        ..color = colors[i % colors.length].withValues(alpha: 0.85);
      final r = 2.0 + rng.nextDouble() * 2.6;
      if (i % 3 == 0) {
        canvas.save();
        canvas.translate(x, y);
        canvas.rotate(rng.nextDouble() * pi);
        canvas.drawRRect(
            RRect.fromRectAndRadius(
                Rect.fromCenter(center: Offset.zero, width: r * 2.6, height: r),
                const Radius.circular(1)),
            paint);
        canvas.restore();
      } else {
        canvas.drawCircle(Offset(x, y), r, paint);
      }
    }
  }

  /// A green tick badge on the left and a saffron star on the right.
  void _badge(Canvas canvas, double w) {
    final side = min(geo.letterW * 0.34, 34.0);
    final c = Offset(
        max(geo.center.dx - geo.letterW * 0.95, side + 12), geo.center.dy + 8);
    canvas.drawCircle(c, side, Paint()..color = Brand.emerald);
    final tick = Path()
      ..moveTo(c.dx - side * 0.42, c.dy + side * 0.02)
      ..lineTo(c.dx - side * 0.1, c.dy + side * 0.34)
      ..lineTo(c.dx + side * 0.46, c.dy - side * 0.34);
    canvas.drawPath(
        tick,
        Paint()
          ..color = Colors.white
          ..style = PaintingStyle.stroke
          ..strokeWidth = side * 0.2
          ..strokeCap = StrokeCap.round
          ..strokeJoin = StrokeJoin.round);

    final sc = Offset(min(geo.center.dx + geo.letterW * 0.95, w - side - 12),
        geo.center.dy - geo.letterH * 0.18);
    canvas.drawPath(_star(sc, side * 0.62), Paint()..color = Brand.saffron);
  }

  Path _star(Offset c, double r) {
    final p = Path();
    for (var i = 0; i < 10; i++) {
      final rad = i.isEven ? r : r * 0.42;
      final a = -pi / 2 + i * pi / 5;
      final pt = c + Offset(cos(a) * rad, sin(a) * rad);
      i == 0 ? p.moveTo(pt.dx, pt.dy) : p.lineTo(pt.dx, pt.dy);
    }
    return p..close();
  }

  void _letter(Canvas canvas) {
    canvas.save();
    canvas.translate(geo.center.dx, geo.center.dy);
    canvas.rotate(4 * pi / 180);
    final r = geo.letterRect;

    // Shadow, then the paper.
    canvas.drawRRect(
        RRect.fromRectAndRadius(
            r.shift(const Offset(0, 4)), const Radius.circular(8)),
        Paint()..color = Colors.black.withValues(alpha: 0.28));
    canvas.drawRRect(RRect.fromRectAndRadius(r, const Radius.circular(8)),
        Paint()..color = Colors.white);

    // Header band with a small emblem.
    canvas.drawRRect(
        RRect.fromRectAndCorners(
            Rect.fromLTWH(r.left, r.top, r.width, r.height * 0.17),
            topLeft: const Radius.circular(8),
            topRight: const Radius.circular(8)),
        Paint()..color = const Color(0xFFE8EEFF));
    canvas.drawCircle(Offset(r.left + r.width * 0.14, r.top + r.height * 0.085),
        r.height * 0.05, Paint()..color = Brand.saffron);
    final line = Paint()..color = const Color(0xFF9FB1DD);
    canvas.drawRRect(
        RRect.fromRectAndRadius(
            Rect.fromLTWH(r.left + r.width * 0.26, r.top + r.height * 0.065,
                r.width * 0.46, r.height * 0.035),
            const Radius.circular(3)),
        line);

    // Body lines.
    final body = Paint()..color = const Color(0xFFD5DDF0);
    final ys = [0.28, 0.37, 0.46, 0.55];
    final ws = [0.78, 0.70, 0.76, 0.52];
    for (var i = 0; i < ys.length; i++) {
      canvas.drawRRect(
          RRect.fromRectAndRadius(
              Rect.fromLTWH(r.left + r.width * 0.11, r.top + r.height * ys[i],
                  r.width * ws[i], r.height * 0.035),
              const Radius.circular(3)),
          body);
    }
    canvas.restore();
  }

  @override
  bool shouldRepaint(_SelectionPainter old) => old.geo.size != geo.size;
}

class _Stamp extends StatelessWidget {
  const _Stamp({required this.text});

  final String text;

  @override
  Widget build(BuildContext context) {
    return Container(
      alignment: Alignment.center,
      decoration: BoxDecoration(
        color: Colors.white.withValues(alpha: 0.55),
        border: Border.all(color: Brand.emerald, width: 3),
        borderRadius: BorderRadius.circular(6),
      ),
      child: FittedBox(
        fit: BoxFit.scaleDown,
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 6),
          child: Text(
            text,
            style: const TextStyle(
              color: Color(0xFF008F64),
              fontWeight: FontWeight.w800,
              fontSize: 22,
              letterSpacing: 1,
            ),
          ),
        ),
      ),
    );
  }
}
