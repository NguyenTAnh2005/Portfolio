from pydantic import BaseModel
from datetime import datetime

class Response(BaseModel):
    id: int
    account_id: int
    token_hash: str
    expires_at: datetime

    # Database tự lo mặc định nên khỏi cần ở đây
    # created_at: datetime
    # revoked: bool

    class Config:
        from_attributes = True


class Create(BaseModel):
    """
    Tạo đối tượng refresh token mới.
    """
    account_id: int
    token_hash: str
    expires_at: datetime


class TokenCreated(BaseModel):
    """
    Tạo mới refresh token bên security/refresh_token.py
    """
    raw: str
    hashed: str
    expires_at: datetime


    

    
    

