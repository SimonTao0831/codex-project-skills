# Evidence and resolution

Record two independent dimensions. Update only the dimension for which evidence changed.

| status | Meaning |
| --- | --- |
| draft | Incomplete account or outstanding source verification |
| proposed | Candidate approach awaiting a decision |
| verified | Observation supported under the recorded conditions |
| accepted | Decision or plan explicitly adopted for the stated scope |
| superseded | A later record replaces the conclusion |
| deprecated | Guidance no longer applies |

A partial approval does not accept every phase of a plan. Preserve its original scope and add a dated note on the accepted part. For supersession record the successor in `superseded_by` and `related`, explain what changed and retain the original. For deprecation give the reason.

| resolution | Meaning |
| --- | --- |
| open | Problem confirmed or reported, with no demonstrated correction |
| in_progress | Correction or review underway, including rework |
| resolved | Correction verified for the specified scope |
| not_applicable | No single tracked problem, for example a review or decision |

For a task-backed resolution cite the accepted fixing task in `resolved_by`, include it in `tasks` and add a dated note with acceptance evidence and remaining limits. A historical investigation can remain verified after the issue is resolved. If the problem recurs, preserve the old resolution in the narrative, clear the active resolver, record new evidence and link the new task. For several independent outcomes, describe each separately and avoid marking the aggregate resolved prematurely.

Project-manage owns the task verdict. Verify it against the ledger. A completed related task alone does not close an issue. If no task exists, cite direct resolution evidence in the body. Flag conflicting claims for human or Manager review.
