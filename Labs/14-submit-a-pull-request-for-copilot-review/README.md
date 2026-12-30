# Lab 14 — Submit a Pull Request for Copilot Review

**CBRE · AI Engineering Full Stack** · Module 03 · Slide 22 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will publish a tested feature branch in your own learner repository and assess review feedback.

## Topic overview

A pull request compares a branch with its base. Copilot comments are suggestions. A human reviewer decides whether to approve.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Open your own training repository in VS Code with Git and GitHub Copilot signed in. Work on a learner branch.
- Complete Labs 10–13 in your own writable course copy.

## Business scenario

The help desk needs evidence that urgent routing works and that the summary change preserves earlier behavior.

## Detailed steps

### Step 1 — Check the target

At the repository root run `git remote -v`, `git branch --show-current` and `git status --short`. Confirm your learner repository and feature/orders branch. Stop if the remote targets the shared course repository.

### Step 2 — Test and stage

In practice run `python -m pytest -q`. Record the result. In Source Control stage only practice Python files and instructions, skill, prompt and reviewer files you authored. Inspect `git diff --cached`. Exclude secrets and generated files.

### Step 3 — Publish the branch

Run `git commit -m "Route urgent orders and expose summary"` then `git push -u origin feature/orders`. Open your own GitHub repository → Pull requests → New pull request. Choose your own default branch as base and feature/orders as compare.

### Step 4 — Request feedback

Paste the completed template below into the description. Create the pull request. Under Reviewers request Copilot if enabled. Inspect each recommendation against the requirement. Record an accept or reject decision with a reason.

### Step 5 — Close the loop

If a fix is needed, add a test, rerun pytest, stage the relevant files, commit and push. Check Files changed and record the PR URL. Leave it open for human review.

### Check your work

The PR contains the intended feature, test evidence and your assessment of the review.

**If you get stuck.** If review is unavailable use the Lab 13 reviewer on the diff and label that feedback as a local review. If no comments appear, inspect the empty case yourself.

## Conclusion

You can now publish a tested feature branch in your own learner repository and assess review feedback.

## Reference links

- [pr-template.md](References/pr-template.md)
- [Further reading](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)
