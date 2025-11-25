"""Pydantic schemas for API request/response validation"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


# Camera Schemas
class CameraBase(BaseModel):
    name: Optional[str] = None
    type: str = Field(..., description="Camera type: speed/redlight/anpr/mobile")
    lat: float = Field(..., ge=-90, le=90)
    lng: float = Field(..., ge=-180, le=180)
    radius_m: int = Field(default=50, ge=1, le=1000)
    speed_limit_kmph: Optional[int] = None
    enforcement_hours: Optional[str] = None
    source: str = Field(default="crowd", description="Source: osm/government/crowd")
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)


class CameraCreate(CameraBase):
    pass


class CameraResponse(CameraBase):
    id: UUID
    last_verified: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class CameraGeoJSON(BaseModel):
    """GeoJSON Feature for camera"""
    type: str = "Feature"
    geometry: dict = Field(..., description="GeoJSON Point geometry")
    properties: CameraResponse


class CameraCollection(BaseModel):
    """GeoJSON FeatureCollection response"""
    type: str = "FeatureCollection"
    features: List[CameraGeoJSON]


# Telemetry Schemas
class TelemetryPointData(BaseModel):
    ts: datetime
    lat: float = Field(..., ge=-90, le=90)
    lng: float = Field(..., ge=-180, le=180)
    speed_kmph: Optional[float] = None
    heading: Optional[float] = Field(None, ge=0, le=360)
    accel: Optional[float] = None
    extra: Optional[dict] = None


class TelemetryRequest(BaseModel):
    device_hash: str = Field(..., min_length=1, max_length=64)
    trip_id: UUID
    points: List[TelemetryPointData] = Field(..., min_items=1, max_items=1000)


class TelemetryResponse(BaseModel):
    success: bool
    points_ingested: int
    message: str


# Model Schemas
class ModelMetadata(BaseModel):
    version: str
    hash: str
    download_url: str
    min_app_version: str
    notes: Optional[str] = None
    created_at: datetime


# Report Schemas
class CameraReport(BaseModel):
    lat: float = Field(..., ge=-90, le=90)
    lng: float = Field(..., ge=-180, le=180)
    type: str = Field(..., description="Camera type: speed/redlight/anpr/mobile")
    speed_limit_kmph: Optional[int] = None
    photo_url: Optional[str] = None
    notes: Optional[str] = None


class CameraReportResponse(BaseModel):
    success: bool
    report_id: UUID
    message: str

