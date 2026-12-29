# Write the design

Design from the review map; reopen source only for gaps, conflicts or decisions
needing more evidence.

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
  and repo. Leave test construction, development mode, private helpers and
  equivalent local flow to `artificer`. Block handoff until the user has agreed
  to every decision in it.
- Choose inputs exposing dropped conditions, misleading proxies and adjacent
  regressions. Check forbidden effects directly, not just final state.

## Write and verify

In the output path, use the [index](design-doc-template.md) for `design.md` and
[handoff](task-handoff-template.md) for each `design/Tn.md`, or the stem chosen
for the review map. Fill them in the user's language, keeping their headings and
field labels in English. Carry the map's shared decisions into the index's **Resolved
Decisions** and single-task ones into that handoff. Link index and handoffs both
ways with relative paths. In the index's `Spec`, link the revision the design was
made from, even if a newer one has appeared.
Define shared contracts once in the index. State each rule in a binding section
or link directly to its definition.

Run [independent review](review.md) with a fresh reviewer, not the
Pathfinder subagent. Only after it passes, report the absolute index path and
handoff links. Direct implementation requests to `overseer` with the index or
selected handoffs, even for one task. Stop without implementing.
