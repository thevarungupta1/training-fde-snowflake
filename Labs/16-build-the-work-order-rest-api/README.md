# Lab 16 — Build the Work Order REST API

**CBRE · AI Engineering Full Stack** · Module 04 · Slide 11 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will create, list and retrieve repairs while distinguishing validation failures from missing data.

## Topic overview

Pydantic checks the body before the handler runs. A path parameter identifies a resource. A valid integer can still refer to a missing record.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use VS Code and the course Python environment. Run commands in this lab’s References directory.

## Business scenario

Building 12 reports a cooling failure. The dispatcher needs a new ID and an Open status.

## Detailed steps

### Step 1 — Prepare the model

Copy starter.py to main.py. Inspect NewOrder. Predict the response for a title of AC, building 0 and priority Emergency. Add `orders = {}` below the model.

### Step 2 — Implement reads

Use the GET handlers in solution.py as a guide. Return `list(orders.values())` for /work-orders. For /work-orders/{order_id} accept an integer, look up the key and raise HTTPException(404, "Work order not found") if absent.

### Step 3 — Create an order

Add the POST handler from solution.py. Inspect the server-assigned id and status. Run `python -m uvicorn main:app --reload`. Open http://127.0.0.1:8000/docs. Expand a route and select **Try it out → Execute**. Stop with Ctrl+C when finished.

### Step 4 — Check the contract

Before stopping, submit request.json in POST. Copy the returned ID into GET by ID and verify the list contains it. Try 9999, then submit the three invalid fields individually. Reload the server and inspect the list again.

### Check your work

Valid creation returns 201, reads return 200, missing records return 404 and invalid bodies return 422. In-memory data disappears after restart.

**If you get stuck.** Save all code before creating records because reload clears memory. Use solution.py as main.py to recover.

## Conclusion

You can now create, list and retrieve repairs while distinguishing validation failures from missing data.

## Reference links

- [starter.py](References/starter.py)
- [solution.py](References/solution.py)
- [request.json](References/request.json)
- [Further reading](https://fastapi.tiangolo.com/tutorial/)
