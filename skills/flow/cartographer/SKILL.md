---
name: cartographer
description: |
  Turn an approved spec into a repo-grounded design index and selectable,
  implementation-ready tasks, one review question each. Route unapproved
  requirements to `harbinger`. Do not modify the spec or code.
---

## 1. Confirm the inputs

Find the approved spec in order: user path, `harbinger` handoff, unique
workspace match. Resolve `Target repo:` from the spec, then conversation.
Ask if unclear; never assume the current repo.

Run `../harbinger/scripts/validate-spec.sh <spec>` from this skill's directory.
Return validation failures, requirement gaps and scope or acceptance changes
to `harbinger`. Splitting tasks alone needs no spec change.

## 2. Trace behavior and check compatibility

Save a review map tracing each Rn's triggers, callers, decisions, failure
policies and observable results to in-scope files and symbols.

Check affected callers, stored data, public interfaces and existing issues
the design relies on or worsens. Present findings together. Document
nonblockers; resolve blockers before designing. Ask only for user decisions,
one at a time with concrete options. Record each choice and consequence.

## 3. Split by review question

**One task, one question a focused check can answer.** Split independent
changes even in one call chain. Requirements, files and commit or merge
plans do not dictate task boundaries.

- Keep inseparable effects together and name the invariant. Check preservation
  with the change that puts it at risk.
- Require only dependencies needed to implement or verify the task. Maintain
  mandatory compatibility. Mark unsafe states **not releasable** and name
  the resolving task.
- Assign each cross-task contract one owner task, preferably existing, to
  verify the real producer-to-consumer path once both sides are ready.

## 4. Resolve the design before handoff

From each task's prerequisite state, choose **one method**, not just an
outcome. Fix responsibilities, edit points, interfaces, algorithm, data flow
and operation order. Cite the spec and repo. Leave test construction, private
helpers and equivalent local control flow to Artificer. Name unresolved
design choices and block handoff.

Pick inputs that expose plausible mistakes, including dropped conditions,
misleading proxies and adjacent regressions. Check forbidden effects directly;
final state alone cannot rule them out.

## 5. Write the design

In the starting directory, write the [index](references/design-doc-template.md)
at `design.md` and each [handoff](references/task-handoff-template.md) at
`design/Tn.md`. If either path belongs to another feature, use an unused
shared stem. Link both ways with relative paths.

Only **Task Scope**, **Required Decisions** and **Verification** bind the
handoff. State each rule there or link directly to its definition. Define
shared contracts once in the index. Never rely on notes or conversation.

## 6. Verify independently

Give an independent read-only reviewer only these checks and paths to the
spec, index, map, target repo and handoff template. If unavailable, report
`BLOCKED`; never self-approve.

1. **Reviewability:** Flag bundled independent decisions, unjustified coupling and
   fragments without a meaningful focused check.
2. **Executability:** Use only the handoff's binding sections, approved spec,
   cited contracts and repo with prerequisites. Walk each distinct outcome
   through setup, expected baseline, edit points and passing checks. Flag
   missing decisions or evidence.
3. **Design consistency:** From those inputs, can two methods satisfy the rules
   and pass the checks yet differ in responsibility, edit points, interfaces,
   algorithm, data flow or operation order? Show both and flag the missing
   decision. Allow equivalent local implementations.
4. **Coverage:** Map each `Success:`, observable constraint and preservation
   rule to a binding rule or direct link **and** a discriminating check.
   For weak checks, show a violation at the changed boundary that would pass.
   Require distinct outcomes, not exhaustive inputs or unrelated regressions.
   Flag broken links, extra scope and unsourced decisions.
5. **Fidelity:** Check paths, symbols and contracts against the repo and map.
   Check index and handoffs agree. Dependencies must exist, be necessary and
   acyclic; focused checks must not need later work. Verify a resolution for
   each unsafe state and an integration owner for each cross-task contract.

Fix violations and re-review substantive changes. Once review passes, report
the absolute index path and handoff links. Stop without implementing.
