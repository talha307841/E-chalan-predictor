"""Tests for telemetry endpoints"""
import pytest
from datetime import datetime
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4

client = TestClient(app)


def test_submit_telemetry():
    """Test POST /telemetry endpoint"""
    payload = {
        "device_hash": "test-device-hash",
        "trip_id": str(uuid4()),
        "points": [
            {
                "ts": datetime.utcnow().isoformat(),
                "lat": 24.8607,
                "lng": 67.0011,
                "speed_kmph": 50.0,
                "heading": 90.0
            }
        ]
    }
    response = client.post("/api/v1/telemetry", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["points_ingested"] == 1

