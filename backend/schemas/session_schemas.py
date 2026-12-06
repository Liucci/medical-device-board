from pydantic import BaseModel, ConfigDict
from supabase import Client
from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, Field

class BackendSession(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    user_id: str
    email: str
    password: str | None = None
    hospital_id: str | None = None
    hospital_name: str | None = None
    role: str | None = None
    display_name: str | None = None
    access_token: str | None = None
    refresh_token: str | None = None
    client: Client | None = None

class CurrentUserResponse(BaseModel):
    id: str
    hospital_id: str
    hospital_name: str
    role: str
    email: str
    display_name: str

class PendingMfaSession(BaseModel):
    user_id: str
    email: str
    password: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))