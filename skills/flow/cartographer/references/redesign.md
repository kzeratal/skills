# Redesign from a revised spec

Keep every earlier revision intact, including its handoffs and run records.
Work only in the current `design-<feature>-<revision>/` directory.

**Resume first:** If the current index is approved, skip this file. If it is
pending, resume review and approval, not implementation. Continue an unfinished
survey from the current review map.

**Find the earlier design:** Among sibling design directories, use the highest
lower revision with an approved index. Match the index's `Spec` by spec
directory and feature, not by folder name alone. An unversioned spec counts
as revision 1. Ignore pending indexes. If no approved index matches, look for
an earlier survey map without an index, then ask whether a design exists
elsewhere. Without a predecessor, still require approval.

**Design and review:**

1. Survey the revised spec as in Phase 1, with these changes:
   - **Explore afresh.** Do not give the earlier design to `pathfinder` or reuse
     its findings; the repo may have changed too.
   - **Sort the earlier decisions**, from the earlier map, index and handoffs. One
     is affected if a requirement or shared rule it serves changed, the repo no
     longer matches what it relied on, or it depends on an affected decision.
     Find spec changes by comparing the spec file the earlier design links with
     the current one. If that revision was overwritten or removed, use Git, then
     what the earlier design cites. When you can't tell, treat it as affected.
   - Carry unaffected decisions forward with their original basis and
     attribution. Don't ask for blanket reconfirmation. Drop obsolete ones.
     Apply Phase 1 to affected and new choices; when asking, explain what
     changed and what the user chose before.
2. In Phase 2 create `design.md` with `- **Approval:** pending` below `Spec`
   before writing any `Tn.md`. Write every task anew from the updated map;
   don't copy earlier handoffs. Keep the marker through all edits and reviews.
3. Once Phase 2's independent review passes, show the index path, every task
   and the shared decisions, then ask: approve the complete new design?

**Then follow the answer:**

- **Approved:** check the highest spec revision again. If it changed, leave
  this design pending, say what changed and restart at **Check** in the main
  skill. Otherwise remove only the pending line. Report the absolute index
  path and handoff links. Direct implementation to `overseer`, even for one
  task, and stop without implementing.
- **Changes requested:** edit this revision, review again if a binding
  section changed, then ask again.
- **Rejected:** remove only this revision's pending handoffs, map and index,
  then its directory if empty. `overseer` will ask before running older tasks.
