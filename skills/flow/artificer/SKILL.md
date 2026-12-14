---
name: artificer
description: |
  Implement one Cartographer Rn.md with RED → GREEN. Pause on request for case
  approval before writing tests or test review after RED.
---

## Establish Scope

Read the selected `Rn.md`, approved spec, and cited binding sources. Use the
handoff and user selection to resolve the target worktree. Record its starting
revision and existing changes; recognize handed-off test diffs on resumption.
Block before editing on missing prerequisite commits, conflicting contracts,
or unexpected overlap. Implement only the selected Rn.

## Design the Tests

Read [Test Quality](references/test-quality.md) before choosing or reviewing
cases. Map each `Success:` criterion and at-risk preservation rule to an
existing check or new case. Use Commit Scope, Required Decisions, and
Verification as constraints; Implementation Notes are not test assertions.

## Optional Case Approval

On request, show each case's criterion, input/action, and exact expected result.
Wait for approval before editing; ask about cases, not open implementation
choices. For a new session, hand over approved cases, spec and handoff paths,
worktree, and starting revision. Do not repeat approval or require a new plan.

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
   handoff and affected-caller checks with prerequisites present, not later work.

Keep tests and implementation in one Rn changeset. Commit via `seal` only if
authorized; otherwise leave it commit-ready. Report scope, RED/GREEN results,
tested revision or changeset, unrelated overlays, and commit ID if created.
Preserve unrelated changes; do not push or merge.
