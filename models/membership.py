# models/membership_plan.py
from beanie import Document, Indexed
from pydantic import Field
from typing import Optional, Literal
from datetime import datetime

class MembershipPlan(Document):
    # Unique plan name
    name: Indexed(str, unique=True) = Field(..., description="Plan name")

    # Enum for plan type
    type: Literal["monthly", "half-year", "yearly"] = Field(..., description="Plan type")

    duration_in_months: int = Field(..., description="Duration in months")
    price: float = Field(..., description="Plan price")
    description: Optional[str] = Field(None, description="Plan description")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "membership_plan"  # MongoDB collection name

    class Config:
        schema_extra = {
            "example": {
                "name": "Premium Yearly",
                "type": "yearly",
                "duration_in_months": 12,
                "price": 199.99,
                "description": "Access to all facilities and premium classes"
            }
        }
