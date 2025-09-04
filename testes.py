import pytest
import requests

BASE_URL = "http://localhost:5001"

@pytest.fixture(autouse=True)
def setup():
    requests.delete(f"{BASE_URL}/tasks/clear")
    yield

def test_create_task():
    response = requests.post(f"{BASE_URL}/tasks", json={"title": "Task 1", "description": "Description 1"})
    assert response.status_code == 201
    assert response.json()["title"] == "Task 1"
    assert response.json()["description"] == "Description 1"

def test_get_tasks():
    requests.post(f"{BASE_URL}/tasks", json={"title": "Task 1", "description": "Description 1"})
    
    response = requests.get(f"{BASE_URL}/tasks")
    assert response.status_code == 200
    assert len(response.json()["tasks"]) == 1
    assert response.json()["tasks"][0]["title"] == "Task 1"
    assert response.json()["tasks"][0]["description"] == "Description 1"

def test_get_task():
    create_response = requests.post(f"{BASE_URL}/tasks", json={"title": "Task 1", "description": "Description 1"})
    task_id = create_response.json()["id"]
    
    response = requests.get(f"{BASE_URL}/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Task 1"
    assert response.json()["description"] == "Description 1"

def test_update_task():
    create_response = requests.post(f"{BASE_URL}/tasks", json={"title": "Task 1", "description": "Description 1"})
    task_id = create_response.json()["id"]
    
    response = requests.put(f"{BASE_URL}/tasks/{task_id}", json={"title": "Task 2", "description": "Description 2", "completed": False})
    assert response.status_code == 200
    assert response.json()["title"] == "Task 2"
    assert response.json()["description"] == "Description 2"

def test_delete_task():
    create_response = requests.post(f"{BASE_URL}/tasks", json={"title": "Task 1", "description": "Description 1"})
    task_id = create_response.json()["id"]
    
    response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"
