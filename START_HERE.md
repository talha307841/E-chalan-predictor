# 🚀 E-Chalan - Getting Started

Welcome! This guide will help you get the E-Chalan project up and running.

## 📋 Prerequisites

Before starting, ensure you have:

1. **Python 3.10+** (you have 3.10.12 ✓)
2. **PostgreSQL 14+ with PostGIS extension**
3. **pip** (Python package manager)

### Install Missing Dependencies

If you don't have `python3-venv`:
```bash
sudo apt install python3.10-venv
```

If you don't have PostgreSQL with PostGIS:
```bash
sudo apt install postgresql postgresql-contrib postgresql-14-postgis-3
```

## 🏃 Quick Start

### Step 1: Set Up Python Environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 2: Set Up Database

```bash
# Create database (if it doesn't exist)
createdb echalan

# Enable PostGIS extension
psql -d echalan -c "CREATE EXTENSION IF NOT EXISTS postgis;"
```

### Step 3: Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env and set your database URL:
# DATABASE_URL=postgresql://your_username:your_password@localhost:5432/echalan
```

### Step 4: Run Migrations

```bash
# Make sure you're in the backend directory with venv activated
alembic upgrade head
```

### Step 5: Seed Sample Data

```bash
python scripts/seed_cameras.py --sample
```

### Step 6: Start the Server

```bash
uvicorn app.main:app --reload
```

### Step 7: Test the API

Open your browser and visit:
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

Or test with curl:
```bash
# Get cameras
curl "http://localhost:8000/api/v1/cameras?bbox=24.8,67.0,24.9,67.1"

# Get latest model
curl "http://localhost:8000/api/v1/model/latest"
```

## 📁 Project Structure

```
e-chalan/
├── backend/          # FastAPI backend (start here!)
├── ml/              # ML training pipeline
├── android/         # Android app (Kotlin + Compose)
├── ios/             # iOS app (Swift + SwiftUI)
├── infra/           # Infrastructure as Code
├── docs/            # Documentation
└── ops/             # Operations runbooks
```

## 🐛 Troubleshooting

### "Module not found" errors
- Make sure virtual environment is activated: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Database connection errors
- Check PostgreSQL is running: `sudo systemctl status postgresql`
- Verify database exists: `psql -l | grep echalan`
- Check PostGIS is enabled: `psql -d echalan -c "\dx"`

### Port 8000 already in use
- Use a different port: `uvicorn app.main:app --reload --port 8001`

## 📚 Next Steps

1. ✅ Backend is running
2. Explore the API at http://localhost:8000/docs
3. Check out the mobile app skeletons in `android/` and `ios/`
4. Review the ML pipeline in `ml/`
5. Read the full project plan in `readme.md`

## 💡 Development Tips

- The API auto-reloads on code changes (thanks to `--reload` flag)
- Check `backend/tests/` for example API tests
- See `backend/app/openapi.yaml` for full API specification
- All code follows the structure outlined in the project plan

Happy coding! 🎉

