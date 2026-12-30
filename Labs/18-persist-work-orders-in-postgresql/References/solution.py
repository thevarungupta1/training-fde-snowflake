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

from fastapi import Depends
from database import Session, Ticket, select

async def session():
    async with Session() as db:
        yield db

@app.post("/work-orders",status_code=201)
async def create(order: NewOrder, db=Depends(session)):
    ticket = Ticket(**order.model_dump())
    db.add(ticket)
    await db.commit()
    return ticket

@app.get("/work-orders")
async def all_orders(db=Depends(session)):
    return (await db.scalars(select(Ticket).order_by(Ticket.id))).all()

@app.get("/work-orders/{order_id}")
async def get_order(order_id:int, db=Depends(session)):
    ticket = await db.get(Ticket, order_id)
    if ticket is None:
        raise HTTPException(404,"Work order not found")
    return ticket
