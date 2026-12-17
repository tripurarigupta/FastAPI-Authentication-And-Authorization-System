import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DB_CONNECTION = os.getenv("DB_CONNECTION")



engine = create_engine(DB_CONNECTION)

Base = declarative_base()

SessionLocal = sessionmaker(
    autoflush= False,
    autocommit = False,
    bind = engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()