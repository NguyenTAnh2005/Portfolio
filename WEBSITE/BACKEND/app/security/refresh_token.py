import secrets
import hashlib
from datetime import datetime, timedelta, timezone
from app.schemas.refresh_token import TokenCreated


def hash(token_raw:str):
    """
    Hash theo thuật toán sha 256 kèm theo mã hóa sang hệ thập lục phân (hex).
    """
    token_hash = hashlib.sha256(token_raw.encode("utf-8")).hexdigest()
    return token_hash


def create(expires_delta_day:timedelta):
    """
    Function tạo một chuỗi refresh_token ngẫu nhiên kèm theo thời hạn sử dụng:
    1. Tạo chuỗi raw 32 ký tự 
    2: Tạo chuỗi refresh hash bằng cách gọi hàm
    3: Khởi tạo hạn sử dụng 
    4: Trả về kết quả.
    """
    raw = secrets.token_urlsafe(32)
    hashed = hash(token_raw=raw)

    expire_time = datetime.now(timezone.utc) + expires_delta_day

    return TokenCreated(
        raw= raw,
        hashed=hashed,
        expires_at=expire_time
    )