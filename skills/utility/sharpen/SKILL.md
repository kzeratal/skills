---
name: sharpen
description: Update an existing Agent Skill to meet user requirements, then prune instructions that do not improve agent behavior. Use when asked to revise or sharpen a skill, or to trim an existing skill without changing its behavior.
---

1. **Change the skill to meet the requirement.** Read the canonical `SKILL.md`, relevant references, and any examples or failures that explain the request. Apply clear requirements directly. If a decision would materially change behavior and available evidence cannot settle it, ask one question at a time with a recommended answer. For a prune-only request, treat current intended behavior as the requirement and skip the behavior change.
2. **Sharpen the edited skill.** Delete text that no longer applies, repeats another rule, or states what an agent can already infer. For each candidate deletion, ask: would removing it change when the skill triggers, what the agent does, or how it verifies success? If yes, keep or tighten it unless the requirement makes that behavior obsolete. Keep examples that resolve a real ambiguity; cut examples that only repeat the rule.
3. **Verify after pruning.** Check a concrete case for the requested behavior and one nearby case that should stay unchanged. Run the repository's targeted skill check if available. Report whether verification was a walkthrough or a live invocation.
