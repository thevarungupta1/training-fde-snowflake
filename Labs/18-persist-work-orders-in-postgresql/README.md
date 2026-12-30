# Lab 18 — Persist Work Orders in PostgreSQL

**CBRE · AI Engineering Full Stack** · Module 04 · Slide 19 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will connect the REST API to PostgreSQL and prove a repair survives an API restart.

## Topic overview

SQLAlchemy maps Ticket to work_orders. The asyncpg driver carries queries. A shared engine manages a pool while each request gets its own session. The vector extension prepares the database for Module 06.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use VS Code and the course Python environment. Run commands in this lab’s References directory.
- Docker Compose with a private learner workspace and free port 55432.

## Business scenario

After a server restart the dispatcher lost an open repair. Preserve the Lab 16 API contract while replacing the dictionary.

## Detailed steps

### Step 1 — Start the isolated database

Check Docker is running and LAB_PASSWORD is set as described in setup. Run `docker compose up -d` then `docker compose exec db pg_isready -U learner -d facilities`. Wait for accepting connections.

### Step 2 — Initialize the schema

Open database.py. Identify the mapped attributes, five pooled connections and two overflow slots. Run `python database.py`. Verify with `docker compose exec db psql -U learner -d facilities -c "SELECT extversion FROM pg_extension WHERE extname='vector';"`.

### Step 3 — Replace the dictionary

Copy starter.py to main.py. Keep its request model. Copy the imports and session provider below the model from solution.py. Implement each handler using the corresponding block there. Trace add → commit, scalars → all and get → 404.

### Step 4 — Submit a repair

Run `python -m uvicorn main:app --reload`. Open http://127.0.0.1:8000/docs. Expand a route and select **Try it out → Execute**. Stop with Ctrl+C when finished. Use the Lab 16 payload {"title":"AC failure","building_id":12,"priority":"High"} and record the generated ID before stopping.

### Step 5 — Prove persistence

Restart Uvicorn. Fetch the ID and compare title and priority. Run `docker compose exec db psql -U learner -d facilities -c "SELECT * FROM work_orders ORDER BY id DESC LIMIT 3;"`. Stop Uvicorn. Leave the database for Module 06 or pause it with `docker compose stop`.

### Check your work

The original ID and Open status survive restart. Verify SQL and HTTP return the same row.

**If you get stuck.** Check port 55432 and the original password. Changing the environment variable does not reset a populated volume. Run `docker compose logs db` and preserve the volume.

## Conclusion

You can now connect the REST API to PostgreSQL and prove a repair survives an API restart.

## Reference links

- [compose.yaml](References/compose.yaml)
- [database.py](References/database.py)
- [starter.py](References/starter.py)
- [solution.py](References/solution.py)
- [Further reading](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
