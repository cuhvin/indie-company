#!/usr/bin/env bash
# Producer's dispatch tool: point an agent at its task file via Herdr, then wait until the
# agent marks the task DONE or BLOCKED (or goes idle without finishing).
#
# Usage: bash scripts/dispatch.sh <creative|animator|sound|qa> [extra note]
# Run it as a background command so several agents can work in parallel.
set -euo pipefail
cd "$(dirname "$0")/.."

agent=${1:?usage: dispatch.sh <creative|animator|sound|qa> [note]}
note=${2:-}
task="tasks/$agent.md"
case $agent in
  creative) role=agents/creative-director.md ;;
  animator) role=agents/pixel-animator.md ;;
  sound)    role=agents/sound-editor.md ;;
  qa)       role=agents/qa-critic.md ;;
  *) echo "unknown agent: $agent" >&2; exit 2 ;;
esac
[[ -f $task ]] || { echo "missing $task — write it first (templates/task.md)" >&2; exit 2; }

field() { sed -n "s/^$1:[[:space:]]*\([A-Za-z0-9_-]*\).*/\1/p" "$task" | head -1; }
status=$(field status); version=$(field version)
case $status in
  TODO|REVISE) ;;
  *) echo "$task has status '$status'. Set it to TODO or REVISE before dispatching." >&2; exit 2 ;;
esac

msg="[Producer] New work (v$version, status $status): read $task and follow $role and AGENTS.md. Save deliverables to the listed paths, then set status: DONE and append a Handoff note."
[[ $status == REVISE ]] && msg="[Producer] Revision needed (v$version): read the Revision request in $task and the review it links. Fix every numbered item, then set status: DONE with a Handoff note answering each fix by number."
[[ -n $note ]] && msg="$msg Note: $note"

echo "→ dispatching $agent (v$version, $status)"
herdr agent prompt "$agent" "$msg" >/dev/null

agent_status() { herdr agent get "$agent" 2>/dev/null | jq -r '.result.agent.agent_status // ([.. | objects | .agent_status? // empty] | first) // empty' 2>/dev/null; }

start=$(date +%s); idle_since=""
while :; do
  sleep 5
  status=$(field status)
  case $status in
    DONE|BLOCKED) break ;;
  esac
  hs=$(agent_status || true)
  elapsed=$(( $(date +%s) - start ))
  if [[ $hs == blocked ]]; then
    echo "⚠ $agent is waiting for approval in its pane (herdr status: blocked). Ask the Boss to approve it."
    herdr agent wait "$agent" --until working --until idle --until done --timeout 300000 >/dev/null 2>&1 || true
    continue
  fi
  # Agent went idle/done but never updated the task file: report back instead of hanging.
  if [[ $hs == idle || $hs == done ]] && (( elapsed > 30 )); then
    [[ -z $idle_since ]] && idle_since=$(date +%s)
    if (( $(date +%s) - idle_since > 60 )); then status="IDLE_WITHOUT_DONE"; break; fi
  else
    idle_since=""
  fi
  (( elapsed > 2700 )) && { status="TIMEOUT"; break; }
done

echo "← $agent finished: status=$status after $(( ($(date +%s) - start) / 60 )) min"
echo "--- handoff note ---"
sed -n '/^## Handoff note/,$p' "$task" | tail -n 20
if [[ $status == IDLE_WITHOUT_DONE || $status == TIMEOUT ]]; then
  echo "--- last lines of $agent's terminal ---"
  herdr agent read "$agent" --source recent-unwrapped --lines 25 2>/dev/null || true
fi
