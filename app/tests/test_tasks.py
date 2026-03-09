from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_task():

    response = client.post(
        "/tasks/",
        json={
            "type": "data_access",
            "dataset": "sales_data",
            "reason": "analysis"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "PENDING"


def test_approve_task():

    create = client.post(
        "/tasks/",
        json={
            "type": "data_access",
            "dataset": "finance",
            "reason": "audit"
        }
    )

    task_id = create.json()["id"]

    approve = client.patch(f"/tasks/{task_id}/approve")

    assert approve.status_code == 200
    assert approve.json()["status"] == "APPROVED"


def test_reject_task():

    create = client.post(
        "/tasks/",
        json={
            "type": "resource_provision",
            "resource_type": "VM",
            "quantity": 2
        }
    )

    task_id = create.json()["id"]

    reject = client.patch(f"/tasks/{task_id}/reject")

    assert reject.status_code == 200
    assert reject.json()["status"] == "REJECTED"


def test_invalid_transition():

    create = client.post(
        "/tasks/",
        json={
            "type": "config_change",
            "config_key": "timeout",
            "new_value": "30"
        }
    )

    task_id = create.json()["id"]

    client.patch(f"/tasks/{task_id}/approve")

    second = client.patch(f"/tasks/{task_id}/approve")

    assert second.status_code == 400