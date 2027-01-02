# Skills

[OMP](https://omp.sh) skills for delivering code and maintaining reusable workflows. One plugin installs both directories; the directory names are for browsing, not separate install targets.

| Group | Skills |
| --- | --- |
| [Flow](skills/flow/) | `harbinger`, `alchemist`, `cartographer`, `artificer`, `inquisitor`, `overseer` |
| [Utility](skills/utility/) | `brainstorm`, `seal`, `sharpen`, `reflect`, `pathfinder` |

Start with `harbinger` for something new, or `alchemist` to discuss a change based on an existing repo's architecture. Both write a spec for `cartographer`.

`cartographer` keeps `design.md`, `review-map.md` and task handoffs (`T1.md`, `T2.md`, …) together in `design-<feature>-<revision>/`. For example, `spec-weekend-reminder-2.md` gets `design-weekend-reminder-2/` without replacing `design-weekend-reminder-1/`. `overseer` blocks pending designs and asks before running an older revision.

Use `overseer` to run any approved implementation: pass one `Tn.md`, selected task IDs and their design index, or the index alone for all tasks. `overseer` dispatches `artificer` workers, sends each commit to an independent `inquisitor` reviewer, then lands passing commits on a local integration branch. Do not invoke `artificer` directly. `inquisitor` can still review an existing changeset on its own.

Once every indexed task has landed and integration checks pass, `overseer` dispatches the bundled read-only `auditor` for the complete spec. Assign the `design` model role in OMP for this agent. Partial runs keep their task reviews but defer the audit and merge recommendation.

`alchemist` and `cartographer` use the `scout` agent for `pathfinder` surveys. Direct `pathfinder` requests and surveys without an available `scout` run in the current session.

## Requirements

Loading a skill does not guarantee its workflow can run. For example, `harbinger`, `alchemist` and `cartographer` require an independent read-only reviewer. `inquisitor` needs an isolated task changeset or an exact single-parent commit, plus check evidence for that state or a way to reproduce it. `overseer` requires a Git target repo and background subagents: the default agent for implementation and `reviewer` for review. The active OMP profile controls their models and effort.

## Install and upgrade

Remove any previous manual installation of these skills first to avoid duplicate entries. To try a local checkout, pass its absolute path in place of `kzeratal/skills` when adding the marketplace.

```sh
# Install
omp plugin marketplace add kzeratal/skills
omp plugin install skills@jimmy-kao

# Upgrade in the current profile
omp plugin marketplace update jimmy-kao
omp plugin upgrade skills@jimmy-kao

# Upgrade in the default profile and every named profile (requires jq)
./scripts/upgrade-skills.sh
```

The script skips profiles without a user-scope installation. If an upgrade fails,
it continues with the remaining profiles and exits nonzero.

Run `/reload-plugins` in an open session, or start a new one.

## License

[MIT](LICENSE). `reflect` was adapted from [pstack's `reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md), also under the MIT License.
