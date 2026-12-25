from app.core.exception import AppException
from fastapi import status

MISSING_TOKEN = AppException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    error_code="MISSING_TOKEN",
    message="Chưa đăng nhập hoặc thiếu token!",
)

TOKEN_EXPIRED = AppException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    error_code="TOKEN_EXPIRED",
    message="Phiên đăng nhập đã kết thúc, vui lòng đăng nhập lại!",
)

INVALID_TOKEN = AppException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    error_code="INVALID_TOKEN",
    message="Token không hợp lệ hoặc đã bị thay đổi!",
)

FORBIDDEN_ACCESS = AppException(
    status_code=status.HTTP_403_FORBIDDEN,
    error_code="FORBIDDEN_ACCESS",
    message="Bạn không có quyền quản trị viên để thực hiện hành động này!"
)