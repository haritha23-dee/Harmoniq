import os
import supabase
from dotenv import load_dotenv
from supabase import create_client, Client
from supabase.lib.client_options import ClientOptions

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

opts = ClientOptions(postgrest_client_timeout=20.0)
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def sign_up(email, password):
    try:
        response = supabase.auth.sign_up({
            "email": email,
            "password": password
        })
        return True, "Account created successfully! Please login"

    except TimeoutError:
        return False, "Server Timeout: Supabase is waking up. Please wait 1 minute and try again."
    except Exception as e:
        return False, str(e)

def sign_in(email, password):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        return True, response.user.email
    except TimeoutError:
        return False, "Server Timeout: Check your internet connection or try again in a minute."
    except Exception as e:
        # Check if the error message contains 'timeout'
        if "timeout" in str(e).lower() or "read operation" in str(e).lower():
             return False, "API Timeout: Supabase server is taking too long to respond. Try again."
        return False, "Invalid Email or Password."
    
def get_google_auth_url():
    """Fetches the Google OAuth sign-in URL from supabase"""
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