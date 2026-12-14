---
name: cartographer
description: |
  Turn an approved requirements spec into a codebase-grounded design index and
  one selectable, commit-sized implementation handoff per requirement. Check
  compatibility, interface changes, and blockers before designing.

  Use only with an approved spec; route unapproved requirements to `harbinger`.
  Do not modify the spec or code.
---

## 1. Load Spec and Resolve Target Repo

Find the approved spec in this order: user-provided path, `harbinger` handoff,
then unique approved spec in the workspace. Ask if none can be identified.
Run `../harbinger/scripts/validate-spec.sh <spec>` from this skill's directory;
return failures to `harbinger`.

Use the spec's `Target repo:` header, then the conversation. Ask if ambiguous;
do not assume the workspace is the target.

## 2. Requirement-Driven Research

For each Rn, record affected files, symbols, and contracts in a scratch map
for Step 5. If new code is needed, name the nearest existing candidate.
Do not explore beyond the approved scope.

## 3. Reality Check

Check mapped locations for compatibility with existing callers and stored data,
changes to public interfaces, and existing issues the design would build on
or worsen. Present findings together. Document nonblocking findings; resolve
anything that would make the design unusable before proceeding.

Ask about decisions only when user input is needed, one at a time with concrete
options. Record answers in Resolved Decisions. Return any scope-changing
answer to `harbinger`.

## 4. Plan and Write the Handoffs

Plan one focused commit per spec Rn. Dependencies must be necessary and
acyclic. Each commit must pass its focused checks with prerequisites present,
without relying on later commits. Merge groups govern landing, not which
commits must pass. If the requirements cannot be sliced this way, return them
to `harbinger`.

Write directly in the workflow's starting directory:

- [Design index](references/design-doc-template.md): `design.md`.
- [Requirement handoff](references/requirement-handoff-template.md):
  `design/Rn.md`, one per spec ID.

If either path belongs to another feature, use an unused shared stem, such as
`logo-design.md` and `logo-design/R1.md`. Keep links relative between the
index and handoffs and update both directions for the chosen stem. Order the
index by dependency; link each handoff to its exact spec section.

## 5. Verify the Design

Give an independent read-only reviewer these checks and the paths to the spec,
index, map, target repo, and [handoff template](references/requirement-handoff-template.md),
without conversation history. If independent review is unavailable, report it
blocked; do not substitute self-review.

1. **Traceability:** one linked handoff and commit scope per spec Rn. Check
   coverage against the handoff template's Verification rules. Flag unsourced
   decisions and extra work.
2. **Fidelity:** verify files, symbols, and interfaces against the map and repo;
   check handoffs agree with the index's decisions and dependencies.
3. **Commit boundaries:** confirm prerequisite IDs exist and the plan meets
   Step 4, including within merge groups.

Fix violations and re-review substantive changes. Return requirements gaps to
`harbinger`. After review passes, report the absolute index path and handoff
links. Stop without implementing. Selection does not authorize unselected
prerequisites or merge group peers.
