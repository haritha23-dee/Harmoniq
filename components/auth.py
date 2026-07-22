import os
import supabase
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def sign_up(email, password):
    try:
        response = supabase.auth.signup({
            "email": email,
            "password": password
        })
        return True, "Account created successfully! Please login"
    except Exception as e:
        return False, str(e)

def sign_in_user(email, password):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
    except Exception as e:
        return False, str(e)

def get_google_auth_url():
    try:
        response = supabase.auth.sign_in_with_oauth({
            "provider": "google",
            "options": {
                "redirect_to": "http://localhost:8501"      #localhost url of streamlit
            }
        })
        return response.url
    except Exception as e:
        return False, str(e)

def reset_password(email):
    try:
        supabase.auth.reset_password_email(email, options={"redirect to": "http://localhost:8501"})
        return True, "Password reset link sent to your email! If not check in your spam!!"
    except Exception as e:
        return False, str(e)

def sign_out():
    try:
        supabase.auth.sign_out()
    except Exception as e:
        pass