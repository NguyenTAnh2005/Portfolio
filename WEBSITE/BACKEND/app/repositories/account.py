"""
# Get user theo id: 
# Cập nhật email, username: 
# Cập nhật Password:
# Get user theo email: Hỗ trợ tìm kiếm user khi đăng nhập 
"""

from sqlalchemy.orm import Session
from pydantic import EmailStr
from app.models import Account
from app.error import account as AccountError


def get_account(db: Session, account_id: int):
    db_account = db.query(Account).filter(Account.id == account_id).first()
    if not db_account:
        raise AccountError.ACCOUNT_NOT_FOUND
    return db_account

def get_account_by_email(db: Session, account_email: EmailStr):
    db_account = db.query(Account).filter(Account.email == account_email).first()
    if not db_account:
        raise AccountError.ACCOUNT_NOT_FOUND
    return db_account
