#!/usr/bin/env bash
# Developer helper for Uttarakhand Exam Saathi. Run from the project folder, e.g. ./dev.sh start
#
#   ./dev.sh start     Build the web app, serve it at http://localhost:8765 and open the browser
#   ./dev.sh stop      Stop that web server
#   ./dev.sh status    Show whether the web server is running
#   ./dev.sh chrome    Run in Chrome with hot reload (press r = reload, R = restart, q = quit)
#   ./dev.sh emulator  Start the Android emulator (Pixel8_API36) in the background
#   ./dev.sh android   Run on a connected Android phone or emulator (hot reload as above)
#   ./dev.sh devices   List phones/emulators Flutter can see
#   ./dev.sh test      Run the automated tests (unit, widget, layout, content)
#   ./dev.sh integration  Run the system tests on the running Android emulator
#   ./dev.sh check     Check the content files (questions, exams, notes)
#   ./dev.sh news      Build and publish today's news capsule now
#   ./dev.sh news-schedule [install|remove|status]   The hourly 8:01 AM to 11:01 PM update
#   ./dev.sh questions Regenerate the question bank from tool/gen
#   ./dev.sh pyq       Rebuild the previous-year papers from Previous_Year_Papers/ (slow the first time)
set -euo pipefail

cd "$(dirname "$0")"
PORT="${PORT:-8765}"
PID_FILE=".dart_tool/web_server.pid"

# Flutter is installed in ~/development/flutter. ~/.config is owned by root on
# this Mac, so Flutter keeps its settings in ~/development/.config instead.
export PATH="$HOME/development/flutter/bin:$PATH"
export XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/development/.config}"
# Android builds use the Java that ships with Android Studio.
export JAVA_HOME="${JAVA_HOME:-/Applications/Android Studio.app/Contents/jbr/Contents/Home}"
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:--Djava.net.preferIPv4Stack=true}"
SDK="$HOME/Library/Android/sdk"

is_running() {
  lsof -ti "tcp:$PORT" -sTCP:LISTEN >/dev/null 2>&1
}

case "${1:-help}" in
  start)
    if is_running; then
      echo "A server is already running on port $PORT. Run ./dev.sh stop first."
      exit 1
    fi
    echo "Building the web app..."
    # DEV_TOOLS shows the Developer options in Settings (never in store builds).
    # --pwa-strategy=none: no offline cache for the local preview, so a rebuild always shows up on reload
    flutter build web --release --pwa-strategy=none --dart-define=DEV_TOOLS=true
    mkdir -p .dart_tool
    nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory build/web >/dev/null 2>&1 &
    echo $! >"$PID_FILE"
    sleep 1
    echo "Serving at http://localhost:$PORT  (stop with ./dev.sh stop)"
    # Open it in the default browser (set NO_OPEN=1 to skip).
    if [ -z "${NO_OPEN:-}" ] && command -v open >/dev/null; then
      open "http://localhost:$PORT"
    fi
    ;;
  stop)
    if is_running; then
      lsof -ti "tcp:$PORT" -sTCP:LISTEN | xargs kill
      rm -f "$PID_FILE"
      echo "Stopped the server on port $PORT."
    else
      echo "No server is running on port $PORT."
    fi
    ;;
  status)
    if is_running; then echo "Running at http://localhost:$PORT"; else echo "Not running."; fi
    ;;
  chrome)
    flutter run -d chrome
    ;;
  emulator)
    nohup "$SDK/emulator/emulator" -avd Pixel8_API36 >/dev/null 2>&1 &
    echo "Starting the emulator. Waiting for it to boot..."
    "$SDK/platform-tools/adb" wait-for-device
    until [ "$("$SDK/platform-tools/adb" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; do sleep 2; done
    echo "Emulator is ready."
    ;;
  android)
    flutter run
    ;;
  devices)
    flutter devices
    ;;
  test)
    flutter test
    ;;
  integration)
    # Needs the emulator running (./dev.sh emulator). Allows notifications first
    # so the permission dialog does not block the test.
    "$SDK/platform-tools/adb" shell pm grant in.ukexamprep.uk_learning_app android.permission.POST_NOTIFICATIONS 2>/dev/null || true
    flutter test integration_test/app_test.dart -d emulator-5554
    ;;
  check)
    python3 tool/validate_content.py
    python3 -m unittest discover -s tool/news
    ;;
  news)
    python3 tool/news/capsule.py --publish "${@:2}"
    ;;
  news-schedule)
    tool/news/schedule.sh "${2:-status}"
    ;;
  questions)
    python3 tool/generate_questions.py
    ;;
  pyq)
    python3 tool/pyq/inventory.py
    python3 tool/pyq/extract.py
    ;;
  *)
    sed -n '2,17p' "$0" | sed 's/^# \{0,1\}//'
    ;;
esac
