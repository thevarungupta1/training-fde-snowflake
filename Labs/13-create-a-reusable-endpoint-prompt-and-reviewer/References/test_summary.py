from fastapi.testclient import TestClient
from main import app, orders

def test_summary():
    assert TestClient(app).get("/work-orders/summary").json() == {"total":2,"urgent":1}

def test_empty(monkeypatch):
    monkeypatch.setattr("main.orders", [])
    assert TestClient(app).get("/work-orders/summary").json() == {"total":0,"urgent":0}
