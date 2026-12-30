from fastapi import FastAPI
from models import Order
from service import queue

app = FastAPI()
orders = [Order(title="Lift", priority="High"), Order(title="Desk")]

@app.get("/work-orders/summary")
def summary():
    return {"total": len(orders), "urgent": sum(queue(o) == "urgent" for o in orders)}
