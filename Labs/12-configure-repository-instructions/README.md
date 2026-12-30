# Lab 12 — Configure Repository Instructions

**CBRE · AI Engineering Full Stack** · Module 03 · Slide 16 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will apply repository and file-specific instructions and verify the result in a new chat.

## Topic overview

Persistent instructions supply shared conventions. A path pattern narrows Python guidance. Tests and review determine whether the implementation actually follows the rules.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Open your own training repository in VS Code with Git and GitHub Copilot signed in. Work on a learner branch.

## Business scenario

Two engineers have implemented different escalation rules. The team wants one place for business logic and repeatable tests.

## Detailed steps

### Step 1 — Set the repository rules

At your learner repository root create `.github/copilot-instructions.md`. Copy the matching example below. Add one rule requiring whole rupees for work-order costs.

### Step 2 — Configure agent guidance

Copy AGENTS.md to the root. If a file exists, merge only compatible exercise guidance. Copy python.instructions.md to `.github/instructions/python.instructions.md`. Inspect the applyTo pattern.

### Step 3 — Check scope

Start a fresh chat. Attach practice/service.py and ask “Which project rules apply here? Propose an is_urgent(order) helper that reuses queue.” Review instruction references if displayed. Compare with asking about a Markdown file.

### Step 4 — Verify behavior

Apply the helper and tests for High and Low. Inspect the file locations, type hints and test assertions. Run `python -m pytest -q` inside practice.

### Check your work

The helper returns True for High and False for Low. Tests pass. Record one rule Copilot followed and one you checked manually.

**If you get stuck.** Open the repository root as the workspace. Check spelling and the glob. If instructions are disabled, attach the files explicitly and record the difference.

## Conclusion

You can now apply repository and file-specific instructions and verify the result in a new chat.

## Reference links

- [copilot-instructions.md](References/copilot-instructions.md)
- [AGENTS.md](References/AGENTS.md)
- [python.instructions.md](References/python.instructions.md)
- [Further reading](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
