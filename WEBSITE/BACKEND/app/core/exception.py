from enum import Enum
from app.schemas.response import AppResponse

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


class AppException(Exception):
    """
        Class báo lỗi chung
    """
    status_code: int = 500
    error_code: str = "INTERNAL_SERVER_ERROR"
    message: str = f"❌ Đã có lỗi từ máy chủ, vui lòng thử lại sau."

    def __init__(
            self,
            message: str | None = None,
            error_code: str | Enum | None = None,
            status_code: int | None = None
    ):
        if message is not None:
            self.message = message

        if error_code is not None:
            # Nếu error được truyền theo biến có sẵn
            if isinstance(error_code, Enum):
                self.error_code = error_code.value
            self.error_code = error_code

        if status_code is not None:
            if isinstance(status_code, Enum):
                """
                Nếu là enum thì lấy value của enum, còn lại thì gán thẳng (int)
                """
                self.status_code = status_code.value
            self.status_code = status_code

        # Cho class cha là Exception có sẵn của Python thông tin về lỗi
        super().__init__(self.message)


def register_handler(app: FastAPI):
    """
        Đăng ký handler. 
    """
    @app.exception_handler(AppException)
    async def app_exc_handler(
        request: Request,
        exc: AppException
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content= jsonable_encoder(
                AppResponse(
                    success=False,
                    message=exc.message,
                    error_code=exc.error_code,
                    data=None
                )
            )
        )