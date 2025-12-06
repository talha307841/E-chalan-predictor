#!/usr/bin/env python3
"""Initialize the database and create tables"""
import sys
sys.path.insert(0, '/home/hamza/Documents/E-chalan-predictor/backend')

from app.database import init_db, engine
from app.models import Base
import random

print("🔧 Initializing database...")

# Create all tables
init_db()

print("✅ Database tables created successfully!")

# Seed some sample cameras
from app.models import Camera, CameraType, CameraStatus
from sqlalchemy.orm import Session
print("📍 Seeding sample cameras...")

session = Session(engine)

# Check if cameras already exist
existing_cameras = session.query(Camera).count()
if existing_cameras > 0:
    print(f"⚠️  Database already has {existing_cameras} cameras. Skipping seed.")
else:
    # Generate 50 mock cameras for Karachi
    KARACHI_LAT = 24.8607
    KARACHI_LNG = 67.0011
    
    for i in range(1, 51):
        camera = Camera(
            lat=KARACHI_LAT + (random.random() - 0.5) * 0.1,
            lng=KARACHI_LNG + (random.random() - 0.5) * 0.1,
            type=random.choice([CameraType.SPEED_CAM, CameraType.RED_LIGHT, CameraType.SURVEILLANCE]),
            status=random.choice([CameraStatus.ACTIVE, CameraStatus.ACTIVE, CameraStatus.ACTIVE, CameraStatus.MAINTENANCE])
        )
        session.add(camera)
    
    session.commit()
    print(f"✅ Seeded 50 sample cameras!")

session.close()

print("\n🎉 Database initialization complete!")
print("\nYou can now start the API server:")
print("  uvicorn app.main:app --reload")
