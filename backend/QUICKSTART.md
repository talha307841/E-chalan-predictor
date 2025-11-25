# Quick Start Guide

## Option 1: Local Development (Recommended for now)

### Prerequisites
- Python 3.11+
- PostgreSQL 14+ with PostGIS extension
- Redis (optional, for Celery)

### Setup Steps

1. **Run setup script:**
   ```bash
   cd backend
   ./setup_local.sh
   ```

2. **Activate virtual environment:**
   ```bash
   source venv/bin/activate
   ```

3. **Configure database:**
   ```bash
   # Create database
   createdb echalan
   
   # Enable PostGIS
   psql -d echalan -c "CREATE EXTENSION postgis;"
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your database URL:
   # DATABASE_URL=postgresql://your_user:your_password@localhost:5432/echalan
   ```

5. **Run migrations:**
   ```bash
   alembic upgrade head
   ```

6. **Seed sample data:**
   ```bash
   python scripts/seed_cameras.py --sample
   ```

7. **Start the server:**
   ```bash
   uvicorn app.main:app --reload
   ```

8. **Access API docs:**
   - Open http://localhost:8000/docs in your browser

## Option 2: Docker (if you have Docker permissions)

```bash
cd backend
docker-compose up -d
```

Then access http://localhost:8000/docs

## Testing the API

```bash
# Get cameras in a bounding box (Karachi area)
curl "http://localhost:8000/api/v1/cameras?bbox=24.8,67.0,24.9,67.1"

# Get latest model
curl "http://localhost:8000/api/v1/model/latest"

# Report a camera
curl -X POST "http://localhost:8000/api/v1/report_camera" \
  -H "Content-Type: application/json" \
  -d '{
    "lat": 24.8607,
    "lng": 67.0011,
    "type": "speed",
    "speed_limit_kmph": 60
  }'
```

## Troubleshooting

- **PostGIS not found**: Install PostGIS extension: `sudo apt-get install postgresql-postgis`
- **Connection refused**: Make sure PostgreSQL is running: `sudo systemctl status postgresql`
- **Import errors**: Make sure virtual environment is activated and dependencies are installed

