#!/bin/bash
# Installs or removes the scheduled job that updates the news capsule every
# night at 12:01 AM on this Mac.
#
#   tool/news/schedule.sh install     set it up (and run once now)
#   tool/news/schedule.sh remove      stop and delete it
#   tool/news/schedule.sh status      show whether it is installed and the last log lines
#
# The job also tries at 3, 6, 9 ... hours past midnight. Those extra tries do
# nothing once today's capsule is published; they only matter when the Mac was
# asleep at 12:01 AM (macOS then runs the job as soon as it wakes).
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
    for h in 0 3 6 9 12 15 18 21; do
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
    echo "Installed. The news capsule now updates every night at 12:01 AM."
    echo "Log: $LOG"
    ;;
  remove)
    launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null || true
    rm -f "$PLIST"
    echo "Removed. The news capsule will no longer update by itself."
    ;;
  status)
    if launchctl print "$DOMAIN/$LABEL" >/dev/null 2>&1; then
      echo "Installed: updates every night at 12:01 AM (and retries when the Mac wakes)."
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
