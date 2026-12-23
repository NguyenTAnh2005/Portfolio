from app.core.app_config import AppSetting
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL = AppSetting.DB_URL
engine = create_engine(url=DB_URL)

SessionLocal = sessionmaker(
    autoflush=False, 
    autocommit=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
