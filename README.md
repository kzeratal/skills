# Skills

[OMP](https://omp.sh) skills for delivering code and maintaining reusable workflows. One plugin installs both directories; the directory names are for browsing, not separate install targets.

| Group | Skills |
| --- | --- |
| [Flow](skills/flow/) | `harbinger`, `alchemist`, `cartographer`, `artificer`, `inquisitor`, `overseer` |
| [Utility](skills/utility/) | `brainstorm`, `seal`, `sharpen`, `reflect`, `pathfinder` |

Start with `harbinger` for something new, or `alchemist` to discuss a change based on an existing repo's architecture. Both write a spec for `cartographer`.

## Requirements

Loading a skill does not guarantee its workflow can run. For example, `harbinger`, `alchemist` and `cartographer` require an independent read-only reviewer. `inquisitor` needs an isolated task changeset or an exact single-parent commit, plus check evidence for that state or a way to reproduce it. `overseer` requires background subagents and a Git target repo.

## Install and upgrade

Remove any previous manual installation of these skills first to avoid duplicate entries. To try a local checkout, pass its absolute path in place of `kzeratal/skills` when adding the marketplace.

```sh
# Install
omp plugin marketplace add kzeratal/skills
omp plugin install skills@jimmy-kao

# Upgrade
omp plugin marketplace update jimmy-kao
omp plugin upgrade skills@jimmy-kao
```

Run `/reload-plugins` in an open session, or start a new one.

## License

[MIT](LICENSE). `reflect` was adapted from [pstack's `reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md), also under the MIT License.
