"""Feature engineering for ML models"""
import pandas as pd
import numpy as np
from typing import List


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate distance in meters using Haversine formula"""
    R = 6371000  # Earth radius in meters
    
    phi1 = np.radians(lat1)
    phi2 = np.radians(lat2)
    delta_phi = np.radians(lat2 - lat1)
    delta_lambda = np.radians(lon2 - lon1)
    
    a = (np.sin(delta_phi / 2) ** 2 +
         np.cos(phi1) * np.cos(phi2) * np.sin(delta_lambda / 2) ** 2)
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    
    return R * c


def compute_features(points: pd.DataFrame, cameras: pd.DataFrame) -> pd.DataFrame:
    """
    Compute features for each telemetry point.
    
    Features:
    - distance_to_nearest_camera: meters
    - speed_over_limit: km/h over speed limit
    - heading_alignment: angle difference to camera
    - accel_mean: rolling mean acceleration
    """
    features = points.copy()
    
    # Distance to nearest camera
    def min_distance_to_camera(row):
        distances = cameras.apply(
            lambda cam: haversine_distance(row['lat'], row['lng'], cam['lat'], cam['lng']),
            axis=1
        )
        return distances.min()
    
    features['distance_to_nearest_camera'] = features.apply(min_distance_to_camera, axis=1)
    
    # Speed over limit (if speed_limit available)
    if 'speed_kmph' in features.columns and 'speed_limit_kmph' in cameras.columns:
        # TODO: Match to nearest camera's speed limit
        features['speed_over_limit'] = features['speed_kmph'] - 60  # Placeholder
    else:
        features['speed_over_limit'] = 0.0
    
    # Heading alignment (placeholder)
    features['heading_alignment'] = 0.0
    
    # Rolling acceleration mean
    if 'accel' in features.columns:
        features['accel_mean'] = features['accel'].rolling(window=10, center=True).mean()
    else:
        features['accel_mean'] = 0.0
    
    return features

