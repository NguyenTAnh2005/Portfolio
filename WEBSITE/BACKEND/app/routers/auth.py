from fastapi import APIRouter, Cookie, Depends, Response
from sqlalchemy.orm import Session

from app.core.app_config import AppSetting
from app.dependencies.db import get_db
from app.dependencies.auth import get_current_admin, get_current_account
from app.models import Account
from app.schemas.auth import LoginRequest, AuthData, LoginResponse
from app.schemas.response import AppResponse
from app.schemas.account import Response as AccountResponse
from app.services import auth as AuthService
from app.error import refresh_token as RefreshTokenError

BASE = AppSetting.API_URL
router = APIRouter(prefix=BASE+"/auth", tags=["Authentication"])

COOKIE_PATH = BASE+"/auth"  # cookie chỉ được gửi kèm các request /auth/*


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


@router.post("/logout")
def logout(
    response: Response,
    db: Session = Depends(get_db),
    refresh_token: str | None = Cookie(default=None, alias=AppSetting.REFRESH_TOKEN_KEY_COOKIE)
):
    if refresh_token is not None:
        AuthService.logout(db=db, refresh_token=refresh_token)

    response.delete_cookie(
        key=AppSetting.REFRESH_TOKEN_KEY_COOKIE,
        httponly=True,
        secure=AppSetting.COOKIE_SECURE,
        samesite="none",
        path=COOKIE_PATH
    )

    return AppResponse(
        message=f"🎉 Đăng xuất thành công.",
        data=None
    )


@router.post("/refresh-access-token")
def refresh_access(
    response: Response,
    db: Session = Depends(get_db),
    refresh_token: str| None = Cookie(default= None, alias=AppSetting.REFRESH_TOKEN_KEY_COOKIE)
):
    if refresh_token is None:
        raise RefreshTokenError.INVALID_REFRESH_TOKEN
    result = AuthService.refresh_access(db=db, refresh_token= refresh_token)
    _set_refresh_cookie(
        response= response,
        raw_token= result.refresh_token,
        max_age= result.expires_in
    )
    return AppResponse(
        message= f"🎉 Tạo mới phiên đăng nhập thành công.",
        data=LoginResponse(
            access_token=result.access_token,
            expires_in= result.expires_in,
            account= result.account
        )
    )


@router.get("/get-me", response_model=AppResponse[AccountResponse])
def getMe(
    current_account: Account = Depends(get_current_account)
):
    return AppResponse(
        data=AccountResponse.model_validate(current_account),
        message=f"🎉 Lấy thông tin tài khoản hiện tại thành công!"
    )


@router.post("/clean-token", response_model=AppResponse)
def clean_token(
    db: Session = Depends(get_db),
    current_admin: Account = Depends(get_current_admin)
):
    AuthService.clean_token(db=db)

    return AppResponse(
        message=f"🎉 Dọn dẹp các token hết hạn thành công.",
        data=None
    )

