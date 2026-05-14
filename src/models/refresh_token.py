from datetime import datetime

from beanie import Document
from pydantic import Field
from bson import ObjectId


class RefreshToken(Document):
    user_id: str
    token_hash: str
    expires_at: datetime
    revoked: bool = False

    class Settings:
        name = "refresh_tokens"