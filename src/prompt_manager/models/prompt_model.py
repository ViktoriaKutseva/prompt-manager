
from datetime import datetime

from sqlmodel import Field, SQLModel


class PromptModel(SQLModel, table=True):
    prompt_id: int | None = Field(default=None, primary_key=True)
    title: str
    content: str
    tags: str | None = None  # Store tags as comma-separated string
    created_at: datetime = Field(default_factory=datetime.utcnow)


class PromptCreate(SQLModel):
    title: str
    content: str
    tags: str | None = None  # Store tags as comma-separated string