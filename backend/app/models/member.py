"""Member model"""
from pydantic import BaseModel, Field
from typing import Optional


class Member(BaseModel):
    """Member model"""
    uid: Optional[str] = Field(None, description="Member UID")
    sharing_operation_id: str = Field(..., description="Sharing operation ID")
    ean: str = Field(..., min_length=18, max_length=18, description="EAN code (18 characters)")
    street: Optional[str] = Field(None, min_length=2, max_length=50, description="Street")
    number: Optional[str] = Field(None, min_length=1, max_length=10, description="Street number")
    zip_code: Optional[int] = Field(None, ge=0, le=1000000, description="ZIP code")
    city: Optional[str] = Field(None, min_length=2, max_length=50, description="City")
    country: Optional[str] = Field(None, min_length=2, max_length=50, description="Country")

