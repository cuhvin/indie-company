#!/usr/bin/env bash
# Studio status board: task statuses, versions, latest QA verdicts, deliverables present.
# Usage: bash scripts/status.sh      (the Herdr "board" pane runs it under `watch`)
cd "$(dirname "$0")/.."

B=$'\e[1m'; D=$'\e[2m'; R=$'\e[0m'; G=$'\e[32m'; Y=$'\e[33m'; C=$'\e[36m'; M=$'\e[35m'; RD=$'\e[31m'
color() { case $1 in DONE|PASS) echo "$G$1$R";; IN_PROGRESS) echo "$C$1$R";; REVISE) echo "$M$1$R";;
  BLOCKED) echo "$RD$1$R";; TODO) echo "$Y$1$R";; *) echo "$D${1:--}$R";; esac; }
field() { sed -n "s/^$2:[[:space:]]*\([A-Za-z0-9_-]*\).*/\1/p" "$1" 2>/dev/null | head -1; }

title=$(sed -n 's/^# *\(Title: *\)\{0,1\}//p' output/creative/concept.md 2>/dev/null | head -1)
echo "${B}🎮 PIXEL FORGE STUDIO${R}  ${D}${title:-no concept yet}${R}"
printf "${B}%-10s %-22s %-4s %-28s${R}\n" AGENT STATUS VER "LATEST REVIEW"
for a in creative animator sound qa; do
  t=tasks/$a.md
  if [[ -f $t ]]; then s=$(field "$t" status); v=$(field "$t" version); else s=""; v=""; fi
  rev=$(ls -1 reviews/"$a"-v*.md 2>/dev/null | sort -V | tail -1)
  if [[ -n $rev ]]; then
    verdict=$(sed -n 's/^Verdict:[[:space:]]*\([A-Z]*\).*/\1/p' "$rev" | head -1)
    rv="$(basename "$rev" .md) $(color "$verdict")"
  else rv="$D-$R"; fi
  printf "%-10s %-31s %-4s %s\n" "$a" "$(color "${s:-—}")" "${v:+v$v}" "$rv"
done
echo
echo "${B}DELIVERABLES${R}"
for f in output/creative/concept.md output/creative/storyboard.md output/creative/palette.json \
         output/animation/trailer.html output/audio/theme.wav output/video/trailer.mp4 output/final/index.html; do
  if [[ -f $f ]]; then echo "  ${G}✔${R} $f"; else echo "  ${D}· $f${R}"; fi
done
n=$(ls reviews/*-v*.md 2>/dev/null | wc -l); rv=$(grep -l '^Verdict: *REVISE' reviews/*.md 2>/dev/null | wc -l)
echo
echo "${B}REVIEW LOOP${R}  $n reviews, $rv sent back for revision"
