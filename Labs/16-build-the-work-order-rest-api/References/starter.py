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
