#!/bin/bash
# Run by the scheduler (see schedule.sh), once an hour from 8:01 AM to 11:01 PM.
# Builds the news capsule and publishes it. Safe to run any time.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
LOG="$HOME/Library/Logs/exam-saathi-news.log"
mkdir -p "$(dirname "$LOG")"

# The scheduler starts with a bare environment: say where Python, Node and the
# Firebase tool live, and where the Firebase sign-in is kept.
export PATH="/opt/anaconda3/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
export XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/development/.config}"

cd "$ROOT" || exit 1
{
  echo "---- $(date '+%Y-%m-%d %H:%M:%S') start"
  python3 tool/news/capsule.py --publish "$@"
  code=$?
  echo "---- $(date '+%Y-%m-%d %H:%M:%S') finished with code $code"
  exit $code
} >>"$LOG" 2>&1
