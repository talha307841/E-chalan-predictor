from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('app/static/index.html')

@app.get("/health")
def health_check():
    return {"status": "healthy"}

from pydantic import BaseModel

class Camera(BaseModel):
    lat: float
    lng: float
    type: str = "speed_cam"
    status: str = "active"

import random

# Generate 50 mock cameras for Karachi
CAMERAS = []
KARACHI_LAT = 24.8607
KARACHI_LNG = 67.0011

for i in range(1, 51):
    CAMERAS.append({
        "id": i,
        "lat": KARACHI_LAT + (random.random() - 0.5) * 0.1,
        "lng": KARACHI_LNG + (random.random() - 0.5) * 0.1,
        "type": random.choice(["speed_cam", "red_light", "surveillance"]),
        "status": random.choice(["active", "active", "active", "maintenance"])
    })

@app.get("/api/v1/cameras")
def get_cameras():
    return CAMERAS

@app.post("/api/v1/cameras")
def add_camera(camera: Camera):
    new_id = len(CAMERAS) + 1
    new_cam = camera.dict()
    new_cam["id"] = new_id
    CAMERAS.append(new_cam)
    return new_cam

class Challan(BaseModel):
    lat: float
    lng: float
    vehicle_number: str = "ABC-123"
    timestamp: str = "Just now"

CHALLANS = []

@app.get("/api/v1/challans")
def get_challans():
    return CHALLANS

@app.post("/api/v1/challans")
def create_challan(challan: Challan):
    new_id = len(CHALLANS) + 1
    new_challan = challan.dict()
    new_challan["id"] = new_id
    CHALLANS.append(new_challan)
    return new_challan
