import logging
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from core.config import settings
from core.database import verify_db_connection

# ── Routes ────────────────────────────────────────────────────────────────────
from routes import (
    admin,
    ai_chatbot,
    ai_document,
    ai_resume,
    auth,
    marketplace,
    notifications,
    subscriptions,
    tenants,
    users,
)

# ─────────────────────────────────────────────
# Logging Configuration
# ─────────────────────────────────────────────
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s | %(levelname)-8s | %(name)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────
# Lifespan (startup / shutdown)
# ─────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION} [{settings.APP_ENV}]")
    db_ok = verify_db_connection()
    if not db_ok:
        logger.warning(
            "⚠️  Database is NOT reachable. "
            "Ensure MySQL is running and .env credentials are correct."
        )
    yield
    logger.info("🛑 Application shutdown complete.")


# ─────────────────────────────────────────────
# FastAPI Instance
# ─────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "Backend REST API built with FastAPI, MySQL, SQLAlchemy, Alembic, and JWT Auth.\n\n"
        "Use `/docs` for the interactive Swagger UI or `/redoc` for ReDoc."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

# ─────────────────────────────────────────────
# CORS Middleware
# ─────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS_LIST,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────────────────────
# Global Exception Handlers
# ─────────────────────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception on {request.method} {request.url}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An unexpected error occurred. Please try again later."},
    )


@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": f"Route '{request.url.path}' not found."},
    )


# ─────────────────────────────────────────────
# Core / System Routes
# ─────────────────────────────────────────────
@app.get(
    "/health",
    tags=["System"],
    summary="Health check",
    response_description="Service health status",
)
def health_check():
    """
    Returns the current health status of the application and its dependencies.

    - **status**: overall service state (`healthy` / `degraded`)
    - **database**: whether the MySQL connection is reachable
    """
    db_ok = verify_db_connection()
    return {
        "status": "healthy" if db_ok else "degraded",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
        "database": "connected" if db_ok else "unreachable",
    }


@app.get(
    "/version",
    tags=["System"],
    summary="Application version",
)
def version():
    """Returns the current application version and environment info."""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
    }


# ─────────────────────────────────────────────
# Feature Routers
# ─────────────────────────────────────────────
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tenants.router)
app.include_router(marketplace.router)
app.include_router(subscriptions.router)
app.include_router(notifications.router)
app.include_router(admin.router)
app.include_router(ai_chatbot.router)
app.include_router(ai_resume.router)
app.include_router(ai_document.router)
