---
name: cartographer
description: |
  Turn an approved spec into a codebase-grounded design index and selectable
  tasks ready for local implementation and verification, each answering one
  review question. Route unapproved requirements to `harbinger`. Do not modify
  the spec or code.
---

## 1. Confirm the inputs

Use the first available approved spec: user path, `harbinger` handoff, or unique
workspace match. Resolve the target repo from `Target repo:`, then conversation.
Ask if either is unclear. Never assume the current repo is the target.

Run `../harbinger/scripts/validate-spec.sh <spec>` from this skill's directory.
Return validation failures, requirement gaps and changes to scope or acceptance
to `harbinger`. Splitting work alone never requires a spec change.

## 2. Trace behavior and check compatibility

For each Rn, map the trigger, callers, decisions, failure policies and observable
results to files and symbols. Stay within scope. Save this map for review.

Check callers, stored data, public interfaces and existing issues the design
would rely on or worsen. Present findings together. Document nonblockers;
resolve blockers before designing. Ask only for decisions the user must make,
one at a time with concrete options. Record each choice and its consequence.

## 3. Split by review question

**One task, one question a focused check can answer.** A requirement can span
tasks; a task can cover several requirements. Neither file boundaries nor
commit and merge plans determine the split.

- Split behaviors or failure policies that can be judged independently, even
  in the same call chain. Keep inseparable effects together and name the
  invariant that makes separate checks misleading.
- Require only prerequisites needed to perform and check the task. Preserve
  mandatory compatibility throughout. Mark unsafe intermediate states as
  **not releasable** and name the task that resolves each one.
- For every cross-task contract, assign one task to verify the real path from
  producer to consumer once both are ready. Prefer an existing task. Local
  checks alone cannot establish integration.

## 4. Resolve the design before handoff

For each task, walk the current path with prerequisites in place. Choose where
responsibility lives, what changes at each boundary and how success and failure
reach the caller. Ground each choice in the spec and repo. Resolve engineering
tradeoffs here. If a necessary decision remains open, name it and block handoff.

Leave only local choices that preserve the design, such as helper names or
equivalent control flow. For example, “handle a failed refresh” still leaves
a policy open. “On timeout, keep the cached value, return the timeout to the
caller and skip the write” fixes the policy while leaving the code local.

## 5. Write the design

In the starting directory, write the [index](references/design-doc-template.md)
to `design.md` and one [handoff](references/task-handoff-template.md) per task
to `design/Tn.md`. If either path belongs to another feature, use a free shared
stem such as `logo-design.md` and `logo-design/T1.md`. Link index and handoffs
both ways with relative paths.

Put binding changes in Task Scope and Required Decisions. Define shared
contracts once in the index and link directly to them from each affected
handoff. A selected task must be usable without the planning conversation
or reading unrelated tasks.

## 6. Verify independently

Give a read-only reviewer only the following checks and the paths to the spec,
index, map, target repo and handoff template. If independent review is unavailable,
report `BLOCKED`; do not self-approve.

1. **Reviewability:** Flag bundled independent decisions, unjustified coupling
   and fragments with no meaningful check of their own.
2. **Executability:** Start from each handoff, its cited sources and the repo
   with prerequisites. Walk one owned case and each distinct failure policy
   from edit points to observable checks. Flag any missing step or design
   choice you had to invent. If two materially different behaviors or contracts
   would pass, show the ambiguity. Allow equivalent local implementations.
3. **Coverage:** Trace every `Success:`, observable constraint and preservation
   rule to checks. Flag broken links, extra scope and unsourced decisions.
4. **Fidelity:** Verify paths, symbols and contracts against the repo and map.
   Check index and handoffs agree, dependencies exist and are necessary and
   acyclic, and no focused check needs later work. Verify each unsafe state has
   a resolution and each cross-task contract has an integration check owner.

Fix violations and re-review substantive changes. Once review passes, report
the absolute index path and handoff links. Stop without implementing.
