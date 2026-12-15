# Skills

Agent skills for delivering code and maintaining reusable workflows. One plugin installs both directories; the directory names are for browsing, not separate install targets.

| Group | Skills |
| --- | --- |
| [Flow](skills/flow/) | `harbinger`, `cartographer`, `artificer`, `inquisitor` |
| [Utility](skills/utility/) | `brainstorm`, `seal`, `sharpen`, `reflect` |

## Install

### Claude Code

```sh
claude plugin marketplace add kzeratal/skills
claude plugin install skills@jimmy-kao
```

Start a new session to use the skills.

### OMP

```sh
omp plugin marketplace add kzeratal/skills
omp plugin install skills@jimmy-kao
```

Run `/reload-plugins` in an open session, or start a new one.

### Codex

```sh
codex plugin marketplace add kzeratal/skills
codex plugin add skills@jimmy-kao
```

Alternatively, after adding the marketplace, open the desktop Plugins Directory, choose **Jimmy Kao Skills**, and install **skills**.

To try a local checkout instead, pass its absolute path in place of `kzeratal/skills` when adding the marketplace.

Loading a skill does not guarantee its workflow can run. For example, `harbinger` and `cartographer` require an independent read-only reviewer. `inquisitor` needs an isolated task changeset or an exact single-parent commit, plus check evidence for that state or a way to reproduce it. Remove any previous manual installation of these skills before installing the plugin to avoid duplicate entries.

## License

[MIT](LICENSE). `reflect` was adapted from [pstack's `reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md), also under the MIT License.
