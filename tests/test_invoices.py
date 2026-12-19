import pytest


@pytest.fixture()
def customer_id(client):
    response = client.post("/customers", json={"name": "Nikos", "email": "nikos@example.com"})
    return response.json()["id"]


def test_create_invoice(client, customer_id):
    response = client.post(
        "/invoices", json={"customer_id": customer_id, "amount": 120.5, "description": "Website"}
    )
    assert response.status_code == 201
    assert response.json()["amount"] == 120.5


def test_invoice_for_unknown_customer_is_rejected(client):
    response = client.post("/invoices", json={"customer_id": 42, "amount": 10})
    assert response.status_code == 400


def test_negative_amount_is_rejected(client, customer_id):
    response = client.post("/invoices", json={"customer_id": customer_id, "amount": -5})
    assert response.status_code == 422


def test_list_customer_invoices(client, customer_id):
    client.post("/invoices", json={"customer_id": customer_id, "amount": 10})
    client.post("/invoices", json={"customer_id": customer_id, "amount": 20})
    response = client.get(f"/customers/{customer_id}/invoices")
    assert response.status_code == 200
    assert [inv["amount"] for inv in response.json()] == [10, 20]


def test_deleting_customer_removes_their_invoices(client, customer_id):
    invoice_id = client.post("/invoices", json={"customer_id": customer_id, "amount": 10}).json()["id"]
    client.delete(f"/customers/{customer_id}")
    assert client.get(f"/invoices/{invoice_id}").status_code == 404
