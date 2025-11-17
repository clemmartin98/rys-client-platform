"""Client model"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, field_validator
import re


class Client(BaseModel):
    """Client model with advanced validation"""
    id: Optional[str] = None
    first_name: str = Field(..., min_length=2, max_length=50, description="First name")
    last_name: str = Field(..., min_length=2, max_length=50, description="Last name")
    email: str = Field(..., description="Valid email address")
    validation_ean: Optional[str] = Field(None, min_length=18, max_length=18, description="EAN code (18 characters)")
    available_eans: Optional[List[str]] = Field(default=[], description="List of available EANs")
    status: str = Field(default="member", description="Client status")
    phone: str = Field(..., min_length=0, max_length=15, description="Phone number")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation date")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Update date")

    @field_validator('email')
    @classmethod
    def validate_email(cls, v: str) -> str:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, v):
            raise ValueError('Invalid email format')
        return v

