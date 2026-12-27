from fastapi import FastAPI, Depends, status
from app.dependencies.db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.schemas.response import AppResponse
from app.core.exception import AppException, register_handler

from app.core.app_config import AppSetting
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth


app = FastAPI()
register_handler(app)

origins = [
    AppSetting.FE_URL,
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Chỉ cho phép origins được gọi API
    allow_methods=["*"],    # Cho phép tất cả HTTP methods:
    allow_headers=["*"],    # Cho phép tất cả headers: Content-Type, Authorization,...
    allow_credentials=True  # Cho phép gửi thông tin xác thực như cookie, token, Authorization header
)

app.include_router(
    auth.router,
)

@app.get("/")
def welcome():
  return AppResponse(message=f"👋 Chào mừng đến với Backend!")

@app.get("/api/health")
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
