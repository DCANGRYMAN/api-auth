from datetime import datetime
from enum import Enum

from beanie import Document
from pydantic import EmailStr
from pymongo import IndexModel


class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"


class User(Document):
    name: str
    email: EmailStr
    password_hash: str
    role: Role = Role.USER
    is_verified: bool = False
    is_active: bool = True
    failed_attempts: int = 0
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()

    class Settings:
        name = "users"
        indexes = [IndexModel("email", unique=True)]