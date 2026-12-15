# `Tn — <single-purpose task>`

- **Objective:** _One observable outcome._
- **Review question:** _What must the evidence prove?_
- **Coverage:** [Rn](<absolute spec path with section anchor>) — _clauses owned; repeat for each Rn._
- **Design:** [Design index](../design.md)
- **Target repo:** `<absolute path>`
- **Depends on:** `<task IDs or None>`

## Task Scope

- **Path:** _Trace the trigger through files, symbols and callers to effects. Name any invariant requiring joint review._
- **Preserve:** _Affected behavior that must not change._
- **Exclude:** _Adjacent work owned elsewhere._
- **Intermediate state:** _Remaining gaps, release restrictions and resolving task IDs, or `None.`_

## Required Decisions

- _Cite the spec clause, design decision or repo contract behind each binding choice, or write `None.`_

## Implementation Notes

- _Justify new code against the nearest existing candidate. Suggest steps only when useful._

## Verification

- **Focused:** _For each owned clause and preservation rule, give the input or action, expected result, state change and required or forbidden effects. One check may cover several clauses._
- **Integration:** _For paths owned here, give the producer input, real consumer and expected final behavior. Otherwise link the owning task or write `None.`_
