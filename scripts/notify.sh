#!/usr/bin/env bash
# Producer's mid-task message: tell an agent that is ALREADY working that an input changed.
# Unlike dispatch.sh it does not need a TODO/REVISE task and does not wait.
# Usage: bash scripts/notify.sh <creative|animator|sound|qa> "<message>"
set -euo pipefail
agent=${1:?usage: notify.sh <agent> "<message>"}; msg=${2:?message required}
case $agent in creative|animator|sound|qa) ;; *) echo "unknown agent: $agent" >&2; exit 2 ;; esac
herdr agent prompt "$agent" "[Producer] Update: $msg" >/dev/null
echo "→ notified $agent"
