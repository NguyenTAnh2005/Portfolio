from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    FE_URL: str
    DB_URL: str
    API_URL: str
    SECRET_KEY: str

    ACCESS_TOKEN_TTL_MIN: int = 15
    REFRESH_TOKEN_TTL_DAYS: int = 3
    # Biến refresh token lưu trên Cookie
    REFRESH_TOKEN_KEY_COOKIE : str = "refresh_token"
    COOKIE_SECURE: str
    
    FIRST_EMAIL:str
    FIRST_PASSWORD: str

    GITHUB_KEY: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"
        case_sensitive = True

AppSetting = Settings()