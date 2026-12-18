# Acceptance review

Start with the original criteria, exclusions and target revision or run. Read the assigned member's report and any independent review. Reconcile the [assigned tier](../SKILL.md#risk-based-verification), required check owners and reuse conditions. Never count a shared log as a second independent run. Check that both refer to the same deliverable.

1. Inspect the actual diff or compare against a known baseline. Without a baseline, identify the files reviewed and qualify claims about unrelated changes.
2. Match tests to criteria and check outputs, exit status, failures and skipped cases. Repeat a focused check when useful and authorized. For experiments inspect the run ID, settings, artifacts and terminal outcome. Separate offline fixtures from live verification.
3. For conflicting reports, reproduce the disagreement in isolation where practical. Passing unit tests can coexist with an uncovered failure. A quiet chat, a launch command or an author claiming completion cannot establish acceptance.
4. Record the outcome by criterion. For Rework, capture expected versus actual behavior, reproduction conditions, severity, affected files and the regression case needed. Coordinate a fix and independent retest when authorized. For a missing prerequisite use Blocked and name the next step.
5. Accept only when the agreed scope is verified. State residual limits and link the evidence. Distinguish task completion from milestone completion, release and deployment.
6. For authorized integration, follow [Git delivery](git-workflow.md). For Squash Merge, compare the complete QA candidate and integration trees and verify the candidate trailer. Record both full SHAs and integration checks. After verifying synchronized main, complete configured cleanup and report any remaining refs separately. Preserve release tags.

The Manager owns the decision. If QA is unavailable, disclose the coverage gap and perform appropriate Manager checks. Keep required independent review pending if it was part of the agreed scope.
