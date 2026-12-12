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
    assert robot["battery"] == 15

def test_get_robot_by_id():
    robots = client.get("/robots").json()
    for robot in robots:
<<<<<<< HEAD
        assert client.get(f"/robots/{robot['id']}").status_code == 200
=======
        assert client.get(f"robots/{robot['id']}").status_code == 200
>>>>>>> 5b7cedb23bd3cbb71a9a34f46f172f6270202abd
        

def test_get_mission_robot():
    response = client.get("/robots/1000")
    assert response.status_code == 404
    assert response.json()["detail"] == "Not found!"

def test_get_robots_needing_charging():
    response = client.get('/robots?needs_charging=True')
    assert response.status_code == 200
    robots = response.json()
    assert len(robots) == 1
    assert robots[0]["name"] == "Vega" # добавил [0] типо чтобы у первого элемента из списка.
    assert robots[0]["battery"] <= 20# добавил [0] типо чтобы у первого элемента из списка.