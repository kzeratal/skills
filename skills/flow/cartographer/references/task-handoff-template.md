# `Tn — <single-purpose task>`

- **Objective:** _One observable outcome._
- **Review question:** _What must the evidence prove?_
- **Coverage:** [Rn](<absolute spec path with section anchor>) — _clauses owned; repeat for each Rn._
- **Design:** [Design index](../design.md)
- **Target repo:** `<absolute path>`
- **Depends on:** `<task IDs or None>`

## Task Scope

- **Path and changes:** _Trace trigger → callers → effects by file and symbol. Show current → intended behavior or coverage gap. Mark proposed additions and justify them against existing candidates. Name any invariant requiring joint review._
- **Preserve:** _State observable behavior for adjacent branches at risk. Cite the spec or repo._
- **Exclude:** _Adjacent work owned elsewhere._
- **Intermediate state:** _Remaining gaps, release restrictions and resolving task IDs, or `None.`_

## Required Decisions

- **Method:** _Give the necessary steps and interfaces at the edit points. Bind algorithms, data flow or order only where they matter. Distinguish user choices from design defaults, cite the basis and link shared decisions._
- **Outcomes:** _For each required outcome: trigger → caller result, state transition and required or forbidden effects. Cite or link the governing rule._

## Implementation Notes

_Optional local guidance only._

## Verification

- **Method review:** _Which binding constraints need diff review beyond the tests? Allow equivalent local methods. Don't test private implementation details._
- **Run:** _Give working directory, setup, harness and focused and affected-caller commands or reproducible manual steps. State what behavior is missing today and what already passes, including test-only coverage. Mark proposed checks; require a new automated test only if the spec or repo does, and cite it. Don't prescribe when tests are written._
- **Focused:** _Cover each owned clause and preservation rule: input → caller result, state and required or forbidden effects. Identify observation points. One check may cover several clauses._
- **Integration:** _Producer input → real consumer → expected final behavior. If owned elsewhere, link that task. If none, write `None.`_
