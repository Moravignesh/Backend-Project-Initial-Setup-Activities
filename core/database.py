import logging
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.exc import OperationalError

from core.config import settings

logger = logging.getLogger(__name__)

# ─────────────────────────────────────────────
# Engine
# ─────────────────────────────────────────────
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,       # Reconnects on stale connections
    pool_recycle=300,         # Recycle connections every 5 minutes
    pool_size=10,
    max_overflow=20,
    echo=settings.DEBUG,      # Log SQL when DEBUG=True
)

# ─────────────────────────────────────────────
# Session Factory
# ─────────────────────────────────────────────
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# ─────────────────────────────────────────────
# Declarative Base
# ─────────────────────────────────────────────
class Base(DeclarativeBase):
    pass


# ─────────────────────────────────────────────
# Dependency — FastAPI route injection
# ─────────────────────────────────────────────
def get_db():
    """Yield a DB session and guarantee cleanup."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ─────────────────────────────────────────────
# Connectivity check (used at startup)
# ─────────────────────────────────────────────
def verify_db_connection() -> bool:
    """Return True if the database is reachable, False otherwise."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        logger.info("Database connection verified successfully.")
        return True
    except OperationalError as exc:
        logger.error(f" Database connection failed: {exc}")
        return False
