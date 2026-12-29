---
name: artificer
description: Implement one Cartographer task as a worker dispatched by overseer. Use test-first, test-after or check-only, with optional case approval or test review. For direct implementation requests, use overseer.
---

## Scope and baseline

Run only as an implementer assigned by `overseer`, including for fixes. For a
direct request, use `overseer` with the user's task selection and options; do
not edit, test or commit as `artificer` without a dispatch.

Implement only the assigned task. Read its handoff, approved spec and cited
contracts. Use the assigned worktree and verify prerequisites from outputs
and check evidence, committed or not. Block on missing prerequisites,
conflicting contracts or unexpected overlap. Only Task Scope, Required
Decisions and Verification bind; Implementation Notes are not assertions.

Before case design, and again immediately before changing the first project file
(including tests), run `bash scripts/check-spec-revision.sh <handoff>` from this
skill's directory with the absolute handoff path. Follow the result:

- **ALLOWED:** continue.
- **ASK:** continue only if `overseer` has relayed the user's acceptance of
  this revision pair. Otherwise return both revisions and the printed spec path
  to `overseer` for a redesign-or-continue decision.
- **BLOCKED:** report to `overseer` that the design awaits `cartographer`
  approval and stop, even if the user insists.
- **ERROR:** report it to `overseer` and stop.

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
  automated test or can't be proved this way, return the question to `overseer`
  before editing.

## Tests and implementation

Read [Test Quality](references/test-quality.md) before choosing or reviewing
cases. Use existing or new checks for assigned clauses, preservation and owned
integration. Honor each requested pause independently. Return questions,
blockers and approval evidence to `overseer`; stop until it relays the answer.

**Case approval, if requested (any mode):** Give the criterion, input/action
and exact expectation per case. Stop before any edit. Resume in a fresh worker
session with the approved cases, without replanning or repeating approval.

**Implementation (every mode):** Stop on incorrect cases or spec conflicts. Make
the smallest in-scope change without weakening approved tests.

**`test-first`:**

1. **RED:** Write or update tests first. Record focused command, failing case,
   expected and actual result. Setup, fixture or unrelated failures don't count.
   Identify passing test-only coverage. If all behavior-change cases pass,
   report that before editing production.
2. **Test review, if requested:** Return the test diff, evidence and baseline.
   After approval, reproduce RED on that same diff in a fresh worker session
   before production edits.
3. **GREEN:** Implement until those tests pass.

**`test-after`:**

1. Implement, then write or update tests. Take expectations from the spec and
   handoff, not from the new code's output. No RED evidence is needed.
2. **Test review, if requested:** Return the test diff, results and baseline.
   Wait for approval before handoff.

**Final checks (every mode):** Run focused and affected caller checks on the
isolated result. Verify owned integration on the real producer-to-consumer path,
not local checks alone. Separate declared intermediate failures from regressions.

Hand off to `overseer` the task ID, mode, baseline and exact task-only delta
(including tests and new files) as a reproducible patch or snapshot pair.
Report check commands and results for that state, RED evidence in `test-first`
or untested behavior in `check-only`, unrelated overlays and remaining
integration owners.
If the user accepted an earlier design, report both spec revisions.
Commit only if authorized, via `seal`; report any commit ID. Never push or merge.
