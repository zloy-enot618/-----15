from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_robots():
    response = client.get("/robots")

    
