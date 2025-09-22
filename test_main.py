from fastapi.testclient import TestClient
from main import api, tickets

client = TestClient(api)

def test_index():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Welcome to the Ticket Booking System"}

def test_add_ticket():
    tickets.clear()
    ticket_data = {
        "id": 1,
        "flight_name": "Airbus 320",
        "flight_date": "2025-10-15",
        "flight_time": "14:30",
        "destination": "Paris"
    }
    response = client.post("/ticket", json=ticket_data)
    assert response.status_code == 200
    assert response.json() == ticket_data

def test_get_tickets():
    response = client.get("/ticket")
    assert response.status_code == 200
    assert len(response.json()) == 1

def test_update_ticket():
    updated_data = {
        "id": 1,
        "flight_name": "Boeing 737",
        "flight_date": "2025-11-15",
        "flight_time": "15:30",
        "destination": "London"
    }
    response = client.put("/ticket/1", json=updated_data)
    assert response.status_code == 200
    assert response.json() == updated_data

def test_delete_ticket():
    response = client.delete("/ticket/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert tickets == []
