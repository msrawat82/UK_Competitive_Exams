/// Browser notifications for the web app. On other platforms these do
/// nothing (Android uses Firebase Cloud Messaging instead).
library;

export 'browser_notifications_stub.dart'
    if (dart.library.js_interop) 'browser_notifications_web.dart';
