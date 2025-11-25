"""Tests for camera endpoints"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_cameras():
    """Test GET /cameras endpoint"""
    response = client.get("/api/v1/cameras?bbox=24.8,67.0,24.9,67.1")
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "FeatureCollection"
    assert "features" in data


def test_get_cameras_invalid_bbox():
    """Test GET /cameras with invalid bbox"""
    response = client.get("/api/v1/cameras?bbox=invalid")
    assert response.status_code == 400


def test_report_camera():
    """Test POST /report_camera endpoint"""
    payload = {
        "lat": 24.8607,
        "lng": 67.0011,
        "type": "speed",
        "speed_limit_kmph": 60
    }
    response = client.post("/api/v1/report_camera", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "report_id" in data

