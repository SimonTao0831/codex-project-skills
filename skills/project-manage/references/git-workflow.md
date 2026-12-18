# Git task and release workflow

Honor the repository's branch protection, review process, remote and existing merge policy. Apply these defaults to new projects and explicitly adopted changes going forward. Preserve published history, prior acceptance records and tags. Check authorization for the actual repository and operation. Setup alone grants no publishing or cleanup rights.

## One accepted batch, one main commit

Use one temporary task branch per batch. Use the lead task ID in the existing branch convention and list all included IDs in the ledger and squash message. Keep the candidate trailer intact. A child task alone triggers no additional branch, merge, push or tag. Preserve separate delivery requirements and previously agreed workflows.

1. Start each batch from synchronized `main` on `codex/t-NNN-short-description` or `codex/hotfix-description`. Check the working tree and linked worktrees and coordinate shared checkouts. Record the base SHA and branch in the brief. Keep task branches local when reviewers share the checkout. Publish a branch only when needed and authorized, for example for a pull request or CI.
2. SWE can make multiple scoped commits for implementation, tests, fixes and related documentation. Include relevant ledger updates before freezing the candidate. Keep routine dispatch notes and raw QA evidence local. Batch administrative updates with the next task or milestone. Avoid a separate main push per status change.
3. SWE reports the full candidate SHA, checks and limitations. When assigned or required, QA independently verifies that exact clean revision. Manager verifies every candidate against the assigned gates. The Manager reviews the diff, reports and artifacts. Rework stays on the branch. If main advanced, incorporate the new base on the task branch and repeat review and affected tests on the new candidate. Never carry acceptance across an unreviewed change.
4. For Squash Merge, confirm the approved branch tip is unchanged and descends from current synchronized main. On clean main, squash the **accepted SHA**. Compare the staged tree before committing and the final tree afterward. Stop on conflict, empty changes, unexpected edits or a mismatch. Return changes to the task branch for review.
5. Run required integration tests on the single new commit. Normally push main once per accepted batch when authorized. Verify the full integration SHA on live main. If a push fails or its outcome is uncertain, inspect both sides and reconcile before proceeding. Never force-push main or rewrite published history.

For direct integration, the following commands illustrate the checks. Stop at any failure. Use the repository's required pull request process where applicable and verify the resulting commit.

```bash
set -e
test "$(git symbolic-ref HEAD)" = refs/heads/main
test -z "$(git status --porcelain)"
test "$(git rev-parse --verify "refs/heads/$task_branch")" = "$accepted_sha"
base_sha=$(git rev-parse refs/heads/main)
test "$(git ls-remote --exit-code origin refs/heads/main | cut -f1)" = "$base_sha"
git merge-base --is-ancestor "$base_sha" "$accepted_sha"
git merge --squash "$accepted_sha"
test "$(git write-tree)" = "$(git rev-parse "$accepted_sha^{tree}")"
test "$(git write-tree)" != "$(git rev-parse "$base_sha^{tree}")"
git commit -m "$task_subject" -m "Accepted-Candidate: $accepted_sha"
integration_sha=$(git rev-parse HEAD)
test "$(git show -s --format=%P HEAD)" = "$base_sha"
test "$(git rev-parse HEAD^{tree})" = "$(git rev-parse "$accepted_sha^{tree}")"
```

Use a subject such as `feat(T-012): support offline inference`. Keep the full `Accepted-Candidate` trailer in the squash message. Record the base, candidate and integration SHAs, tree identity, test results and cleanup outcome in dated closeout evidence. The candidate object may expire after branch removal. The squash commit preserves the reviewed files. Record post-commit facts locally first and fold them into the next ledger update without amending a published commit or creating an extra push solely to record its hash.

## Automatic cleanup during Manager closeout

Where automatic cleanup is authorized, retire only the accepted temporary task branch in the same Manager turn after verified publication. Confirm the task is finished, unprotected and unused, including by worktrees or an ongoing rebase. Use the accepted SHA from review evidence and the integration SHA from publication. Never infer approval from a branch tip or sweep branches by pattern.

For the standard `origin/main` layout, run the [cleanup helper](../scripts/cleanup_merged_branch.py) from main. Omit `--apply` for a preview.

```bash
python3 -B "${CODEX_HOME:-$HOME/.codex}/skills/project-manage/scripts/cleanup_merged_branch.py" \
  "$task_branch" "$accepted_sha" --squash "$integration_sha" --apply
```

Squash mode requires a single-parent integration on the first-parent history of synchronized main, the expected candidate trailer, a shared base and identical trees. The candidate itself usually falls outside main's ancestry. For legacy merges or repositories using ancestry-based integration, omit `--squash` only when the accepted commit is an ancestor of main. Never use one mode to bypass a failed check in the other.

The helper checks both task tips, uses a remote lease on the exact accepted SHA and conditionally deletes the local ref only while main and the task tip still match. It tolerates a local-only task branch. Verify both refs are absent. Preserve changed, active, unrelated or unverified work. On failure, inspect both sides, report pending cleanup separately from acceptance and retain the evidence. Never use unconditional deletion to bypass a failed check. For other layouts, use equivalent protections.

## Releases

Tag only an approved formal release at its verified main commit. Use one annotated `vMAJOR.MINOR.PATCH` tag unless the repository specifies another format. Check existing local and remote tags first. Push only that tag when authorized and verify its target commit on the remote. Preserve existing tags indefinitely. Never move, overwrite or remove a tag during branch cleanup. Ordinary task merges do not create tags or releases. For shared rollbacks, review a revert on a task branch instead of rewriting history.
