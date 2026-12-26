---
name: artificer
description: Implement one selected Cartographer task in a selectable development mode (test-first, test-after or check-only), with optional case approval or test review. Not design or changeset review.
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

Before designing cases or changing production, require **Required Decisions** to
state or directly link the **Method**. Never infer the method from existing
code or expected outcomes. If it is missing or leaves a design choice open
(including operation order), stop and return the gap to `cartographer`. Private
helpers and equivalent local flow are yours.

Before edits capture a reproducible revision plus prerequisite changes. Identify
unrelated edits including untracked files; preserve them. On resumption retain
that baseline and account for handed-off tests.

## Development mode

Use the mode the user names, else the one project instructions require, else
`test-first`. State the mode and its source before editing; don't switch without
the user's agreement.

- **`test-first`:** RED, then GREEN.
- **`test-after`:** implement, then write or update tests.
- **`check-only`:** implement, then prove Verification with existing checks or
  reproducible manual steps; add no tests. If Verification requires a new
  automated test or can't be proved this way, say so and ask before editing.

## Tests and implementation

Read [Test Quality](references/test-quality.md) before choosing or reviewing
cases. Use existing or new checks for assigned clauses, preservation and owned
integration. Honor each requested pause independently.

**Case approval, if requested (any mode):** Show criterion, input/action and
exact expectation per case. Ask only about cases; wait before any edit. Pass
approved cases, mode, spec and handoff paths, worktree, baseline and any accepted
spec revision to a new session without replanning or repeating approval.

**Implementation (every mode):** Stop on incorrect cases or spec conflicts. Make
the smallest in-scope change without weakening approved tests.

**`test-first`:**

1. **RED:** Write or update tests first. Record focused command, failing case,
   expected and actual result. Setup, fixture or unrelated failures don't count.
   Identify passing test-only coverage. If all behavior-change cases pass,
   report that before editing production.
2. **Test review, if requested:** Show test diff, evidence and baseline. Wait
   for approval. In a new session reproduce RED on that same diff before
   production edits.
3. **GREEN:** Implement until those tests pass.

**`test-after`:**

1. Implement, then write or update tests. Take expectations from the spec and
   handoff, not from the new code's output. No RED evidence is needed.
2. **Test review, if requested:** Show test diff, results and baseline. Wait for
   approval before handoff.

**Final checks (every mode):** Run focused and affected caller checks on the
isolated result. Verify owned integration on the real producer-to-consumer path,
not local checks alone. Separate declared intermediate failures from regressions.

Hand off the task ID, mode, baseline and exact task-only delta (including tests
and new files) as a reproducible patch or snapshot pair. Report check commands
and results for that state (plus RED evidence in `test-first`, or behavior left
without test coverage in `check-only`), unrelated overlays and remaining
integration owners.
If the user accepted an earlier design, report both spec revisions.
Commit only if authorized, via `seal`; report any commit ID. Never push or merge.
