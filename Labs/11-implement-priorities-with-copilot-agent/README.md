# Lab 11 — Implement Priorities with Copilot Agent

**CBRE · AI Engineering Full Stack** · Module 03 · Slide 13 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will review a multi-file change and verify priority routing.

## Topic overview

A plan identifies files and tests. Agent can edit multiple files and request tool permissions. A chat checkpoint can undo an experiment while a Git commit records a durable baseline.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Open your own training repository in VS Code with Git and GitHub Copilot signed in. Work on a learner branch.

## Business scenario

The help desk routes High and Critical requests to the urgent queue. Existing tickets without priority must still work.

## Detailed steps

### Step 1 — Record a baseline

Use the Lab 10 practice folder. From the repo root run `git add practice/service.py practice/test_service.py` and `git commit -m "Verify work order costs and SLA"`. Run the existing tests inside practice.

### Step 2 — Plan the change

Open Chat and select an available model within your usage allowance. Use `/plan` with [task.txt](References/task.txt). Confirm that the plan touches only the three requested files.

### Step 3 — Implement and inspect

Select Agent. Attach the task and practice folder. Ask it to implement the plan. Read each requested command before allowing it. Reject installs, pushes or edits outside practice. Inspect new files in Source Control as well as tracked changes in `git diff`.

### Step 4 — Exercise the checkpoint

In a fresh turn ask for a temporary comment in models.py. Restore that turn’s checkpoint if available, or remove just the comment manually. Run `python -m pytest -q` inside practice. Keep the feature edits.

### Check your work

All four levels route correctly, omitted priority defaults to Medium, and Emergency raises validation error. Earlier tests still pass.

**If you get stuck.** For recovery copy the three Python files from References into practice after saving your attempts. Keep test_service.py.

## Conclusion

You can now review a multi-file change and verify priority routing.

## Reference links

- [task.txt](References/task.txt)
- [models.py](References/models.py)
- [service.py](References/service.py)
- [test_priority.py](References/test_priority.py)
- [Further reading](https://code.visualstudio.com/docs/agents/guides/prompt-examples)
