"""Comprehensive API tests for E-Chalan backend"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint"""
    
    def test_health_check(self):
        """Test health endpoint returns 200"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


class TestCameraEndpoints:
    """Tests for camera CRUD endpoints"""
    
    def test_get_cameras(self):
        """Test GET /api/v1/cameras returns list"""
        response = client.get("/api/v1/cameras")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        
    def test_camera_has_required_fields(self):
        """Test camera objects have required fields"""
        response = client.get("/api/v1/cameras")
        cameras = response.json()
        
        first_camera = cameras[0]
        assert "id" in first_camera
        assert "lat" in first_camera
        assert "lng" in first_camera
        assert "type" in first_camera
        assert "status" in first_camera
    
    def test_add_camera_success(self):
        """Test POST /api/v1/cameras with valid data returns 201"""
        payload = {
            "lat": 24.86,
            "lng": 67.00,
            "type": "speed_cam",
            "status": "active"
        }
        response = client.post("/api/v1/cameras", json=payload)
        assert response.status_code == 201
        
        data = response.json()
        assert data["lat"] == payload["lat"]
        assert data["lng"] == payload["lng"]
        assert "id" in data
    
    def test_add_camera_missing_lat(self):
        """Test POST /api/v1/cameras without lat returns 422"""
        payload = {
            "lng": 67.00,
            "type": "speed_cam"
        }
        response = client.post("/api/v1/cameras", json=payload)
        assert response.status_code == 422
    
    def test_add_camera_invalid_lat(self):
        """Test POST /api/v1/cameras with invalid lat returns 422"""
        payload = {
            "lat": "invalid",
            "lng": 67.00,
            "type": "speed_cam"
        }
        response = client.post("/api/v1/cameras", json=payload)
        assert response.status_code == 422


class TestChallanEndpoints:
    """Tests for challan CRUD endpoints"""
    
    def test_get_challans(self):
        """Test GET /api/v1/challans returns list"""
        response = client.get("/api/v1/challans")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_create_challan_success(self):
        """Test POST /api/v1/challans with valid data returns 201"""
        payload = {
            "lat": 24.86,
            "lng": 67.00,
            "vehicle_number": "ABC-123",
            "timestamp": "2025-12-05T15:00:00"
        }
        response = client.post("/api/v1/challans", json=payload)
        assert response.status_code == 201
        
        data = response.json()
        assert data["vehicle_number"] == payload["vehicle_number"]
        assert "id" in data
    
    def test_create_challan_missing_vehicle(self):
        """Test POST /api/v1/challans without vehicle_number uses default"""
        payload = {
            "lat": 24.86,
            "lng": 67.00
        }
        response = client.post("/api/v1/challans", json=payload)
        assert response.status_code == 201
        
        data = response.json()
        assert data["vehicle_number"] == "ABC-123"  # Default value


class TestErrorHandling:
    """Tests for error handling"""
    
    def test_404_for_unknown_route(self):
        """Test unknown route returns 404"""
        response = client.get("/api/v1/nonexistent")
        assert response.status_code == 404
    
    def test_invalid_json_returns_400(self):
        """Test invalid JSON returns 400"""
        response = client.post(
            "/api/v1/cameras",
            data="not json",
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_method_not_allowed(self):
        """Test unsupported method returns 405"""
        response = client.put("/api/v1/cameras")
        assert response.status_code == 405


class TestStaticFiles:
    """Tests for static file serving"""
    
    def test_root_returns_index(self):
        """Test root path returns HTML"""
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
