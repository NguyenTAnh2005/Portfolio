"""
# Login
# Logout

# Cấp access mới
# Clean refresh db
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
from app.core.app_config import AppSetting
from app.schemas import (
    refresh_token as SchemasRefreshToken,
    account as SchemasAccount,
    auth as SchemasAuth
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
    new_access_token = JwtService.create(
        email= db_account.email,
        id = db_account.id, 
        expires_delta= None
    )

    expires_day = timedelta(days=AppSetting.REFRESH_TOKEN_TTL_DAYS)
    new_refresh_token = RefreshTokenService.create(expires_delta_day= expires_day)
    
    refresh_token_db = SchemasRefreshToken.Create(
        account_id= db_account.id,
        # BỔ SUNG SCHEMAS 
        token_hash= new_refresh_token["hashed"],
        expires_at= new_refresh_token["expire"]
    )
    RefreshTokenRepo.create(db= db, create_data=refresh_token_db)

    # Trả về cho router
    return SchemasAuth.AuthData(
        access_token= new_access_token,
        refresh_token=new_refresh_token["raw"],
        expires_in= int(expires_day.total_seconds()),  # Max age của cookie quy định int
        account= SchemasAccount.Response.model_validate(db_account)
    )








