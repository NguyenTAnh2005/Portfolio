from app.core.app_config import AppSetting
import jwt
from datetime import datetime, timedelta, timezone
from pydantic import EmailStr


ALGORITHM = "HS256"
def create(
    id: int,
    email: EmailStr,
    expires_delta: timedelta | None = None
):
    """
    Tạo token jwt.
    Đầu vào: id, email, time exp
    Đầu ra: Chuỗi token 
    """
    now = datetime.now(timezone.utc)
    if expires_delta is None:
        expires_delta = timedelta(
            minutes= AppSetting.ACCESS_TOKEN_TTL_MIN
        )
    expires = now + expires_delta

    payload = {
        "sub": email,   # Subject
        "data": id,
        "iat": now,     # Issued at
        "exp": expires  # expires
    }

    token = jwt.encode(
        payload= payload,
        key= AppSetting.SECRET_KEY,
        algorithm= ALGORITHM
    )

    return token


