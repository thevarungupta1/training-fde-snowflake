# Lab 19 — Test the Work Order API with pytest

**CBRE · AI Engineering Full Stack** · Module 04 · Slide 22 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will check six API behaviors with a fresh database per test.

## Topic overview

TestClient exercises the routes. A dependency override substitutes in-memory SQLite. These tests verify API behavior. PostgreSQL and pgvector integration remain separate Lab 18 checks.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use VS Code and the course Python environment. Run commands in this lab’s References directory.

## Business scenario

A release changed the priority rules. The team wants fast tests that leave existing repairs untouched.

## Detailed steps

### Step 1 — Inspect isolation

Read conftest.py. Locate the session override and teardown. The local database module uses a placeholder for its unused PostgreSQL engine. No live database is needed.

### Step 2 — Start with one test

Copy starter.py to test_api.py and run `python -m pytest -q` in this References folder. Expect one passing health test.

### Step 3 — Exercise success

Add test_create, test_list and test_get using solution.py for guidance. Create records inside each test. Use the ID returned by POST. Run `python -m pytest -v`.

### Step 4 — Cover errors

Ask Copilot to add a missing ID case and an invalid priority case. Verify 404 and 422 independently. Run the suite twice. Temporarily change 422 to 400, observe the failure and restore it.

### Check your work

Each complete run reports six passing tests. Explain why one test cannot use an ID from another.

**If you get stuck.** Check the filename begins with test_. Copy solution.py to test_api.py to restore all six tests.

## Conclusion

You can now check six API behaviors with a fresh database per test.

## Reference links

- [main.py](References/main.py)
- [database.py](References/database.py)
- [conftest.py](References/conftest.py)
- [starter.py](References/starter.py)
- [solution.py](References/solution.py)
- [Further reading](https://fastapi.tiangolo.com/tutorial/testing/)
