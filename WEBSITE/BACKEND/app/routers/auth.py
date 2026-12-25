from fastapi import APIRouter, Cookie, Depends, Response
from sqlalchemy.orm import Session

from app.core.app_config import AppSetting
from app.dependencies.db import get_db
from app.dependencies.auth import get_current_admin
from app.models import Account
from app.models.enums import RoleType
from app.schemas.auth import LoginRequest, AuthData, LoginResponse
from app.schemas.response import AppResponse
from app.services import auth as AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

COOKIE_PATH = "/auth"  # cookie chỉ được gửi kèm các request /auth/*


def _set_refresh_cookie(response: Response, raw_token: str, max_age: int):
    response.set_cookie(
        key=AppSetting.REFRESH_TOKEN_KEY_COOKIE,
        value=raw_token,
        max_age=max_age,
        httponly=True,
        secure=AppSetting.COOKIE_SECURE,  # Chỉ gửi dữ liệu cookie qua HTTPS - bảo mật hơn
        samesite="none", # Khác domain giữa FE và BE
        path=COOKIE_PATH,
    )


@router.post("/login", response_model=AppResponse[LoginResponse])
def login(
    body: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    result = AuthService.login(db = db, email= body.email, password= body.password)
    _set_refresh_cookie(
        response= response,
        raw_token= result.refresh_token,
        max_age= result.expires_in
    )
    return AppResponse(
        message= f"🎉 Bạn đã đăng nhập thành công.",
        data=LoginResponse(
            access_token=result.access_token,
            expires_in= result.expires_in,
            account= result.account
        )
    )
