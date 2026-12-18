# Codex Project Skills

Coordinate a project across Codex conversations with six reusable skills. Start with a team preview, hand a specific revision to QA, and keep decisions in the project where they belong.

## Install and preview a team

Use a trusted checkout on Linux with Git, Python 3.10+ and Codex. Access to this private repository is required. The knowledge validator also needs PyYAML in its tooling environment.

```sh
git clone https://github.com/SimonTao0831/codex-project-skills.git
cd codex-project-skills
./scripts/install.sh
./scripts/install.sh --check
```

Expect six OK lines. The installer links each directory into `$CODEX_HOME/skills` (default `~/.codex/skills`). Existing directories are protected. Keep the checkout in place. See [migration and rollback](docs/installation.md) for existing installations.

Open your target project in a fresh Codex conversation and try this read-only prompt.

```text
$project-init Preview a Standard team for this project. List existing roles,
missing roles and unavailable tools. Do not create chats or change files.
```

The Standard team includes Manager, SWE and QA. Creating persistent conversations requires host support. You can also use [manual handoffs](examples/software-project.md).

## Choose a skill

| Goal | Skill | What to expect |
| --- | --- | --- |
| Set up a project | [project-init](skills/project-init/SKILL.md) | Team profile, role identities and project layout |
| Coordinate delivery | [project-manage](skills/project-manage/SKILL.md) | Batches, acceptance decisions and authorized Git operations |
| Implement a change | [project-swe](skills/project-swe/SKILL.md) | Focused tests and a reproducible candidate |
| Verify a candidate | [project-qa](skills/project-qa/SKILL.md) | Independent evidence, defects and a verdict |
| Recover prior work | [project-knowledge](skills/project-knowledge/SKILL.md) | Indexed findings, decisions and provenance |
| Review disk usage | [project-storage](skills/project-storage/SKILL.md) | Reclaim estimates and retention risks before deletion |

## How the team works

```mermaid
flowchart TD
    Owner[Project owner] <-->|Scope and decisions| Manager[00 Manager]
    Init[project-init] -->|Team setup| Manager
    Manager -->|Batch| SWE[01 SWE]
    SWE -->|Frozen candidate| QA[02 QA]
    QA -->|Independent findings| Manager
    SWE -->|Implementation evidence| Manager
    Manager <-->|Optional review| Experts[Design, research and other specialists]
    Manager <-->|Decisions and evidence| KB[Project knowledge base]
    Manager -->|Storage review| Audit[project-storage]
```

These are working agreements. Installation starts no background jobs. Each project keeps its own tasks, evidence and private chat bindings. See [architecture and team profiles](docs/architecture.md), the [research example](examples/research-project.md) and [release history](CHANGELOG.md).
