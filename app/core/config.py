import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    PROJECT_NAME = "Car Price Prediction API"
    API_KEY = os.getenv("API_KEY", "demo-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "secret")
    JWT_ALGORITHM = "HS256"
    JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "30"))
    AUTH_USERNAME = os.getenv("AUTH_USERNAME", "sanket")
    AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "2006")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
    MODEL_PATH = os.getenv("MODEL_PATH", "app/models/model.joblib")


settings = Settings()




