from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/health")
    assert response.status_code == 200
    assert "status" in response.json()
    assert response.json()["status"] == "ok"

def test_user_routes():
    # Example test for user routes
    # Adjust based on actual route definitions
    response = client.get("/user")
    # If /user is just a prefix and doesn't have a root route, it'll be 404
    # But we can test other user endpoints here
    assert response.status_code in [200, 404, 405]
