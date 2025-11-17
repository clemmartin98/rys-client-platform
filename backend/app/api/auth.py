"""Authentication and OAuth endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from app.core.config import settings
from app.core.security import get_current_user_email

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/login")
async def login():
    """Initiate OAuth login flow"""
    auth_url = (
        f"https://{settings.auth0_domain}/authorize"
        f"?response_type=code"
        f"&client_id={settings.auth0_client_id}"
        f"&redirect_uri={settings.auth0_callback_url}"
        f"&scope=openid profile email"
        f"&audience={settings.auth0_audience}"
    )
    return RedirectResponse(url=auth_url)


@router.get("/callback")
async def callback(code: str):
    """OAuth callback handler"""
    # Exchange code for token
    # In production, implement full OAuth flow
    return {"message": "OAuth callback", "code": code}


@router.get("/me")
async def get_current_user(email: str = Depends(get_current_user_email)):
    """Get current authenticated user"""
    return {"email": email}

