"""Pydantic schemas for request/response validation"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, validator


# ===== Camera Schemas =====

class CameraBase(BaseModel):
    """Base camera schema"""
    lat: float = Field(..., ge=-90, le=90, description="Latitude")
    lng: float = Field(..., ge=-180, le=180, description="Longitude")
    type: str = Field("speed_cam", description="Camera type")
    status: str = Field("active", description="Camera status")
    speed_limit_kmph: Optional[int] = Field(None, ge=0, le=200, description="Speed limit in km/h")


class CameraCreate(CameraBase):
    """Schema for creating a camera"""
    pass


class CameraOut(CameraBase):
    """Schema for camera response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CameraGeoJSON(BaseModel):
    """GeoJSON Feature for a camera"""
    type: str = "Feature"
    geometry: dict
    properties: dict

    @classmethod
    def from_camera(cls, camera):
        """Create GeoJSON feature from Camera model"""
        return cls(
            type="Feature",
            geometry={
                "type": "Point",
                "coordinates": [camera.lng, camera.lat]
            },
            properties={
                "id": camera.id,
                "type": camera.type,
                "status": camera.status,
                "speed_limit_kmph": camera.speed_limit_kmph,
                "created_at": camera.created_at.isoformat() if camera.created_at else None
            }
        )


class CameraCollectionGeoJSON(BaseModel):
    """GeoJSON FeatureCollection for cameras"""
    type: str = "FeatureCollection"
    features: list[CameraGeoJSON]


# ===== Challan Schemas =====

class ChallanBase(BaseModel):
    """Base challan schema"""
    lat: float = Field(..., ge=-90, le=90)
    lng: float = Field(..., ge=-180, le=180)
    vehicle_number: str = Field("ABC-123", min_length=1, max_length=50)
    violation_type: Optional[str] = None
    fine_amount: Optional[float] = Field(None, ge=0)


class ChallanCreate(ChallanBase):
    """Schema for creating a challan"""
    timestamp: Optional[str] = None
    camera_id: Optional[int] = None


class ChallanOut(ChallanBase):
    """Schema for challan response"""
    id: int
    timestamp: datetime
    camera_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


# ===== User Schemas =====

class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr


class UserCreate(UserBase):
    """Schema for user registration"""
    password: str = Field(..., min_length=6, max_length=100)


class UserOut(UserBase):
    """Schema for user response"""
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ===== Auth Schemas =====

class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Token payload data"""
    email: Optional[str] = None


class LoginRequest(BaseModel):
    """Login request schema"""
    email: EmailStr
    password: str
