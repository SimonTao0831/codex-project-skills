---
name: project-knowledge
description: Find, archive, connect, update and validate a project's shared Markdown knowledge base. Use for prior findings, research, experiments, decisions, defect history, knowledge migration, index maintenance and context recovery across project roles. Leave live assignment tracking and acceptance decisions to project-manage.
---

# Project Knowledge

Use this workflow in any project role. Reply in Chinese by default. Respect the project's language conventions and default to English for stored material. Resolve bundled paths relative to this SKILL.md.

## Choose the operation

Verify the actual project root and its AGENTS.md. Respect read-only, preview and scope limits. Keep records local to the intended project. Questions about past findings and requests for validation are read-only. Archive, migrate or repair only within the authorized task.

- **Find or resume.** Follow [retrieval](references/retrieval.md). Search by meaning, task, topic, author or run ID. Distinguish historical observations from current state.
- **Initialize.** Follow [archive structure](references/knowledge-structure.md). Reuse existing conventions. For a new archive use the [index template](assets/knowledge-index.md) and create only missing pieces.
- **Capture or migrate.** Follow [archiving](references/archiving.md) and the [metadata contract](references/metadata.md). Use the [record template](assets/knowledge-record.md) for new records. Keep the original evidence and preserve stable identifiers.
- **Reconcile.** Follow [lifecycle](references/lifecycle.md). Keep the evidence status separate from the issue resolution. Link tasks, experiments and successor findings. A knowledge edit cannot accept a task or authorize a new assignment.
- **Validate.** Run the read-only [validator](scripts/validate_knowledge.py) after writes. Check the meaning of changes separately, including conflicts with newer results. Report failures and remaining uncertainty.

## Run the validator

Use Python 3.10+ with PyYAML in a tooling environment. From the verified project root, for a personal Codex installation run

```bash
python3 -B "${CODEX_HOME:-$HOME/.codex}/skills/project-knowledge/scripts/validate_knowledge.py" . --strict
```

Pass a project or its knowledge directory. Use `--archive` and `--tasks` for alternative paths relative to the project. Omit `--strict` to inspect a legacy archive before migration. The script checks local structure and references without writing files or accessing the network. It cannot prove claims, detect every paraphrase or confirm that a line still has its historical meaning. Report the records inspected, evidence dates, changes, validation result and open issues.

## Example requests

- "Why did we reject the earlier approach? Find the original evidence and check whether the decision still applies."
- "Archive this negative result with the run IDs, settings and limits. Link it to the relevant task."
- "Audit the knowledge base for stale summaries and broken links. Report findings without editing files."
