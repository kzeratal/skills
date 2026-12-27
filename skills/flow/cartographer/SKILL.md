---
name: cartographer
description: Survey the target repo for an approved spec while asking the user design questions, then design selectable implementation tasks, one review question each. Not requirements gathering, coding or changeset review.
---

Work in two phases: survey the repo and settle choices with the user, then write
the design. Write no index or handoff until the user ends the survey.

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
output path now; write all outputs there even after changing directories.
Locate the approved spec by user path, then unique workspace match. Each
revision is its own file, `spec-<requirements>-<revision>.md`; use the highest one
in that directory and its absolute path, and say so if the user named an older
one. A spec with another name counts as revision 1. The user is responsible for
its readiness. Fix the revision to design from when starting, or when restarting
after a revision.

A spec problem is an approved requirement that is unworkable or contradictory,
an unclear problem, goal or scope, or a need to add, change or waive a
requirement or acceptance criterion. Open details of how it works, such as
limits, timings and failures, are not problems, whether or not the spec lists
them under "Left to design": settle them with the user in Phase 1. Filling one
in within the approved scope does not change a requirement. A missing
`Target repo:` is not a problem either. Splitting alone needs no revision.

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

**Map:** Keep findings in `design/review-map.md` in the output path. If
`design.md` or `design/` there belongs to another feature, use an unused
`<stem>.md` and `<stem>/` for the whole design instead. Start the map with
`- **Spec:** <absolute spec path>`, then the repo revision if known, findings by Rn with `path:line` citations and symbols,
**Open questions** and **Decisions**. Update it after every answer. If a map for
this spec and revision exists without an index, continue from it without
repeating settled questions.

**First pass:** From the spec, list its open details as open questions, and what
the design needs to know about the repo. Delegate that exploration to a
read-only subagent using the `pathfinder` skill. Give it the target repo,
approved spec path and relevant Rn IDs. Request a concise Cartographer handoff tracing each Rn's triggers, callers,
decisions, failure policies and observable results. Include affected callers,
stored data, public interfaces and existing issues the design may rely on or
worsen. If delegation is unavailable, use `pathfinder` inline. Verify what you
rely on, then tell the user briefly what exists today and what it means for the
spec.

**Then repeat until no question is open and the user has agreed to every
decision:**

1. Pick the open question affecting the most other decisions.
2. Read the code it depends on until the options are concrete, using
   `pathfinder` again for wide searches. If the spec, conversation or a repo fact
   answers it, record that and pick the next. An existing repo pattern is a
   reason to recommend an option, not an answer.
3. Ask as below, then wait.
4. Record the answer, reason and consequence. Look at the repo again for what it
   opens, closes or contradicts, and update the open questions. If it undermines
   an earlier answer, say so and ask that one again.

**Ask the user** about every design decision, in one of two ways, one question
per reply:

- **Choice:** when the options differ in something they would care about: visible
  behavior within the spec, compatibility, stored data, new dependencies, cost,
  risk, or how the work is split and released. Say what you found in the repo
  that raises it, explain it in plain words, give two or three concrete options
  with pros and cons, and recommend one.
- **Agreement:** for decisions you made yourself, such as approach, edit points,
  interfaces and data flow, and for open details with a clear default. List up
  to five related ones, each with your choice, the reason and its main downside
  in plain words, then ask whether they agree. Turn each one they reject or
  doubt into a **Choice** question.

Mark a decision agreed only after the user says so; silence or an answer to
something else doesn't count. Don't ask about what `artificer` decides, such as
private helpers. If an answer would add, change or waive a requirement or
acceptance criterion, follow **Stop** above.

**End the survey:** Summarize the agreed decisions and remaining risks. Ask one
question: is anything missing or wrong, or should you write the design? Go on
only when the user says to.

## Phase 2: Write the design

Follow [Write the design](references/write-design.md). Use only agreed decisions.
If designing or reviewing needs a new or changed one, stop writing, ask about it
as in Phase 1, then update everything it affects. Don't repeat the end-of-survey
question.
