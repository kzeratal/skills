---
name: harbinger
description: Clarify vague requirements through targeted Q&A and turn them into an explicit spec before design.
---

# Scope

Clarify **what the user wants**, not how to build it.
Never read, search, or explore code.

# Clarification Dimensions

For each requirement, surface any unspecified dimension that would change its
scope or acceptance criteria, including but not limited to:

- **Actor** — who performs the action; which roles/permissions
- **Trigger** — when/where the behavior happens
- **Input constraints** — accepted formats, size limits, quantity, validation
- **Affected scope** — which pages/products/users see the effect; blast radius
- **Capability boundary** — support only the named use case, or support other consumers too?
- **Behavior on failure/edge** — invalid input, conflicts, empty states, removal/rollback
- **Success criteria** — how the user knows the requirement is met

Example: "Product A should support custom logo upload on page X" is missing actor (who can upload), affected scope (where the logo appears), input constraints (formats, max size), and edge behavior (replace/remove existing logo).

# Questioning Rules

1. Ask via the available question interface (or directly in conversation), one question at a time with 2–4 concrete options.
2. Ask scope-affecting questions first. Skip dimensions the user already answered or that don't apply.
3. Never fill a gap by guessing. A gap is either: asked and answered, recorded as an explicit assumption the user confirmed, or listed as an open question.
4. Stop asking when remaining gaps no longer change scope or acceptance.

# Workflow

1. Restate the requirement as understood; list the unclear dimensions.
2. Ask questions per the rules above.
3. Draft the spec in a temp file using `references/spec-template.md`.
4. Run both validation checks before asking for approval. In the user's language, present the description and any Key Decisions before the detailed requirements.
5. On approval, save the English spec as `spec.md` in the directory where the
   workflow started. If that name belongs to another feature, use an unused
   feature-specific filename there. Report the absolute path for `cartographer`.

# Spec Writing Rules

- Describe the release outcome in plain language. Give each requirement an observable acceptance criterion.
- State user-confirmed boundaries in the affected requirements. Summarize only choices that rule out materially different outcomes under Key Decisions, citing the affected requirement IDs. Omit the section if none qualify.
- Under Out of Scope, list only confirmed exclusions, or write `None.`. Reserve Open Questions for gaps that do not change scope or acceptance.

# Spec Validation

**Format contract** — run `scripts/validate-spec.sh <draft>` relative to this
skill's directory. Fix failures and rerun until it exits 0. `cartographer`
runs the same check on intake.

**Semantic review** — the script cannot judge these. Ask an independent
read-only reviewer to evaluate the draft with only the draft file path, the
Clarification Dimensions list above, and these checks — no conversation
history. If independent review is unavailable, report that verification is
blocked; do not substitute self-review or claim the spec is approved:

1. For each requirement, is any scope-affecting dimension neither covered in
   its details nor by an Assumption? (A gap closed in conversation but absent
   from the file is still a gap — downstream reads only the file.)
2. Do any Open Questions actually change scope or acceptance?
3. Does any requirement contradict another requirement or an assumption?
4. Test the wording against materially different outcomes. Name the alternatives and cite the requirement that excludes one, or flag the choice as unresolved if both fit.

Fix omissions using answers the user already gave. Ask the user to resolve any remaining choice that changes scope or acceptance before seeking approval. Record the answer in the affected requirements and recheck them.
