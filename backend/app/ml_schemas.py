"""Pydantic schemas for ML prediction endpoint"""
from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class PredictionRequest(BaseModel):
    """Request schema for risk prediction"""
    lat: float = Field(..., ge=-90, le=90, description="Current latitude")
    lng: float = Field(..., ge=-180, le=180, description="Current longitude")
    speed_kmph: float = Field(..., ge=0, le=300, description="Current speed in km/h")
    
    class Config:
        json_schema_extra = {
            "example": {
                "lat": 24.8607,
                "lng": 67.0011,
                "speed_kmph": 75.0
            }
        }


class RiskFactors(BaseModel):
    """Risk contributing factors"""
    distance_to_camera_m: float
    distance_risk: float
    speed_risk: float
    time_risk: float


class PredictionResponse(BaseModel):
    """Response schema for risk prediction"""
    risk_score: float = Field(..., description="Risk score (0-100)")
    risk_level: str = Field(..., description="Risk level: low, medium, high")
    factors: RiskFactors
    nearest_camera: Optional[int] = Field(None, description="ID of nearest camera")
    recommendations: List[str] = Field(default_factory=list)
    model_version: str = Field(default="1.0.0")


class ModelInfo(BaseModel):
    """Model metadata"""
    version: str
    features: List[str]
    description: str
