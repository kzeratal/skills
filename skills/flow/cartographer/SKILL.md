---
name: cartographer
description: Design selectable implementation tasks from an approved spec and target repo, one review question each. Not requirements gathering, coding or changeset review.
---

## Terms

- **Review question:** the one claim a reviewer of a task's diff must confirm.
- **Binding sections:** a handoff's **Task Scope**, **Required Decisions** and
  **Verification**. Only these bind; notes and chat do not.
- **Contract owner:** the task that checks the real producer-to-consumer path
  of a cross-task contract.
- **Not releasable:** a state that is unsafe to ship until a named later task
  lands.

## Confirm and trace

Do not change code or the spec. Record the invoking directory as an absolute
output path now; write all outputs there even after changing directories.
Locate the approved spec by user path, then unique workspace match. The user is
responsible for its readiness. Resolve `Target repo:` from the spec, then
conversation. Ask if unclear; never assume the current repo. Stop and return
unapproved requirements, gaps or scope/acceptance changes to the user;
splitting alone needs no revision.

Delegate repo exploration to a read-only subagent using the `pathfinder`
skill. Give it the target repo, approved spec path and relevant Rn IDs.
Request a concise Cartographer handoff tracing each Rn's triggers, callers,
decisions, failure policies and observable results. Include affected callers,
stored data, public interfaces and existing issues the design may rely on or
worsen. If delegation is unavailable, use `pathfinder` inline.

Save verified findings by Rn in `design/review-map.md` with repo revision if
known, `path:line` citations, symbols and open questions. Design from the map;
reopen source only for gaps, conflicts or decisions needing more evidence.
Present findings together. Document nonblockers; resolve blockers before
design. Ask only for user decisions, one at a time with concrete options.
Record choices and consequences.

## Design for focused review

- One task per independently checkable question, even within a call chain.
  Don't split by requirement, file or commit plan. Keep inseparable effects in
  one task and name the invariant. Check each preservation rule in the same
  task as the change that risks it.
- Add a dependency only when a task cannot be implemented or verified without
  it. Maintain mandatory compatibility. Mark unsafe states **not releasable**
  with a resolving task. Give each cross-task contract one owner (prefer an
  existing task) to check the real producer-to-consumer path once both sides
  exist.
- From each prerequisite state, specify **one method**: responsibilities,
  edit points, interfaces, algorithm, data flow and operation order. Cite spec
  and repo. Leave test construction, private helpers and equivalent local flow
  to `artificer`. Name unresolved choices and block handoff.
- Choose inputs exposing dropped conditions, misleading proxies and adjacent
  regressions. Check forbidden effects directly, not just final state.

## Write and verify

In the output path, use the [index](references/design-doc-template.md) for
`design.md` and [handoff](references/task-handoff-template.md) for each
`design/Tn.md`. If `design.md` or `design/` belongs to another feature, use an
unused `<stem>.md` and `<stem>/` instead, including the review map. Link index and handoffs both ways
with relative paths. Define shared contracts once in the index. State each rule
in a binding section or link directly to its definition.

Run [independent review](references/review.md) with a fresh reviewer, not the
Pathfinder subagent. Only after it passes, report the absolute index path and
handoff links. Stop without implementing.
