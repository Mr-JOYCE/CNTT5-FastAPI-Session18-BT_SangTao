from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DB_URL = os.getenv('DATABASE_URL', 'mysql+pymysql://user:password@localhost:3306/workshop_db')

engine = create_engine(DB_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def init_db():
    from .Models import base as models_base
    models_base.Base.metadata.create_all(bind=engine)
