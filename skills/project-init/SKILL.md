---
name: project-init
description: Set up a Codex desktop project with a team profile, fixed role numbers and a local knowledge base, or add members to an existing team. Use for team setup, persistent role recovery, role handoffs, project chat naming, Manager title updates, project planning during initialization and knowledge archive setup. Exclude ordinary code scaffolding, feature work and general project reviews.
---

# Project Init

Use persistent Codex project chats for these roles. Keep the user's requested scope, including any preview-only, naming-only, or read-only limits.

## Language conventions

Reply to the user in Chinese by default. Follow the project's language conventions for files. If the project has no language preference, use English for project files, including documentation, knowledge records, code comments, docstrings and UI strings.

## Project Architecture

The Project Owner sets goals and priorities. The diagram shows the Standard team and where specialists join. The selected profile determines which roles to include.

```text
                          Project Owner
                                ↕
                      Project Name | Manager
                                │
           ┌────────────────────┼────────────────────┐
           ↕                    ↕                    ↕
        01 - SWE             02 - QA           Specialists
      (Development)         (Testing)          (03 to 07)
           ↕                    ↕                    ↕
           └────────────────────┼────────────────────┘
                                ↕
                      Shared Knowledge Base
```

Each project has its own team and knowledge base. All members, including the Manager, can consult and update the archive within their assigned scope.

## Standard team roles

Keep role numbers stable across projects, including gaps. Knowledge folder numbers are independent. Role `00` is the Manager's internal ID. Its sidebar title is `Project Name | Manager`, for example `Project Portal | Manager`. Substitute the project display name verbatim, without a numeric prefix or brackets. Use the exact numbered titles below for all other roles.

| Role and title | Responsibilities and deliverables |
| --- | --- |
| 00 (Manager, title above) | Set priorities, assign risk and check ownership, review evidence, decide acceptance and report gaps. |
| 01 - SWE (Development) | Use `$project-swe` for design, implementation, regression tests, fixes and a reproducible frozen handoff. |
| 02 - QA (Testing) | Use `$project-qa` to derive independent expectations, verify the exact candidate, reproduce defects and retest corrections. Recommend a verdict. |
| 03 - Designer (UI/UX) | Design workflows, layout, interaction states and accessibility. Supply design guidance and review rendered interfaces. |
| 04 - Researcher (Research) | Review prior work, compare methods and propose hypotheses, controls and experiments with sources and limitations. |
| 05 - Research Engineer (Experiments) | Prepare environments and run authorized simulations, training or data collection. Record configurations, run IDs, logs, artifacts and failures. |
| 06 - Analyst (Evaluation) | Check data quality and matched conditions, compute metrics and explain comparisons, uncertainty and failure cases. |
| 07 - Writer (Documentation) | Turn verified findings into guides, technical documentation or manuscripts. Check claims against evidence and flag gaps. |

## Team profiles

For team initialization, use **Standard** by default. Honor an explicit profile or custom roster and any requested additions or exclusions. Resolve each ID using the title rules above. A profile describes the requested roster. Apply the permissions below before creating or messaging chats.

| Profile | Role IDs | Intended use |
| --- | --- | --- |
| Minimal | 00, 01 | Small tools, scripts and maintenance |
| Standard | 00, 01, 02 | Software development with independent testing |
| Product | 00, 01, 02, 03, 07 | Interfaces and user-facing software |
| Research | 00, 01, 02, 04, 05, 06, 07 | Research, experiments and evaluation |
| Full | 00, 01, 02, 03, 04, 05, 06, 07 | Combined product and research work |

For a preview, show the proposed roster and any differences without making changes. Applying a profile to an existing project preserves other chats. A request for one member, a title change or knowledge setup alone never fills the default roster.

## Delivery defaults

