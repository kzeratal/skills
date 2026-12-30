# `<title>`

- **Spec:** `<absolute path>/spec-<requirements>-<revision>.md`
- **Target repo:** `<absolute path>`
- **Review map:** [review map](design/review-map.md)

## Goal

_State the outcome and why it matters in one or two sentences._

## Task Index

_List tasks in dependency order. Identify the earliest useful end-to-end check or trial. Select by task ID._

| Task | Approved clauses | Review question | Depends on |
| --- | --- | --- | --- |
| [T1 — <name>](design/T1.md) | <Rn and clauses> | <single question> | <task IDs or None> |

## Integration

_One heading per cross-task contract. Cite its basis, producer and consumer
tasks and symbols, shared data or interface, ownership, ordering and failure
rules as applicable. Link the real-path check owner and the task lifting
each stated release restriction. Write `None.` if empty._

## Compatibility & Interface Impact

- _One finding and its consequence per bullet, or `None.`_

## Resolved Decisions

_One heading per other shared decision: basis, who chose it and consequence.
Trace necessary algorithms and ordered data flow across tasks. Keep local
decisions in handoffs. Write `None.` if empty._

## Out of scope

_List exclusions that readers might otherwise assume are included._
