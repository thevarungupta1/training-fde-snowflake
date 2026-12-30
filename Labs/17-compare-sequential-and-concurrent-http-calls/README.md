# Lab 17 — Compare Sequential and Concurrent HTTP Calls

**CBRE · AI Engineering Full Stack** · Module 04 · Slide 15 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will time two independent HTTP requests and confirm both approaches return the same data.

## Topic overview

Awaiting each lookup before starting the next adds their waits. asyncio.gather schedules both. HTTPX ASGITransport calls the two FastAPI routes in process, so no extra ports are needed.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use VS Code and the course Python environment. Run commands in this lab’s References directory.

## Business scenario

A dispatcher needs a vendor and an asset record before assigning a repair. Neither lookup depends on the other.

## Detailed steps

### Step 1 — Inspect the mock services

Open starter.py. Locate /vendor and /equipment. Predict elapsed time for 2 and 3 second waits. Run `python starter.py` to capture the baseline.

### Step 2 — Overlap the waits

Replace the second results assignment in the else block with `results = await asyncio.gather(client.get("/vendor"), client.get("/equipment"))`. Change the second mode label to concurrent.

### Step 3 — Measure

Run `python starter.py` twice. Record elapsed seconds and confirm both JSON payloads match. Compute 100 × (sequential − concurrent) / sequential.

### Step 4 — Change one assumption

Change the vendor delay to one second and predict the new times before rerunning. Explain why an equipment lookup requiring the vendor ID would have to wait.

### Check your work

Initial timings should be close to 5 and 3 seconds. Record observed timings and both service values.

**If you get stuck.** Use asyncio.sleep inside async routes. Compare with solution.py if both runs still take five seconds.

## Conclusion

You can now time two independent HTTP requests and confirm both approaches return the same data.

## Reference links

- [starter.py](References/starter.py)
- [solution.py](References/solution.py)
- [Further reading](https://www.python-httpx.org/async/)
