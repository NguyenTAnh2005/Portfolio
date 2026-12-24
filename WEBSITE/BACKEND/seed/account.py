from app.core.app_config import AppSetting
from app.security import password as PasswordService

account_password = PasswordService.hash(AppSetting.FIRST_PASSWORD)
account = {
    "name": "Admin_Nguyen",
    "password": account_password,
    "email": AppSetting.FIRST_EMAIL,
    "role" : "ADMIN"
}