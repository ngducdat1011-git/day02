from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClubBase(BaseModel):
    name: str
    description: str | None = None


class ClubCreate(ClubBase):
    owner_id: int


class ClubUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


class ClubResponse(ClubBase):
    id: int
    owner_id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )