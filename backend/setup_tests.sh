#!/bin/bash
# Setup script for testing environment

set -e

echo "🔧 Setting up E-Chalan testing environment..."

# Check if we're in the backend directory
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: Must be run from backend directory"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip --quiet

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt --quiet

# Verify pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "❌ Error: pytest not installed correctly"
    exit 1
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run tests:"
echo "  source venv/bin/activate"
echo "  pytest"
echo ""
echo "Or use the Makefile:"
echo "  make test-local"
