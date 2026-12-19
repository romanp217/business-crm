def make_customer(client, **overrides):
    payload = {"name": "Maria Papadopoulou", "email": "maria@example.com", "phone": "+30 2310 000000"}
    payload.update(overrides)
    return client.post("/customers", json=payload)


def test_create_and_get_customer(client):
    response = make_customer(client)
    assert response.status_code == 201
    customer = response.json()
    assert customer["id"] == 1

    response = client.get(f"/customers/{customer['id']}")
    assert response.status_code == 200
    assert response.json()["email"] == "maria@example.com"


def test_duplicate_email_is_rejected(client):
    make_customer(client)
    response = make_customer(client, name="Someone Else")
    assert response.status_code == 409


def test_invalid_email_is_rejected(client):
    response = make_customer(client, email="not-an-email")
    assert response.status_code == 422


def test_update_customer(client):
    customer_id = make_customer(client).json()["id"]
    response = client.patch(f"/customers/{customer_id}", json={"phone": "+30 6900 000000"})
    assert response.status_code == 200
    assert response.json()["phone"] == "+30 6900 000000"
    assert response.json()["name"] == "Maria Papadopoulou"


def test_delete_customer(client):
    customer_id = make_customer(client).json()["id"]
    assert client.delete(f"/customers/{customer_id}").status_code == 204
    assert client.get(f"/customers/{customer_id}").status_code == 404


def test_missing_customer_returns_404(client):
    assert client.get("/customers/999").status_code == 404
