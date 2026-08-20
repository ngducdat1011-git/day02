from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ClubActivityBase(BaseModel):
    title: str
    description: str | None = None
    assignee_id: int |None = None
    status: str
    priority: str
    due_date: datetime |None = None


class ClubActivityCreate(ClubActivityBase):
    club_id: int


class ClubActivityUpdate(BaseModel):
    title: str |None = None
    description: str |None = None
    assignee_id: int |None = None
    status: str |None = None
    priority: str |None = None
    due_date: datetime |None = None


class ClubActivityResponse(ClubActivityBase):
    id: int
    club_id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )