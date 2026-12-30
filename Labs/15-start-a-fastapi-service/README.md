# Lab 15 — Start a FastAPI Service

**CBRE · AI Engineering Full Stack** · Module 04 · Slide 7 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will serve a welcome message and verify application health through Swagger UI.

## Topic overview

Uvicorn imports the app object from main.py. FastAPI maps a method and path to a Python function. A dictionary becomes a JSON response.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use VS Code and the course Python environment. Run commands in this lab’s References directory.

## Business scenario

A facilities dashboard needs a quick way to check whether the service is reachable.

## Detailed steps

### Step 1 — Create the application

Open this References folder in the terminal. Run `python -c "import fastapi, uvicorn"`. Copy starter.py to main.py and open it. Confirm that app is a FastAPI instance.

### Step 2 — Add a route

Below app, type the following and save.

```python
@app.get("/")
def welcome():
    return {"message": "Work Order API"}
```

### Step 3 — Implement health

Add a second function named health mapped to GET /health returning `{"status":"healthy"}`. Use Copilot to explain how the decorator connects the path to the function.

### Step 4 — Exercise both routes

Run `python -m uvicorn main:app --reload`. Open http://127.0.0.1:8000/docs. Expand a route and select **Try it out → Execute**. Stop with Ctrl+C when finished. Record the status and JSON for both routes before stopping.

### Check your work

Both requests return 200. Open /missing to check that an unknown route returns 404.

**If you get stuck.** If Uvicorn cannot import main, confirm that main.py is in your terminal directory. Compare with solution.py.

## Conclusion

You can now serve a welcome message and verify application health through Swagger UI.

## Reference links

- [starter.py](References/starter.py)
- [solution.py](References/solution.py)
- [Further reading](https://fastapi.tiangolo.com/tutorial/)
