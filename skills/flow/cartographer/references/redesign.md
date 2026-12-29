# Redesign from a revised spec

Only one approved design may be available at any moment: leave the earlier
design unchanged until the user approves the new one, whether or not its tasks
have been implemented.

**Find the earlier design:** an index or review map whose `Spec` is any revision
of this spec: same directory and `<requirements>`, or an older file named
`<requirements>` or `spec-<requirements>` without a revision. Ignore staged redesigns (everything
under a `<stem>-redesign/` directory, even a map without an index). If the output
path has none, ask whether one exists elsewhere. Make its index's directory the
output path or, for a map alone, the parent of the map's
directory. If that index is already at the spec's current revision, skip this
file and work directly in the output path without approval. If no earlier design
exists anywhere, keep the output path; the new design still needs staging and
approval.

**Design and stage:**

1. Run both phases again from the revised spec, with these changes to Phase 1:
   - **Explore afresh.** Do not give the earlier design to `pathfinder` or reuse
     its findings; the repo may have changed too.
   - **Sort the earlier decisions**, from the earlier map, index and handoffs. One
     is affected if a requirement or shared rule it serves changed, the repo no
     longer matches what it relied on, or it depends on an affected decision.
     Find spec changes by comparing the spec file the earlier design links with
     the current one. If that revision was overwritten or removed, use Git, then
     what the earlier design cites. When you can't tell, treat it as affected.
   - **Ask only about affected and new decisions**, as in Phase 1. Say what
     changed and what the user decided before. Drop decisions no longer needed
     and say so.
   - **Then confirm the rest together:** list every unaffected decision in one
     reply, grouped by topic, each with its choice and reason, and ask one
     question: do they all still stand? Reopen only those the user rejects or
     doubts, plus any that depend on them. Until the user answers, mark them
     unconfirmed in the new map; none counts as agreed.

   In Phase 2 write every task anew from the agreed decisions; don't copy
   earlier handoffs.
2. Write everything, including the review map, under `<stem>-redesign/` in the
   output path, where `<stem>` is the earlier index's name without `.md` or the
   one Phase 1 would choose. Keep the final relative names, such as
   `design-redesign/design/T1.md`. Replace files staged earlier for this spec,
   except an unfinished survey map at the same revision, which you continue;
   if the directory belongs to another spec, use an unused name.
3. Add `- **Approval:** pending` below the index's `Spec`.
4. Run the independent review on the staged files. Once it passes, show the
   staged index path, every task and the shared decisions, then ask one
   question: approve the complete new design?

**Then follow the answer:**

- **Approved:** find the spec's highest revision again. If it differs from the
  staged one, install nothing, remove the staging directory, say what changed and start
  again from **Check** in the main skill. Otherwise install in this order, so an
  interruption leaves no runnable task: remove the earlier index, then its `T*.md` files and
  review map; move the staged handoffs and map into place; write the index last,
  without the pending line; remove the staging directory. Report the absolute
  index path and handoff links. Direct implementation to `overseer`, even for
  one task, and stop without implementing.
- **Changes requested:** edit the staged files, review again if a binding
  section changed, then ask again.
- **Rejected:** remove the staging directory and leave the earlier design as it
  is. Say `overseer` will ask before running tasks from the earlier design.
