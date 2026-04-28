import firebase_admin
from firebase_admin import credentials, firestore
import os
from ..config import settings

def initialize_firebase():
    if not firebase_admin._apps:
        # Check for service account path in env, otherwise use default
        cred_path = settings.FIREBASE_SERVICE_ACCOUNT_PATH
        if cred_path and os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
        else:
            # Fallback to default credentials or mock for development
            try:
                firebase_admin.initialize_app()
            except Exception as e:
                print(f"Warning: Firebase could not be initialized with default credentials: {e}")
                # In a real scenario, we'd handle this more gracefully
    
    return firestore.client()

db = initialize_firebase()
