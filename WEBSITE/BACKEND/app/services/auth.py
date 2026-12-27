"""
## Login
## Logout

## Cấp access mới
## Clean refresh db
"""
from sqlalchemy.orm import Session
from pydantic import EmailStr
from datetime import timedelta

from app.repositories import (
    account as AccountRepository,
    refresh_token as RefreshTokenRepo
)
from app.security import (
    password as PasswordService,
    jwt as JwtService,
    refresh_token as RefreshTokenService
)
from app.error import auth as AuthError
from app.models.enums import RoleType
from app.models.auth import RefreshToken, Account
from app.core.app_config import AppSetting
from app.schemas import (
    refresh_token as SchemasRefreshToken,
    account as SchemasAccount,
    auth as SchemasAuth
)
from app.error import refresh_token as RefreshTokenError


def _create_new_token(db: Session, db_account: Account):
    """
    Helper hỗ trợ tạo mới token. 
    """
    # 1. Access token 
    new_access_token = JwtService.create(
        email= db_account.email,
        id = db_account.id, 
        expires_delta= None
    )

    # 2. Refresh token 
    expires_day = timedelta(days=AppSetting.REFRESH_TOKEN_TTL_DAYS)
    new_refresh_token = RefreshTokenService.create(expires_delta_day= expires_day)
    refresh_token_db = SchemasRefreshToken.Create(
        account_id= db_account.id,
        token_hash= new_refresh_token.hashed,
        expires_at= new_refresh_token.expires_at
    )
    RefreshTokenRepo.create(db= db, create_data=refresh_token_db)

    # 3. Encapclution
    return SchemasAuth.AuthData(
        access_token= new_access_token,
        refresh_token=new_refresh_token.raw,
        # Max age Cookie yêu cầu int, giây đếm ngược 
        expires_in= int(expires_day.total_seconds()),    
        account= SchemasAccount.Response.model_validate(db_account)
    )


def login(db: Session,email: EmailStr, password: str):
    """
    0. Validate - Pydantic lo 
    1. Có account theo email đó ?
    2. Mật khẩu có khớp ?
    3. Quyền admin ?
    4. Tạo mới Access token, Refresh token
    """
    # 1
    db_account = AccountRepository.get_account_by_email(db= db, account_email=email)
    
    # 2
    is_valid_password = PasswordService.verify(
        plain_password= password,
        hashed_password=db_account.password
    )
    if not is_valid_password: 
        raise AuthError.WRONG_PASSWORD

    # 3 
    if db_account.role != RoleType.ADMIN: 
        raise AuthError.NOT_ADMIN
    
    # 4
    return _create_new_token(db=db, db_account= db_account)


def _check_token_reused(db: Session, db_token: RefreshToken):
    """
    Khi phát hiện một token được gửi đến có giá trị revoked sẵn là True
    -> Chứng tỏ có ai đó đang sử dụng một refresh cũ.
    -> đã có người xâm nhập vì token này không dùng nữa, chẳng qua chưa hết hạn thôi.
    -> revoked = True toàn bộ
    -> Trả lỗi
    """
    if db_token.revoked == True:
        RefreshTokenRepo.update_all_revoked(db=db, account_id=db_token.account_id)
        raise RefreshTokenError.INVALID_REFRESH_TOKEN
    

def refresh_access(db: Session, refresh_token: str|None = None):
    """
    1. token in db ? 
    2. Revoked = true ??? --> hecker ?
    3. If revoked false --> gán true, cấp token mới 
    4. Return router 
    """
    # 1.
    db_token = RefreshTokenRepo.get_by_token(
        db=db, token_hash= RefreshTokenService.hash(refresh_token)
    )
    # 2. 
    _check_token_reused(db=db, db_token=db_token)

    # 3. 
    RefreshTokenRepo.update_revoked(db=db, db_token=db_token)
    db_account = AccountRepository.get_account(db=db, account_id=db_token.account_id)
    return _create_new_token(db=db, db_account=db_account)
    

def logout(db:Session, refresh_token: str):
    """
    1. token in db ? 
    2. revoke = true ?
    3. revoke = false ? 
    """
    db_token = RefreshTokenRepo.get_by_token(
        db= db, token_hash= RefreshTokenService.hash(refresh_token)
    )
    _check_token_reused(db=db, db_token= db_token)
    RefreshTokenRepo.update_revoked(db=db, db_token=db_token)


def clean_token(db: Session):
    """
    Chủ động dọn dẹp token 
    """
    RefreshTokenRepo.clean(db=db)









