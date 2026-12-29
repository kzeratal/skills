---
name: overseer
description: Run all or several of a Cartographer design's tasks (Tn.md) to completion with as many parallel workers as dependencies allow, reviewing and integrating each on a local branch. Not design, implementing a single task or reviewing one changeset.
---

Coordinate only: workers implement with `artificer` and review with
`inquisitor`. Don't edit project files or resolve conflicts yourself.

Running this skill authorizes local worktrees, branches and one commit per task
in the target repo. Never push, touch the user's checkout or merge into their
branch.

## Plan

1. Read the design index and every selected `Tn.md`; default to all of them. Run
   `bash ../artificer/scripts/check-spec-revision.sh <handoff>` from this
   skill's directory on one handoff and follow `artificer`'s rules for the
   result. Settle an `ASK` with the user now and pass the answer to every worker.
2. Build the graph from each **Depends on**. Never drop a dependency, even one
   that looks unnecessary. For a cycle, unknown ID or index that disagrees with
   a handoff, stop and name `cartographer`. An unselected prerequisite must
   already be in the base; otherwise ask whether to add it.
3. Compare **Path and changes** between tasks that could run together. Run two
   in sequence only if they edit the same symbol or one changes what the other
   relies on. Sharing a file is not a reason.
4. Base the run on the revision the user names, else the target repo's `HEAD`.
   Uncommitted changes are not included; ask first if a task needs them.
5. Set `<run>` to `<requirements>-<revision>` from the spec linked in the design
   index, even if the user accepted continuing with an earlier design. For
   `spec-<requirements>-<revision>.md`, drop `spec-` and `.md`. For an unversioned
   name, strip the extension and any leading `spec-`, then append `-1`.
6. Keep `overseer-<run>.md` beside the handoffs. If it records the same spec
   path, resume after checking it against Git and live agents. Otherwise start
   a new run and create `overseer/<run>/integration` in its own worktree
   outside the target repo's checkout. Leave other runs' files and branches
   alone, including unversioned ones; if a required name is already taken by
   another run, stop and report the collision.
7. Show the graph, the pairs you put in sequence and why, and the development
   mode (the user's choice, else `artificer`'s default). Start without waiting
   for approval.

Record the spec path, base, integration branch, and each task's state, agent,
worktree, baseline, commit and verdict. Update the record at every change.

## Dispatch loop

A task is **ready** when every prerequisite has landed and no unfinished task it
must follow remains. Whenever anything finishes, do all the work it allows, then
dispatch **every** ready task in one batch. Never wait for a batch to finish:
request a wake-up per result (`wake: each`). If worker slots run short, start the
task with the longest chain of dependents first.

**Implement:** Create branch `overseer/<run>/Tn` in a new worktree from the
integration tip; that tip is its baseline. Give a background subagent:

- the `artificer` skill, absolute handoff and spec paths, worktree, baseline,
  mode and any accepted spec revision;
- permission to make exactly one commit with `seal` on that branch, and to edit
  only that worktree;
- instructions to stop and return any question, blocker or error as its result
  at once, with the command, actual output and what it tried, instead of
  guessing or working around it; otherwise `artificer`'s handoff report. An
  expected RED failure is not an error.

Tasks whose checks share a port, database or other outside state may run
together, but must not run those checks at the same time unless each can use its
own.

**Review:** As soon as a task's commit exists, give a fresh subagent the
`inquisitor` skill, that commit, the handoff and spec paths, and the
implementer's report. Don't add your own opinion of the change. It returns
errors the same way.

- `PASS`: land it.
- `CHANGES REQUIRED`: send the findings to the same implementer, have it amend
  the commit, then return it to the same reviewer. After a third such verdict,
  hold the task.
- `BLOCKED`: supply the missing input if you have it; otherwise hold the task.

**Land:** One task at a time. If the integration tip has moved past the baseline,
rebase the task's commit onto it and rerun the handoff's Verification there. A
clean rebase that passes keeps its `PASS`. Send a conflict or failure to the
implementer, then review the new commit. Fast-forward the integration branch,
then remove the task's worktree and, from the integration worktree, its branch
with `git branch -d` (never `-D`).

**Report errors:** Tell the user about every error as soon as you learn of it:
worker errors, `CHANGES REQUIRED`, `BLOCKED`, rebase conflicts, failed checks,
dead workers and your own failed commands. Give the task, what failed with the
key output, which tasks it delays, and what happens next or the one question you
need answered. Never hide an error because a retry fixed it. Reporting doesn't
pause the run: continue the fixes this skill defines and every unaffected task.
Hold a task whose error has no defined fix.

**Hold:** Record the reason, keep the worktree, and hold only the tasks that
depend on it; everything else continues. A missing or conflicting design decision goes to
`cartographer`; don't decide it yourself. If the spec gets a new revision, stop
dispatching and ask.

If a worker dies or goes silent, inspect its worktree before replacing it. Never
have two implementers in one worktree.

## Finish

When nothing is running or ready, run each distinct Verification command once on
the integration tip. Send a failure to the implementer of the task that caused
it, in a new worktree, as a new commit that is reviewed and landed the same way.

Report the integration branch and tip, each task's commit and verdict, final
check results, every error and how it ended, held tasks with their questions,
and any **not releasable** state that remains. Give the command to merge the branch, but don't run it.
