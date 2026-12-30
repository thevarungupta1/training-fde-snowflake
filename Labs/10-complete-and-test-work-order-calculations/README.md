# Lab 10 — Complete and Test Work Order Calculations

**CBRE · AI Engineering Full Stack** · Module 03 · Slide 9 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will complete a cost function and reproduce an SLA boundary error with pytest.

## Topic overview

Inline suggestions complete nearby code. Ask can explain a function before you edit it. A failing test gives the assistant a concrete counterexample.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Open your own training repository in VS Code with Git and GitHub Copilot signed in. Work on a learner branch.

## Business scenario

A repair is late only after 24 hours. The dashboard currently marks a repair late at exactly 24 hours.

## Detailed steps

### Step 1 — Start a feature branch

From your clean learner repository root run `git switch -c feature/orders`. Create a folder named `practice` at the root. Copy [service.py](References/service.py) and [test_service.py](References/test_service.py) into it. In the terminal run `cd practice` then `python -m pytest -q`. Expect two failures.

### Step 2 — Explain the boundary

Select `overdue` and open Chat → Ask. Enter “Trace 23, 24 and 25 hours against a target of 24. Which result breaks our rule?” Check the comparison yourself.

### Step 3 — Complete the calculation

Remove the placeholder exception. Type `return sum(` below the comment and inspect the inline completion. Press Tab only if open orders are excluded and null costs are handled. Otherwise press Esc and refine the comment.

### Step 4 — Fix and extend the tests

Change the boundary comparison. Ask Chat to “Add a pytest case for 23 hours and a completed repair with zero cost.” Review the diff and run `python -m pytest -q`. Save your changes for Lab 11.

### Check your work

All tests pass. Explain why the expected total is ₹900 rather than ₹1,300.

**If you get stuck.** Check you are inside practice. Compare the two functions with [solution.py](References/solution.py).

## Conclusion

You can now complete a cost function and reproduce an SLA boundary error with pytest.

## Reference links

- [service.py](References/service.py)
- [test_service.py](References/test_service.py)
- [solution.py](References/solution.py)
- [Further reading](https://code.visualstudio.com/docs/agents/guides/prompt-examples)
- [requirements.txt](References/requirements.txt)
