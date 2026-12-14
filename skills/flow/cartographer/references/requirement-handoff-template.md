# `Rn — <short requirement name>`

- **Spec:** [Approved requirement](<absolute path to spec with Rn heading anchor>)
- **Design:** [Design index](../design.md)
- **Target repo:** `<absolute path>`
- **Depends on:** `<Rn IDs or None>`
- **Merge group:** `<link to group or None>`

## Commit Scope

- **Deliver:** _Outcome this commit owns._
- **Preserve:** _Affected behavior that must not change._
- **Exclude:** _Adjacent work outside this commit._

## Required Decisions

- _State the decision and cite its source: approved spec clause, resolved design decision, or existing repo contract. Write `None.` if none apply._

## Implementation Notes

- _Name relevant files and symbols. Justify new code against the nearest existing candidate. Suggest steps only when useful._

## Verification

_Map every `Success:` criterion, any other observable constraint in the selected
Rn, and each `Preserve` rule to a focused check and expected result on this commit
with prerequisites present. One check may cover multiple clauses. A constraint in
`Success:` is binding without a separate requirement bullet._

## Commit Review

Provide the approved spec, this handoff, commit ID, and check results.

- **Spec:** Check required behavior and what must stay unchanged.
- **Handoff:** Check commit scope, sourced decisions, and passing checks. Do not block equivalent implementation steps.

Review the commit against its parent; prerequisites are context. Cite the
violated clause and diff or check evidence for each blocker. If the spec and
handoff conflict, report the conflict instead of approving the commit.
