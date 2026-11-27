import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_messaging/firebase_messaging.dart';
import 'package:flutter/foundation.dart';

import '../data/models.dart';
import '../firebase_options.dart';
import 'browser_notifications.dart';
import 'cloud_service.dart';

/// Firebase (free Spark plan): anonymous sign-in, Firestore for rankings and
/// notices, Cloud Messaging topics for job alerts.
class FirebaseCloud implements CloudService {
  FirebaseCloud._();

  /// Starts Firebase; returns null when the project is not configured or
  /// start-up fails (the app then runs offline-only).
  static Future<FirebaseCloud?> start() async {
    try {
      await Firebase.initializeApp(
          options: DefaultFirebaseOptions.currentPlatform);
      return FirebaseCloud._();
    } catch (e) {
      debugPrint('Online features off: $e');
      return null;
    }
  }

  FirebaseFirestore get _db => FirebaseFirestore.instance;

  Future<String> _uid() async {
    final auth = FirebaseAuth.instance;
    final user = auth.currentUser ?? (await auth.signInAnonymously()).user;
    return user!.uid;
  }

  @override
  bool get available => true;

  @override
  Future<RankResult> submitScore({
    required String boardId,
    required String name,
    required double score,
    required double maxScore,
    required int seconds,
  }) async {
    final uid = await _uid();
    final scores = _db.collection('rankings').doc(boardId).collection('scores');
    final mine = scores.doc(uid);
    final existing = await mine.get();
    var first = true;
    var counted = score;
    if (existing.exists) {
      first = false;
      counted = (existing.data()!['score'] as num).toDouble();
    } else {
      await mine.set({
        'name': name,
        'score': score,
        'max': maxScore,
        'seconds': seconds,
        'at': FieldValue.serverTimestamp(),
      });
    }
    return _rank(scores, uid, counted, first);
  }

  Future<RankResult> _rank(CollectionReference<Map<String, dynamic>> scores,
      String uid, double counted, bool first) async {
    final above =
        await scores.where('score', isGreaterThan: counted).count().get();
    final total = await scores.count().get();
    final topSnap =
        await scores.orderBy('score', descending: true).limit(10).get();
    return RankResult(
      rank: (above.count ?? 0) + 1,
      total: total.count ?? 1,
      myScore: counted,
      firstAttempt: first,
      top: [
        for (final d in topSnap.docs)
          LeaderEntry(
            name: d.data()['name'] as String? ?? '',
            score: (d.data()['score'] as num).toDouble(),
            seconds: (d.data()['seconds'] as num?)?.toInt() ?? 0,
            isMe: d.id == uid,
          ),
      ],
    );
  }

  @override
  Future<RankResult?> currentRank(String boardId) async {
    final uid = await _uid();
    final scores = _db.collection('rankings').doc(boardId).collection('scores');
    final mine = await scores.doc(uid).get();
    if (!mine.exists) return null;
    return _rank(scores, uid, (mine.data()!['score'] as num).toDouble(), true);
  }

  Query<Map<String, dynamic>> _latestNotices(int limit) =>
      _db.collection('notices').orderBy('date', descending: true).limit(limit);

  static Notice _notice(QueryDocumentSnapshot<Map<String, dynamic>> d) {
    final data = d.data();
    return Notice(
      id: d.id,
      title: LText.fromJson(data['title']),
      body: LText.fromJson(data['body']),
      url: data['url'] as String? ?? '',
      examIds: (data['exams'] as List?)?.cast<String>() ?? const [],
      date: (data['date'] as Timestamp?)?.toDate() ?? DateTime(2000),
    );
  }

  @override
  Future<List<Notice>> notices({int limit = 30}) async {
    final snap = await _latestNotices(limit).get();
    return [for (final d in snap.docs) _notice(d)];
  }

  @override
  Stream<List<Notice>> watchNotices({int limit = 20}) => _latestNotices(limit)
      .snapshots()
      .map((snap) => [for (final d in snap.docs) _notice(d)]);

  @override
  Future<bool> enableNotifications() async {
    // The web app shows browser notifications itself (see notice_alerts.dart).
    if (kIsWeb) return requestBrowserNotifications();
    final settings = await FirebaseMessaging.instance.requestPermission();
    return settings.authorizationStatus == AuthorizationStatus.authorized ||
        settings.authorizationStatus == AuthorizationStatus.provisional;
  }

  final Set<String> _subscribed = {};

  @override
  Future<void> setTopics(Set<String> topics) async {
    if (kIsWeb) return; // Topics are not supported on the web.
    final m = FirebaseMessaging.instance;
    for (final t in _subscribed.difference(topics)) {
      await m.unsubscribeFromTopic(t);
    }
    for (final t in topics.difference(_subscribed)) {
      await m.subscribeToTopic(t);
    }
    _subscribed
      ..clear()
      ..addAll(topics);
  }
}
