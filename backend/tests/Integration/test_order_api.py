def test_def_create_order(client):
    response = client.post(
        "/users",
        json={"name": "Test", "email": "Test@email.com", "password": "Test123"},
    )

    data = response.json()
    assert response.status_code == 201
    assert data["name"] == "Test"
    assert "password" not in response.json()
    token = data["token"]

    response = client.post(
        "/orders",
        json={"items": [{"item_id": 1, "quantity": 2}]},
        headers={"Authorization": f"Bearer {token}"},
    )
