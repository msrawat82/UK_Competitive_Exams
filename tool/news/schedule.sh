#!/bin/bash
# Installs or removes the scheduled job that refreshes the news capsule every
# hour from 8:01 AM to 11:01 PM (16 times a day) on this Mac.
#
#   tool/news/schedule.sh install     set it up (and run once now)
#   tool/news/schedule.sh remove      stop and delete it
#   tool/news/schedule.sh status      show whether it is installed and the last log lines
#
# Every run rebuilds the headlines and publishes them. The rolling sections
# (Who's who, Landmark events ...) still move only once a day, on the first run
# of the day. If the Mac is asleep at a slot, macOS runs the job when it wakes.
set -eu
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
LABEL="in.ukexamprep.newscapsule"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/exam-saathi-news.log"
DOMAIN="gui/$(id -u)"

case "${1:-status}" in
  install)
    mkdir -p "$HOME/Library/LaunchAgents" "$(dirname "$LOG")"
    chmod +x "$ROOT/tool/news/run_nightly.sh"
    times=""
    for h in 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23; do
      times="$times
        <dict><key>Hour</key><integer>$h</integer><key>Minute</key><integer>1</integer></dict>"
    done
    cat >"$PLIST" <<PLIST_EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>$LABEL</string>
    <key>ProgramArguments</key>
    <array><string>/bin/bash</string><string>$ROOT/tool/news/run_nightly.sh</string></array>
    <key>StartCalendarInterval</key>
    <array>$times
    </array>
    <key>RunAtLoad</key><true/>
    <key>StandardOutPath</key><string>$LOG</string>
    <key>StandardErrorPath</key><string>$LOG</string>
</dict>
</plist>
PLIST_EOF
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null || true
    launchctl bootstrap "$DOMAIN" "$PLIST"
    echo "Installed. The news capsule now refreshes every hour from 8:01 AM to 11:01 PM."
    echo "Log: $LOG"
    ;;
  remove)
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null || true
    rm -f "$PLIST"
    echo "Removed. The news capsule will no longer update by itself."
    ;;
  status)
    if launchctl print "$DOMAIN/$LABEL" >/dev/null 2>&1; then
      echo "Installed: refreshes every hour from 8:01 AM to 11:01 PM (and runs when the Mac wakes)."
    else
      echo "Not installed. Run: tool/news/schedule.sh install"
    fi
    echo "--- last log lines ($LOG)"
    tail -n 12 "$LOG" 2>/dev/null || echo "(no log yet)"
    ;;
  *)
    sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'
    ;;
esac
