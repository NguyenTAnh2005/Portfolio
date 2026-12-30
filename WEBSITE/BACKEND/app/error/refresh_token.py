from app.core.exception import AppException
from fastapi import status

INVALID_REFRESH_TOKEN = AppException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    error_code="INVALID_REFRESH_TOKEN",
    message=f"❌ Phiên đăng nhập không hợp lệ, vui lòng đăng nhập lại."
)
