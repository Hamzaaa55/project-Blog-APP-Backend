# test_db.py
import time
from sqlalchemy import create_engine
from core.config import settings

print("--- Database Connection Test ---")

# This will try to create the SQLAlchemy engine using your .env file
try:
    print(f"Attempting to connect to the database")
    engine = create_engine(settings.DATABASE_URL)

    connection = engine.connect()

    print("✅ Database connection is successful!")

    connection.close()
    print("Connection closed.")

except Exception as e:
    print("❌ Database connection failed.")
    print(f"Error: {e}")

