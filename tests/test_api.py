from app import app


def test_get_inventory_returns_list():
    client = app.test_client()
    response = client.get("/inventory")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)
