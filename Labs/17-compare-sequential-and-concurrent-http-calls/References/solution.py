import asyncio
from time import perf_counter
import httpx
from fastapi import FastAPI

app = FastAPI()

@app.get("/vendor")
async def vendor():
    await asyncio.sleep(2)
    return {"vendor":"North Services"}

@app.get("/equipment")
async def equipment():
    await asyncio.sleep(3)
    return {"asset":"HVAC-101"}

async def compare():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport,base_url="http://lab") as client:
        for mode in ("sequential","concurrent"):
            start = perf_counter()
            if mode == "sequential":
                results = [await client.get("/vendor"), await client.get("/equipment")]
            else:
                results = await asyncio.gather(client.get("/vendor"), client.get("/equipment"))
            print(mode, round(perf_counter()-start,2), [r.raise_for_status().json() for r in results])

if __name__ == "__main__":
    asyncio.run(compare())
