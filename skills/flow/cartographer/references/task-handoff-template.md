# `Tn — <single-purpose task>`

- **Objective:** _One observable outcome._
- **Review question:** _What must the evidence prove?_
- **Coverage:** [Rn](<absolute spec path with section anchor>) — _clauses owned; repeat for each Rn._
- **Design:** [Design index](../design.md)
- **Target repo:** `<absolute path>`
- **Depends on:** `<task IDs or None>`

## Task Scope

- **Path:** _Trace the trigger through files, symbols and callers to effects. Name any invariant requiring joint review._
- **Changes:** _At each affected file and symbol, describe current → intended behavior and how the changes connect. Mark new symbols as proposed, identify callers and justify new code against the nearest existing candidate. For test-only work, identify the coverage gap._
- **Preserve:** _Affected behavior that must not change._
- **Exclude:** _Adjacent work owned elsewhere._
- **Intermediate state:** _Remaining gaps, release restrictions and resolving task IDs, or `None.`_

## Required Decisions

- _State the chosen rule and cite its basis. For each relevant branch, specify condition → result, state and side effects, including what must not happen. Link shared contracts by section. If scope already fixes every choice, say why._

## Implementation Notes

- _Optional local guidance only. Keep required behavior and design choices above._

## Verification

- **Run:** _Identify the test file or harness, setup and focused and affected-caller commands (or reproducible manual steps). Distinguish proposed tests from existing checks. State what should fail before the change and what should already pass._
- **Focused:** _For each owned clause and preservation rule, give the input or action, expected result, state change and required or forbidden effects. One check may cover several clauses._
- **Integration:** _For paths owned here, give the producer input, real consumer and expected final behavior. Otherwise link the owning task or write `None.`_
