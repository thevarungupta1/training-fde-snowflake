order = {"title":"AC failure","building_id":12,"priority":"High"}

def test_health(client):
    assert client.get("/health").json() == {"status":"healthy"}

def test_create(client):
    result = client.post("/work-orders",json=order)
    assert result.status_code == 201
    assert result.json()["status"] == "Open"

def test_list(client):
    assert client.get("/work-orders").json() == []
    client.post("/work-orders",json=order)
    assert len(client.get("/work-orders").json()) == 1

def test_get(client):
    created = client.post("/work-orders",json=order).json()
    response = client.get(f"/work-orders/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created

def test_missing(client):
    assert client.get("/work-orders/9999").status_code == 404

def test_invalid(client):
    assert client.post("/work-orders",json=dict(order,priority="Emergency")).status_code == 422
