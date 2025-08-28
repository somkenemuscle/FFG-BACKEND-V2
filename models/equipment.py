# models/equipment.py
from beanie import Document
from pydantic import Field, HttpUrl
from typing import Optional
from datetime import datetime

class Equipment(Document):
    name: str = Field(..., description="Equipment name")
    image: HttpUrl = Field(..., description="URL to the equipment image")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "equipment"  # MongoDB collection name

    class Config:
        schema_extra = {
            "example": {
                "name": "Treadmill",
                "image": "https://example.com/images/treadmill.jpg"
            }
        }
