---
name: artificer
description: Implement one selected Cartographer task with RED → GREEN, including optional case approval or test review. Not design or changeset review.
---

## Scope and baseline

Implement only the selected task. Read its handoff, approved spec and cited
contracts. Resolve the worktree and verify prerequisites from outputs and check
evidence, committed or not. Block on missing prerequisites, conflicting
contracts or unexpected overlap. Only Task Scope, Required Decisions and
Verification bind; Implementation Notes are not assertions.

Before case design, and again immediately before changing the first project file
(including tests), run `bash scripts/check-spec-revision.sh <handoff>` from this
skill's directory with the absolute handoff path. Change no files until it
allows the task or the user accepts the difference:

- **ALLOWED:** continue.
- **ASK:** state both revisions and ask whether to redesign or to continue this
  task with its earlier design. Redesign: name `cartographer` with the printed
  spec path and stop. Continue: don't ask again for this task unless the spec's
  revision changes.
- **BLOCKED:** say the design awaits approval in `cartographer` and stop, even
  if the user insists.
- **ERROR:** report it and stop.

Before designing production-change tests, require **Required Decisions** to
state or directly link the **Method**. Never infer the method from existing
code or expected outcomes. If it is missing or leaves a design choice open
(including operation order), stop and return the gap to `cartographer`. Private
helpers and equivalent local flow are yours.

Before edits capture a reproducible revision plus prerequisite changes. Identify
unrelated edits including untracked files; preserve them. On resumption retain
that baseline and account for handed-off tests.

## Tests and implementation

Read [Test Quality](references/test-quality.md) before choosing or reviewing
cases. Use existing or new checks for assigned clauses, preservation and owned
integration. Honor each requested pause independently:

1. **Case approval, if requested:** Show criterion, input/action and exact
   expectation per case. Ask only about cases; wait before any edit. Pass
   approved cases, spec and handoff paths, worktree, baseline and any accepted
   spec revision to a new session without replanning or repeating approval.
2. **RED:** Write or update tests first. Record focused command, failing case,
   expected and actual result. Setup, fixture or unrelated failures don't count.
   Identify passing test-only coverage. If all behavior-change cases pass,
   report that before editing production.
3. **Test review, if requested:** Show test diff, evidence and baseline. Wait
   for approval. In a new session reproduce RED on that same diff before
   production edits.
4. **GREEN:** Stop on incorrect cases or spec conflicts. Make the smallest
   in-scope change without weakening approved tests. Rerun focused and affected
   caller checks on the isolated result. Verify owned integration on the real
   producer-to-consumer path, not local checks alone. Separate declared
   intermediate failures from regressions.

Hand off the task ID, baseline and exact task-only delta (including tests and
new files) as a reproducible patch or snapshot pair. Report RED/GREEN commands
and results for that state, unrelated overlays and remaining integration owners.
If the user accepted an earlier design, report both spec revisions.
Commit only if authorized, via `seal`; report any commit ID. Never push or merge.
