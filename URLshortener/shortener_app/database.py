# Prepare SQLite Database

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from .config import get_settings

engine = create_engine(
    get_settings().db_url, connect_args={"check_same_thread": False} #allows more than one request at a time to communicate with the database
)
# engine: the entry point to the database

SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)

Base = declarative_base() 
#connects the database engine to the SQLAlchemy functionality of the models

