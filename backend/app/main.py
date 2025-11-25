"""FastAPI application entry point"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core import get_settings
from app.routes import cameras, telemetry, models, reports

settings = get_settings()

app = FastAPI(
    title="E-Chalan API",
    description="Predictive safety system for challan zone alerts",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else [],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(cameras.router, prefix=settings.api_v1_prefix, tags=["cameras"])
app.include_router(telemetry.router, prefix=settings.api_v1_prefix, tags=["telemetry"])
app.include_router(models.router, prefix=settings.api_v1_prefix, tags=["models"])
app.include_router(reports.router, prefix=settings.api_v1_prefix, tags=["reports"])


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "e-chalan-api",
        "version": "0.1.0"
    }


@app.get("/health")
async def health():
    """Detailed health check"""
    return {
        "status": "healthy",
        "environment": settings.environment
    }

