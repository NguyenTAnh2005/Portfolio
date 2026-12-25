"""
Get token 
Create token 
Update revoked 
Clean 
"""

from sqlalchemy.orm import Session
from datetime import datetime, timezone

from app.models.auth import RefreshToken
from app.schemas import refresh_token as SchemasToken
from app.error import refresh_token as RefreshTokenError


def create(db: Session, create_data: SchemasToken.Create):
    new_token = RefreshToken(**create_data.model_dump())
    db.add(new_token)
    db.commit()
    db.refresh(new_token)

    return new_token

