---
name: sharpen
description: Update an existing Agent Skill to meet user requirements, then prune instructions that do not improve agent behavior. Use when asked to revise or sharpen a skill, or to trim an existing skill without changing its behavior.
---

1. **Apply the requirement.** Read the canonical `SKILL.md`, relevant references, and examples or failures. For prune-only requests, preserve intended behavior. Ask one question at a time with a recommendation only when evidence cannot settle a material choice.
2. **Prune for the model that runs the skill.** Merge overlapping instructions into one concise rule per behavior. Cut obsolete text and redundant examples. Preserve triggers, actions, and verification. If the runtime model has missed a condition, keep it explicit even if the editor finds it obvious.
3. **Verify after pruning.** Check the requested behavior and a nearby case that should stay unchanged. Replay relevant failures on the target model and effort when available. Run the repository's targeted check if present. Distinguish live results from walkthroughs.
