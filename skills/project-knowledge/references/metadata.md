# Record and index contract

Use UTF-8 Markdown under a category directory. Use `YYYY-MM-DD-topic.md` for new files. Keep one top-level YAML mapping between lines containing `---`. Use a single-line title without a pipe. Quote date strings and values that YAML might coerce.

| Key | Convention |
| --- | --- |
| id | Stable KB-001 style ID, at least three digits, never reused |
| title, author | Nonempty title and source role or contributor |
| date, updated | Original and last substantive revision dates in YYYY-MM-DD form, updated no earlier than date |
| category | Directory name without the numeric prefix, for example development |
| type | Short lowercase kind such as review, plan, investigation, experiment, analysis, decision or reference |
| status | Evidence state from [lifecycle](lifecycle.md) |
| resolution | Issue state from [lifecycle](lifecycle.md). Omit for non-issues or use not_applicable |
| tags | List of meaningful keyword strings, without commas or pipes |
| related | List of other KB IDs, empty when none |
| tasks | Optional list of task IDs such as T-001, matching the project ledger |
| resolved_by | Optional single fixing task ID. Required for a task-backed resolved issue. Must refer to a linked Done task |
| superseded_by | Single successor KB ID required for superseded records. Include it in related |
| runs | Optional list of source run IDs. Keep configuration and context in the body |

The index uses the columns in the index template. Date means original date. Use comma-separated keywords and task IDs in metadata order. Use a dash for an empty task list. Title links point to records relative to the index. Summaries may highlight current outcomes.

Legacy mode accepts original seven-column indexes and records without updated, type, tasks or resolution. Strict mode checks the seven standard directories and the new index, and requires updated and type. The task ledger uses a Markdown table with ID and Status columns. Task IDs can be plain text or links. Only referenced tasks require a ledger. The script checks simple inline relative Markdown links, heading anchors and source line fragments. Avoid nested link syntax, reference-style links and literal pipes in table cells. External URLs and run storage require separate evidence review.
