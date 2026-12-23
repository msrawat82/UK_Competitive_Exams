import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:uk_learning_app/app_version.dart';

void main() {
  test('the version shown in the app is the one in pubspec.yaml', () {
    final line = File('pubspec.yaml')
        .readAsLinesSync()
        .firstWhere((l) => l.startsWith('version:'));
    expect(appVersion, line.split(':').last.split('+').first.trim());
  });
}
