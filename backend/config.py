"""
GObot Backend Configuration
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "GObot Smart Pump Vehicle Roadtrip Assistant")
    APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"

    # Firebase
    FIREBASE_CREDENTIALS: str = os.getenv("FIREBASE_CREDENTIALS", "")
    FIREBASE_PROJECT_ID: str = os.getenv("FIREBASE_PROJECT_ID", "gobot-ph")
    FIREBASE_SERVICE_ACCOUNT_PATH: str = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH", "backend/database/serviceAccountKey.json")

    # API Keys
    OPENROUTESERVICE_KEY: str = os.getenv("ORS_API_KEY", "")
    OSRM_BASE_URL: str = os.getenv("OSRM_URL", "http://router.project-osrm.org")

    # AI Engine
    MISTRAL_MODEL_PATH: str = os.getenv("MISTRAL_MODEL_PATH", "./ai_engine/models/mistral-7b-instruct.gguf")
    EMBEDDING_MODEL_NAME: str = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")

    # Data
    DATABASE_DIR: str = os.getenv("DB_DIR", os.path.join(os.path.dirname(__file__), "..", "database"))

    # Quality thresholds (for AAES)
    QUALITY_THRESHOLD: float = float(os.getenv("QUALITY_THRESHOLD", "9.5"))
    MAX_ITERATIONS: int = int(os.getenv("MAX_ITERATIONS", "10"))

settings = Settings()
