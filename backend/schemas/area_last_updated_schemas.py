from datetime import datetime
from pydantic import BaseModel
class AreaLastUpdatedResponse(BaseModel):
    stock_updated_at: datetime | None = None
    ward_updated_at: datetime | None = None