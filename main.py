from fastapi import FastAPI, HTTPException
app = FastAPI()
robots = [
    {
        "id": 1,
        "name": "Orion",
        "battery": 80
    },
    {
        "id": 2,
        "name": "Vega",
        "battery": 15
    }
]

@app.get("/robots")
def get_robots(needs_charging: bool = False):
    if needs_charging:
        return [
            robot 
            for robot in robots
            if robot["battery"] <= 20
        ]
    return robots

@app.get("/robots/{robot_id}")
def get_robot_by_id(robot_id: int):
    for robot in robots:
        if robot["id"] == robot_id:
            return robot
    raise HTTPException(
        status_code=404,
        detail="Not found!"
    )
    

