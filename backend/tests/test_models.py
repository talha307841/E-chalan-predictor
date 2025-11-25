"""Tests for model endpoints"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_latest_model():
    """Test GET /model/latest endpoint"""
    response = client.get("/api/v1/model/latest")
    assert response.status_code == 200
    data = response.json()
    assert "version" in data
    assert "download_url" in data
    assert "min_app_version" in data

