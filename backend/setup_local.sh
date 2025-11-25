#!/bin/bash
# Local development setup script (without Docker)

set -e

echo "🚀 Setting up E-Chalan backend for local development..."

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Found Python $PYTHON_VERSION"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Check if PostgreSQL is available
if command -v psql &> /dev/null; then
    echo "✓ PostgreSQL client found"
else
    echo "⚠️  PostgreSQL client not found. You'll need PostgreSQL with PostGIS installed."
    echo "   Install: sudo apt-get install postgresql postgresql-contrib postgis"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Make sure PostgreSQL is running with PostGIS extension"
echo "2. Create database: createdb echalan"
echo "3. Enable PostGIS: psql -d echalan -c 'CREATE EXTENSION postgis;'"
echo "4. Set DATABASE_URL in .env file"
echo "5. Run migrations: alembic upgrade head"
echo "6. Seed data: python scripts/seed_cameras.py --sample"
echo "7. Start server: uvicorn app.main:app --reload"
echo ""

