# Archive structure

First locate the existing archive, ledger and project conventions. The defaults below apply to a new archive. Organize by subject across roles. The directory numbers have no relation to team IDs.

| Directory under knowledge/ | Keep here |
| --- | --- |
| 00-management | Milestone plans, reviews of progress and handoffs |
| 01-research | Literature synthesis, methods and hypotheses |
| 02-development | Engineering reviews, technical investigations and defect reproductions |
| 03-experiments | Protocols, configurations, run IDs and observed results |
| 04-analysis | Comparisons, interpretation, uncertainty and negative findings |
| 05-decisions | Alternatives, rationale, approval evidence and conditions to revisit |
| 06-references | Annotated sources, provenance and external documentation links |

Create the seven directories and `knowledge/INDEX.md` for a new standard archive. Fill the project title, leave the table empty until there is real material and preserve existing prose. Keep one row per record sorted by stable ID. Use relative title links. Include source date, author, status, resolution, tasks, keywords and a one-sentence summary. For mixed or legacy layouts, retain user files and report differences before any destructive conversion.

Current guidance lives in `docs/`. Task state and acceptance live in the task ledger. Keep large artifacts in their storage location and cite run IDs, configuration and relative paths. Put only reusable knowledge in the archive.

Respect existing sharing rules. For a new private archive, add the appropriate root ignore rule when allowed. Check whether files are already tracked. An ignore rule does not make tracked files private. Never untrack or publish as part of setup. Avoid hard links from public docs to ignored files. Refer to local KB IDs there.
