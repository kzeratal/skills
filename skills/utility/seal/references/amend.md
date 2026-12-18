# Amendment and mixed execution

Verify explicit targets belong to the current branch and match intent. Otherwise
inspect history, patches and blame. Shared paths, existing commits or recent HEAD
alone never establish ownership. Search `git log --oneline <base>..HEAD`:

- On `main` or the default branch use its matching remote-tracking ref. Known
  published commits need explicit targets.
- On topic branches use the known PR base or repo default, not the topic's own
  tracking ref. Include published branch-only commits.
- Without a suitable base, automatic mode can still commit clearly independent
  work. Ask if routing depends on a base or target. In explicit amend mode raise
  unmapped groups in the scope question; never substitute a new commit.

Announce all mappings before staging, without adding an approval gate. Record
starting tip, original target hashes and complete messages. Amend on the original
branch. Preflight both modes before writing; stop if isolation cannot preserve
content and staging.

Check the entire rewrite range (targets and replays) for merges. If any,
stop and ask about a new commit vs separate merge handling; ordinary rebase
would flatten history.

- **HEAD alone:** Amend before any new commits. Precisely stage selected
  changes and run `git commit --amend --no-edit` once. For explicit message
  replacement instead validate first under the skill's message rules, stage and
  amend once with that replacement.
- **Older or multiple targets:** Read [History amendment](amend-history.md)
  before any write and follow its preflight, execution and recovery. If pending
  same-branch groups would block rebase, commit them first as planned replays.
  Isolate new groups destined for a separate branch if they would obstruct it.
