from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "sqlite:///USER.db"

engine = create_engine(
    DATABASE_URL, echo=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

db = SessionLocal()

class Base(DeclarativeBase):
    pass

Base.metadata.create_all(engine)