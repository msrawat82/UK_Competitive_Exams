import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';

/// Banner art: the Garhwal Himalaya at sunrise. Ridgelines are built with
/// midpoint displacement so they look naturally jagged; peaks get a sunlit
/// and a shadowed face, snow catches the dawn light, and haze separates the
/// ranges before deodar forest in the foreground.
///
/// Mountains fill the bottom [mountainHeight] pixels; the sky above stays
/// dark enough for white text.
class HimalayaPainter extends CustomPainter {
  const HimalayaPainter({this.mountainHeight = 170, this.tick = 0});

  final double mountainHeight;

  /// Changes make the picture repaint (used once the Hindi font has loaded).
  final int tick;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    final mh = min(mountainHeight, h * 0.7);
    final top = h - mh;
    final rng = Random(7);

    // ---- Sky -------------------------------------------------------------
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: const [
            Color(0xFF0B1636),
            Color(0xFF23305E),
            Color(0xFF6A4E7E),
            Color(0xFFE3896F),
            Color(0xFFF6C58F)
          ],
          stops: [
            0,
            (top * 0.55) / h,
            (top + mh * 0.05) / h,
            (top + mh * 0.35) / h,
            (top + mh * 0.6) / h
          ],
        ).createShader(Offset.zero & size),
    );

    // Fading stars in the upper sky.
    final star = Paint();
    for (var i = 0; i < 40; i++) {
      final x = rng.nextDouble() * w;
      final y = rng.nextDouble() * top * 0.7;
      star.color = Colors.white
          .withValues(alpha: 0.15 + rng.nextDouble() * 0.45 * (1 - y / top));
      canvas.drawCircle(Offset(x, y), rng.nextDouble() * 1.1 + 0.3, star);
    }

    // Warm dawn glow around the rising sun.
    final sun = Offset(w * 0.78, top + mh * 0.26);
    canvas.drawCircle(
      sun,
      mh * 1.1,
      Paint()
        ..shader = RadialGradient(colors: [
          const Color(0xFFFFE6B0).withValues(alpha: 0.85),
          const Color(0xFFFFB27A).withValues(alpha: 0.35),
          const Color(0x00FFB27A),
        ], stops: const [
          0,
          0.25,
          1
        ]).createShader(Rect.fromCircle(center: sun, radius: mh * 1.1)),
    );

    // The sun, half hidden behind the peaks.
    final disc = Rect.fromCircle(center: sun, radius: mh * 0.1);
    canvas.drawCircle(
      sun,
      mh * 0.1,
      Paint()
        ..shader = const RadialGradient(
          colors: [Color(0xFFFFF8DC), Color(0xFFFFE9A8)],
        ).createShader(disc),
    );

    Offset at(double nx, double ny) => Offset(nx * w, top + ny * mh);

    // ---- Main snow range (Nanda Devi-like twin summit) --------------------
    final mainRidge = _fractal([
      at(-0.02, 0.58),
      at(0.08, 0.44),
      at(0.15, 0.5),
      at(0.24, 0.3),
      at(0.3, 0.36),
      at(0.36, 0.14),
      at(0.4, 0.2),
      at(0.44, 0.17),
      at(0.52, 0.38),
      at(0.6, 0.28),
      at(0.67, 0.42),
      at(0.76, 0.26),
      at(0.84, 0.4),
      at(0.91, 0.33),
      at(1.02, 0.46),
    ], rng, 0.12, 5);
    _drawRange(
      canvas,
      mainRidge,
      h,
      rock: const Color(0xFF5E6A8E),
      shadow: const Color(0xFF2A3358),
      snowTop: const Color(0xFFFFEDE4),
      snowBottom: const Color(0xFFB9C7E6),
      snowDepth: mh * 0.2,
      rng: rng,
    );

    _haze(canvas, w, top + mh * 0.42, mh * 0.3, const Color(0xFFF2C6A6), 0.45);

    // ---- Middle range: lower, lightly dusted --------------------------------
    final midRidge = _fractal([
      at(-0.02, 0.66),
      at(0.1, 0.52),
      at(0.22, 0.62),
      at(0.34, 0.5),
      at(0.46, 0.64),
      at(0.6, 0.54),
      at(0.74, 0.66),
      at(0.86, 0.55),
      at(1.02, 0.64),
    ], rng, 0.18, 5);
    _drawRange(
      canvas,
      midRidge,
      h,
      rock: const Color(0xFF4A5F78),
      shadow: const Color(0xFF2B3A52),
      snowTop: const Color(0xFFF7E6DE),
      snowBottom: const Color(0x80C3CFE6),
      snowDepth: mh * 0.17,
      rng: rng,
    );

    _haze(canvas, w, top + mh * 0.6, mh * 0.22, const Color(0xFFC9B6C2), 0.4);

    // ---- Char Dham shrines high on the snowy range, west to east ------------
    final scale = mh * 0.17;
    for (final (nx, draw, size)
        in <(double, void Function(Canvas, Offset, double), double)>[
      (0.11, _yamunotri, 0.85),
      (0.34, _gangotri, 1.0),
      (0.6, _kedarnath, 1.15),
      (0.86, _badrinath, 1.05),
    ]) {
      // Sit on the highest point of the ridge near the chosen spot.
      var best = Offset(nx * w, _yAt(midRidge, nx * w));
      for (final p in midRidge) {
        if ((p.dx - nx * w).abs() < w * 0.04 && p.dy < best.dy) best = p;
      }
      final base = best.translate(0, scale * size * 0.22);
      // Soft snowfield around the shrine's base, fading out on every side.
      final field = Rect.fromCenter(
          center: base.translate(0, scale * 0.08),
          width: scale * size * 2.0,
          height: scale * 0.7);
      canvas.drawOval(
        field,
        Paint()
          ..shader = const RadialGradient(
            colors: [Color(0xFFF6EFEA), Color(0xCCEFE8E6), Color(0x00E6E9F2)],
            stops: [0, 0.45, 1],
          ).createShader(field),
      );
      draw(canvas, base, scale * size);
    }

    // ---- Forested hills -----------------------------------------------------
    final forest = _fractal([
      at(-0.02, 0.8),
      at(0.15, 0.7),
      at(0.3, 0.77),
      at(0.48, 0.68),
      at(0.64, 0.78),
      at(0.82, 0.7),
      at(1.02, 0.76),
    ], rng, 0.08, 4);
    _fillUnder(canvas, forest, h, const Color(0xFF243E3A));

    final near = _fractal([
      at(-0.02, 0.92),
      at(0.2, 0.86),
      at(0.42, 0.94),
      at(0.62, 0.87),
      at(0.84, 0.93),
      at(1.02, 0.88),
    ], rng, 0.06, 4);
    _fillUnder(canvas, near, h, const Color(0xFF12211D));

    // ---- River winding out of the valley -------------------------------------
    final riverTop = _yAt(forest, w * 0.5) + 1;
    double riverT(double y) =>
        ((y - riverTop) / (h - riverTop)).clamp(0.0, 1.0);
    double riverX(double t) => w * (0.5 + 0.045 * sin(t * pi * 1.4) + 0.05 * t);
    double riverHalf(double t) => 0.8 + w * 0.08 * pow(t, 1.7);
    _river(canvas, riverTop, h, riverX, riverHalf, rng);

    bool inRiver(double x, double y) {
      if (y < riverTop) return false;
      final t = riverT(y);
      return (x - riverX(t)).abs() < riverHalf(t) + 3;
    }

    _trees(canvas, forest, rng, const Color(0xFF1B302C), 7, 13, 5,
        skip: inRiver);
    _trees(canvas, near, rng, const Color(0xFF0C1714), 12, 22, 7,
        skip: inRiver);

    // ---- Birds near the sun -------------------------------------------------
    final bird = Paint()
      ..color = const Color(0xCC2A2238)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.4
      ..strokeCap = StrokeCap.round;
    for (final (dx, dy, s) in [
      (-0.2, -0.05, 5.0),
      (-0.16, -0.12, 4.0),
      (-0.24, -0.14, 3.5)
    ]) {
      final c = Offset(sun.dx + dx * w, sun.dy + dy * mh);
      canvas.drawPath(
        Path()
          ..moveTo(c.dx - s, c.dy - s * 0.3)
          ..quadraticBezierTo(c.dx - s * 0.4, c.dy - s * 0.6, c.dx, c.dy)
          ..quadraticBezierTo(
              c.dx + s * 0.4, c.dy - s * 0.6, c.dx + s, c.dy - s * 0.3),
        bird,
      );
    }

    // Darken the top-left a little so the heading stays readable.
    canvas.drawRect(
      Offset.zero & size,
      Paint()
        ..shader = const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.centerRight,
          colors: [Color(0x66000814), Color(0x00000814)],
        ).createShader(Offset.zero & size),
    );
  }

  /// Midpoint displacement between control points; displacement scales with
  /// segment width so the detail looks the same at any banner size.
  static List<Offset> _fractal(
      List<Offset> points, Random rng, double roughness, int depth) {
    var list = points;
    var r = roughness;
    for (var d = 0; d < depth; d++) {
      final next = <Offset>[];
      for (var i = 0; i < list.length - 1; i++) {
        final a = list[i], b = list[i + 1];
        next.add(a);
        final dx = b.dx - a.dx;
        next.add(Offset((a.dx + b.dx) / 2 + (rng.nextDouble() - 0.5) * dx * 0.2,
            (a.dy + b.dy) / 2 + (rng.nextDouble() * 2 - 1) * r * dx));
      }
      next.add(list.last);
      list = next;
      r *= 0.6;
    }
    return list;
  }

  static Path _under(List<Offset> ridge, double bottom) {
    final path = Path()..moveTo(ridge.first.dx, bottom);
    for (final p in ridge) {
      path.lineTo(p.dx, p.dy);
    }
    return path
      ..lineTo(ridge.last.dx, bottom)
      ..close();
  }

  static void _fillUnder(
          Canvas canvas, List<Offset> ridge, double bottom, Color color) =>
      canvas.drawPath(_under(ridge, bottom), Paint()..color = color);

  static void _drawRange(
    Canvas canvas,
    List<Offset> ridge,
    double bottom, {
    required Color rock,
    required Color shadow,
    required Color snowTop,
    required Color snowBottom,
    required double snowDepth,
    required Random rng,
  }) {
    final body = _under(ridge, bottom);
    final highest = ridge.map((p) => p.dy).reduce(min);
    canvas.save();
    canvas.clipPath(body);
    canvas.drawPath(body, Paint()..color = rock);

    // Snow: from the ridge down to a jagged snowline, deeper on high peaks.
    final snow = Path()..moveTo(ridge.first.dx, ridge.first.dy);
    for (final p in ridge) {
      snow.lineTo(p.dx, p.dy);
    }
    final phase = rng.nextDouble() * 6;
    for (final p in ridge.reversed) {
      final height = (bottom - p.dy) / (bottom - highest);
      final wobble = 0.8 + 0.2 * sin(p.dx / 9 + phase) + 0.12 * sin(p.dx / 3.3);
      final depth = snowDepth * (0.25 + 1.1 * height * height) * wobble;
      snow.lineTo(p.dx, p.dy + depth);
    }
    snow.close();
    canvas.drawPath(
      snow,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [snowTop, snowBottom],
        ).createShader(Rect.fromLTRB(
            0, highest, ridge.last.dx, highest + snowDepth * 1.6)),
    );

    // Shadow faces: the sun is to the right, so the slope that falls away to
    // the left of each summit is in shade. Each facet runs from a summit
    // down its left flank to the valley floor below.
    final shade = Paint()..color = shadow.withValues(alpha: 0.55);
    for (var i = 2; i < ridge.length - 2; i++) {
      final p = ridge[i];
      final isPeak = p.dy < ridge[i - 1].dy &&
          p.dy < ridge[i + 1].dy &&
          p.dy < ridge[i - 2].dy &&
          p.dy < ridge[i + 2].dy;
      if (!isPeak) continue;
      var j = i - 1;
      while (j > 0 && ridge[j - 1].dy >= ridge[j].dy) {
        j--;
      }
      if (i - j < 2) continue;
      final facet = Path()..moveTo(p.dx, p.dy);
      for (var k = i - 1; k >= j; k--) {
        facet.lineTo(ridge[k].dx, ridge[k].dy);
      }
      final v = ridge[j];
      final drop = v.dy - p.dy;
      final spurEnd = Offset(p.dx - (p.dx - v.dx) * 0.15, v.dy + drop * 0.9);
      // Spur line from the summit down, slightly irregular.
      final spur = _fractal([spurEnd, p], rng, 0.12, 3);
      facet.lineTo(v.dx, v.dy + drop * 0.6);
      for (final q in spur) {
        facet.lineTo(q.dx, q.dy);
      }
      facet.close();
      canvas.drawPath(facet, shade);
    }

    // Rim light on the sunlit edges.
    final rim = Paint()
      ..color = Colors.white.withValues(alpha: 0.35)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1;
    final rimPath = Path()..moveTo(ridge.first.dx, ridge.first.dy);
    for (final p in ridge) {
      rimPath.lineTo(p.dx, p.dy);
    }
    canvas.drawPath(rimPath, rim);
    canvas.restore();
  }

  static void _haze(Canvas canvas, double w, double y, double height,
      Color color, double alpha) {
    final rect = Rect.fromLTWH(0, y, w, height);
    canvas.drawRect(
      rect,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            color.withValues(alpha: 0),
            color.withValues(alpha: alpha),
            color.withValues(alpha: 0)
          ],
        ).createShader(rect),
    );
  }

  /// Deodar-like conifers standing on [ridge].
  static double _yAt(List<Offset> ridge, double x) {
    for (var i = 0; i < ridge.length - 1; i++) {
      final a = ridge[i], b = ridge[i + 1];
      if (x >= a.dx && x <= b.dx) {
        final span = b.dx - a.dx;
        return span == 0 ? a.dy : a.dy + (b.dy - a.dy) * (x - a.dx) / span;
      }
    }
    return ridge.last.dy;
  }

  static void _river(Canvas canvas, double top, double bottom,
      double Function(double) cx, double Function(double) half, Random rng) {
    const steps = 40;
    final left = <Offset>[], right = <Offset>[];
    for (var i = 0; i <= steps; i++) {
      final t = i / steps;
      final y = top + (bottom - top) * t;
      left.add(Offset(cx(t) - half(t), y));
      right.add(Offset(cx(t) + half(t), y));
    }
    final path = Path()..moveTo(left.first.dx, left.first.dy);
    for (final p in left.skip(1)) {
      path.lineTo(p.dx, p.dy);
    }
    for (final p in right.reversed) {
      path.lineTo(p.dx, p.dy);
    }
    path.close();
    final bounds = Rect.fromLTRB(0, top, 1, bottom);
    canvas.drawPath(
      path,
      Paint()
        ..shader = const LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            Color(0xFFF6D3A8),
            Color(0xFF8FB6D3),
            Color(0xFF3E7298),
            Color(0xFF214A66)
          ],
          stops: [0, 0.25, 0.65, 1],
        ).createShader(bounds),
    );
    // Pale banks of sand and stones.
    final bank = Paint()
      ..color = const Color(0x99C9C2B0)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.2;
    for (final side in [left, right]) {
      final edge = Path()..moveTo(side.first.dx, side.first.dy);
      for (final p in side.skip(1)) {
        edge.lineTo(p.dx, p.dy);
      }
      canvas.drawPath(edge, bank);
    }
    // Sparkles of the sunrise on the water.
    final glint = Paint()
      ..color = const Color(0xCCFFF1D6)
      ..strokeWidth = 1
      ..strokeCap = StrokeCap.round;
    for (var i = 0; i < 18; i++) {
      final t = 0.15 + rng.nextDouble() * 0.8;
      final y = top + (bottom - top) * t;
      final c = cx(t) + (rng.nextDouble() - 0.5) * half(t);
      final len = 1.5 + half(t) * 0.25 * rng.nextDouble();
      canvas.drawLine(Offset(c - len, y), Offset(c + len, y), glint);
    }
  }

  static Paint _fill(Color c) => Paint()..color = c;

  static void _flag(Canvas canvas, Offset top, double s) {
    canvas.drawLine(
        top,
        top.translate(0, -s * 0.22),
        Paint()
          ..color = const Color(0xFF5D4037)
          ..strokeWidth = 0.8);
    canvas.drawPath(
      Path()
        ..moveTo(top.dx, top.dy - s * 0.22)
        ..lineTo(top.dx + s * 0.18, top.dy - s * 0.17)
        ..lineTo(top.dx, top.dy - s * 0.12)
        ..close(),
      _fill(const Color(0xFFFF8F00)),
    );
  }

  static void _kalash(Canvas canvas, Offset at, double s) {
    final gold = _fill(const Color(0xFFFFC94D));
    canvas.drawCircle(at.translate(0, -s * 0.03), s * 0.035, gold);
    canvas.drawRect(
        Rect.fromCenter(
            center: at.translate(0, -s * 0.08),
            width: s * 0.02,
            height: s * 0.06),
        gold);
  }

  /// Shades a shape: [lit] on the right half, [shade] on the left.
  static void _twoTone(
      Canvas canvas, Path path, double splitX, Color lit, Color shade) {
    final bounds = path.getBounds();
    canvas.save();
    canvas.clipPath(path);
    canvas.drawRect(
        Rect.fromLTRB(bounds.left, bounds.top, splitX, bounds.bottom),
        _fill(shade));
    canvas.drawRect(
        Rect.fromLTRB(splitX, bounds.top, bounds.right, bounds.bottom),
        _fill(lit));
    canvas.restore();
  }

  /// A curved Nagara spire with horizontal courses and an amalaka disc.
  static Offset _spire(Canvas canvas, double cx, double baseY, double half,
      double height, Color lit, Color shade,
      {Color course = const Color(0x55302A24)}) {
    final apexY = baseY - height;
    final path = Path()
      ..moveTo(cx - half, baseY)
      ..cubicTo(cx - half, baseY - height * 0.55, cx - half * 0.45,
          apexY + height * 0.08, cx - half * 0.25, apexY)
      ..lineTo(cx + half * 0.25, apexY)
      ..cubicTo(cx + half * 0.45, apexY + height * 0.08, cx + half,
          baseY - height * 0.55, cx + half, baseY)
      ..close();
    _twoTone(canvas, path, cx, lit, shade);
    final band = Paint()
      ..color = course
      ..strokeWidth = 0.7;
    canvas.save();
    canvas.clipPath(path);
    for (var k = 1; k < 7; k++) {
      final y = baseY - height * k / 7;
      canvas.drawLine(Offset(cx - half, y), Offset(cx + half, y), band);
    }
    canvas.drawLine(
        Offset(cx, baseY), Offset(cx, apexY), band..strokeWidth = 0.5);
    canvas.restore();
    // Amalaka (ribbed disc) on top.
    canvas.drawOval(
        Rect.fromCenter(
            center: Offset(cx, apexY - half * 0.08),
            width: half * 0.75,
            height: half * 0.22),
        _fill(shade));
    return Offset(cx, apexY - half * 0.18);
  }

  /// Kedarnath: grey stone; a tall spire over the sanctum, and in front a
  /// mandapa with a stepped pyramid roof and a gabled entrance.
  static void _kedarnath(Canvas canvas, Offset b, double s) {
    const lit = Color(0xFFA9A299);
    const shade = Color(0xFF6F685F);
    canvas.drawRect(
        Rect.fromLTRB(b.dx - s * 0.5, b.dy - s * 0.06, b.dx + s * 0.5, b.dy),
        _fill(const Color(0xFF59534C)));
    // Sanctum and spire (behind, to the right).
    final sx = b.dx + s * 0.16;
    canvas.drawRect(
        Rect.fromLTRB(
            sx - s * 0.2, b.dy - s * 0.42, sx + s * 0.2, b.dy - s * 0.06),
        _fill(lit));
    final top =
        _spire(canvas, sx, b.dy - s * 0.42, s * 0.2, s * 0.5, lit, shade);
    _kalash(canvas, top, s);
    _flag(canvas, top.translate(0, -s * 0.1), s);
    // Mandapa with a stepped pyramid roof.
    final mL = b.dx - s * 0.46, mR = b.dx + s * 0.02;
    final wall = Path()
      ..addRect(Rect.fromLTRB(mL, b.dy - s * 0.34, mR, b.dy - s * 0.06));
    _twoTone(canvas, wall, mL + (mR - mL) * 0.35, lit, shade);
    var y = b.dy - s * 0.34;
    for (var k = 0; k < 4; k++) {
      final inset = s * 0.04 * k;
      final slab = Path()
        ..addRect(Rect.fromLTRB(
            mL - s * 0.03 + inset, y - s * 0.05, mR + s * 0.03 - inset, y));
      _twoTone(canvas, slab, mL + (mR - mL) * 0.35,
          k.isEven ? lit : const Color(0xFF9A938A), shade);
      y -= s * 0.05;
    }
    // Gabled front with the doorway.
    final cx = (mL + mR) / 2;
    canvas.drawPath(
      Path()
        ..moveTo(cx - s * 0.17, b.dy - s * 0.34)
        ..lineTo(cx, b.dy - s * 0.5)
        ..lineTo(cx + s * 0.17, b.dy - s * 0.34)
        ..close(),
      _fill(const Color(0xFF8C857C)),
    );
    canvas.drawRRect(
      RRect.fromRectAndCorners(
          Rect.fromLTRB(
              cx - s * 0.07, b.dy - s * 0.28, cx + s * 0.07, b.dy - s * 0.06),
          topLeft: Radius.circular(s * 0.07),
          topRight: Radius.circular(s * 0.07)),
      _fill(const Color(0xFF2B2622)),
    );
    // Nandi in front.
    canvas.drawOval(
        Rect.fromCenter(
            center: Offset(cx, b.dy - s * 0.02),
            width: s * 0.1,
            height: s * 0.05),
        _fill(shade));
  }

  /// Badrinath: tall painted facade (Singhdwar) with arched door and windows,
  /// crowned by gilded roofs.
  static void _badrinath(Canvas canvas, Offset b, double s) {
    final left = b.dx - s * 0.32, right = b.dx + s * 0.32;
    final top = b.dy - s * 0.62;
    canvas.drawRect(
        Rect.fromLTRB(left - s * 0.05, b.dy - s * 0.06, right + s * 0.05, b.dy),
        _fill(const Color(0xFF6D4C41)));
    // Facade in bright bands.
    canvas.drawRect(Rect.fromLTRB(left, top, right, b.dy - s * 0.06),
        _fill(const Color(0xFFD84315)));
    const bands = [
      Color(0xFF2E7D32),
      Color(0xFFF9A825),
      Color(0xFF1565C0),
      Color(0xFFF9A825),
      Color(0xFF2E7D32)
    ];
    final bw = (right - left) / 11;
    for (var i = 0; i < bands.length; i++) {
      final x = left + bw * (1 + i * 2);
      canvas.drawRect(Rect.fromLTRB(x, top, x + bw * 0.55, b.dy - s * 0.06),
          _fill(bands[i]));
    }
    // Cornices.
    for (final y in [top, top + s * 0.22]) {
      canvas.drawRect(
          Rect.fromLTRB(
              left - s * 0.03, y - s * 0.025, right + s * 0.03, y + s * 0.01),
          _fill(const Color(0xFFFFC94D)));
    }
    // Arched windows on both sides, upper row.
    final dark = _fill(const Color(0xFF3E2723));
    for (final dx in [-0.22, -0.11, 0.11, 0.22]) {
      canvas.drawRRect(
        RRect.fromRectAndCorners(
          Rect.fromCenter(
              center: Offset(b.dx + s * dx, top + s * 0.12),
              width: s * 0.06,
              height: s * 0.1),
          topLeft: Radius.circular(s * 0.03),
          topRight: Radius.circular(s * 0.03),
        ),
        dark,
      );
    }
    // Main arched gate.
    final gate = RRect.fromRectAndCorners(
      Rect.fromLTRB(
          b.dx - s * 0.1, b.dy - s * 0.36, b.dx + s * 0.1, b.dy - s * 0.06),
      topLeft: Radius.circular(s * 0.1),
      topRight: Radius.circular(s * 0.1),
    );
    final gold = _fill(const Color(0xFFFFC94D));
    canvas.drawRRect(gate.inflate(s * 0.03), gold);
    canvas.drawRRect(gate, dark);
    // Gilded roofs: a tall central dome and two small cupolas.
    canvas.drawPath(
      Path()
        ..moveTo(b.dx - s * 0.17, top - s * 0.02)
        ..cubicTo(b.dx - s * 0.17, top - s * 0.2, b.dx - s * 0.04,
            top - s * 0.3, b.dx, top - s * 0.36)
        ..cubicTo(b.dx + s * 0.04, top - s * 0.3, b.dx + s * 0.17,
            top - s * 0.2, b.dx + s * 0.17, top - s * 0.02)
        ..close(),
      gold,
    );
    canvas.drawPath(
      Path()
        ..moveTo(b.dx, top - s * 0.36)
        ..cubicTo(b.dx + s * 0.04, top - s * 0.3, b.dx + s * 0.17,
            top - s * 0.2, b.dx + s * 0.17, top - s * 0.02)
        ..lineTo(b.dx, top - s * 0.02)
        ..close(),
      _fill(const Color(0xFFF2B33A)),
    );
    for (final dx in [-0.27, 0.27]) {
      final c = Offset(b.dx + s * dx, top - s * 0.02);
      canvas.drawPath(
        Path()
          ..moveTo(c.dx - s * 0.06, c.dy)
          ..quadraticBezierTo(
              c.dx - s * 0.06, c.dy - s * 0.12, c.dx, c.dy - s * 0.15)
          ..quadraticBezierTo(
              c.dx + s * 0.06, c.dy - s * 0.12, c.dx + s * 0.06, c.dy)
          ..close(),
        gold,
      );
    }
    final apex = Offset(b.dx, top - s * 0.36);
    _kalash(canvas, apex, s);
    _flag(canvas, apex.translate(0, -s * 0.1), s);
  }

  /// Gangotri: white granite with a tall central spire and smaller turrets.
  static void _gangotri(Canvas canvas, Offset b, double s) {
    const white = Color(0xFFF4F0EA);
    const shadeWhite = Color(0xFFC4BDB2);
    canvas.drawRect(
        Rect.fromLTRB(b.dx - s * 0.42, b.dy - s * 0.06, b.dx + s * 0.42, b.dy),
        _fill(const Color(0xFF8D8478)));
    final body = Path()
      ..addRect(Rect.fromLTRB(
          b.dx - s * 0.36, b.dy - s * 0.4, b.dx + s * 0.36, b.dy - s * 0.06));
    _twoTone(canvas, body, b.dx - s * 0.1, white, shadeWhite);
    const course = Color(0x40807870);
    for (final dx in [-0.27, 0.27]) {
      final t = _spire(canvas, b.dx + s * dx, b.dy - s * 0.4, s * 0.08,
          s * 0.24, white, shadeWhite,
          course: course);
      _kalash(canvas, t, s * 0.7);
    }
    for (final dx in [-0.14, 0.14]) {
      final t = _spire(canvas, b.dx + s * dx, b.dy - s * 0.4, s * 0.1, s * 0.34,
          white, shadeWhite,
          course: course);
      _kalash(canvas, t, s * 0.75);
    }
    final top = _spire(
        canvas, b.dx, b.dy - s * 0.4, s * 0.15, s * 0.55, white, shadeWhite,
        course: course);
    _kalash(canvas, top, s);
    _flag(canvas, top.translate(0, -s * 0.1), s);
    canvas.drawRRect(
      RRect.fromRectAndCorners(
          Rect.fromLTRB(b.dx - s * 0.07, b.dy - s * 0.3, b.dx + s * 0.07,
              b.dy - s * 0.06),
          topLeft: Radius.circular(s * 0.07),
          topRight: Radius.circular(s * 0.07)),
      _fill(const Color(0xFF5D4037)),
    );
  }

  /// Yamunotri: small shrine with a cream base and a tall tapering roof
  /// painted in saffron and yellow.
  static void _yamunotri(Canvas canvas, Offset b, double s) {
    canvas.drawRect(
        Rect.fromLTRB(b.dx - s * 0.36, b.dy - s * 0.06, b.dx + s * 0.36, b.dy),
        _fill(const Color(0xFF6D6259)));
    final body = Path()
      ..addRect(Rect.fromLTRB(
          b.dx - s * 0.3, b.dy - s * 0.36, b.dx + s * 0.3, b.dy - s * 0.06));
    _twoTone(canvas, body, b.dx - s * 0.08, const Color(0xFFF0E6D6),
        const Color(0xFFCFC3B0));
    canvas.drawRect(
        Rect.fromLTRB(
            b.dx - s * 0.33, b.dy - s * 0.41, b.dx + s * 0.33, b.dy - s * 0.36),
        _fill(const Color(0xFFC62828)));
    final top = _spire(canvas, b.dx, b.dy - s * 0.41, s * 0.22, s * 0.55,
        const Color(0xFFFFA726), const Color(0xFFE65100),
        course: const Color(0x99FFE082));
    _kalash(canvas, top, s);
    _flag(canvas, top.translate(0, -s * 0.1), s);
    canvas.drawRRect(
      RRect.fromRectAndCorners(
          Rect.fromLTRB(b.dx - s * 0.07, b.dy - s * 0.27, b.dx + s * 0.07,
              b.dy - s * 0.06),
          topLeft: Radius.circular(s * 0.07),
          topRight: Radius.circular(s * 0.07)),
      _fill(const Color(0xFF4E342E)),
    );
  }

  static void _trees(Canvas canvas, List<Offset> ridge, Random rng, Color color,
      double minH, double maxH, double gap,
      {bool Function(double x, double y)? skip}) {
    final paint = Paint()..color = color;
    final startX = ridge.first.dx;
    final endX = ridge.last.dx;
    var x = startX;
    var seg = 0;
    while (x < endX) {
      while (seg < ridge.length - 2 && ridge[seg + 1].dx < x) {
        seg++;
      }
      final a = ridge[seg], b = ridge[seg + 1];
      final t = ((x - a.dx) / (b.dx - a.dx)).clamp(0.0, 1.0);
      final y = a.dy + (b.dy - a.dy) * t + 2;
      final th = minH + rng.nextDouble() * (maxH - minH);
      final tw = th * 0.32;
      final tree = Path();
      // Three stacked tiers for a conifer outline.
      for (var tier = 0; tier < 3; tier++) {
        final tierTop = y - th + tier * th * 0.28;
        final tierBottom = tierTop + th * 0.45;
        final half = tw * (0.55 + tier * 0.25);
        tree
          ..moveTo(x, tierTop)
          ..lineTo(x - half, tierBottom)
          ..lineTo(x + half, tierBottom)
          ..close();
      }
      tree.addRect(Rect.fromLTWH(x - 0.6, y - th * 0.15, 1.2, th * 0.15 + 2));
      if (skip == null || !skip(x, y)) canvas.drawPath(tree, paint);
      x += gap * (0.5 + rng.nextDouble());
    }
  }

  @override
  bool shouldRepaint(covariant HimalayaPainter oldDelegate) =>
      oldDelegate.mountainHeight != mountainHeight || oldDelegate.tick != tick;
}

/// The banner picture. It repaints a couple of times after start-up so the
/// Hindi letter on the book appears as soon as the font is ready (matters on
/// the web; phones already have the font).
class HimalayaArt extends StatefulWidget {
  const HimalayaArt({super.key, this.mountainHeight = 170});

  final double mountainHeight;

  @override
  State<HimalayaArt> createState() => _HimalayaArtState();
}

class _HimalayaArtState extends State<HimalayaArt> {
  int _tick = 0;
  final List<Timer> _timers = [];

  @override
  void initState() {
    super.initState();
    for (final ms in [800, 2500, 6000]) {
      _timers.add(Timer(Duration(milliseconds: ms), () {
        if (mounted) setState(() => _tick++);
      }));
    }
  }

  @override
  void dispose() {
    for (final t in _timers) {
      t.cancel();
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => CustomPaint(
        painter:
            HimalayaPainter(mountainHeight: widget.mountainHeight, tick: _tick),
      );
}
