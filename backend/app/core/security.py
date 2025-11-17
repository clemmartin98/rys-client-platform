"""Security utilities for OAuth and authentication"""
import secrets
from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from app.core.config import settings

security = HTTPBearer()


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """Verify JWT token from Auth0"""
    try:
        token = credentials.credentials
        # Verify token with Auth0 public key
        # In production, fetch the public key from Auth0
        payload = jwt.decode(
            token,
            options={"verify_signature": False}  # In production, verify signature
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )


def get_current_user_email(token_data: dict = Depends(verify_token)) -> str:
    """Extract user email from token"""
    email = token_data.get("email")
    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email not found in token"
        )
    return email

