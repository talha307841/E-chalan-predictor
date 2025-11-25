"""Camera endpoints"""
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from app.database import get_db
from app.schemas import CameraCollection, CameraGeoJSON, CameraResponse
from app.models import Camera

router = APIRouter()


@router.get("/cameras", response_model=CameraCollection)
async def get_cameras(
    bbox: str = Query(..., description="Bounding box: lat1,lng1,lat2,lng2"),
    db: Session = Depends(get_db)
):
    """
    Get cameras within a bounding box.
    
    Returns GeoJSON FeatureCollection of cameras intersecting the bbox.
    """
    try:
        # Parse bbox: lat1,lng1,lat2,lng2
        parts = bbox.split(",")
        if len(parts) != 4:
            raise HTTPException(status_code=400, detail="Invalid bbox format. Use: lat1,lng1,lat2,lng2")
        
        lat1, lng1, lat2, lng2 = map(float, parts)
        
        # Ensure proper min/max
        min_lat, max_lat = min(lat1, lat2), max(lat1, lat2)
        min_lng, max_lng = min(lng1, lng2), max(lng1, lng2)
        
        # PostGIS query: find cameras within bounding box
        query = text("""
            SELECT id, name, type, 
                   ST_X(geom::geometry) as lng, 
                   ST_Y(geom::geometry) as lat,
                   radius_m, speed_limit_kmph, enforcement_hours,
                   source, confidence, last_verified, created_at, updated_at
            FROM cameras
            WHERE ST_Intersects(
                geom::geometry,
                ST_MakeEnvelope(:min_lng, :min_lat, :max_lng, :max_lat, 4326)
            )
        """)
        
        result = db.execute(query, {
            "min_lng": min_lng,
            "min_lat": min_lat,
            "max_lng": max_lng,
            "max_lat": max_lat
        })
        
        features = []
        for row in result:
            camera = CameraResponse(
                id=row.id,
                name=row.name,
                type=row.type,
                lat=row.lat,
                lng=row.lng,
                radius_m=row.radius_m,
                speed_limit_kmph=row.speed_limit_kmph,
                enforcement_hours=row.enforcement_hours,
                source=row.source,
                confidence=row.confidence,
                last_verified=row.last_verified,
                created_at=row.created_at,
                updated_at=row.updated_at
            )
            
            feature = CameraGeoJSON(
                geometry={
                    "type": "Point",
                    "coordinates": [row.lng, row.lat]
                },
                properties=camera
            )
            features.append(feature)
        
        return CameraCollection(features=features)
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid bbox values: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

