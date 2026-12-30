"""
# Get account hiện tại 
# Get admin hiện tại 
"""
import jwt
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt import ExpiredSignatureError, InvalidTokenError
from pydantic import ValidationError
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.app_config import AppSetting
from app.dependencies.db import get_db
from app.error import jwt as JwtError
from app.schemas.auth import TokenPayload
from app.repositories import account as AccountRepository
from app.models import Account
from app.models.enums import RoleType

# HTTPBearer: Swagger hiện ô paste token (không cần endpoint form-encoded).
# auto_error=False để mình tự raise AppException → response lỗi đồng bộ toàn hệ thống.
bearer = HTTPBearer(auto_error=False)
ALGORITHM = "HS256"


def get_current_account(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db)
):
    """
        Giải mã Bearer token, trả về Account hiện tại. Raise AppException nếu lỗi.
    """

    # 1. Thiếu / sai header 
    if credentials is None or not credentials.credentials:
        raise JwtError.MISSING_TOKEN
    token = credentials.credentials  # token đã được tách sẵn chuỗi "Bearer "

    # 2. Decode
    try:
        payload = jwt.decode(jwt=token, key=AppSetting.SECRET_KEY, algorithms=ALGORITHM)
        token_data = TokenPayload(**payload)

    # 2.1 Lỗi hết hạn token  
    except ExpiredSignatureError:
        raise JwtError.TOKEN_EXPIRED
    # 2.2 Lỗi token, validate lỗi
    except (InvalidTokenError, ValidationError): 
        raise JwtError.INVALID_TOKEN

    # 2.3 Lỗi thiếu data hoặc sub 
    if token_data.data is None or token_data.sub is None:
        raise JwtError.INVALID_TOKEN

    # 3. Truy vấn Account
    db_account = AccountRepository.get_account(
        db=db, account_id=token_data.data
    )

    # 4. Trả về account 
    return db_account


def get_current_admin(current_account: Account = Depends(get_current_account)):
    """ Kiểm tra quyền admin"""
    if current_account.role != RoleType.ADMIN: 
        raise JwtError.FORBIDDEN_ACCESS

    return current_account

    
