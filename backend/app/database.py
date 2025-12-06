"""Database configuration and session management"""
import os
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from typing import Generator

from app.models import Base

# Get database URL from environment or use SQLite default for development
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./echalan.db"  # SQLite for local development
)

# Create engine
# Use StaticPool for SQLite (testing), otherwise use default pooling
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    
    # Enable spatialite extension for SQLite
    @event.listens_for(engine, "connect")
    def load_spatialite(dbapi_conn, connection_record):
        """Load SpatiaLite extension for spatial queries"""
        try:
            dbapi_conn.enable_load_extension(True)
            dbapi_conn.load_extension("mod_spatialite")
        except Exception:
            # SpatiaLite not available, skip spatial features
            pass
else:
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function to get database session.
    
    Yields:
        Session: SQLAlchemy database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)


def drop_db():
    """Drop all database tables (use with caution!)"""
    Base.metadata.drop_all(bind=engine)

