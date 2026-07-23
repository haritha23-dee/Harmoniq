import os
from fastapi import APIRouter, HTTPException
from app.models.user_schema import UserAuth, PasswordReset
from app.core.database import supabase # Our singleton client

router = APIRouter()

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5500")

@router.post("/signup")
async def sign_up(user: UserAuth):
    try:
        response = supabase.auth.sign_up({
            "email": user.email,
            "password": user.password
        })
        return {"status": "success", "message": "Account created successfully! Please login."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def sign_in(user: UserAuth):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": user.email,
            "password": user.password
        })
        #frontend will store this access_token in localStorage
        return {
            "status": "success", 
            "access_token": response.session.access_token,
            "user": response.user.email
        }
    except Exception as e:
        if "timeout" in str(e).lower() or "read operation" in str(e).lower():
             raise HTTPException(status_code=504, detail="API Timeout: Supabase server is taking too long.")
        raise HTTPException(status_code=401, detail="Invalid Email or Password.")

@router.get("/google-url")
async def get_google_auth_url():
    """Returns the OAuth URL for the frontend to redirect the user to."""
    try:
        response = supabase.auth.sign_in_with_oauth({
            "provider": "google",
            "options": {
                "redirect_to": FRONTEND_URL # Dynamic redirect
            }
        })
        return {"url": response.url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/reset-password")
async def reset_password(data: PasswordReset):
    try:
        supabase.auth.reset_password_email(
            data.email, 
            options={"redirect_to": FRONTEND_URL}
        )
        return {"status": "success", "message": "Password reset link sent! Check your spam folder."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))