# E-Chalan Backend

FastAPI backend with PostGIS for camera data management, telemetry ingestion, and model serving.

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with PostGIS extension
- **ORM**: SQLAlchemy
- **Migrations**: Alembic
- **Task Queue**: Celery (for async processing)
- **API Docs**: OpenAPI/Swagger

## Setup

### Prerequisites

- Python 3.11+
- PostgreSQL 14+ with PostGIS extension
- Docker & Docker Compose (for local development)

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Seed sample data:
```bash
python scripts/seed_cameras.py
```

5. Start the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`  
API docs at `http://localhost:8000/docs`

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── core.py              # Config, settings
│   ├── database.py          # DB connection, session
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── routes/              # API route handlers
│   │   ├── cameras.py
│   │   ├── telemetry.py
│   │   ├── models.py
│   │   └── reports.py
│   └── services/            # Business logic
│       ├── camera_service.py
│       └── telemetry_service.py
├── alembic/                 # Database migrations
├── scripts/                 # Utility scripts
├── tests/                   # Test suite
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

## API Endpoints

- `GET /cameras?bbox=lat1,lng1,lat2,lng2` - Get cameras in bounding box
- `POST /telemetry` - Submit telemetry data
- `GET /model/latest` - Get latest model metadata
- `POST /report_camera` - Report a new camera location

See `app/openapi.yaml` for full API specification.

## Testing

```bash
pytest tests/ -v --cov=app
```

## Contributing

See [CONTRIBUTING.md](../docs/CONTRIBUTING.md) for guidelines.

