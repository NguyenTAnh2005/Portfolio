from sqlalchemy import String, Boolean, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class Info(Base):
    __tablename__="info"
    # id fullname hometown gender major languages framework intro bio contact
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    hometown: Mapped[str] = mapped_column(String(50))
    # true for male, false for female.
    # CÁc dự án sau nên dùng enum định nghĩa giới tính riêng hẳn hoi nhé!
    gender: Mapped[bool] = mapped_column(Boolean, default=True)
    major: Mapped[str] = mapped_column(String(30))

    techstack: Mapped[dict] = mapped_column(JSONB, nullable=False)
    # {"language": [], "framework": [], "database": [], "tools": []}
    intro: Mapped[str] = mapped_column(Text)
    # [ { "type": "facebook", "url": "https://facebook.com/...", "visible": true}, {..}]
    contact: Mapped[dict] = mapped_column(JSONB, default=list)
    bio: Mapped[str] = mapped_column(String(500))

