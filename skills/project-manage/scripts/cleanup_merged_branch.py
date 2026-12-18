"""Retire one accepted Git task branch. Preview unless --apply is supplied."""

import argparse
import os
import re
import subprocess
import sys


def git(*args, allowed=(0,), input_text=None):
    result = subprocess.run(
        ["git", *args], text=True, input=input_text, stdout=subprocess.PIPE,
        env=dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1"),
    )
    if result.returncode not in allowed:
        sys.exit(f"Stopped: git {args[0]} failed ({result.returncode}). Recheck both refs.")
    return result.stdout.strip()


def require(ok, message):
    if not ok:
        sys.exit("Stopped: " + message)


def check_squash(accepted, integration, main_tip):
    require(git("rev-parse", "--verify", integration + "^{commit}") == integration,
            "expected a squash commit")
    parents = git("show", "-s", "--format=%P", integration).split()
    require(len(parents) == 1, "expected a single-parent squash")
    parent = parents[0]
    require(integration in git("rev-list", "--first-parent", f"{parent}..{main_tip}").splitlines(),
            "squash is absent from the first-parent history of main")
    git("merge-base", "--is-ancestor", parent, accepted)
    trailer = git("show", "-s", "--format=%(trailers:key=Accepted-Candidate,valueonly)", integration)
    require(trailer == accepted, "squash trailer differs from the accepted SHA")
    tree = git("rev-parse", integration + "^{tree}")
    require(tree == git("rev-parse", accepted + "^{tree}"), "squash tree differs from QA candidate")
    require(tree != git("rev-parse", parent + "^{tree}"), "empty squash")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("branch", help="one short task branch name")
    parser.add_argument("accepted", help="full SHA of the candidate accepted by the Manager")
    parser.add_argument("--squash", metavar="SHA", help="full integration SHA for a squash merge")
    parser.add_argument("--apply", action="store_true", help="remove only the verified task refs")
    args = parser.parse_args()
    branch, accepted = args.branch, args.accepted
    require(re.fullmatch(r"codex/(?:t-[0-9]{3,}|hotfix)-[a-z0-9][a-z0-9-]*", branch),
            "expected codex/t-NNN-description or codex/hotfix-description")
    for sha in (accepted, args.squash):
        if sha is not None:
            require(re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", sha), "use a full commit SHA")
    task = f"refs/heads/{branch}"
    base = "refs/heads/main"
    require(git("rev-parse", "--is-inside-work-tree") == "true", "run inside the project")
    fetch_url = git("remote", "get-url", "origin")
    require(git("remote", "get-url", "--push", "--all", "origin") == fetch_url,
            "origin must have one matching push URL")
    require(git("config", "--bool", "--get", "remote.origin.mirror", allowed=(0, 1)) != "true",
            "mirror remotes are out of scope")

    main_tip = git("rev-parse", "--verify", base)

    def local_check():
        require(git("rev-parse", "--verify", base) == main_tip, "main changed during cleanup")
        require(git("symbolic-ref", "-q", "HEAD") == base, "finish integration on main first")
        worktrees = git("worktree", "list", "--porcelain").splitlines()
        require(f"branch {task}" not in worktrees, "task branch is checked out in another worktree")
        # A rebase can temporarily detach HEAD from the branch being rewritten.
        for line in worktrees:
            if not line.startswith("worktree "):
                continue
            directory = git("-C", line[len("worktree "):], "rev-parse", "--absolute-git-dir")
            for state in ("rebase-merge/head-name", "rebase-apply/head-name", "BISECT_START"):
                path = os.path.join(directory, state)
                if os.path.exists(path):
                    with open(path, encoding="utf-8") as stream:
                        require(stream.read().strip() not in (task, branch), "task branch is in use")
        require(not git("symbolic-ref", "-q", task, allowed=(0, 1)), "unexpected symbolic task ref")
        tip = git("rev-parse", "--verify", "--quiet", task, allowed=(0, 1))
        require(not tip or tip == accepted, "local branch differs from the accepted SHA")
        return tip

    def remote_check():
        lines = git("ls-remote", "--symref", "origin", "HEAD", base, task).splitlines()
        refs = dict(line.split("\t", 1)[::-1] for line in lines)
        require(refs.get(base) == main_tip, "main differs from origin/main")
        require(f"ref: {base}\tHEAD" in lines, "expected main as remote default branch")
        tip = refs.get(task)
        require(not tip or tip == accepted, "remote branch differs from the accepted SHA")
        return tip

    local = local_check()
    remote = remote_check()
    require(git("rev-parse", "--verify", accepted + "^{commit}") == accepted, "expected a commit")
    if args.squash:
        check_squash(accepted, args.squash, main_tip)
    else:
        git("merge-base", "--is-ancestor", accepted, main_tip)
    print(f"Verified {branch} at {accepted} against {main_tip}. Local={bool(local)} remote={bool(remote)}.")
    if not args.apply:
        print("Preview only. No branches changed.")
        return
    local_check()
    if remote:
        git("push", "--no-follow-tags", f"--force-with-lease={task}:{accepted}", "origin", f":{task}")
    require(not remote_check(), "remote branch is still present")
    if local and local_check():
        # Squash commits lack candidate ancestry. Guard both refs in one transaction.
        git("update-ref", "--no-deref", "--stdin",
            input_text=f"verify {base} {main_tip}\ndelete {task} {accepted}\n")
    require(not local_check() and not remote_check(), "verify remaining refs before continuing")
    print("Local and remote task branches are absent. No tags targeted.")


if __name__ == "__main__":
    main()
