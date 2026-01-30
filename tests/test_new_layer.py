import pytest
from fastapi.testclient import TestClient
from main import app
from storage import storage_service
from security import verify_token
import os

client = TestClient(app)

# Mock auth to bypass Firebase
async def mock_verify_token():
    return {"uid": "test_user_123"}

app.dependency_overrides[verify_token] = mock_verify_token

def setup_module(module):
    # Use a test file for storage
    storage_service.storage_file = "tests/test_data.json"
    storage_service.ensure_storage_dir()
    # Clear it
    if os.path.exists(storage_service.storage_file):
        os.remove(storage_service.storage_file)
        storage_service.ensure_storage_dir()

def teardown_module(module):
    # Cleanup
    if os.path.exists(storage_service.storage_file):
        os.remove(storage_service.storage_file)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "Backend3"}

def test_post_energy_update():
    payload = {
        "tasks_completed": 5,
        "screen_time": 45,
        "idle_time": 20,
        "steps": 1000
    }
    response = client.post("/energy/update", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    # Validation of fields
    assert "currentEnergy" in data
    assert "bioOrb" in data
    assert "predictedFocus" in data
    assert "color" in data["bioOrb"]
    
    # Check logic roughly
    # Base 50 + (5*5)=25 + (1000/500)=2 + (20/15)=1.33 = 78.33 -> 78
    # Screen time 45 < 60, no penalty.
    assert data["currentEnergy"] >= 78

def test_get_energy_insights_persistence():
    # Should retrieve the data saved in previous test
    response = client.get("/energy/insights")
    assert response.status_code == 200
    data = response.json()
    assert "currentEnergy" in data
    assert "lastUpdated" in data
    assert "bioOrb" in data

def test_endpoint_validation():
    # Sending invalid types
    payload = {
        "tasks_completed": "lots",
        "screen_time": -10
    }
    response = client.post("/energy/update", json=payload)
    assert response.status_code == 422
