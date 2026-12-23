# Skills

Agent skills for delivering code and maintaining reusable workflows. One plugin installs both directories; the directory names are for browsing, not separate install targets.

| Group | Skills |
| --- | --- |
| [Flow](skills/flow/) | `harbinger`, `cartographer`, `artificer`, `inquisitor` |
| [Utility](skills/utility/) | `brainstorm`, `seal`, `sharpen`, `reflect`, `pathfinder` |

## Requirements

Loading a skill does not guarantee its workflow can run. For example, `harbinger` and `cartographer` require an independent read-only reviewer. `inquisitor` needs an isolated task changeset or an exact single-parent commit, plus check evidence for that state or a way to reproduce it.

## Install and upgrade

Remove any previous manual installation of these skills first to avoid duplicate entries. To try a local checkout, pass its absolute path in place of `kzeratal/skills` when adding the marketplace.

### Claude Code

```sh
# Install
claude plugin marketplace add kzeratal/skills
claude plugin install skills@jimmy-kao

# Upgrade
claude plugin marketplace update jimmy-kao
claude plugin update skills@jimmy-kao
```

Start a new session to load the change.

### OMP

```sh
# Install
omp plugin marketplace add kzeratal/skills
omp plugin install skills@jimmy-kao

# Upgrade
omp plugin marketplace update jimmy-kao
omp plugin upgrade skills@jimmy-kao
```

Run `/reload-plugins` in an open session, or start a new one.

### Codex

```sh
# Install
codex plugin marketplace add kzeratal/skills
codex plugin add skills@jimmy-kao

# Upgrade (also reinstalls the plugin)
codex plugin marketplace upgrade jimmy-kao
```

To install from the desktop app instead, add the marketplace, open the Plugins Directory, choose **Jimmy Kao Skills**, and install **skills**. Codex also refreshes Git marketplaces in the background at startup.

## License

[MIT](LICENSE). `reflect` was adapted from [pstack's `reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md), also under the MIT License.
