from sqlalchemy import create_engine # type: ignore
from sqlalchemy.orm import declarative_base, sessionmaker # pyright: ignore[reportMissingImports]
from .config import settings # type: ignore

# Synchronous engine for PostgreSQL
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False
)

Base = declarative_base()

# Dependency to get a database session (synchronous)
def get_db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()