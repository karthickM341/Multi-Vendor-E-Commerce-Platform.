from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


# ==========================================================
# Database Engine
# ==========================================================

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False,
)


# ==========================================================
# Session Factory
# ==========================================================

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# ==========================================================
# Base Model
# ==========================================================

Base = declarative_base()


# ==========================================================
# Database Dependency
# ==========================================================

def get_db():
    """
    Dependency for database session.

    Usage:
        db: Session = Depends(get_db)
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ==========================================================
# Create Tables
# ==========================================================

def create_tables():
    """
    Create all database tables.
    Used during development.
    """

    Base.metadata.create_all(bind=engine)