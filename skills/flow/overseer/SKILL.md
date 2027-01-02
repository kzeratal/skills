---
name: overseer
description: Run implementation for any Cartographer task selection, from one Tn.md to the entire design. Dispatch implementers and independent reviewers, then integrate on a local branch. Not design or standalone review.
---

This is the only implementation entry point for Cartographer tasks, even a
single task. Dispatch `artificer` on the default agent (omit `agent`) and
`inquisitor` on an independent `agent: reviewer`. Leave model and effort to
the profile. If either worker type is unavailable, report the blocker. Never
implement or resolve conflicts yourself.

Running this skill authorizes local worktrees, branches and one commit per task
in the target repo. Never push, touch the user's checkout or merge into their
branch.

## Plan

1. Accept one or more `Tn.md` paths, or a design index with optional task IDs.
   Follow each handoff's **Design** link to a single shared index. Read the
   index and every selected handoff; default to all tasks only when none are
   named.
   Run `bash ../artificer/scripts/check-spec-revision.sh <handoff>` from this
   skill's directory on one handoff. Continue on `ALLOWED`; report and stop
   on `BLOCKED` or `ERROR`. On `ASK`, state both revisions and ask whether to
   continue with the earlier design or redesign with `cartographer` using
   the printed spec path. Stop for redesign; pass any accepted revision pair
   to every worker.
2. Build the graph from each **Depends on**. Never drop a dependency, even one
   that looks unnecessary. For a cycle, unknown ID or index that disagrees with
   a handoff, stop and name `cartographer`.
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
   path, resume after checking it against Git and live agents. Keep landed
   tasks and dispatch only unfinished tasks in the current selection.
   Otherwise start a new run and create `overseer/<run>/integration` in its
   own worktree outside the target repo's checkout. Leave other runs' files
   and branches alone, including unversioned ones; if a required name is
   already taken by another run, stop and report the collision.
7. Check unselected prerequisites against the integration tip. If one is
   missing, ask whether to add it; if added, read its handoff and repeat the
   dependency and overlap checks. Show the graph, any pairs put in sequence
   and why, and the development mode (use `artificer`'s precedence). Start
   without a separate run approval; honor requested case approval and test review.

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

- its assignment from `overseer` to use `artificer`, the absolute handoff and
  spec paths, worktree, baseline, mode, any accepted spec revision, and any
  requested case approval or test review;
- permission to make exactly one commit with `seal` on that branch, and to edit
  only that worktree;
- instructions to stop and return any question, blocker or error as its result
  at once, with the command, actual output and what it tried, instead of
  guessing or working around it; otherwise `artificer`'s handoff report. An
  expected RED failure is not an error.

Tasks whose checks share a port, database or other outside state may run
together, but must not run those checks at the same time unless each can use its
own.

**Worker questions and pauses:** Bring the worker's question or approval
evidence to the user. Keep dispatching unaffected tasks. Pass the user's
response back before resuming the task in the same worktree and baseline.
After case approval or `test-first` test approval, use a fresh implementer
session with the approved evidence and prior decisions; do not repeat approval
or start a second implementer while one is active there.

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

Do not finish while a task is awaiting the user's answer. When nothing is
running or ready, run each distinct Verification command once on the
integration tip. Send a failure to the implementer of the task that caused
it, in a new worktree, as a new commit that is reviewed and landed the same way.

## Whole-design audit

Only when **every task in the index** has landed, including earlier selections,
verify all indexed handoffs together in Finish. After all checks pass, dispatch
one fresh `agent: auditor` for the whole design, never per task. Leave model
and effort to the profile. On resume, reuse an existing PASS only for the same
base, tip, spec revision, design and handoffs. Never duplicate a live audit.

Supply absolute repo, integration worktree, spec and index paths, all handoffs,
any accepted revision pair, base and tip SHAs, the complete base-to-tip diff
(as a readable artifact), and final check evidence. Record the auditor, tip,
verdict and findings in the run record.

- `CHANGES REQUIRED`: route each defect through the Finish failure path as a
  reviewed fix commit. Recheck the integration and audit the new tip. Hold
  after three consecutive change requests or if ownership is unclear.
- `BLOCKED` or unavailable auditor: supply missing evidence if possible;
  otherwise hold integration. Never substitute a task review for the audit.

Report the integration branch and tip, each task's commit and verdict, final
checks, audit status (pending for partial runs), errors and resolutions, held
questions and any **not releasable** state. Give the merge command only for
a verified, releasable tip with audit PASS. Never run it.
