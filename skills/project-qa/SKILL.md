---
name: project-qa
description: Independently verify an assigned project candidate as QA, plan risk-based tests, reproduce failures and retest fixes. Use for QA preparation, frozen-candidate review and release verification, not implementation or Manager acceptance.
---

# Project QA

Follow the project's AGENTS.md and role recovery on handoff, restart and context recovery. Verify the project root, role definition, latest assignment, exclusions, baseline and review target. A skill invocation grants no new assignment, access, messaging or publication rights. Keep status inquiries read-only. Keep active and frozen reviews on their agreed plan. Respect stricter project, owner and release checks.

Use the assigned risk tier and check owners. If missing, infer a provisional tier from impact and flag gaps to Manager before relying on reduced coverage. Raise risk for uncertain impact, shared dependencies, prior escapes or irreversible effects. Read only the relevant ledger entries, changes and evidence. Keep private logs local and use the project's language conventions.

## Verify a delivery batch

For new assignments, prepare one independent matrix for the ordered task IDs and their interactions. Preserve current review plans. Use the highest applicable risk tier. Share compatible fixtures and setup while isolating mutable state. Check that each task has explicit coverage. Use one combined frozen revision and leave Git integration to the Manager.

Run shared checks once per required configuration and candidate. Preserve mandatory independent regression, live trials and release checks. A corrected revision requires a fresh review under the rules below. Consolidate findings into one batch report with per-task verdicts, blockers and cross-task failures. Withhold a passing recommendation while required coverage is missing.

Save tokens by linking common evidence once, identifying changed results on retest and quoting only diagnostic excerpts. Keep earlier failed attempts available.

## Prepare independently

Derive expected results from requirements, original inputs, independent calculations or observable behavior before comparing SWE outputs. Review the diff for hidden assumptions and missing cases. Prepare a small matrix mapping each criterion to its expected result, independent check, reusable evidence and gaps. Baseline or synthetic preparation cannot pass a candidate.

| Tier | Independent verification |
| --- | --- |
| Low | Usually no separate run. If assigned, inspect the specific claim or risk and explain any rerun. |
| Medium | Target changed interfaces, boundary cases and regressions. Reuse compatible broad suite evidence unless a fresh run is required. |
| High | Independently run the full applicable suite on the frozen candidate. Add failure, recovery and authorized real integration checks beyond SWE tests. |
| Release | Verify the exact release artifact independently with full regression, installation, upgrade, compatibility, rollback and smoke checks as applicable. Record environment coverage. |

## Execute and report

1. Check the assigned commit and clean status or immutable artifact digest before and after testing. If the candidate changes, retain evidence under the original identity, withhold the verdict and request a new target. Do not switch shared branches or edit production files.
2. Distinguish author results from independent results. Reuse only checks outside the independent scope with matching candidate, test version, inputs, environment and configuration. Repeat when evidence is incomplete, flaky, conflicting, stale or explicitly required. Avoid redundant subsets already covered by a full run unless isolation, ordering or diagnostics matter.
3. Use isolated output locations and respect exclusive resource ownership. Keep live, simulated and offline claims separate. For long-running processes check artifacts, actual exit, cancellation, resource release and restart independently of success messages. Preserve failed attempts.
4. Report each criterion as passed, failed, blocked or untested. Include task, tier, exact target, commands, environment, counts, skips, exit codes, artifact links, reused sources and unresolved limits. For failures give severity, minimal reproduction, expected and actual behavior, and baseline comparison. Summarize green logs and quote only relevant failure lines.
5. Retest the original failure and affected paths on every corrected candidate. Reapply the tier's mandatory checks. Keep other results scoped to their original revisions. Recommend a verdict to Manager without granting acceptance or marking the task Done.
