# History amendment

Use this procedure for an older target or multiple targets after completing the purpose-first mapping in SKILL.md.

## Preflight — before any fixup

1. Inspect the entire rewrite range, including all targets and commits to replay. If it contains a merge, stop: ordinary rebase would flatten history. Ask whether to create a new commit or handle merge history separately.
2. Confirm the selected changes alone can leave the index and worktree clean for rebase. If unrelated staged, unstaged, or untracked state would obstruct it, preserve everything and ask how to proceed. Never auto-stash or write partial fixups before this check.
3. Retain the recorded starting branch tip, original target hashes/messages, and index/worktree state. Record every fixup hash as created, including its replacement hash when a temporary message is amended.
4. If replacing a message, check amend-fixup support with `git commit -h`; stop and report the Git version prerequisite if unsupported. Validate every replacement final message under SKILL.md's Message rules before creating any fixup.

## Execute

Use original target hashes throughout. Precisely stage each mapped group, then create its fixup:

- **Keep message (default):** `git commit --fixup=<original-target-hash>`.
- **Explicitly replace message:** `GIT_EDITOR=true git commit --fixup=amend:<original-target-hash>`. Immediately set this temporary commit's complete message with `git commit --amend -F <temporary-message-file>`. Write the file in OS temp with `amend! <original-target-subject>`, a blank line, then the complete replacement message; remove it afterward. For a message-only replacement, create the amend-fixup without staged content.

After all groups have fixups, run:

```sh
GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash <earliest-target-parent>
```

If the earliest target is the root, use:

```sh
GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash --root
```

Preserve target and replayed messages verbatim unless replacement was explicitly requested. Finish only when every mapped patch is absorbed at its target and no fixups remain; use SKILL.md's Report checks.

## Resolve or recover

Resolve conflicts only when both sides' existing intentions determine the content. Stage resolved paths precisely and continue with `GIT_EDITOR=true git rebase --continue`.

If resolution requires inventing behavior, run `git rebase --abort`. Report the pre-rebase state actually restored, which may include this invocation's fixups. List retained fixup hashes, conflicts, and unfinished work. Preserve that state: never claim restoration to pre-invocation state or reset away content.
