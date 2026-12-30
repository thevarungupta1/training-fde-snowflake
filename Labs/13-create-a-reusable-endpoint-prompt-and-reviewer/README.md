# Lab 13 — Create a Reusable Endpoint Prompt and Reviewer

**CBRE · AI Engineering Full Stack** · Module 03 · Slide 19 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will package a repeatable endpoint task and use a read-only reviewer.

## Topic overview

A prompt or skill describes a repeatable task. A custom agent defines a role and the tools available to it.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Open your own training repository in VS Code with Git and GitHub Copilot signed in. Work on a learner branch.

## Business scenario

The dashboard needs counts of all tickets and urgent tickets. A reviewer wants proof that an empty queue is handled.

## Detailed steps

### Step 1 — Prepare the API

Copy starter.py to practice/main.py. Confirm that the two sample orders are High and Medium. Predict both counts.

### Step 2 — Create the reusable task

Save add-endpoint.prompt.md under `.github/prompts/` and SKILL.md under `.github/skills/add-endpoint/`. Use the skill in current Copilot sessions. The prompt file is for compatible legacy Local sessions.

### Step 3 — Generate the change

Start Chat in Agent. Type `/add-endpoint` and select the skill. If unavailable, attach SKILL.md and ask to execute its instructions. Check that the route reuses queue and the empty test restores the original list.

### Step 4 — Review independently

Copy reviewer.agent.md to `.github/agents/`. Select Facilities Reviewer in a new chat and attach both changed files. Ask for a boundary-case review. Evaluate its findings, then run `python -m pytest -q` in practice.

### Check your work

The two sample tickets produce total 2 and urgent 1. The empty collection returns both counts as zero.

**If you get stuck.** Compare practice/main.py and test_summary.py with the completed files below. If custom agents are restricted, run the review prompt in Ask.

## Conclusion

You can now package a repeatable endpoint task and use a read-only reviewer.

## Reference links

- [starter.py](References/starter.py)
- [main.py](References/main.py)
- [test_summary.py](References/test_summary.py)
- [add-endpoint.prompt.md](References/add-endpoint.prompt.md)
- [SKILL.md](References/SKILL.md)
- [reviewer.agent.md](References/reviewer.agent.md)
- [Further reading](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
