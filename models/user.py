# models/user.py
from beanie import Document, Indexed
from pydantic import EmailStr, Field
from typing import Optional, Literal
from datetime import datetime


class User(Document):
    fullname: str = Field(..., description="Full name of the user")
    email: Indexed(EmailStr, unique=True) = Field(..., description="Unique email address")
    phone_number: str = Field(..., description="Phone number of the user")
    password: Optional[str] = Field(None, description="Hashed password")
    profile_picture: Optional[str] = Field(None, description="URL to profile image")
    field: Optional[str] = Field(None, description="User's specialization or area of interest")

    role: Literal["customer", "trainer", "admin"] = Field(
        default="customer",
        description="User role in the system"
    )

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "users"  # MongoDB collection name

    class Config:
        schema_extra = {
            "example": {
                "fullname": "Jane Doe",
                "email": "jane.doe@example.com",
                "phone_number": "+2348012345678",
                "password": "hashed_password_here",
                "profile_picture": "https://example.com/jane.jpg",
                "field": "Fitness",
                "role": "customer"
            }
        }
