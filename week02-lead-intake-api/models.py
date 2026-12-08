"""Data models: what a lead looks like in the API and in the database."""
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from pydantic import field_validator
from sqlmodel import Field, SQLModel

from phones import normalize_pk_phone


class LeadStatus(str, Enum):
    new = "new"
    contacted = "contacted"
    qualified = "qualified"
    closed = "closed"


class LeadBase(SQLModel):
    name: str = Field(min_length=2, max_length=100)
    phone: str
    city: str = Field(default="Lahore", max_length=50)
    budget_pkr: Optional[int] = Field(default=None, ge=0)
    message: Optional[str] = Field(default=None, max_length=1000)
    source: str = Field(default="api", max_length=30)

    @field_validator("phone")
    @classmethod
    def clean_phone(cls, v: str) -> str:
        return normalize_pk_phone(v)  # raises ValueError -> FastAPI returns 422


class Lead(LeadBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    phone: str = Field(index=True, unique=True)
    status: LeadStatus = Field(default=LeadStatus.new)
    event_id: Optional[str] = Field(default=None, index=True, unique=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class LeadCreate(LeadBase):
    pass


class LeadUpdate(SQLModel):
    status: Optional[LeadStatus] = None
    message: Optional[str] = None


class FormData(SQLModel):
    name: str
    phone: str
    city: str = "Lahore"
    budget: Optional[int] = None
    message: Optional[str] = None


class WebhookPayload(SQLModel):
    event_id: str
    form: str
    data: FormData
