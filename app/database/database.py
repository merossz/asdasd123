from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import create_engine, DateTime, func, text
from sqlalchemy.pool import NullPool
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column

from app.config import settings

engine = create_engine(settings.get_db_url)

engine_null_pool = create_engine(settings.get_db_url, poolclass=NullPool)


SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
SessionLocal_null_pool = sessionmaker(bind=engine_null_pool, expire_on_commit=False)


Base = declarative_base()
