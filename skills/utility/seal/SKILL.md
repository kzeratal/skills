---
name: seal
description: Purpose-first Git commits and amendments. Use for commit/amend requests or the short forms seal, seal commit, and seal amend.
---

## Intent and mode

Use the current request, then still-applicable explicit conversation intent. For review or dry-run requests, show the plan without staging or committing.

- `seal commit`: create new commits only.
- `seal amend`: amend existing commits only.
- `seal` without an explicit mode: for each purpose group, amend when the patch and original intent establish one eligible owner; commit independent work separately. Existing commits, shared paths, and HEAD recency alone do not establish ownership.

Use existing refs (`git log --oneline <base>..HEAD`) to find amend candidates for automatic mode and for explicit amend without a target:

- On `main` or the repository default branch, compare against its matching remote-tracking ref. A known published commit needs an explicit target.
- On a topic branch, compare against the known PR base or repository default branch, not its own tracking ref. Include published branch-only commits.
- If no suitable base exists, commit clearly independent work; ask if routing depends on knowing the base or an amend target.

## Common checks

1. Resolve the repository/worktree from explicit instructions or conversation, otherwise cwd. Confirm the Git root and read applicable repository guidance. Explain and stop for a missing/non-Git path; ask when candidate repositories remain ambiguous.
2. Inspect the branch, `git status --short`, `git diff`, `git diff --cached`, and relevant untracked contents; record index/worktree state for the final comparison. Report and stop for an in-progress merge, rebase, cherry-pick, revert, or unresolved conflicts. If there are neither committable changes nor an explicit message-only amendment, report no changes.
3. Classify each change as selected, unrelated, or ambiguous. Honor explicit scope; otherwise select by purpose, not staging state. Plan one independently explainable behavior per group, even across files. Before writing, ask one question covering only unresolved scope, mode, or target decisions, with candidates and a recommendation.
4. Apply branch policy only to new commit destinations. Honor an explicit destination when safe and allowed; otherwise stay on the current topic branch. On `main` or the repository default branch, use local policy first. If it does not decide, query the authoritative repository (`gh api 'repos/<owner>/<repo>/branches/<encoded-branch>' --jq '.protected'`; use the matching Enterprise host). Stay only if policy permits it or GitHub confirms the branch is unprotected. Otherwise, including when protection is unknown, create a repo-conventional local topic branch from the current tip and report why. Ask if the destination is ambiguous, conflicts with policy, or would disturb unrelated work.
5. Stage only selected paths or hunks. Preserve unrelated staged, unstaged, and untracked changes, including their staging state; ask if the index cannot be safely isolated. Do not clear the workspace with `git add -A`, `git add .`, hard reset, checkout, stash, or deletion. Exclude and report secrets and binaries.
6. A commit or amend request authorizes local writes, including rewriting published history. Use existing remote information without fetching. Never push or force-push. Report unknown remote state as unknown.

## Commit

Read recent commit style. Generate and validate each message under Message rules before committing its group. Honor overrides; request message review only when asked.

## Amend

1. Verify explicit targets are on the current branch and match the intended change. Otherwise use history, patches, and blame to identify an eligible owner.
2. Announce all mappings before staging; this is not an approval gate. In explicit amend mode, raise unmapped groups in the Common checks question rather than creating new commits.
3. Before rewriting, record the starting branch tip and original target hashes and complete messages.
4. For an older target or multiple targets, read [History amendment](references/amend-history.md) before any write and follow its preflight, execution, and recovery procedure.
5. For HEAD only, first check whether HEAD is a merge; if so, stop and ask whether to create a new commit or handle merge history separately. Otherwise choose exactly one branch:
   - **Keep message (default):** precisely stage the selected changes, then run `git commit --amend --no-edit` once.
   - **Explicitly replace message:** validate the replacement under Message rules, then stage and amend once with the replacement.

## Mixed execution

Preflight both modes before writing. Amend on the original branch. For a HEAD-only target, amend before creating new commits. For older or multiple targets, follow History amendment; if pending new groups on the same branch would block rebase, commit them first as planned replay commits. Isolate new groups destined for a separate branch if they would block the rewrite. Stop before writing if isolation cannot preserve content and staging.

## Report

Verify each selected group landed in its intended commit, unchanged target/replayed messages match exactly, and no fixups remain after a history rewrite. Compare remaining index/worktree state with the recorded state to confirm unrelated content and staging survived. Report the final branch, short hash, and subject for each result, amend old-to-new target mappings, and all uncommitted changes or exclusions. Run only Git-operation checks and repository-required hooks.

## Message rules

Validate each new or replacement final message with `bash <skill-directory>/scripts/validate-message.sh "<message>"`, resolving the directory from this `SKILL.md` and passing the complete message as one argument. Mandatory repository conventions override style; if they conflict with validator limits, explain and ask. Skip validation for unchanged messages and temporary fixups.

- **Subject** ≤ 50 chars, imperative, lowercase after type prefix. No `(scope)`. No code identifiers — describe user-visible behavior.
- **Body** ≤ 4 lines of real content. WHY in 1–2 sentences or 2–3 bullets. No walkthroughs — those belong in the PR description.
- **Tone** colloquial. "used to X" > "Previously X". Em-dash asides fine.
- **Language** English.
- **Trailers** Never add Co-Authored-By.
