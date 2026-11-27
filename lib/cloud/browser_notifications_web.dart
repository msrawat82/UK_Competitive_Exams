import 'dart:js_interop';
import 'dart:js_interop_unsafe';

import 'package:web/web.dart' as web;

bool get browserNotificationsSupported => globalContext.has('Notification');

String get browserNotificationPermission =>
    browserNotificationsSupported ? web.Notification.permission : 'denied';

Future<bool> requestBrowserNotifications() async {
  if (!browserNotificationsSupported) return false;
  try {
    final result = await web.Notification.requestPermission().toDart;
    return result.toDart == 'granted';
  } catch (_) {
    return false;
  }
}

void showBrowserNotification(String title, String body, {String? url}) {
  if (browserNotificationPermission != 'granted') return;
  try {
    final n = web.Notification(
        title, web.NotificationOptions(body: body, icon: 'icons/Icon-192.png'));
    n.onclick = ((web.Event _) {
      web.window.focus();
      if (url != null && url.startsWith('https://')) {
        web.window.open(url, '_blank', 'noopener');
      }
      n.close();
    }).toJS;
  } catch (_) {
    // Some browsers only allow notifications from a service worker.
  }
}
