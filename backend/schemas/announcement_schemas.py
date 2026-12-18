from pydantic import BaseModel

class AnnouncementResponse(BaseModel):
    id: int
    hospital_ids: list[str]
    message: str
    title: str | None = None
    display_type: str = "ticker"
    start_at: str
    end_at: str
    is_active: bool
    created_at: str
    updated_at: str


class AddAnnouncementRequest(BaseModel):
    hospital_ids: list[str]
    message: str
    title: str | None = None
    display_type: str = "ticker"
    start_at: str
    end_at: str


class UpdateAnnouncementRequest(BaseModel):
    id: int
    hospital_ids: list[str]
    message: str | None = None
    title: str | None = None
    display_type: str | None = None
    start_at: str | None = None
    end_at: str | None = None
    is_active: bool | None = None


class AddAnnouncementCRUDRequest(BaseModel):
    message: str
    title: str | None = None
    display_type: str = "ticker"
    start_at: str
    end_at: str


class UpdateAnnouncementCRUDRequest(BaseModel):
    id: int
    message: str | None = None
    title: str | None = None
    display_type: str | None = None
    start_at: str | None = None
    end_at: str | None = None
    is_active: bool | None = None


class FetchActiveAnnouncementsResponse(BaseModel):
    id: int
    message: str
    title: str | None = None
    display_type: str = "ticker"
    start_at: str
    end_at: str