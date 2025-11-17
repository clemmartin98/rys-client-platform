"""Sharing operation model"""
from pydantic import BaseModel, Field
from typing import Optional


class SharingOperation(BaseModel):
    """Sharing operation model"""
    uid: Optional[str] = Field(None, description="Sharing operation UID")
    code: str = Field(..., min_length=2, max_length=50, description="Sharing operation code")
    name: str = Field(..., min_length=2, max_length=50, description="Sharing operation name")
    access_token: Optional[str] = Field(None, description="Access token for the sharing operation")