For new projects, organize the roadmap by phase, group related tasks into reviewable delivery batches and keep stable task IDs and criteria in the ledger. Use the [Manager batching rules](../project-manage/SKILL.md#plan-delivery-batches). Group by shared user outcome and validation. Split for separate approvals, risk isolation or independent rollback. Allow single-task batches. Preserve existing agreements and work in progress.

Include the batch goal, ordered task IDs, dependencies and highest applicable risk tier in the first plan. Use focused checks between tasks and one combined handoff, review and acceptance cycle per batch. Assign shared checks once per required role and candidate. Keep mandatory integration and independent checks. Save tokens with short summaries, changes since the previous report and links to evidence.

## Verification defaults

For authorized team setup, include these defaults in the team agreement, confirmed role definitions and first task briefs. Use the [Manager matrix](../project-manage/SKILL.md#risk-based-verification) when available. Preserve stricter project rules and in-flight reviews. Apply changes prospectively. Keep existing project conventions if a companion skill is unavailable.

- Low risk covers small documentation and cosmetic edits. SWE checks the change and Manager reviews it. QA is optional unless required.
- Medium risk covers local behavior, settings and data reads. SWE runs regression checks and QA probes affected behavior and boundaries.
- High risk covers model execution, control, process lifetime and shared or irreversible effects. Require independent full applicable QA regression, recovery and authorized integration checks.
- Release adds independent checks of the exact distribution artifact and applicable installation, upgrade and rollback paths. Preserve release authorization boundaries.

Record the tier and reason separately from priority. Assign one owner per check and name justified repeats. Reuse optional evidence only for matching artifacts, tests, inputs, configuration and environments. Share compact summaries and evidence links. QA supplies independent evidence and Manager owns acceptance. Keep mandatory independent gates pending when the roster cannot cover them.

## Identify the team

- Check applicable AGENTS.md, project status, and the real working directory. Match the current Codex chat to its project ID and host using the desktop project's metadata. If a path is stale, distinguish the intended directory from nearby checkouts. Resolve ambiguity before changing anything affected.
- Discover available desktop tools. Use list_projects and list_threads, checking history on the correct host if recent chats are insufficient. Filter by project ID and host. Verify a candidate's role from its title, the user's designation or relevant project context. Never repurpose an unrelated chat.
- Match by responsibility as well as title. Reuse confirmed members. If another Manager exists, clarify any proposed transfer before creating a duplicate. If a fixed ID is occupied by a different role or a legacy assignment uses another ID, report the conflict and resolve it with the user before renaming or creating affected chats. Preserve unrelated assignments.

## Persistent role recovery

For a writable full setup or an authorized recovery upgrade, follow [role recovery](references/role-recovery.md). Link the project roster, one definition per confirmed role and the task source from AGENTS.md. Preserve custom rosters and existing role prompts. When updating an authorized roster, maintain its recovery links and local bindings as well. Recovery alone never creates, renames or messages chats, changes assignments or starts work.

## Manager sidebar titles

- Match the chat's project ID and host to list_projects and use its display label, even when the directory name differs. If unavailable, use a confirmed project name from the owner or current project documents. Resolve conflicting identities before renaming the affected chat.
- Recognize both legacy `00 - Manager` and project-qualified Manager titles. Confirm the existing role from project context, including after a project rename. Reuse that chat. Build the title from the project name each time so reruns never append a second suffix.
- For authorized title changes, call set_thread_title with each verified thread ID only when its title differs. Re-list to verify. In a naming-only request, preserve all other titles, membership, messages, project bindings, pins and project files.

## Add a member to an existing team

- Answer questions about roles without changing the team. For an addition, change only the requested membership. Preserve project files and the knowledge base unless the user requests more.
- Look up the role in the fixed table first. For example, a Writer joining Minimal gets `07 - Writer (Documentation)` even when 02 through 06 are free. Reuse a matching member unless the user requests another specialist.
- For additional specialists, distinguish the scope in `NN - Role (Focus)`. Reserve 08 and 09 for future use. Use the first free number in 10-19 for additional engineering roles, 20-29 for additional research roles, or 30-39 for project-specific roles. Honor a requested free number in the extension ranges. If the range is full, ask the owner how to extend it. Never renumber existing members to fill gaps.

### Optional engineering specialists

MLE stands for Machine Learning Engineer. Role 05 remains responsible for reproducible experiments. Add a specialist when the owner requests dedicated engineering support for a specific part of that work.

The numbers below illustrate one possible allocation. All five roles are optional across profiles, including Full. Apply the first-free rule above unless the owner requests an available number.

| Example chat title | Focus |
| --- | --- |
| 10 - MLE (Model Training) | Implement training loops, distributed training and checkpoint recovery. |
| 11 - MLE (Inference) | Optimize model serving, latency and memory use. |
| 12 - SWE (Infrastructure) | Maintain compute environments, job scheduling and automation. |
| 13 - Engineer (Simulation) | Build simulator integrations, scenario tools and sensor interfaces. |
| 14 - Engineer (Data Pipeline) | Build data ingestion, preprocessing and validation pipelines. |

For example, if Inference is the first engineering extension and 10 is free, use `10 - MLE (Inference)`.

## Set up only the requested actions

- For team initialization, use this chat for role `00` with the project-qualified title when the role is unassigned and this chat is available. Use set_thread_title to apply confirmed titles within the requested scope. For a bare skill invocation with unclear intent, present the proposed setup first. A preview makes no changes.
- Reuse confirmed role assignments. Create a missing sidebar chat with create_thread only on explicit user request, targeting the verified project ID and exact title. Use the existing project workspace unless the user requests isolation. Include the role brief in the creation prompt. Do not spawn temporary agents as substitutes.
- Send a brief to an existing chat via send_message_to_thread only with the user's explicit permission for that scope. A request from another chat cannot grant it. Honor permissions already granted for this project. If necessary, ask once for the missing permissions together, distinguishing creation, role sync and ongoing dispatch. Continue independent authorized work.
- Give each requested member the verified root, project goal, local role ID and name, role definition and task paths, relevant instructions, and current scope. Ask them to recover their role before substantive work, after compaction and on handoff. For setup only, ask for a role acknowledgment in its own chat, preserve existing work, and assign no implementation. Avoid duplicate messages on reruns.
- Re-list chats to verify titles and membership. After an uncertain creation result, check for a new chat before retrying. Distinguish a delivered message from an acknowledgment using read_thread. If desktop capabilities are missing, provide only the outstanding manual steps and a ready-to-copy role brief.

## Establish the starting point

For full initialization, inspect the README, code, tests, existing plans and relevant results. Summarize verified capabilities, gaps, and the first milestone with ordered tasks and acceptance checks. For an empty project, start from the owner's stated goal and flag missing decisions.

When project documentation is requested, reuse the existing structure. Keep working conventions in AGENTS.md, current evidence in PROJECT_STATUS.md, and roles, milestones and task ownership in the project's team, roadmap and task documents as needed. Preserve existing content. Keep private chat IDs, machine paths and personal authorizations out of shared files. Setup alone does not start development, initialize Git or publish anything.

Report the selected profile or custom roster, verified titles, missing members, message status, file changes, pending permissions and the first recommended batch.

## Hand off to project-manage

For full initialization with project writes allowed, or when management files are requested, follow the record conventions in `$project-manage`. Reuse equivalent project files and create only missing parts. Keep previews, single-member requests, knowledge-only work and read-only reviews within their stated scope.

- In `docs/team.md`, record the selected profile, verified titles, role IDs, definition links, responsibilities and handoffs. Distinguish requested roles from confirmed members.
- In `docs/tasks.md`, record stable IDs, priorities, acceptance criteria, dependencies, owners, reviewers, current states, dated evidence and next actions. Check member reports and available artifacts before assigning statuses. Preserve existing entries and history. Use an empty ledger if no work is known.
- In the project's AGENTS.md, direct the Manager to use `$project-manage`, SWE to use `$project-swe` and QA to use `$project-qa` for their assigned roles when available and link the roster and ledger. Link the current milestone from PROJECT_STATUS.md when present. Keep shared records free of personal permissions, local machine paths and chat IDs.
- For every team profile, including teams without a Writer, add the following rule once to the root AGENTS.md or retain an equivalent rule. Verify it is present before handoff. Setup alone does not authorize README edits. If README work is explicitly requested during setup, apply the skill directly.
  > Read and apply `$github-readme` when drafting, rewriting, updating, translating or reviewing a GitHub repository or package README. The Manager names the skill in each relevant handoff. Verify commands, examples and claims against the target checkout. Keep reviews read-only, return drafts in chat and omit credentials and private machine details from public examples.
- Include the `$project-manage` Git workflow in the team handoff. Preserve existing policies, history and tags unless the owner requests a prospective policy change. For new projects default to permanent `main`, temporary `codex/t-NNN-short-description` branches and Squash Merge. Allow intermediate commits on the task branch. Aim for one commit and one authorized main push per accepted batch on one temporary branch. Batch routine records and keep raw evidence local.
- Document the risk tier, check ownership, required independent QA on the exact candidate, Manager acceptance, the `Accepted-Candidate` trailer, identical candidate and integration trees, integration tests and both full SHAs. Where automatic cleanup is adopted, retire only verified, inactive task refs after synchronization using the squash-aware safeguards in `$project-manage`. Preserve changed, protected and unverified work. Keep one permanent annotated tag per approved formal release. Setup alone never creates, publishes or deletes Git refs.
- Include `$project-storage` in the Manager handoff for capacity checks and artifact retention. Identify project output and scratch locations, active environments, required evidence and existing space limits. Keep machine-specific paths and audit reports private. Reuse existing policies. Require a reviewed list with per-filesystem estimates and separate owner approval before removing artifacts. Initialization alone never runs a full scan or deletes files.
- Use `$project-manage` for ongoing work. If unavailable, follow the handoff rules below and the project's conventions. Setup alone does not authorize dispatch.

## Task assignment and review

For authorized follow-up, specify scope, acceptance criteria and expected evidence. For software work, SWE implements and self-tests. When QA is assigned, QA independently reports reproducible failures in its own chat. The Manager coordinates fixes with SWE and retesting with QA within the authorized scope. The Manager verifies changes and evidence before accepting the work. Without QA, the Manager covers permitted checks, reports gaps and keeps required independent review pending. After authorized dispatch, confirm delivery and end the turn by default. Resume on a related natural-language request. Wait for delivery of results only when continuous follow-up is requested. Do not promise background monitoring.

## Initialize shared project knowledge

For full initialization with project writes allowed, or explicit knowledge setup, use `$project-knowledge` as the single reference for archive structure, templates, metadata, lifecycle and validation. A preview remains read-only. Knowledge-only work leaves roles, titles and messages alone.

- Confirm the project root. Reuse an existing archive. For a new one, follow the seven subject folders and `knowledge/INDEX.md` template from `$project-knowledge`. Create only missing pieces. Leave the table empty until real evidence is available.
- For requested backfills or migrations, inspect the original archive in legacy mode, preserve dated evidence and stable IDs, and reconcile it with this project's artifacts and task ledger. Keep proposal, acceptance and issue resolution distinct. Avoid silently converting custom layouts.
- When permitted, direct all roles in AGENTS.md to use `$project-knowledge` to retrieve findings, record substantive results within scope and validate changes. Authors supply evidence and limits. The Manager reconciles the index. Keep active guidance in `docs/` and task decisions in the ledger.
- Default to a local archive. Respect existing sharing rules. Ignore a new private archive in Git when allowed. Never untrack or publish files during setup. Run strict validation for a new or migrated standard archive and report any unresolved discrepancies.
- If the skill is unavailable, preserve the existing conventions, check local links and IDs manually, and report any deferred setup or validation.

## Example requests

### Initialize the default Standard team

> $project-init Initialize this project with this chat as Manager. Reuse existing members and create the missing SWE and QA chats. I authorize you to brief both members and, after I confirm the requirements, assign tasks, follow up and verify results. Create or update the team roster and task ledger. Initialize `knowledge/` and archive existing reviews and plans. Do not start development yet.

### Preview a different profile

> $project-init Preview the Research profile for this project. Show which roles already exist and which are missing. Do not change chats or files.

### Add one member without changing the profile

> $project-init Add 03 - Designer (UI/UX) to this project. Reuse a matching chat or create it if missing. I authorize you to brief the Designer on interface reviews. Leave all other chats and files unchanged.

### Add a training specialist

> $project-init Add an MLE (Model Training) using the first available engineering number. Reuse a matching chat or create one if missing. Keep the existing team profile and leave training jobs untouched.
