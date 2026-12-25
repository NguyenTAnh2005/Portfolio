from sqlalchemy import String, Boolean, ForeignKey, DateTime, Enum as SQLEnum, func
from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.models.base import Base
from app.models.enums import RoleType
from datetime import datetime


class Account(Base):
    __tablename__="account"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)

    # Map enum role type vào account model, mặc định là CLIENT
    role: Mapped[str] = mapped_column(SQLEnum(RoleType), default=RoleType.CLIENT, nullable=False)
    # relationship với TOKEN 
    refresh_token: Mapped[list["RefreshToken"]] = relationship(back_populates="account")


class RefreshToken(Base):
    __tablename__= "refresh_token"
    # id, user_id, token_hash, expires_at, created_at, revoked
    id: Mapped[int] = mapped_column(primary_key=True)
    account_id: Mapped[int] = mapped_column(ForeignKey("account.id", ondelete="CASCADE"), index=True)
    token_hash: Mapped[str] = mapped_column(String, nullable=False, index=True)
    expires_at: Mapped[datetime]= mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime]= mapped_column(DateTime(timezone=True), server_default=func.now())
    revoked: Mapped[bool] = mapped_column(Boolean, default=False)

    # relationship 
    account: Mapped["Account"] = relationship(back_populates="refresh_token")

