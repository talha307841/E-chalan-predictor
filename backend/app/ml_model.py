"""
Simple ML model for traffic violation risk prediction

This is a lightweight model that predicts the risk of a violation
based on location proximity to cameras, speed, and time of day.
"""
import numpy as np
from datetime import datetime
from typing import Dict, List
import pickle
import os


class ViolationRiskModel:
    """Simple risk prediction model for traffic violations"""
    
    def __init__(self):
        self.model_version = "1.0.0"
        self.features = ["distance_to_camera", "speed", "hour_of_day", "day_of_week"]
        
    def predict_risk(
        self,
        lat: float,
        lng: float,
        speed_kmph: float,
        cameras: List[Dict]
    ) -> Dict:
        """
        Predict violation risk score (0-100)
        
        Args:
            lat: Current latitude
            lng: Current longitude
            speed_kmph: Current speed in km/h
            cameras: List of nearby cameras
            
        Returns:
            Dictionary with risk score and contributing factors
        """
        # Calculate distance to nearest camera
        min_distance = float('inf')
        nearest_camera = None
        
        for camera in cameras:
            dist = self._haversine_distance(lat, lng, camera['lat'], camera['lng'])
            if dist < min_distance:
                min_distance = dist
                nearest_camera = camera
        
        # Get time-based features
        now = datetime.now()
        hour = now.hour
        day_of_week = now.weekday()
        
        # Calculate risk factors
        distance_risk = self._calculate_distance_risk(min_distance)
        speed_risk = self._calculate_speed_risk(speed_kmph, nearest_camera)
        time_risk = self._calculate_time_risk(hour, day_of_week)
        
        # Weighted combination
        risk_score = (
            distance_risk * 0.5 +
            speed_risk * 0.35 +
            time_risk * 0.15
        )
        
        # Ensure 0-100 range
        risk_score = max(0, min(100, risk_score))
        
        return {
            "risk_score": round(risk_score, 2),
            "risk_level": self._get_risk_level(risk_score),
            "factors": {
                "distance_to_camera_m": round(min_distance, 2),
                "distance_risk": round(distance_risk, 2),
                "speed_risk": round(speed_risk, 2),
                "time_risk": round(time_risk, 2)
            },
            "nearest_camera": nearest_camera['id'] if nearest_camera else None,
            "recommendations": self._get_recommendations(risk_score, speed_kmph)
        }
    
    def _haversine_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate distance in meters between two coordinates"""
        R = 6371000  # Earth radius in meters
        
        lat1_rad = np.radians(lat1)
        lat2_rad = np.radians(lat2)
        dlat = np.radians(lat2 - lat1)
        dlon = np.radians(lon2 - lon1)
        
        a = (np.sin(dlat/2)**2 + 
             np.cos(lat1_rad) * np.cos(lat2_rad) * np.sin(dlon/2)**2)
        c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1-a))
        
        return R * c
    
    def _calculate_distance_risk(self, distance_m: float) -> float:
        """Calculate risk based on distance to camera (0-100)"""
        if distance_m > 500:
            return 0
        elif distance_m > 200:
            return 30
        elif distance_m > 100:
            return 60
        else:
            return 90
    
    def _calculate_speed_risk(self, speed_kmph: float, camera: Dict) -> float:
        """Calculate risk based on speed (0-100)"""
        if not camera:
            return 0
        
        # Default speed limit
        speed_limit = camera.get('speed_limit_kmph', 60)
        
        if speed_kmph <= speed_limit:
            return 0
        elif speed_kmph <= speed_limit + 10:
            return 40
        elif speed_kmph <= speed_limit + 20:
            return 70
        else:
            return 100
    
    def _calculate_time_risk(self, hour: int, day_of_week: int) -> float:
        """Calculate risk based on time (0-100)"""
        # Higher risk during peak enforcement hours
        peak_hours = [8, 9, 17, 18, 19]  # Morning and evening rush
        
        if hour in peak_hours:
            return 80
        elif 6 <= hour <= 22:
            return 50
        else:
            return 20
    
    def _get_risk_level(self, score: float) -> str:
        """Convert score to risk level"""
        if score >= 75:
            return "high"
        elif score >= 40:
            return "medium"
        else:
            return "low"
    
    def _get_recommendations(self, risk_score: float, speed_kmph: float) -> List[str]:
        """Provide recommendations based on risk"""
        recommendations = []
        
        if risk_score >= 75:
            recommendations.append("⚠️ High violation risk! Reduce speed immediately")
            recommendations.append("📍 Camera zone ahead - follow speed limits")
        elif risk_score >= 40:
            recommendations.append("⚡ Moderate risk - maintain safe speed")
            recommendations.append("👀 Stay alert for traffic cameras")
        else:
            recommendations.append("✅ Low risk - continue safe driving")
        
        if speed_kmph > 80:
            recommendations.append("🚗 Consider reducing speed for safety")
        
        return recommendations
    
    def save_model(self, filepath: str):
        """Save model to file"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            pickle.dump(self, f)
    
    @classmethod
    def load_model(cls, filepath: str):
        """Load model from file"""
        if not os.path.exists(filepath):
            # Return new model if file doesn't exist
            return cls()
        
        with open(filepath, 'rb') as f:
            return pickle.load(f)


# Initialize and save default model
if __name__ == "__main__":
    model = ViolationRiskModel()
    model.save_model("models/risk_model.pkl")
    print(f"✅ Model v{model.model_version} created and saved")
