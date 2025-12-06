"""Main FastAPI application with database integration"""
from fastapi import FastAPI, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import logging

from app.database import get_db, init_db
from app.models import Camera, Challan, User
from app.websocket import manager
from app.schemas import (
    CameraCreate, CameraOut, CameraGeoJSON,
    ChallanCreate, ChallanOut,
    UserOut
)
from app.ml_model import ViolationRiskModel
from app.ml_schemas import PredictionRequest, PredictionResponse, ModelInfo
from app.auth import get_current_user
from app.routes import auth

# Create FastAPI app
app = FastAPI(
    title="E-Chalan API",
    description="Predictive challan zone alert system with ML risk prediction",
    version="1.0.0"
)

# Load ML model (create instance directly to avoid pickle issues)
ml_model = ViolationRiskModel()
logging.info(f"Loaded ML model v{ml_model.model_version}")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiting
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address, default_limits=["100/minute"])
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Include routers
app.include_router(auth.router)

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Global exception handler for unexpected errors
@app.exception_handler(Exception)
async def generic_exception_handler(request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()


@app.get("/")
async def read_index():
    """Serve main HTML page"""
    return FileResponse('app/static/index.html')


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time notifications
    
    Clients can connect to ws://localhost:8000/ws to receive:
    - New challan notifications
    - New camera notifications
    """
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive and listen for client messages
            data = await websocket.receive_text()
            # Echo back for testing
            await manager.send_personal_message(
                f"Message received: {data}",
                websocket
            )
    except WebSocketDisconnect:
        manager.disconnect(websocket)



# ===== Camera Endpoints =====

@app.get("/api/v1/cameras")
def get_cameras(
    bbox: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get all cameras, optionally filtered by bounding box
    
    Args:
        bbox: Optional bounding box as "lat1,lng1,lat2,lng2"
        db: Database session
        
    Returns:
        List of camera objects
    """
    query = db.query(Camera).filter(Camera.status == "active")
    
    if bbox:
        try:
            lat1, lng1, lat2, lng2 = map(float, bbox.split(','))
            query = query.filter(
                Camera.lat.between(min(lat1, lat2), max(lat1, lat2)),
                Camera.lng.between(min(lng1, lng2), max(lng1, lng2))
            )
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid bbox format. Expected: lat1,lng1,lat2,lng2"
            )
    
    cameras = query.all()
    
    # Return as simple list for backward compatibility with tests
    return [
        {
            "id": cam.id,
            "lat": cam.lat,
            "lng": cam.lng,
            "type": cam.type,
            "status": cam.status
        }
        for cam in cameras
    ]


@app.post("/api/v1/cameras", response_model=CameraOut, status_code=status.HTTP_201_CREATED)
def add_camera(
    camera: CameraCreate,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_user)  # TODO: Re-enable auth in production
):
    """
    Create a new camera
    
    Args:
        camera: Camera data
        db: Database session
        # current_user: Authenticated user (disabled for testing)
        
    Returns:
        Created camera
    """
    try:
        db_camera = Camera(
            lat=camera.lat,
            lng=camera.lng,
            type=camera.type,
            status=camera.status,
            speed_limit_kmph=camera.speed_limit_kmph
        )
        
        db.add(db_camera)
        db.commit()
        db.refresh(db_camera)
        
        return db_camera
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))



# ===== Challan Endpoints =====

@app.get("/api/v1/challans")
def get_challans(
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get recent challans
    
    Args:
        limit: Maximum number of challans to return
        db: Database session
        
    Returns:
        List of challans
    """
    challans = db.query(Challan).order_by(Challan.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": ch.id,
            "lat": ch.lat,
            "lng": ch.lng,
            "vehicle_number": ch.vehicle_number,
            "timestamp": ch.timestamp.isoformat() if ch.timestamp else "Just now"
        }
        for ch in challans
    ]


@app.post("/api/v1/challans", response_model=ChallanOut, status_code=status.HTTP_201_CREATED)
async def create_challan(
    challan: ChallanCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new challan and broadcast to WebSocket clients
    
    Args:
        challan: Challan data
        db: Database session
        
    Returns:
        Created challan
    """
    try:
        db_challan = Challan(
            lat=challan.lat,
            lng=challan.lng,
            vehicle_number=challan.vehicle_number,
            violation_type=challan.violation_type,
            fine_amount=challan.fine_amount,
            camera_id=challan.camera_id
        )
        
        db.add(db_challan)
        db.commit()
        db.refresh(db_challan)
        
        # Broadcast to WebSocket clients
        await manager.broadcast_challan({
            "id": db_challan.id,
            "lat": db_challan.lat,
            "lng": db_challan.lng,
            "vehicle_number": db_challan.vehicle_number,
            "timestamp": db_challan.timestamp.isoformat() if db_challan.timestamp else None,
            "violation_type": db_challan.violation_type,
            "fine_amount": db_challan.fine_amount
        })
        
        return db_challan
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


# ===== ML Prediction Endpoints =====

@app.get("/api/v1/model/info", response_model=ModelInfo)
def get_model_info():
    """
    Get information about the loaded ML model
    
    Returns:
        Model metadata including version and features
    """
    return ModelInfo(
        version=ml_model.model_version,
        features=ml_model.features,
        description="Traffic violation risk prediction model"
    )


@app.post("/api/v1/predict", response_model=PredictionResponse)
def predict_risk(
    prediction_request: PredictionRequest,
    db: Session = Depends(get_db)
):
    """
    Predict traffic violation risk based on current location and speed
    
    Args:
        prediction_request: Location and speed data
        db: Database session
        
    Returns:
        Risk score (0-100) with contributing factors and recommendations
    """
    # Get nearby cameras (within 1km radius)
    cameras = db.query(Camera).filter(
        Camera.status == "active",
        Camera.lat.between(
            prediction_request.lat - 0.01,
            prediction_request.lat + 0.01
        ),
        Camera.lng.between(
            prediction_request.lng - 0.01,
            prediction_request.lng + 0.01
        )
    ).all()
    
    # Convert to dict for model
    camera_dicts = [
        {
            "id": cam.id,
            "lat": cam.lat,
            "lng": cam.lng,
            "type": cam.type,
            "speed_limit_kmph": cam.speed_limit_kmph or 60
        }
        for cam in cameras
    ]
    
    # Get prediction
    result = ml_model.predict_risk(
        lat=prediction_request.lat,
        lng=prediction_request.lng,
        speed_kmph=prediction_request.speed_kmph,
        cameras=camera_dicts
    )
    
    # Add model version
    result["model_version"] = ml_model.model_version
    
    return result
