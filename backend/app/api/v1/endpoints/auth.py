import os
from fastapi import APIRouter, HTTPException
from app.models.user_schema import UserAuth, PasswordReset
from app.core.database import supabase  

router = APIRouter()

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")


def _ensure_supabase_available():
    if supabase is None:
        raise HTTPException(
            status_code=503,
            detail="Auth service is temporarily unavailable (database not configured)."
        )


@router.post("/signup")
async def sign_up(user: UserAuth):
    _ensure_supabase_available()
    try:
        response = supabase.auth.sign_up({
            "email": user.email,
            "password": user.password
        })
        return {"status": "success", "message": "Account created successfully! Please login."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/signin")
async def sign_in(user: UserAuth):
    _ensure_supabase_available()
    try:
        response = supabase.auth.sign_in_with_password({
            "email": user.email,
            "password": user.password
        })
        return {
            "status": "success",
            "access_token": response.session.access_token,
            "user_id": response.user.id,
            "email": response.user.email
        }
    except Exception as e:
        if "timeout" in str(e).lower() or "read operation" in str(e).lower():
            raise HTTPException(status_code=504, detail="API Timeout: Supabase server is taking too long.")
        raise HTTPException(status_code=401, detail="Invalid Email or Password.")


@router.get("/google-url")
async def get_google_auth_url():
    """Returns the OAuth URL for the frontend to redirect the user to."""
    _ensure_supabase_available()
    try:
        response = supabase.auth.sign_in_with_oauth({
            "provider": "google",
            "options": {
                "redirect_to": FRONTEND_URL
            }
        })
        return {"url": response.url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/reset-password")
async def reset_password(data: PasswordReset):
    _ensure_supabase_available()
    try:
        supabase.auth.reset_password_email(
            data.email,
            options={"redirect_to": f"{FRONTEND_URL}/reset-password"}
        )
        return {"status": "success", "message": "Password reset link sent! Check your spam folder."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))