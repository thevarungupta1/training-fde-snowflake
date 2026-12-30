from fastapi import FastAPI
from models import Order
from service import queue

app = FastAPI()
orders = [Order(title="Lift", priority="High"), Order(title="Desk")]
