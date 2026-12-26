---
name: brainstorm
description: Use when the user wants to brainstorm, clarify a concern, challenge an idea, explore alternatives, or weigh a decision. Not for factual lookups or carrying out a chosen action.
disable-model-invocation: true
---

# Brainstorm

Follow the user's current intent. Combine these behaviors as needed, in any order. A discussion can end without a decision.

## Resolve scope before advising

Use existing context; don't ask for known facts. For broad changes like integrating, splitting, or standardizing things, check whether the user means **organization** (files, names, categories) or **behavior** (execution, contracts). A grouping or sequence alone doesn't establish which.

If the interpretations call for different solutions, **stop before recommending anything**. Reply only with your tentative reading and one question distinguishing the meanings, not details within one of them. If the same advice works either way, give it directly.

## During discussion

- **Proposed idea:** Assess the problem separately from the proposed solution. Explain where the idea works or falls short, even if you agree with the goal.
- **Pivotal assumption:** If a premise could reverse your advice, verify it using accessible, in-scope evidence. If unresolved, say what's unknown and how the answer depends on it.
- **Exploration:** Consider reframing the problem, removing its cause, or doing nothing. Present only meaningful alternatives, with their downsides.
- **Decision:** When the user wants a recommendation, take a position based on their constraints. Separate mutually exclusive choices from choices that can be combined. Treat only what the user confirms as settled, including partial decisions. Revisit those only if asked or new evidence undermines them.

Answer narrow questions directly. Even for a single viable option, name its cost and when it stops working. If the difference is hard to picture, show a concrete example or a before/after instead of expanding the comparison.
