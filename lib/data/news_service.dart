import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import 'news_capsule.dart';

/// Where the nightly job publishes the capsule (a small static file on the
/// free Firebase Hosting site; see tool/news/ and docs/NEWS_CAPSULE.md).
const newsCapsuleUrl = 'https://uttarakhand-exam-news.web.app/capsule.json';

/// Gives the app the latest daily news capsule. The app works fully without it.
abstract class NewsService {
  /// Set at start-up (main.dart); tests can swap in a fake.
  static NewsService instance = NoNews();

  /// The last capsule saved on this device, or null.
  Future<NewsCapsule?> cached();

  /// The newest capsule. Uses the saved one if it is still fresh; throws when
  /// there is no internet or the file is not a capsule (the saved one stays).
  Future<NewsCapsule> refresh({bool force = false});
}

/// Used in tests and when online features are not wanted.
class NoNews implements NewsService {
  @override
  Future<NewsCapsule?> cached() async => null;

  @override
  Future<NewsCapsule> refresh({bool force = false}) =>
      Future.error(StateError('Daily news is not available'));
}

class HttpNewsService implements NewsService {
  HttpNewsService({
    http.Client? client,
    this.url = newsCapsuleUrl,
    this.minGap = const Duration(minutes: 30),
    DateTime Function()? now,
    this.timeout = const Duration(seconds: 12),
  })  : _client = client ?? http.Client(),
        _now = now ?? DateTime.now;

  static const _jsonKey = 'news_capsule_json';
  static const _fetchedKey = 'news_capsule_fetched_at';

  final http.Client _client;
  final String url;

  /// Within this time of the last download the saved copy is used.
  final Duration minGap;
  final Duration timeout;
  final DateTime Function() _now;

  @override
  Future<NewsCapsule?> cached() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final raw = prefs.getString(_jsonKey);
      return raw == null ? null : NewsCapsule.parse(raw);
    } catch (_) {
      return null; // nothing saved, or the saved copy is damaged
    }
  }

  @override
  Future<NewsCapsule> refresh({bool force = false}) async {
    SharedPreferences? prefs;
    try {
      prefs = await SharedPreferences.getInstance();
    } catch (_) {
      prefs = null; // storage unavailable: still fetch, just do not save
    }
    if (!force && prefs != null) {
      final at = prefs.getInt(_fetchedKey);
      final saved = await cached();
      if (saved != null &&
          at != null &&
          _now().difference(DateTime.fromMillisecondsSinceEpoch(at)) < minGap) {
        return saved;
      }
    }
    final response = await _client.get(Uri.parse(url)).timeout(timeout);
    if (response.statusCode != 200) {
      throw http.ClientException('News file answered ${response.statusCode}');
    }
    final body = utf8.decode(response.bodyBytes);
    final capsule = NewsCapsule.parse(body); // throws if it is not a capsule
    if (capsule.isEmpty) {
      throw const FormatException('The news file has no headlines');
    }
    try {
      await prefs?.setString(_jsonKey, body);
      await prefs?.setInt(_fetchedKey, _now().millisecondsSinceEpoch);
    } catch (_) {}
    return capsule;
  }
}
