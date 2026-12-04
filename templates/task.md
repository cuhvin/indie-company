---
agent: <creative|animator|sound|qa>
status: TODO          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 1            # bumped by the Producer on each revision
phase: <optional, e.g. A-music or B-edit>
depends_on: []        # task files whose outputs this task reads
---
# Task: <short title>

## Creative brief
<one paragraph from the Producer: goal, audience, tone>

## Inputs
- <path> — <why you need it>

## Deliverables
- <exact path> — <what it must contain>

## Acceptance criteria
- [ ] <from the agent's Quality bar + anything specific to this brief>

## Notes from the Producer
- <assumptions, priorities, time box>

<!-- On revision the Producer adds:
## Revision request (v2)
- Review: reviews/<agent>-v1.md — fix every numbered item.
-->

<!-- The agent appends on completion:
## Handoff note
- ...
-->
