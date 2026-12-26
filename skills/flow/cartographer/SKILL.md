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
Locate the approved spec by user path, then unique workspace match; use its
absolute path. The user is responsible for its readiness. Capture its
`**Revision:** N` (1 if absent) when starting the design or restarting it after
a revision.

A spec problem is an approved requirement that is unworkable, contradictory
or missing something design needs, or a need to add, change or waive a
requirement or acceptance criterion. A missing `Target repo:` and choices the
spec leaves to design are not problems. Splitting alone needs no revision.

**Check:** Before exploring or designing, and whenever the user resumes after a
stop, reread the spec. If a problem you reported remains and the user has not
clarified it, report it again and stop as below. Otherwise, if the spec's
revision is above 1, resolve the target repo as below, then go to "Redesign from
a revised spec" before exploring.

**Stop:** On finding a problem at any point, report it and the affected Rn. Tell
the user to run `harbinger` with the absolute spec path to revise. Do not edit
the spec, draft a revision, start `harbinger` or continue design. If the user
wants to revise without a reported problem, name `harbinger` with that path and
stop.

**If the user answers instead:** Only an answer explaining what the spec
already means clears a problem. A definition of an undefined term counts if
consistent with every explicit requirement and acceptance criterion; do not
assume the term imposes an unstated restriction. If the answer would add, change
or waive a requirement or acceptance criterion, name `harbinger` with the
absolute spec path again and stay stopped, even if the user insists. Continue
only when all reported problems are clarified; otherwise report the rest and
stay stopped. Put clarifications in the index's **Resolved Decisions**.

Resolve `Target repo:` from the spec, then from a repo the user identified in
conversation. If neither identifies it, ask; do not infer it from the spec's
location or the current repo.

Delegate repo exploration to a read-only subagent using the `pathfinder`
skill. Give it the target repo, approved spec path and relevant Rn IDs.
Request a concise Cartographer handoff tracing each Rn's triggers, callers,
decisions, failure policies and observable results. Include affected callers,
stored data, public interfaces and existing issues the design may rely on or
worsen. If delegation is unavailable, use `pathfinder` inline.

Save verified findings by Rn in `design/review-map.md`, starting with
`- **Spec:** <absolute spec path>`. Include repo revision if known, `path:line`
citations, symbols and open questions. Design from the map; reopen source only
for gaps, conflicts or decisions needing more evidence.
Present findings together. Document nonblockers; resolve blockers before
design.

## Ask the user

At any point before the design is final, ask when the spec, repo and conversation
leave open a choice whose options differ in something the user would care about:
visible behavior within the spec, compatibility, stored data, new dependencies,
cost, risk, or how the work is split and released. Settle other choices yourself.

Ask one question at a time, the one affecting the most other decisions first.
Explain the choice in plain words, give two or three concrete options with pros
and cons, recommend one, then wait. Never record a recommendation as the user's
choice. If an answer would add, change or waive a requirement or acceptance
criterion, follow **Stop** above.

Record each answer, its reason and its consequence in the index's **Resolved
Decisions**, or in the handoff if only one task uses it. Before writing the
design, summarize the main choices, including those you settled, so the user can
object; don't wait for approval.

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
  equivalent local flow to `artificer`. Put unresolved user choices to the user;
  block handoff until they are settled.
- Choose inputs exposing dropped conditions, misleading proxies and adjacent
  regressions. Check forbidden effects directly, not just final state.

## Write and verify

In the output path, use the [index](references/design-doc-template.md) for
`design.md` and [handoff](references/task-handoff-template.md) for each
`design/Tn.md`. If `design.md` or `design/` belongs to another feature, use an
unused `<stem>.md` and `<stem>/` instead, including the review map. Link index
and handoffs both ways with relative paths. Set `- **Spec revision:** N` in the
index to the revision captured at the start, not one reread before writing.
Define shared contracts once in the index. State each rule in a binding section
or link directly to its definition.

Run [independent review](references/review.md) with a fresh reviewer, not the
Pathfinder subagent. Only after it passes, report the absolute index path and
handoff links. Stop without implementing.

## Redesign from a revised spec

Only one approved design may be available at any moment: leave the earlier
design unchanged until the user approves the new one, whether or not its tasks
have been implemented.

**Find the earlier design:** an index or review map whose `Spec` is this spec,
ignoring staged redesigns (a pending index and the files beside it). If the
output path has none, ask whether one exists elsewhere. Make its index's
directory the output path or, for a map alone, the parent of the map's
directory. If that index is already at the spec's current revision, skip this
section and write directly to the output path without approval, as above. If no
earlier design exists anywhere, keep the output path; the new design still needs
staging and approval.

**Design and stage:**

1. Explore again and design every task from the revised spec. Do not use the
   earlier map, decisions or handoffs as input, or call any decision already
   approved.
2. Write everything, including the review map, under `<stem>-redesign/` in the
   output path, where `<stem>` is the earlier index's name without `.md` or the
   one "Write and verify" would choose. Keep the final relative names, such as
   `design-redesign/design/T1.md`. Replace files staged earlier for this spec;
   if the directory belongs to another spec, use an unused name.
3. Add `- **Approval:** pending` below the index's `Spec revision`.
4. Run the independent review on the staged files. Once it passes, show the
   staged index path, every task and the shared decisions, then ask one
   question: approve the complete new design?

**Then follow the answer:**

- **Approved:** reread the spec. If its revision differs from the staged
  one, install nothing, remove the staging directory, say what changed and start
  again from **Check**. Otherwise install in this order, so an interruption
  leaves no runnable task: remove the earlier index, then its `T*.md` files and
  review map; move the staged handoffs and map into place; write the index last,
  without the pending line; remove the staging directory. Report the absolute
  index path and handoff links, then stop without implementing.
- **Changes requested:** edit the staged files, review again if a binding
  section changed, then ask again.
- **Rejected:** remove the staging directory and leave the earlier design as it
  is. Say `artificer` will ask before running any of its tasks.
