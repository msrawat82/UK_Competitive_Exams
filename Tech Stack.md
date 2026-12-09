The app itself

Flutter and Dart. One codebase builds both the Android app and the web app. The screens use Material Design.
Content stored inside the app. The questions, notes, exam patterns and district facts are plain JSON files under assets/content/. This is why the app works with no internet connection.
shared_preferences. Saves your progress, scores, saved questions and “resume where I left off” sessions on the phone or in the browser.
http. Downloads the daily news capsule.
url_launcher. Opens official websites and news links.
web. Lets the web version show browser notifications.

Online features (Firebase free plan)

Firebase Authentication. Anonymous sign-in, so rankings work without a login.
Cloud Firestore. Stores the mock-test rankings and job alerts, protected by firestore.rules.
Firebase Cloud Messaging. Sends push notifications for job alerts.
Firebase Hosting. Serves the daily news file from a separate site, uttarakhand-exam-news, at no cost.

Payments

in_app_purchase. Google Play billing for the ₹49 per-exam pack and the ₹99 all-exams pack. It needs a Play Store listing before it can charge anyone.

Content tools (Python, in tool/)

Python 3.12 with only its standard library. There are no extra Python packages for the news and question tools.
Question generators (tool/gen/). Fact tables and formula templates generate the questions, and numeric answers are computed by code. The output is repeatable.
Content checker (validate_content.py). Checks every question, exam and note before release.
News capsule. Reads news feeds, drops noise, ranks stories, and keeps the “who’s who” and landmark-events sections up to date. A scheduled job on your Mac runs it every hour from 8:01 AM to 11:01 PM.
macOS launchd. The scheduler that triggers that hourly job.
Pillow, numpy and PyObjC. Used once to draw the app icon and the Play Store graphic.

Build and test

Gradle with Android Studio’s Java. Builds the Android APK.
flutter_test and integration_test. 344 automated tests, including layout checks and tests that run on the emulator.
Python unittest. 74 tests for the news and daily-section code.
dev.sh. One command script to start the web app, start the emulator, run tests and publish the news.
Android emulator and a local Python web server. Used for hands-on checking.

Not used: There is no server of your own, no database server, no sign-up system, and no AI. The only online parts are the free Firebase services above.