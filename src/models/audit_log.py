from datetime import datetime

from beanie import Document


class AuditLog(Document):
    user_id: str
    action: str
    ip: str
    timestamp: datetime = datetime.utcnow()

    class Settings:
        name = "audit_logs"