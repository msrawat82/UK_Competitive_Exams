/// Whether this browser can show notifications.
bool get browserNotificationsSupported => false;

/// 'granted', 'denied' or 'default' (not asked yet).
String get browserNotificationPermission => 'denied';

/// Asks the browser for permission; returns whether it was granted.
Future<bool> requestBrowserNotifications() async => false;

/// Shows a notification; clicking it opens [url] when given.
void showBrowserNotification(String title, String body, {String? url}) {}
