# database/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from core.config import settings
import time

while True:
    try:
        engine = create_engine(settings.DATABASE_URL)
        break
    except Exception as e:
        print("⏳ Waiting for database connection...", e)
        time.sleep(3)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
