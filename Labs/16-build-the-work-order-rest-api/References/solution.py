from fastapi import FastAPI

app = FastAPI(title="Facilities")

@app.get("/")
def welcome():
    return {"message": "Work Order API"}

@app.get("/health")
def health():
    return {"status": "healthy"}
from fastapi import HTTPException
from typing import Literal
from pydantic import BaseModel, Field

class NewOrder(BaseModel):
    title: str = Field(min_length=5)
    building_id: int = Field(gt=0)
    priority: Literal["Low","Medium","High","Critical"] = "Medium"

orders = {}

@app.get("/work-orders")
def all_orders():
    return list(orders.values())

@app.get("/work-orders/{order_id}")
def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(404, "Work order not found")
    return orders[order_id]

@app.post("/work-orders", status_code=201)
def create(order: NewOrder):
    key = len(orders) + 1
    orders[key] = dict(id=key, status="Open", **order.model_dump())
    return orders[key]
