def test_create_user(client):
    response = client.post(
        "/users",
        json={"name": "Test", "email": "Test@email.com", "password": "Test123"},
    )

    data = response.json()
    assert response.status_code == 201
    assert data["name"] == "Test"
    assert "password" not in response.json()


def test_get_users(client):
    response = client.get(
        "/users",
    )

    assert response.status_code == 200


def test_get_user(client):
    response = client.post(
        "/users",
        json={"name": "Test", "email": "Test@email.com", "password": "Test123"},
    )

    data = response.json()
    client_user_id = data["id"]

    response = client.get(
        f"/users/{client_user_id}",
    )

    assert response.status_code == 200
    assert data["name"] == "Test"


def test_patch(client):
    response = client.post(
        "/users",
        json={"name": "Test", "email": "Test@email.com", "password": "Test123"},
    )

    data = response.json()
    client_user_id = data["id"]

    response2 = client.patch(
        f"/users/{client_user_id}",
        json={"name": "Test2", "email": "Test@email.com", "password": "Test123"},
    )

    data2 = response2.json()

    assert response.status_code == 201
    assert data2["name"] == "Test2"
