# Independent design review

Give an independent read-only reviewer only the checks below and paths to the
spec, index, review map, target repo and handoff template. If unavailable,
report `BLOCKED`; never self-approve. Fix violations; if a fix adds or changes a
decision, ask the user as in Phase 1 of the main skill. Re-review only when a fix
changes a binding section. After two rounds with findings remaining, stop and
report them to the user.

1. **Reviewability:** Flag bundled independent decisions, unjustified coupling
   and fragments without a meaningful focused check.
2. **Executability:** Using only binding sections, approved spec, cited
   contracts and repo with prerequisites, walk each distinct outcome through
   setup, baseline, edit points and passing checks. Flag missing decisions or proof.
3. **Consistency:** Could two passing methods differ in responsibility, edit
   points, interfaces, algorithm, data flow or operation order? Show both and
   flag the missing decision. Flag only differences that change observable
   behavior, a cross-task interface or another task's edit points; leave
   other differences to `artificer`.
4. **Coverage:** Map every acceptance criterion, observable constraint and
   preservation rule to a binding rule or direct link and a discriminating check. For weak
   checks, show a violation at the changed boundary that would pass. Require
   distinct outcomes, not exhaustive inputs or unrelated regressions. Flag
   broken links, extra scope and unsourced decisions.
5. **Fidelity:** Verify paths, symbols and contracts against repo and map;
   reconcile index and handoffs. Dependencies must exist, be necessary and
   acyclic. Focused checks cannot require later work. Verify a resolution for
   each unsafe state and an integration owner for each cross-task contract.
