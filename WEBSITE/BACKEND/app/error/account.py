from app.core.exception import AppException
from fastapi import status

ACCOUNT_NOT_FOUND = AppException(
    message=f" Account không tồn tại trong hệ thống",
    error_code="ACCOUNT_NOT_FOUND",
    status_code=status.HTTP_404_NOT_FOUND,
)