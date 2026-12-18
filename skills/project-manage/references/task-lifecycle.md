# Task lifecycle and records

Use existing conventions when present. For an authorized setup, create only missing files or sections. Keep the roster and the ledger usable without access to the original conversations.

## Team

In `docs/team.md`, record the profile, verified local role IDs, exact chat titles, links to the authoritative role definitions, responsibilities, handoff boundaries and who accepts work. Identify missing or proposed roles separately. Keep private chat IDs, personal permissions, machine-specific paths and secrets out of shared files.

## Ledger

For new plans, group stable task rows under a phase and batch ID or use equivalent project fields. Record batch scope, ordering, risk and shared evidence once. Track individual criteria and blockers against task IDs. Count each task once, excluding phase and batch headings from task totals. Keep the combined acceptance decision separate from implementation progress.

In `docs/tasks.md`, record the milestone, last checked date, stable task IDs, priority, owner, reviewer, status, dependencies and next action. Distinguish proposed ownership from a delivered assignment. Link each item to acceptance criteria, supporting files or run IDs and a dated decision. For an empty project, provide the table and an empty history without inventing tasks.

| ID | Priority | Task | Owner | Reviewer | Status | Dependencies | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Transitions

| Status | Use when |
| --- | --- |
| Backlog | Proposed or queued work has no active assignment. |
| Ready | Scope, dependencies and acceptance criteria allow dispatch. |
| In Progress | Assignment was delivered or work started. Record whether acknowledged. |
| In Review | A deliverable awaits inspection or a review decision. |
| QA Testing | The candidate is undergoing independent tests. |
| Manager Acceptance | Required reviews are complete and the Manager is checking the evidence. |
| Done | The Manager verified the criteria and recorded the decision and limits. |
| Rework | A criterion failed. Record reproduction, expected correction and whether a fix was dispatched. |
| Blocked | An unmet dependency prevents progress. Record who can unblock it. |
| Paused | Work has been deliberately suspended. Record the resume condition. |
| Cancelled | The task has been withdrawn. Retain the reason and prior evidence. |

Follow the actual sequence. A small team can proceed from review to Manager Acceptance when independent QA is outside scope. A failed review returns to Rework. On redispatch, retain the ID and previous failure, then track the new attempt through testing and acceptance. Record reopenings explicitly.

On authorized updates, append meaningful dated events and refresh the current row. Keep PROJECT_STATUS.md concise and link to the ledger. Put long investigations in the knowledge archive and preserve dated historical reports. Check for concurrent edits, duplicate IDs, broken links and contradictory current states before reporting.
