from typing import Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

class AppResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "Success"
    data: T | None = None
    error_code: str | None = None