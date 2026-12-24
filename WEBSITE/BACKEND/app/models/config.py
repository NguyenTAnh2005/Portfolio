from sqlalchemy import String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base
from datetime import datetime

class Config(Base):
    __tablename__= "config"
    # id, name, value
    # * Kiểm tra xem chạy seed data chưa mỗi khi chạy sever?  
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    value: Mapped[dict] = mapped_column(JSONB, nullable=False)

