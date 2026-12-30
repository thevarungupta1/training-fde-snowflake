order = {"title":"AC failure","building_id":12,"priority":"High"}

def test_health(client):
    assert client.get("/health").json() == {"status":"healthy"}
