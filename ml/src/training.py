"""Model training pipeline"""
import pandas as pd
import numpy as np
import lightgbm as lgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_recall_fscore_support, roc_auc_score
import mlflow
import mlflow.lightgbm
from typing import Dict, Tuple


def train_model(features: pd.DataFrame,
                target: str = 'entered_camera',
                test_size: float = 0.2,
                random_state: int = 42) -> Tuple[lgb.Booster, Dict]:
    """
    Train LightGBM model for camera entry prediction.
    
    Returns:
        model: Trained LightGBM booster
        metrics: Dictionary of evaluation metrics
    """
    # Prepare data
    feature_cols = [
        'distance_to_nearest_camera',
        'speed_over_limit',
        'heading_alignment',
        'accel_mean'
    ]
    
    X = features[feature_cols].fillna(0)
    y = features[target].astype(int)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    # Train model
    train_data = lgb.Dataset(X_train, label=y_train)
    test_data = lgb.Dataset(X_test, label=y_test, reference=train_data)
    
    params = {
        'objective': 'binary',
        'metric': 'binary_logloss',
        'boosting_type': 'gbdt',
        'num_leaves': 31,
        'learning_rate': 0.05,
        'feature_fraction': 0.9,
        'bagging_fraction': 0.8,
        'bagging_freq': 5,
        'verbose': 0
    }
    
    model = lgb.train(
        params,
        train_data,
        num_boost_round=100,
        valid_sets=[test_data],
        callbacks=[lgb.early_stopping(stopping_rounds=10)]
    )
    
    # Evaluate
    y_pred = model.predict(X_test)
    y_pred_binary = (y_pred > 0.5).astype(int)
    
    precision, recall, fscore, _ = precision_recall_fscore_support(
        y_test, y_pred_binary, average='binary', zero_division=0
    )
    auc = roc_auc_score(y_test, y_pred)
    
    metrics = {
        'precision': precision,
        'recall': recall,
        'fscore': fscore,
        'auc': auc
    }
    
    # Log to MLflow
    with mlflow.start_run():
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.lightgbm.log_model(model, "model")
    
    return model, metrics

