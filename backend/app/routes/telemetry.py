"""Telemetry ingestion endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import TelemetryRequest, TelemetryResponse
from app.models import TelemetryPoint

router = APIRouter()


@router.post("/telemetry", response_model=TelemetryResponse)
async def submit_telemetry(
    request: TelemetryRequest,
    db: Session = Depends(get_db)
):
    """
    Submit telemetry data from mobile devices.
    
    Accepts batch of location points with optional speed, heading, acceleration.
    """
    try:
        points_created = []
        
        for point_data in request.points:
            point = TelemetryPoint(
                device_hash=request.device_hash,
                trip_id=request.trip_id,
                ts=point_data.ts,
                lat=point_data.lat,
                lng=point_data.lng,
                speed_kmph=point_data.speed_kmph,
                heading=point_data.heading,
                accel=point_data.accel,
                extra=point_data.extra
            )
            db.add(point)
            points_created.append(point)
        
        db.commit()
        
        return TelemetryResponse(
            success=True,
            points_ingested=len(points_created),
            message=f"Successfully ingested {len(points_created)} telemetry points"
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to ingest telemetry: {str(e)}")

