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


def get_by_token(db: Session, token_hash: str):
    db_token = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if not db_token: 
        raise RefreshTokenError.INVALID_REFRESH_TOKEN
    return db_token


def update_revoked(db: Session, db_token: RefreshToken):
    """
    Khi tạo mới row refresh token ta cần đánh dấu không sử dụng (revoked=True)
    cho token cũ, vẫn lưu lại Db để tránh tình trạng hacker có refresh token cũ
    và yêu cầu tạo mới access_token.
    """
    if db_token.revoked == False:
        db_token.revoked = True
    db.add(db_token)
    db.commit()
    db.refresh(db_token)

    return db_token


def update_all_revoked(db:Session, account_id: int):
    """
    Khi revoke = True thì có nghĩa nó đã được xác định 
    là không sử dụng rồi nhưng lại có nguồn khác gửi đến
    -> Chứng tỏ ai đó đang xâm nhập (Chủ hoặc hacker đang gửi request qua)
    -> Xử lý an toàn -> revoked toàn bộ token hiện có của user
    """
    query = db.query(RefreshToken).filter(RefreshToken.account_id == account_id)
    query.update({RefreshToken.revoked: True}, synchronize_session='fetch')
    db.commit()

    return


def clean(db: Session):
    """
    1 access_token chỉ sống 15 phút, 1 lần tạo mới kéo theo tạo mới 1 access_token mới.
    Kéo theo sẽ có khá nhiều row ở bảng này. Do đó, việc dọn dẹp là khá cần thiết. 
    Và chỉ dọn dẹp những token đã HẾT HẠN kể cả revoke=True hay False.
    token CÒN HẠN sẽ được để lại với mục đích đăng nhập hoặc chống xâm nhập trái phép. 
    """
    query = db.query(RefreshToken).filter(RefreshToken.expires_at < datetime.now(timezone.utc))
    deleted_count = query.delete(synchronize_session='fetch')
    db.commit()
    
    return deleted_count


