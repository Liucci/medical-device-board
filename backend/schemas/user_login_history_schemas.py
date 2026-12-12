from datetime import datetime
from pydantic import BaseModel


class UserLoginHistoryResponse(BaseModel):
    id: str
    user_id: str
    hospital_id: str
    display_name: str | None = None
    session_id: str | None = None
    event_type: str
    ip_address: str | None = None
    user_agent: str | None = None
    created_at: datetime