import firebase_admin
from firebase_admin import auth, credentials
from fastapi import HTTPException, Security, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from config import settings
import json

# Initialize Firebase Admin if credentials are provided
if settings.FIREBASE_PROJECT_ID and settings.FIREBASE_PRIVATE_KEY:
    try:
        # Handle newlines in private key if they are literal \n strings
        private_key = settings.FIREBASE_PRIVATE_KEY.replace('\\n', '\n')
        cred_dict = {
            "type": "service_account",
            "project_id": settings.FIREBASE_PROJECT_ID,
            "private_key": private_key,
            "client_email": settings.FIREBASE_CLIENT_EMAIL,
            "token_uri": "https://oauth2.googleapis.com/token",
        }
        cred = credentials.Certificate(cred_dict)
        firebase_admin.initialize_app(cred)
    except Exception as e:
        print(f"Warning: Failed to initialize Firebase Admin: {e}")

security = HTTPBearer()

async def verify_token(authorization: HTTPAuthorizationCredentials = Security(security)):
    """
    Verify the Firebase JWT token provided in the Authorization header.
    """
    if not (settings.FIREBASE_PROJECT_ID and settings.FIREBASE_PRIVATE_KEY):
        # If Firebase is not configured, we might be in development or testing
        # For production, this should likely fail.
        return {"uid": "dev_user"}

    try:
        token = authorization.credentials
        decoded_token = auth.verify_id_token(token)
        return decoded_token
    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid authentication credentials: {e}"
        )
