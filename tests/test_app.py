import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200

def test_health_returns_healthy_status(client):
    response = client.get('/health')
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_predict_returns_200(client):
    response = client.post('/predict')
    assert response.status_code == 200

def test_predict_returns_result(client):
    response = client.post('/predict')
    data = response.get_json()
    assert 'result' in data
    assert 'confidence' in data