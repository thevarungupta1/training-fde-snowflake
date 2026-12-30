from typing import Literal
from pydantic import BaseModel

class Order(BaseModel):
    title: str
    priority: Literal["Low", "Medium", "High", "Critical"] = "Medium"
