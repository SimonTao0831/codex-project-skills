# Team profiles and project boundaries

Choose the smallest group that covers the work. IDs remain stable when a role is omitted.

| Profile | Members |
| --- | --- |
| Minimal | 00 Manager, 01 SWE |
| Standard (default) | Minimal plus 02 QA |
| Product | Standard plus 03 Designer and 07 Writer |
| Research | Standard plus 04 Researcher, 05 Research Engineer, 06 Analyst and 07 Writer |
| Full | All eight roles |

The Manager chat uses `Project Name | Manager`. Other titles use the numbered names in [project-init](../skills/project-init/SKILL.md). Roles describe people or conversations. A skill can serve several roles.

## One batch from request to decision

1. The owner defines the outcome. The Manager groups related work and specifies the risk, acceptance checks and exclusions.
2. SWE implements and tests the change. A handoff includes a revision, reproduction steps, results and remaining uncertainty.
3. QA tests the same revision independently. The Designer reviews the same build for interface changes. A correction creates a new review target.
4. The Manager reconciles evidence and records acceptance or requests rework. Publication, cleanup and external messages depend on actual authorization.

## Where state lives

The shared checkout holds instructions, templates and tools. Each target project owns its task ledger, status and knowledge archive. Keep real chat IDs, credentials, local host bindings and raw experiment data out of this repository. The storage audit is optional. Deletion requires a separate decision on exact candidates.

Desktop tools vary by host. If chat dispatch is unavailable, provide a role brief and hand it to the intended conversation manually. Record a handoff as delivered only after confirmation.
