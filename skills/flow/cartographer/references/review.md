# Independent design review

Give an independent read-only reviewer only the checks below and paths to the
spec, index, review map, target repo and handoff template. If unavailable,
report `BLOCKED`; never self-approve. Fix violations using the Phase 1 decision
filter, not a new round of approvals. Re-review only when a fix
changes a binding section. After two rounds with findings remaining, stop and
report them to the user.

1. **Simplicity and reviewability:** Flag extra scope, needless decisions or
   exceptions, speculative abstractions, unjustified coupling and tasks with
   no single meaningful review question. Prefer removing surplus rules to
   elaborating them.
2. **Executability:** Using only binding sections, approved spec, cited
   contracts and repo with prerequisites, walk each distinct outcome through
   setup, baseline, edit points and passing checks. Flag missing decisions or proof.
3. **Consistency:** An unspecified case or two valid implementations aren't
   defects. For a missing decision, show what required outcome, safety
   property or cross-task contract could fail. Leave equivalent methods to
   `artificer`.
4. **Coverage:** Map every acceptance criterion, observable constraint and
   preservation rule to a binding rule or direct link and a discriminating check. For weak
   checks, show a violation at the changed boundary that would pass. Require
   distinct required outcomes, not every consequence of a general rule.
   Flag broken links and decisions without a basis.
5. **Fidelity:** Verify paths, symbols and contracts against repo and map;
   reconcile index and handoffs. Dependencies must exist, be necessary and
   acyclic. Focused checks cannot require later work. Verify a resolution for
   each unsafe state and an integration owner for each cross-task contract.
