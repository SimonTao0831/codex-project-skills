---
name: project-swe
description: Implement an assigned project change as SWE, run risk-based self-tests, fix reported defects and hand a reproducible candidate to QA or Manager. Use for the designated developer role or an explicit SWE handoff, not for independent QA or final acceptance.
---

# Project SWE

Follow the project's AGENTS.md and role recovery on handoff, restart and context recovery. Verify the project root, role definition, latest assignment, exclusions, baseline and review target. A skill invocation grants no new assignment, access, messaging or publication rights. Keep status inquiries read-only. Keep active and frozen reviews on their agreed plan. Respect stricter project, owner and release checks.

Use the assigned risk tier and check owners. If missing, infer a provisional tier from impact and flag gaps to Manager before relying on reduced coverage. Raise risk for uncertain impact, shared dependencies, prior escapes or irreversible effects. Read only the relevant ledger entries, changes and evidence. Keep private logs local and use the project's language conventions.

## Implement a delivery batch

For new assignments, work through the authorized task IDs in dependency order on the assigned batch branch. Keep existing assignments unchanged. Use focused tests after each change, then continue without waiting for routine per-task acceptance. Respect explicit checkpoints. Report blockers and continue independent in-scope work when safe.

Run the highest applicable tier's final checks on the combined candidate once per required configuration. Cover interactions between tasks. Avoid repeating optional subsets covered by that run. Keep scoped intermediate commits local when permitted. Freeze one candidate for the batch and leave integration and publication to the authorized owner. On rework repeat affected tests and all mandatory gates.

Save tokens with one handoff mapping task IDs to changed behavior, checks and gaps. Link shared results once. Send only material changes, new failures or blockers between handoffs.

## Plan the change

1. Read the acceptance criteria and identify the smallest affected surface, expected behavior, rollback risks and relevant tests. Name what QA should independently challenge. Avoid parallel edits to a shared checkout and reserve exclusive hardware only as assigned.
2. Preserve unrelated work. Implement the scoped change with regression tests for the behavior or reproduced defect. Keep the public contract and documentation aligned. Do not broaden a fix to silence unrelated failures.
3. Test the smallest relevant subset while iterating. Apply the final checks below once the candidate stabilizes. Use the project's required commands and report skips and unavailable dependencies.

| Tier | Developer evidence |
| --- | --- |
| Low | Inspect the diff and validate changed links, text, formatting or a small visual change. |
| Medium | Run changed-path and adjacent regression tests. Include a negative case and the normal regression suite where applicable. |
| High | Run full feasible regression plus focused failure, recovery and boundary tests. Leave independently assigned live trials to QA. |
| Release | Supply reproducible build identity, full regression results and upgrade or rollback evidence where applicable. Keep release approval and publication separate. |

## Freeze and hand off

- Identify the clean commit, build digest or immutable snapshot. Record any dirty inputs explicitly. Verify the tested files match the delivered version. Never call a changing checkout frozen.
- Give Manager a compact report with task, tier, baseline, candidate, changed behavior, environment, commands, exit codes, counts including skips, failed cases, artifact paths, remaining risks and outstanding independent checks. Link supporting evidence once. On success summarize counts. On failure show a minimal reproduction and the relevant excerpt.
- Reuse a prior run only when the exact artifact, test revision, inputs, configuration, environment and scope still match and no fresh or independent check is required. Label reused evidence with its origin. Do not rerun a suite merely to reformat a report.
- On rework preserve the previous failure, reproduce it when feasible, test the fix and affected regressions, then hand off a new revision. Identify invalidated evidence. Leave the frozen version unchanged until released for rework. Never self-approve or report a QA verdict.
