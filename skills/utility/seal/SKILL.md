---
name: seal
description: Create or amend local Git commits by purpose, including seal, seal commit, seal amend and dry runs. Not push or code review.
---

## Select scope and mode

Follow the current request, then still-applicable explicit intent. For review
or dry runs show only the plan; never stage or write.

1. Resolve the worktree from instructions, conversation, then cwd. Confirm Git
   root and repo guidance. Stop and explain invalid paths; ask if ambiguous.
2. Record branch, `git status --short`, `git diff`, `git diff --cached` and
   relevant untracked contents for comparison. Stop and report conflicts or
   ongoing merge, rebase, cherry-pick or revert. Report no changes and stop if
   nothing is committable and no explicit message-only amendment was requested.
3. Classify changes as selected, unrelated or ambiguous. Honor explicit scope;
   otherwise group by independently explainable behavior across files, not
   staging state. Exclude and report secrets and binaries without exposing them.
4. `seal commit` creates only new commits. `seal amend` rewrites only existing
   ones. Automatic `seal` amends groups with one eligible owner established by
   patch and original intent; commit independent work separately. For automatic
   or amend mode follow [amendment](references/amend.md) before any write.

## Preflight all groups before writing

- New commits only: honor a safe, allowed explicit destination; otherwise stay on
  the current topic branch. On `main` or the default branch follow local policy
  first. If undecided, for GitHub query the authoritative host (including Enterprise)
  with `gh api 'repos/<owner>/<repo>/branches/<encoded-branch>' --jq '.protected'`.
  Stay only if policy permits or GitHub confirms unprotected. Otherwise, including
  unknown protection, create a repo-conventional local topic branch from the
  current tip at execution and report why.
- Ask one question with candidates and a recommendation only for unresolved
  scope, mode, target or destination (including policy conflicts or risk to
  unrelated work). Ask if the index cannot be isolated safely.
- Authorization covers local writes, even rewriting published history. Never
  fetch or push. Report unknown remote state. In a scoped handoff state what
  stays untouched: unrelated content, its staging and the remote.
- Stage only selected paths or hunks. Preserve unrelated staged, unstaged and
  untracked content and staging state. Never clear with `git add -A`, `git add .`,
  hard reset, checkout, stash or deletion.

## Messages and execution

Read recent style for new commits. Honor overrides; seek message review only
on request. Commit each planned group separately in the preflighted order.
Before committing a new or replacement final message run
`bash scripts/validate-message.sh "$message"` from this skill's directory with
the full message as one argument. Skip unchanged messages and temporary fixups.
Stop on failure. Mandatory repo style wins; explain and ask if it conflicts
with validator limits.

- Validator: subject ≤50 characters; never add `Co-Authored-By`.
- Also check: imperative, lowercase after type prefix, no `(scope)` or code
  identifiers. Describe user-visible behavior. English, colloquial ("used to"
  over "Previously"; em-dash asides fine). Body ≤4 content lines explaining
  why in 1–2 sentences or 2–3 bullets, not a walkthrough.

## Report

Run only Git-operation checks and required hooks. Verify each group landed as
planned, unchanged target and replayed messages match exactly, no rewrite fixups
remain, and unrelated content and staging match the recorded state. Report final
branch, short hash and subject per result, old-to-new target mappings, remaining
changes and exclusions.
