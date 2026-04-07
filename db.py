from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./test.db"

# Creates DB connection check_same_thread=False → needed for SQLite + FastAPI
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Creates DB session factory
SessionLocal = sessionmaker(bind=engine)
# Base class for models
Base = declarative_base()