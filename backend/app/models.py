"""Database models for E-Chalan"""
from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum

# Only import Geometry if geoalchemy2 is available
try:
    from geoalchemy2 import Geometry
    GEOALCHEMY2_AVAILABLE = True
except ImportError:
    GEOALCHEMY2_AVAILABLE = False

Base = declarative_base()


class CameraType(str, enum.Enum):
    """Camera type enumeration"""
    SPEED_CAM = "speed_cam"
    RED_LIGHT = "red_light"
    SURVEILLANCE = "surveillance"


class CameraStatus(str, enum.Enum):
    """Camera status enumeration"""
    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    INACTIVE = "inactive"


class Camera(Base):
    """Camera location model"""
    __tablename__ = "cameras"

    id = Column(Integer, primary_key=True, index=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    type = Column(SQLEnum(CameraType), default=CameraType.SPEED_CAM)
    status = Column(SQLEnum(CameraStatus), default=CameraStatus.ACTIVE)
    speed_limit_kmph = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    challans = relationship("Challan", back_populates="camera")

    def __repr__(self):
        return f"<Camera(id={self.id}, type={self.type}, lat={self.lat}, lng={self.lng})>"


class Challan(Base):
    """Traffic challan model"""
    __tablename__ = "challans"

    id = Column(Integer, primary_key=True, index=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    vehicle_number = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    camera_id = Column(Integer, ForeignKey("cameras.id"), nullable=True)
    violation_type = Column(String, nullable=True)
    fine_amount = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    camera = relationship("Camera", back_populates="challans")

    def __repr__(self):
        return f"<Challan(id={self.id}, vehicle={self.vehicle_number}, timestamp={self.timestamp})>"


class User(Base):
    """User model for authentication"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Integer, default=1)
    is_admin = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"

