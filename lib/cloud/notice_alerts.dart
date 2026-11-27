import 'dart:async';

import 'package:flutter/foundation.dart';

import '../state/app_state.dart';
import 'browser_notifications.dart' as browser;
import 'cloud_service.dart';

/// Shows a notification for each new job notice.
typedef ShowNotification = void Function(String title, String body,
    {String? url});

/// Web app job alerts. Browsers cannot follow Cloud Messaging topics without
/// a paid server, so while the app is open in a tab it watches the notices
/// collection and shows a browser notification for each new notice of a
/// followed exam (or for everyone). Android gets push notifications instead.
class NoticeAlerts {
  NoticeAlerts(this.state, {ShowNotification? show, this.enabled = kIsWeb})
      : _show = show ?? browser.showBrowserNotification;

  final AppState state;
  final ShowNotification _show;

  /// Whether this platform uses these alerts (the web only).
  final bool enabled;

  StreamSubscription<List<Notice>>? _sub;

  bool get watching => _sub != null;

  /// Starts or stops watching to match the settings; call when they change.
  void sync() {
    final want = enabled && state.online && state.alertsOn;
    if (want && _sub == null) {
      _sub = CloudService.instance
          .watchNotices()
          .listen(_onNotices, onError: (Object _) {});
    } else if (!want && _sub != null) {
      _sub!.cancel();
      _sub = null;
    }
  }

  void _onNotices(List<Notice> latest) {
    final seen = state.seenNoticeIds;
    if (seen == null) {
      // First check: notices already published are not news.
      state.markNoticesSeen(latest.map((n) => n.id));
      return;
    }
    final followed = state.followedExams;
    final fresh = latest.where((n) => !seen.contains(n.id)).toList().reversed;
    for (final n in fresh) {
      if (n.examIds.isEmpty || n.examIds.any(followed.contains)) {
        _show(n.title.of(state.lang), n.body.of(state.lang),
            url: n.url.isEmpty ? null : n.url);
      }
    }
    state.markNoticesSeen(fresh.map((n) => n.id));
  }

  void dispose() {
    _sub?.cancel();
    _sub = null;
  }
}
