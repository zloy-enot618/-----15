from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_robots():
    response = client.get("/robots")
    assert response.status_code == 200
    robots = response.json()
    assert len(robots) == 2
        
def test_get_robot_by_id_1():
    response = client.get("/robots/1")
    assert response.status_code == 200 # 1
    robot = response.json()
    assert robot["id"] == 1 # 2
    assert robot["name"] == "Orion" # 3
    assert robot["battery"] == 80 # 4

def test_get_robot_by_id_2():
    response = client.get("/robots/2")
    assert response.status_code == 200
    robot = response.json()
    assert robot["id"] == 2
    assert robot["name"] == "Vega"
    assert robot["battery"] == "15"
