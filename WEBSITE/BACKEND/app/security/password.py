from pwdlib import PasswordHash

_password_hasher = PasswordHash.recommended()


def hash(plain_password: str) -> str:
    """Băm mật khẩu bằng Argon2id (mặc định của pwdlib)."""
    return _password_hasher.hash(plain_password)



