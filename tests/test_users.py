from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post(
        '/users',
        json={
            'username': 'test',
            'password': 'password123',
            'email': 'test@example.com'
        }
    )
    assert response.status_code == 201