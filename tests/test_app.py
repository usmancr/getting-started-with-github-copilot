import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_get_activities():
    # Arrange
    # Act
    response = client.get("/activities")
    # Assert
    assert response.status_code == 200
    assert "Chess Club" in response.json()


def test_signup_duplicate_rejected():
    # Arrange
    email = "dup@mergington.edu"
    url = "/activities/Chess Club/signup"
    # Act
    first = client.post(url, params={"email": email})
    second = client.post(url, params={"email": email})
    # Assert
    assert first.status_code == 200
    assert second.status_code == 400
