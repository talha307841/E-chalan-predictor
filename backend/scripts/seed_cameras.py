"""Seed script to load sample camera data from GeoJSON"""
import json
import sys
from pathlib import Path
from sqlalchemy import text
from app.database import SessionLocal, engine
from app.models import Camera
import uuid

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


def load_cameras_from_geojson(geojson_path: str):
    """Load cameras from GeoJSON file"""
    with open(geojson_path, 'r') as f:
        data = json.load(f)
    
    db = SessionLocal()
    
    try:
        cameras_created = 0
        
        for feature in data.get('features', []):
            geom = feature['geometry']
            props = feature.get('properties', {})
            
            if geom['type'] != 'Point':
                continue
            
            lng, lat = geom['coordinates']
            
            camera = Camera(
                id=uuid.uuid4(),
                name=props.get('name', f"Camera at {lat:.4f}, {lng:.4f}"),
                type=props.get('type', 'speed'),
                geom=text(f"ST_GeogFromText('POINT({lng} {lat})')"),
                radius_m=props.get('radius_m', 50),
                speed_limit_kmph=props.get('speed_limit_kmph'),
                enforcement_hours=props.get('enforcement_hours'),
                source=props.get('source', 'seed'),
                confidence=props.get('confidence', 1.0)
            )
            
            db.add(camera)
            cameras_created += 1
        
        db.commit()
        print(f"✓ Created {cameras_created} cameras from {geojson_path}")
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error loading cameras: {e}")
        raise
    finally:
        db.close()


def create_sample_cameras():
    """Create a few sample cameras for testing"""
    db = SessionLocal()
    
    try:
        # Sample cameras in Karachi, Pakistan
        sample_cameras = [
            {
                "name": "Shahrah-e-Faisal Speed Camera",
                "type": "speed",
                "lat": 24.8607,
                "lng": 67.0011,
                "speed_limit_kmph": 60,
                "source": "seed"
            },
            {
                "name": "MA Jinnah Road Red Light Camera",
                "type": "redlight",
                "lat": 24.8600,
                "lng": 67.0100,
                "speed_limit_kmph": 50,
                "source": "seed"
            },
            {
                "name": "Clifton Mobile Camera",
                "type": "mobile",
                "lat": 24.8000,
                "lng": 67.0300,
                "speed_limit_kmph": 80,
                "source": "seed"
            }
        ]
        
        cameras_created = 0
        for cam_data in sample_cameras:
            camera = Camera(
                id=uuid.uuid4(),
                name=cam_data["name"],
                type=cam_data["type"],
                geom=text(f"ST_GeogFromText('POINT({cam_data['lng']} {cam_data['lat']})')"),
                radius_m=50,
                speed_limit_kmph=cam_data.get("speed_limit_kmph"),
                source=cam_data["source"],
                confidence=1.0
            )
            db.add(camera)
            cameras_created += 1
        
        db.commit()
        print(f"✓ Created {cameras_created} sample cameras")
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error creating sample cameras: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Seed camera data")
    parser.add_argument("--geojson", type=str, help="Path to GeoJSON file")
    parser.add_argument("--sample", action="store_true", help="Create sample cameras")
    
    args = parser.parse_args()
    
    if args.geojson:
        load_cameras_from_geojson(args.geojson)
    elif args.sample:
        create_sample_cameras()
    else:
        print("Usage: python seed_cameras.py --sample OR --geojson <path>")
        sys.exit(1)

