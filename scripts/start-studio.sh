#!/usr/bin/env bash
# Open Pixel Forge Studio: one Herdr workspace, six panes, five agents.
#
#   ┌──────────────────────┬──────────────┐
#   │                      │ creative (cx)│
#   │  producer (claude)   ├──────────────┤
#   │  ← the Boss types    │ animator (cl)│
#   │     here             ├──────────────┤
#   ├──────────────────────┤ sound (cx)   │
#   │  board (status.sh)   ├──────────────┤
#   │                      │ qa (cx)      │
#   └──────────────────────┴──────────────┘
#
# Usage:
#   bash scripts/start-studio.sh            fresh start (closes any old pixel-forge workspace)
#   bash scripts/start-studio.sh --resume   keep the open workspace; start only missing agents
# Run it from a pane OUTSIDE pixel-forge (a fresh start closes pixel-forge).
set -uo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
command -v herdr >/dev/null || { echo "herdr not installed — see README 'Setup'"; exit 1; }
command -v jq >/dev/null || { echo "jq is required"; exit 1; }
RESUME=0; [[ ${1:-} == --resume ]] && RESUME=1

CLAUDE_ARGS=(--permission-mode acceptEdits)
CODEX_ARGS=(--sandbox workspace-write --ask-for-approval on-request)
LABELS=(producer creative animator sound qa board)

existing=$(herdr workspace list | jq -r '.result.workspaces[]? | select(.label=="pixel-forge") | .workspace_id' | head -1)

if (( RESUME )) && [[ -n $existing ]]; then
  echo "resuming studio workspace $existing"
  panes=$(herdr pane list --workspace "$existing")
  for p in "${LABELS[@]}"; do
    printf -v "$p" '%s' "$(jq -r --arg l "$p" '.result.panes[] | select(.label==$l) | .pane_id' <<<"$panes" | head -1)"
    [[ -n ${!p} ]] || { echo "pane '$p' not found in $existing — run without --resume"; exit 1; }
  done
else
  for old in $(herdr workspace list | jq -r '.result.workspaces[]? | select(.label=="pixel-forge") | .workspace_id'); do
    echo "closing previous studio workspace $old"
    herdr workspace close "$old" >/dev/null
  done
  ws=$(herdr workspace create --cwd "$ROOT" --label pixel-forge --focus) || exit 1
  producer=$(jq -r '.result.root_pane.pane_id' <<<"$ws")
  split() { herdr pane split "$1" --direction "$2" --cwd "$ROOT" --no-focus | jq -r '.result.pane.pane_id'; }
  creative=$(split "$producer" right)
  sound=$(split "$creative" down)
  animator=$(split "$creative" down)
  qa=$(split "$sound" down)
  board=$(split "$producer" down)
  for p in "${LABELS[@]}"; do herdr pane rename "${!p}" "$p" >/dev/null; done
  herdr pane run "$board" "watch -c -t -n 2 bash scripts/status.sh" >/dev/null
fi

running() { herdr agent list | jq -e --arg n "$1" '.result.agents[] | select(.name==$n)' >/dev/null; }
failed=()
start() { # name kind pane args...
  local name=$1 kind=$2 pane=$3; shift 3
  if running "$name"; then echo "✔ $name already running"; return 0; fi
  echo "… starting $name ($kind) in $pane — if that pane shows a first-run notice or a trust prompt, answer it"
  if herdr agent start "$name" --kind "$kind" --pane "$pane" --timeout 120000 -- "$@" >/dev/null; then
    echo "✔ $name ready"
  elif running "$name"; then
    echo "✔ $name started (slow to report ready)"
  else
    echo "✘ $name did not start"; failed+=("$name")
  fi
}
start producer claude "$producer" "${CLAUDE_ARGS[@]}"
start creative codex  "$creative" "${CODEX_ARGS[@]}"
start animator claude "$animator" "${CLAUDE_ARGS[@]}"
start sound    codex  "$sound"    "${CODEX_ARGS[@]}"
start qa       codex  "$qa"       "${CODEX_ARGS[@]}"

if (( ${#failed[@]} )); then
  echo
  echo "Not started: ${failed[*]}. Clear any prompt in those panes, then run:"
  echo "  bash scripts/start-studio.sh --resume"
  exit 1
fi

brief() { # name text — waits (up to 2 min) for a startup screen to be cleared, then sends
  local name=$1 text=$2 try
  for try in 1 2 3 4 5 6 7 8; do
    if herdr agent prompt "$name" "$text" >/dev/null 2>&1; then echo "✉ briefed $name"; return 0; fi
    (( try == 1 )) && echo "… $name is showing a startup screen — answer it in the $name pane"
    herdr agent wait "$name" --until idle --until done --timeout 15000 >/dev/null 2>&1 || sleep 2
  done
  echo "✘ could not brief $name — answer the prompt in its pane, then: bash scripts/start-studio.sh --resume"
}
onboard() { # name instruction-file
  brief "$1" "You are the '$1' agent of Pixel Forge Studio. Read AGENTS.md and $2 now. Reply with ONE line: your role and what you wait for. Do not start any work until a [Producer] message points you at a task file."
}
onboard creative agents/creative-director.md
onboard animator agents/pixel-animator.md
onboard sound    agents/sound-editor.md
onboard qa       agents/qa-critic.md
brief producer "You are the Producer of Pixel Forge Studio. Read AGENTS.md, agents/producer.md and templates/task.md now. Your teammates (creative, animator, sound, qa) are already running in this Herdr workspace; you reach them ONLY through 'bash scripts/dispatch.sh <agent>' (new or revised task) and 'bash scripts/notify.sh <agent> \"msg\"' (update for an agent already working). Reply with one line, then wait for the Boss's request."

herdr agent focus producer >/dev/null 2>&1 || true
echo "Studio is open. Talk to the producer pane."
