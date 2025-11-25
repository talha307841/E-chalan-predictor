# E-Chalan Predictive Safety System

Production-grade cross-platform mobile app + backend + ML pipeline that predicts entering challan (ticket) zones and warns drivers before violations.

## 🎯 Overview

E-Chalan helps drivers avoid traffic violations by:
- **Real-time Alerts**: Notifications when approaching known camera zones
- **Predictive ML**: Machine learning models predict risk before entering zones
- **Crowd-sourced Data**: Users report new camera locations
- **Offline Support**: Works without internet connection

## 📁 Repository Structure

This is a monorepo containing:

- [`backend/`](./backend/) - FastAPI server with PostGIS
- [`ml/`](./ml/) - ML training pipeline and model export
- [`android/`](./android/) - Kotlin + Jetpack Compose Android app
- [`ios/`](./ios/) - Swift + SwiftUI iOS app
- [`infra/`](./infra/) - Terraform, Kubernetes, Docker configs
- [`docs/`](./docs/) - Documentation and guides
- [`ops/`](./ops/) - Runbooks and monitoring configs

## 🚀 Quick Start

### Backend

```bash
cd backend
docker-compose up -d
alembic upgrade head
python scripts/seed_cameras.py --sample
```

API available at `http://localhost:8000/docs`

### Mobile Apps

See individual READMEs in `android/` and `ios/` directories.

### ML Pipeline

```bash
cd ml
pip install -r requirements.txt
jupyter lab
```

## 📚 Documentation

- [Architecture Overview](./docs/architecture/overview.md)
- [Contributing Guide](./docs/CONTRIBUTING.md)
- [API Documentation](./backend/app/openapi.yaml)

## 🛠️ Tech Stack

- **Backend**: FastAPI, PostgreSQL + PostGIS, Celery, Redis
- **ML**: LightGBM, TensorFlow Lite, CoreML
- **Mobile**: Kotlin/Jetpack Compose (Android), Swift/SwiftUI (iOS)
- **Infra**: Kubernetes, Terraform, AWS

## 📋 Project Status

- ✅ Backend API and database schema
- ✅ ML pipeline structure
- 🚧 Mobile app skeletons (in progress)
- 🚧 CI/CD pipelines (in progress)
- ⏳ Production deployment

## 🤝 Contributing

See [CONTRIBUTING.md](./docs/CONTRIBUTING.md) for guidelines.

## 📄 License

MTY Consultency

## 🔗 Links

- [API Docs](http://localhost:8000/docs) (local)
- [Project Plan](./readme.md)

