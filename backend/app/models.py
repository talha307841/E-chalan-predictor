"""SQLAlchemy database models"""
from sqlalchemy import Column, String, Integer, Float, DateTime, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from geoalchemy2 import Geography
from datetime import datetime
import uuid
from app.database import Base


class Camera(Base):
    """Camera location model with PostGIS geography"""
    __tablename__ = "cameras"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text)
    type = Column(String(50))  # speed/redlight/anpr/mobile
    geom = Column(Geography(geometry_type="POINT", srid=4326), nullable=False)
    radius_m = Column(Integer, default=50)
    speed_limit_kmph = Column(Integer)
    enforcement_hours = Column(Text)  # JSON string or time range
    source = Column(String(50))  # osm/government/crowd
    confidence = Column(Float, default=1.0)
    last_verified = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TelemetryPoint(Base):
    """Telemetry data point from mobile devices"""
    __tablename__ = "telemetry_points"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_hash = Column(String(64), nullable=False, index=True)
    trip_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    ts = Column(DateTime, nullable=False, index=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    speed_kmph = Column(Float)
    heading = Column(Float)
    accel = Column(Float)
    extra = Column(JSON)  # Additional metadata
    created_at = Column(DateTime, default=datetime.utcnow)

