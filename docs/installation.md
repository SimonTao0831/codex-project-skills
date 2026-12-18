# Installation and recovery

Run commands from the repository root. Keep the checkout outside the destination skills directory. Use the same CODEX_HOME for every step. Choose a stable, trusted path since edits in the checkout immediately affect the linked files.

## Existing installation

Stop editing the six skill folders during migration. Preview differences against the installed files first. With identical contents and permission bits, run the following.

```sh
./scripts/install.sh --adopt
./scripts/install.sh --check
```

The installer checks the entire set before starting. Conflicting links, extra files or changed originals block adoption. Each existing directory is exchanged atomically with its link. Save the printed backup path under CODEX_HOME/project-skill-backups. The six exchanges are separate operations. If interrupted, inspect the backup and links before continuing.

Linux adoption requires libc renameat2 and a filesystem supporting atomic exchange. The macOS renamex_np path is untested. Native Windows installation is untested. The knowledge validator uses PyYAML. Git operations require Git access and appropriate remote permissions.

## Updates and rollback

Run `./scripts/update.sh` on a clean main branch to fast-forward from origin. Review incoming changes first. To use this exact release, run `git switch --detach v0.1.0` in a clean checkout. Return with `git switch main`. Reopen the target conversation if discovery is stale.

To restore original directories, replace the example path with the backup printed by adoption.

```sh
./scripts/install.sh --restore "${CODEX_HOME:-$HOME/.codex}/project-skill-backups/original-EXAMPLE"
```

Restoration moves the saved directories back. It leaves the checkout intact. For a fresh installation, run `./scripts/uninstall.sh` to unlink this checkout's skills before moving it. Restore adopted directories before unlinking any remaining fresh links.
