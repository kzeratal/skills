# Write the design

Design from the review map; reopen source only for gaps, conflicts or decisions
needing more evidence.

## Design for focused review

- Cover the whole spec. Within dependencies and safety constraints, order
  tasks for the earliest useful end-to-end check or user trial. Don't require
  each task to ship or dismantle working behavior early without need.
- One task per independently checkable question, even within a call chain.
  Don't split by requirement, file or commit plan. Keep inseparable effects in
  one task and name the invariant. Check each preservation rule in the same
  task as the change that risks it.
- Add a dependency only when a task cannot be implemented or verified without
  it. Maintain mandatory compatibility. Mark unsafe states **not releasable**
  with a resolving task. Give each cross-task contract one owner (prefer an
  existing task) to check the real producer-to-consumer path once both sides
  exist.
- From each prerequisite state, specify one workable path. Bind only what
  correctness, verification or coordination needs. Cite the spec and repo;
  distinguish user choices from design defaults. Leave equivalent local
  methods, private helpers, test construction and development mode to `artificer`.
- Choose inputs exposing dropped conditions, misleading proxies and adjacent
  regressions. Check forbidden effects directly, not just final state.

## Write and verify

Beside `review-map.md`, use the [index](design-doc-template.md) for `design.md`
and [handoff](task-handoff-template.md) for each `Tn.md`.
Fill them in the user's language, keeping their headings and
field labels in English. Carry the map's shared decisions into the index's **Resolved
Decisions** and single-task ones into that handoff. Link index and handoffs both
ways with relative paths. In the index's `Spec`, link the revision the design was
made from, even if a newer one has appeared.
Define shared contracts once in the index. State each rule in a binding section
or link directly to its definition.

Run [independent review](review.md) with a fresh reviewer, not the
Pathfinder subagent. After it passes, return a pending design to
[Redesign](redesign.md) for approval. Otherwise report the absolute index path
and handoff links. Direct implementation requests to `overseer` with the index
or selected handoffs, even for one task. Stop without implementing.
