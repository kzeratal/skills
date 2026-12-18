---
name: harbinger
description: Clarify requirements for a pre-design spec or revise its scope or acceptance criteria. Not open-ended advice or design from an approved spec.
---

## Clarify what, not how

Never explore, search or read code. Restate the request and list material gaps.
Check each requirement for **actor/permissions, trigger, input limits and
validation, affected users/products, supported consumers, failures and edge
cases (including removal), and observable success**. Include other dimensions
that change scope or acceptance.

Ask scope first, one question at a time with 2–4 concrete options via the
question interface or conversation. Skip known or irrelevant points. Never
guess a material gap: get an answer or explicit confirmation of an assumption.
Stop when remaining gaps affect neither scope nor acceptance.

## Draft and verify

Draft an English spec in a temporary file using the [template](references/spec-template.md).
Describe the release plainly. Give each requirement an observable Success and
its confirmed boundaries. Include Key Decisions only for choices ruling out
material alternatives; cite affected IDs. List only confirmed exclusions or
`None.` under Out of Scope. Only immaterial gaps belong in Open Questions.

Before approval, pass both gates:

1. Run `bash scripts/validate-spec.sh <draft>` from this skill's directory
   with the absolute draft path. Fix format errors and rerun until exit 0.
2. Give an independent read-only reviewer **only** the draft path, dimensions
   above and these checks, not conversation history:
   - Flag material dimensions missing from a requirement and its assumptions,
     scope or acceptance changes hidden in Open Questions, and contradictions
     between requirements or assumptions.
   - Name materially different outcomes and cite the requirement excluding one.
     If both fit, flag the unresolved choice.

If either gate is unavailable, report `BLOCKED`; never self-approve. Repair
omissions from prior answers, since downstream reads only the file. Ask about
remaining material choices, record answers in affected requirements and repeat
verification.

## Request approval

Present the description and any Key Decisions before details in the user's
language. Only on approval save the English `spec.md` in the starting directory.
Avoid collisions with other features by choosing an unused feature-specific
filename there. To revise, draft from the existing spec, ask only about affected
requirements, pass both gates and on approval overwrite that same file.
Hand `cartographer` the actual absolute path, never a placeholder. Before
saving, never present the path as an existing file.
