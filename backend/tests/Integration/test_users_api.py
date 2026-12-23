def test_create_user(client):
    response = client.post(
        "/users",
        json={"name": "Test", "email": "Test@email.com", "password": "Test123"},
    )

    data = response.json()
    assert response.status_code == 201
    assert data["name"] == "Test"
    assert "password" not in response.json()
