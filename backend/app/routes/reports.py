"""Camera reporting endpoints"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from uuid import uuid4
from app.database import get_db
from app.schemas import CameraReport, CameraReportResponse
from app.models import Camera
from datetime import datetime

router = APIRouter()


@router.post("/report_camera", response_model=CameraReportResponse)
async def report_camera(
    report: CameraReport,
    db: Session = Depends(get_db)
):
    """
    Report a new camera location from users.
    
    Creates a camera record with source='crowd' and confidence=0.5.
    Requires admin verification before being used in predictions.
    """
    try:
        # Create camera with crowd source
        camera = Camera(
            id=uuid4(),
            name=f"Reported {report.type} camera",
            type=report.type,
            geom=text(f"ST_GeogFromText('POINT({report.lng} {report.lat})')"),
            radius_m=50,  # Default
            speed_limit_kmph=report.speed_limit_kmph,
            source="crowd",
            confidence=0.5,  # Low confidence until verified
            last_verified=None
        )
        
        db.add(camera)
        db.commit()
        db.refresh(camera)
        
        return CameraReportResponse(
            success=True,
            report_id=camera.id,
            message="Camera report submitted successfully. Pending admin verification."
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create camera report: {str(e)}")

