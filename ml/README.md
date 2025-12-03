# E-Chalan ML Pipeline

Machine learning pipeline for training and deploying predictive models for challan zone detection.

## Overview

This repository contains:
- Data preprocessing and feature engineering
- Model training (LightGBM baseline)
- Model evaluation and metrics
- Export to TFLite (Android) and CoreML (iOS)
- Model versioning and registry

## Structure

```
ml/
├── data/                    # Raw and processed datasets
│   ├── raw/                 # Raw telemetry data
│   ├── processed/           # Preprocessed features
│   └── labels/              # Generated labels
├── notebooks/               # Jupyter notebooks
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_training.ipynb
│   └── 04_evaluation.ipynb
├── src/                     # Python modules
│   ├── preprocessing.py
│   ├── features.py
│   ├── training.py
│   └── export.py
├── models/                  # Trained models (gitignored)
├── requirements.txt
└── Dockerfile
```

## Setup

### Prerequisites

- Python 3.11+
- Jupyter Lab
- Docker (for GPU training)

### Installation

```bash
pip install -r requirements.txt
```

### Local Development

1. Start Jupyter:
```bash
jupyter lab
```

2. Run notebooks in order:
   - `01_data_exploration.ipynb` - Explore telemetry data
   - `02_feature_engineering.ipynb` - Create features
   - `03_training.ipynb` - Train models
   - `04_evaluation.ipynb` - Evaluate and export

### Docker Training

For GPU-accelerated training:

```bash
docker build -t echalan-ml .

# For GPU (requires NVIDIA GPU + Container Toolkit)
docker run --gpus all -v $(pwd):/workspace echalan-ml python src/training.py

# For CPU (if no NVIDIA GPU available)
docker run -v $(pwd):/workspace echalan-ml python src/training.py
```

## Model Pipeline

1. **Data Collection**: Telemetry from mobile apps
2. **Preprocessing**: Map-matching, smoothing, quality filters
3. **Labeling**: Generate enter-in-T labels (true/false)
4. **Feature Engineering**: 
   - Distance to camera
   - Speed over limit
   - Heading alignment
   - Acceleration stats
5. **Training**: LightGBM with temporal/geographic splits
6. **Evaluation**: Precision@k, Recall@k, FPR, calibration
7. **Export**: TFLite (quantized) and CoreML formats
8. **Registry**: Upload to S3 with manifest

## Model Requirements

- **Size**: <= 2MB
- **Inference Time**: < 10ms on mid-tier phones
- **Accuracy**: Precision@5 > 0.8, FPR < 0.1

## Contributing

See [CONTRIBUTING.md](../docs/CONTRIBUTING.md)

