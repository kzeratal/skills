---
name: artificer
description: |
  Implement one Cartographer task with RED → GREEN. Pause on request for case
  approval before writing tests or test review after RED.
---

## Establish Scope

Read the selected task handoff, approved spec and cited binding sources.
Resolve the target worktree. Verify prerequisite tasks are complete from their
outputs and check evidence, committed or not. Implement only the selected task.
Block on missing prerequisites, conflicting contracts or unexpected overlap.

Before editing, capture a reproducible baseline: starting revision plus any
prerequisite changes. Distinguish unrelated edits, including untracked files.
On resumption use the original baseline and recognize handed-off test changes.

## Design the Tests

Read [Test Quality](references/test-quality.md) before choosing or reviewing
cases. Map the task's assigned clauses, preservation rules and any integration
it owns to existing checks or new cases. Task Scope, Required Decisions and
Verification bind; Implementation Notes are not test assertions.

## Optional Case Approval

On request, show each case's criterion, input/action, and exact expected result.
Wait for approval before editing; ask about cases, not open implementation
choices. For a new session, hand over approved cases, spec and handoff paths,
worktree and baseline. Do not repeat approval or require a new plan.

## RED → GREEN

1. **RED:** Write or update tests before changing production code. Run focused
   checks; record the command, failing case, and expected versus actual outcome.
   Setup, fixture, and unrelated failures do not count. Record passing test-only
   coverage without inventing RED. If all behavior-change cases pass, report it
   before editing production.
2. **Test review, on request:** Stop with test diff, check evidence, and baseline.
   Await approval. In a new session, reproduce any recorded RED with the same
   test diff before editing production.
3. **GREEN:** Make the smallest in-scope production change without weakening
   approved tests. Stop if a case is wrong or conflicts with the spec. Rerun
   focused and affected-caller checks on the isolated task result. For assigned
   integration checks, exercise the real producer-to-consumer path. Distinguish
   declared intermediate failures from regressions; never claim integration
   passed on local results alone.

Hand off the task ID, baseline and exact task-only delta (including tests and
new files) as a reproducible patch or snapshot pair. Report RED/GREEN commands
and results for that state, unrelated overlays and remaining integration owners.
Preserve unrelated changes. Commit via `seal` only if authorized; report its ID
if created. Do not push or merge.
