"""Model serving endpoints"""
from fastapi import APIRouter, HTTPException
from datetime import datetime
from app.core import get_settings
from app.schemas import ModelMetadata

router = APIRouter()
settings = get_settings()


@router.get("/model/latest", response_model=ModelMetadata)
async def get_latest_model():
    """
    Get metadata for the latest ML model.
    
    Returns version, download URL, and minimum app version requirements.
    """
    # TODO: Implement actual model registry lookup from S3/manifest
    # For now, return placeholder
    
    # In production, this would:
    # 1. Query model registry/manifest from S3
    # 2. Check min_app_version compatibility
    # 3. Generate signed download URL
    
    return ModelMetadata(
        version="0.1.0",
        hash="placeholder-hash",
        download_url=f"https://{settings.s3_bucket_models}.s3.{settings.aws_region}.amazonaws.com/v0.1.0/model.tflite",
        min_app_version="0.1.0",
        notes="Initial baseline model",
        created_at=datetime.utcnow()
    )

