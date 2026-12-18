# Recover a persistent project role

## Install or upgrade

1. Verify each existing chat against the host, project, actual root, roster and role assignment. Keep confirmed custom IDs even when they differ from the standard profile. Treat titles as clues. Reuse existing prompts or create `docs/roles/NN-role.md` only for confirmed roles. Record the role ID and name, duties, boundaries, relevant skills, collaborators, reporting, and how to resume. Keep task progress in the ledger or its existing equivalent.
2. Link definitions from the roster. Put the recovery sequence below in the project AGENTS.md with real relative paths. Use the same sequence in onboarding and refer back to it from each role. Do not duplicate live assignments. If a candidate is frozen, use the project's ignored local management directory for a temporary roster and definitions, link it from a local startup reference and note what to reconcile after the freeze.
3. When the project has private ignored storage, bind confirmed chats in `.local/management/role-bindings.json`. Keep raw chat IDs, host details and absolute paths out of shared files. Key each entry by the SHA-256 of the canonical project root, a NUL byte and the verified thread ID (UTF-8). From the project root, pass one verified ID on stdin to the [lookup helper](../scripts/resolve_role.py) with `--fingerprint` to compute its key. The value is an object such as `{"role":"02 - QA (Testing)","definition":"docs/roles/02-qa.md"}`. Preserve unrelated bindings. Resolve identity conflicts before replacing entries. A move or replacement chat requires fresh verification. A sidebar rename alone does not.
4. Check each definition and recovery path against the actual roster. Test matching, unknown IDs and wrong roots. Report any unavailable or unconfirmed mapping. No private storage or helper available? Use the verified roster and handoff fallback below.

## Recovery sequence for every role

Before substantive work, on handoff and after context recovery, compaction or restart:

1. Reread AGENTS.md. Verify the root and host. From the project root run `python3 -B "${CODEX_HOME:-$HOME/.codex}/skills/project-init/scripts/resolve_role.py"` when available. It reads the current CODEX_THREAD_ID and returns a local role and definition without changing anything. Never set an assumed ID to recover a live role.
2. Cross-check the result with the project's roster and latest explicit assignment. If lookup fails, use verified current chat metadata, the roster and the latest role handoff. A title, task topic or active window alone cannot identify a role. If identity or scope conflicts remain, pause only affected actions and request clarification. Do not assume Manager.
3. Reread the matched definition, project status, assigned task and relevant knowledge. Reconcile task ID, owner, allowed actions, evidence, candidate and next step. Respect the latest user scope. A role binding grants no authority. Never replay a completed action, dispatch, training job or release just because a task appears in history. Resume only authorized work.
