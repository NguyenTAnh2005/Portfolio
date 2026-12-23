from fastapi import FastAPI, Depends, status
from app.core.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.schemas.response import AppResponse
from app.core.exception import AppException, register_handler


app = FastAPI()


@app.get("/")
def welcome():
  return AppResponse(message=f"👋 Chào mừng đến với Backend!")

@app.get("/health")
def check_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return AppResponse(message="Hệ thống và Database hoạt động bình thường")
    except Exception:
        raise AppException(
            message=f"❌ Không thể kết nối đến Database",
            error_code="DB_CONNECTION_ERROR",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
