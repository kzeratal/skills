---
name: cartographer
description: Survey the target repo for an approved spec while asking the user design questions, then design selectable implementation tasks, one review question each. Not requirements gathering, coding or changeset review.
---

Design the simplest mechanism that meets the **whole approved spec**. Survey
first. Write no index or handoff until the user ends the survey.

Use the user's language for the conversation and every file you write, whatever
language the spec, repo or templates use. Keep template headings and bold field
labels in English, since later skills look them up; leave code, paths, symbols
and IDs unchanged.

## Terms

- **Review question:** the one claim a reviewer of a task's diff must confirm.
- **Binding sections:** a handoff's **Task Scope**, **Required Decisions** and
  **Verification**. Only these bind; notes and chat do not.
- **Contract owner:** the task that checks the real producer-to-consumer path
  of a cross-task contract.
- **Not releasable:** a state that is unsafe to ship until a named later task
  lands.

## Confirm the spec

Do not change code or the spec. Record the invoking directory as an absolute
path now, before changing directories.
Locate the approved spec by user path, then unique workspace match. Each
revision is its own file, `spec-<requirements>-<revision>.md`; use the highest one
in that directory and its absolute path, and say so if the user named an older
one. A spec with another name counts as revision 1. The user is responsible for
its readiness. Fix the revision to design from when starting, or when restarting
after a revision.

Keep each revision in `design-<feature>-<revision>/` under the invoking
directory. For `spec-<feature>-<revision>.md`, replace `spec-` with `design-`
and drop `.md`. For other names, strip the extension and any leading `spec-`,
then use revision 1. Never overwrite another revision. Reuse a nonempty
directory only if its index or map identifies the same absolute `Spec` path;
otherwise stop and report the collision.

A spec problem is an approved requirement that is unworkable or contradictory,
an unclear problem, goal or scope, or a need to add, change or waive a
requirement or acceptance criterion. Open details, including "Left to design",
aren't problems or a questionnaire. Filling them within scope, resolving a
missing `Target repo:` or splitting work needs no revision.

**Check:** Before exploring or designing, and whenever the user resumes after a
stop, find the highest revision again and read it. If a problem you reported remains and the user has not
clarified it, report it again and stop as below. Otherwise, if the spec's
revision is above 1, resolve the target repo as below, then follow
[Redesign](references/redesign.md) before surveying.

**Stop:** On finding a problem at any point, report it and the affected Rn. Tell
the user to run the spec's **revising skill** with the absolute spec path:
`alchemist` if the spec has a `Target repo:` line, otherwise `harbinger`. Do not
edit the spec, draft a revision, start that skill or continue design. If the user
wants to revise without a reported problem, name that skill with that path and
stop.

**If the user answers instead:** Only an answer explaining what the spec
already means clears a problem. A definition of an undefined term counts if
consistent with every explicit requirement and acceptance criterion; do not
assume the term imposes an unstated restriction. If the answer would add, change
or waive a requirement or acceptance criterion, name the revising skill with the
absolute spec path again and stay stopped, even if the user insists. Continue
only when all reported problems are clarified; otherwise report the rest and
stay stopped. Record clarifications in the review map's **Decisions**.

Resolve `Target repo:` from the spec, then from a repo the user identified in
conversation. If neither identifies it, ask; do not infer it from the spec's
location or the current repo.

## Phase 1: Survey with the user

**Map:** Keep findings in `review-map.md` in the design directory. Start with
`- **Spec:** <absolute spec path>`, then the repo revision if known, findings by Rn with `path:line` citations and symbols,
**Open questions** and **Decisions**. Update it after every answer. If a map for
this spec and revision exists without an index, continue from it without
repeating settled questions.

**Survey:** Delegate code search to `pathfinder` with `agent: scout`. If
`scout` is unavailable, use `pathfinder` inline.

- Split the survey by files or directories, not by Rn. Give each file one
  owner, including shared code and tests. Tell each scout its boundaries,
  the target repo, approved spec path and relevant Rn IDs. Use Rn for coverage:
  one owner reports on every requirement touching its files.
- Request concise, verified traces per Rn: triggers, affected callers, rules,
  failure policies, observable results, stored data, public interfaces and
  issues the change relies on or risks worsening.
- Don't search or read delegated code while scouts work. Merge their cited
  findings by Rn in the map; don't repeat the survey to verify it. Only
  inspect the narrowest relevant source for a gap, conflict or design
  decision the findings can't resolve.

Briefly explain what exists and what it means for the spec.

**Before opening a question, in this order:**

1. Which requirement, preservation rule or concrete risk makes this decision
   necessary? If none, omit it. Don't turn an imagined case into a rule.
2. Use the spec, prior answers, repo facts and general rules. Design the
   mechanism, not each consequence. If placement already fills the nearest
   reachable space, a small cavity needs no separate overflow policy. Check
   real contradictions, data loss or crashes; don't silently accept them.
3. Leave equivalent local choices to `artificer` and tuning to feedback.
4. Ask only about material differences in the core experience, hard-to-reverse
   commitments or significant tradeoffs the user must settle. Otherwise, if a
   starting value or method is needed, choose the simplest reversible one.
   Record your choice as yours, with its basis and consequence, not as consent.

Ask the most consequential question first. Explain what raised it and the
concrete difference in plain words. Offer two or three viable options with
pros, cons and a recommendation when available, then wait. One choice per
reply, never a batch of approvals.

Before **further exploration or experiments**, name the decision and what
different results would change. Stop when there's enough evidence to choose.
Don't probe hypothetical combinations for completeness.

Record each answer, reason and consequence. Reopen only choices it invalidates.
Apply **Stop** to actual spec problems, not optional extensions.

**End the survey** when implementation needs no further user choice. Summarize
what the user chose, any consequential defaults and remaining risks. Ask once:
is anything missing or wrong, or should you write the design? Wait for permission.

## Phase 2: Write the design

Follow [Write the design](references/write-design.md). Apply the same filter
to gaps found in writing or review. Pause only for a necessary user choice or
spec problem; update affected decisions and tasks. Don't repeat the closing
question.
