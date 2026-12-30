from pydantic import BaseModel, Field, EmailStr
from app.schemas.account import Response as AccountResponse
from app.core.app_config import AppSetting

class TokenPayload(BaseModel):
    sub: str | None = None       # email
    data: int | None = None      # account id
    # Không cần khai báo exp / iat — Pydantic mặc định bỏ qua extra field,
    # còn PyJWT đã validate exp rồi.


class LoginRequest(BaseModel):
    email: EmailStr = Field(default= AppSetting.FIRST_EMAIL, min_length=3, max_length=255)
    password: str = Field(default=AppSetting.FIRST_PASSWORD, min_length=1, max_length=128)



class BaseAuth(BaseModel):
    access_token: str
    account: AccountResponse

class AuthData(BaseAuth):
    """
    Khung dữ liệu service trả về login và refresh access mới
    """
    expires_in: int     # Sẽ hết hạn trong mấy giây ( COOKIE đếm ngược)
    refresh_token: str



class LoginResponse(BaseAuth):
    """
    Khung dữ liệu dùng chung cho cả login và refresh access
    """
    token_type: str = "bearer"
