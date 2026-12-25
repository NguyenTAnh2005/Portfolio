from app.core.exception import AppException
from fastapi import status

WRONG_PASSWORD = AppException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    error_code="WRONG_PASSWORD",
    message=f" Email hoặc mật khẩu chưa chính xác. Vui lòng kiếm tra lại!"
)

NOT_ADMIN = AppException(
    status_code=status.HTTP_403_FORBIDDEN,
    error_code= "NOT_ADMIN",
    message=f" Chức năng đăng nhập hiện tại chỉ dành cho các tài khoản Admin!"
)
    