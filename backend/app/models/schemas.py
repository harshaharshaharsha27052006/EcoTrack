"""Pydantic validation schemas for incoming API payloads."""

from datetime import date
from typing import Optional, Literal, Dict, Any
from pydantic import BaseModel, Field, field_validator


CategoryType = Literal["transportation", "food", "energy"]
BudgetPeriodType = Literal["daily", "weekly", "monthly"]


class RegisterRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    email: str = Field(..., min_length=5, max_length=120)
    password: str = Field(..., min_length=6, max_length=128)
    location: Optional[str] = Field(default="India", max_length=80)

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        v = v.strip().lower()
        if "@" not in v or "." not in v.split("@")[-1]:
            raise ValueError("Invalid email address format")
        return v


class LoginRequest(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    firebase_id_token: Optional[str] = None


class ProfileUpdateRequest(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=80)
    location: Optional[str] = Field(default=None, max_length=80)
    household_size: Optional[int] = Field(default=None, ge=1, le=20)
    primary_commute: Optional[str] = Field(default=None, max_length=50)
    diet_preference: Optional[str] = Field(default=None, max_length=50)


class ActivityCreateRequest(BaseModel):
    category: CategoryType
    activity_type: str = Field(..., min_length=2, max_length=60)
    quantity: float = Field(..., gt=0, le=1_000_000)
    unit: str = Field(..., min_length=1, max_length=30)
    activity_date: str = Field(..., description="YYYY-MM-DD")
    notes: Optional[str] = Field(default="", max_length=300)
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)
    verify_external: Optional[bool] = Field(default=False)

    @field_validator("activity_date")
    @classmethod
    def validate_date(cls, v: str) -> str:
        try:
            date.fromisoformat(v)
        except ValueError as exc:
            raise ValueError("activity_date must be in YYYY-MM-DD format") from exc
        return v


class ActivityUpdateRequest(BaseModel):
    category: Optional[CategoryType] = None
    activity_type: Optional[str] = Field(default=None, min_length=2, max_length=60)
    quantity: Optional[float] = Field(default=None, gt=0, le=1_000_000)
    unit: Optional[str] = Field(default=None, min_length=1, max_length=30)
    activity_date: Optional[str] = None
    notes: Optional[str] = Field(default=None, max_length=300)
    metadata: Optional[Dict[str, Any]] = None

    @field_validator("activity_date")
    @classmethod
    def validate_date(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            try:
                date.fromisoformat(v)
            except ValueError as exc:
                raise ValueError("activity_date must be in YYYY-MM-DD format") from exc
        return v


class BudgetRequest(BaseModel):
    period: BudgetPeriodType
    amount_kg: float = Field(..., gt=0, le=100_000)
    start_date: Optional[str] = None

    @field_validator("start_date")
    @classmethod
    def validate_start_date(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            try:
                date.fromisoformat(v)
            except ValueError as exc:
                raise ValueError("start_date must be in YYYY-MM-DD format") from exc
        return v


class CalculationPreviewRequest(BaseModel):
    category: CategoryType
    activity_type: str
    quantity: float = Field(..., ge=0, le=1_000_000)
    unit: str
    verify_external: Optional[bool] = False
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)
