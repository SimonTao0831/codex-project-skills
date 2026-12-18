---
name: project-storage
description: Audit project disk usage, estimate reclaimable space, identify disposable files and review retention risks. Use on storage questions, low-space warnings, large planned writes, task or phase reviews and explicit cleanup approvals. Default to read-only inspection and require separate owner confirmation of exact candidates before deletion.
---

# Project Storage

Reply in the user's language. Write records and examples in English. A storage review never grants cleanup permission.

## Bound the review

1. Verify the physical project root, checkout, applicable instructions, active jobs, assignments, worktrees and output locations. Consult the task ledger and knowledge index for dependencies, run IDs and required evidence. Respect stricter retention rules.
2. Start with free space on each relevant filesystem and the largest immediate subdirectories. Separate persistent volumes, temporary memory filesystems, quotas and remote storage. For a planned write include download, extraction, temporary copies and peak output. State uncertainty if the estimate is incomplete.
3. Limit inspection to this project and specifically attributable scratch paths. Verify ownership with commands, metadata or records. A matching name alone is insufficient. Do not scan a whole home, shared cache or temporary volume. Do not traverse links into neighboring projects. Avoid reading secrets or exposing process arguments.
4. Use lightweight metadata checks during active work. Defer costly hashing, scans of busy trees and other disruptive checks. Report gaps. Never launch or stop jobs, install packages, change branches or create a background monitor for a review.

## Measure

Run the bundled Unix helper with explicit physical paths. It prints JSON to stdout and has no deletion mode.

```bash
python3 -B "${CODEX_HOME:-$HOME/.codex}/skills/project-storage/scripts/audit_storage.py" "$PWD"
```

Run a separate pass on disjoint candidate paths. Never add a parent total to a child total. Within one invocation each inode contributes allocated bytes once. Links are skipped and nested mounts are flagged. A nonzero exit means the inventory needs review. On other platforms use local read-only equivalents and state limitations.

Use single_link_file_bytes only for screened files. This excludes directory blocks and multiply linked files. Check skipped links and special entries separately. Shared extents, snapshots, compression, open handles and concurrent changes can alter actual recovery. The metadata digest is a change detector, not content verification. Never infer duplicate content from it. Use bounded size grouping and content hashes for suspected duplicates, then verify an independent retained copy and its consumers.

## Decide what to retain

Assign the most protective applicable class. Record the reason and related task.

| Class | Examples and disposition |
| --- | --- |
| Protected | Source, uncommitted work, Git data, configuration, credentials, shared installations, original datasets, weights and user-pinned assets. Keep. |
| Active | Running jobs, live environments, current worktrees, review inputs and pending handoffs. Keep until released and rechecked. |
| Evidence | Accepted baselines, QA logs, design references, recordings, failed or incomplete runs, reports and reproducibility inputs. Keep under the project policy. |
| Reproducible | Old isolated test environments or generated builds with verified inputs and a known rebuild procedure. Consider rebuild cost and offline needs. |
| Temporary | Attributable scratch files from completed tasks with no remaining consumers. Consider for review. |
| Duplicate | Verified identical copies with a retained original and no independent path requirement. Consider only redundant copies. |
| Unknown | Missing provenance, ownership, access or retention context. Keep pending investigation. |

Check references in code, configuration, documentation, manifests, tests, reports and other active workspaces within scope. Check visible process working directories, executable paths, open files and mappings where available. State visibility limits. Age, Git ignore rules and a completed task alone never establish disposability. Keep uncertain entries out of totals.

## Present the decision

Give a dated private inventory with stable candidate IDs, exact paths, file counts, allocated sizes, estimated recovery per filesystem, reasons, rebuild costs and exclusions. Include process coverage, reference checks, uncertainties and a recheck method. Group intact disposable directories only after checking their contents. Keep reports outside tracked files and avoid writing reports for read-only inquiries unless requested. Offer an explicit selection such as `Approve A1 and A3 from the December 16 review`. Wait for a separate owner reply. Approval for Git branch retirement never covers local artifacts.

## After explicit approval

- Match the approval to the reviewed paths and action. Clarify ambiguous scope. Never expand it with patterns, parent directories or new discoveries.
- Recheck ownership, exact physical path, links, mounts, metadata, contents, activity and dependencies immediately before acting. Skip changed, active, unsafe or uncertain items and report why. Never follow links or remove their targets. Preserve disallowed evidence even inside an approved group.
- Use the narrowest authorized action. Moving, archiving, uploading, purging caches and deleting each need matching authority. Do not use broad cleanup commands. Stop on unexpected changes.
- Verify the selected paths and protected neighbors afterwards. Report actual removals, skipped items, errors and observed free-space changes per filesystem separately from estimates. Record the decision privately when authorized.
