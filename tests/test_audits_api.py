from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_audit_csv_upload_creates_audit_run():
    response = client.post(
        "/api/v1/audits/csv",
        files={"file": ("orders.csv", b"order_id,total\n1,25.50\n2,\n", "text/csv")},
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["filename"] == "orders.csv"
    assert payload["row_count"] == 2
    assert payload["missing_cells"] == 1


def test_audit_rejects_non_csv_file():
    response = client.post(
        "/api/v1/audits/csv",
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )

    assert response.status_code == 400
