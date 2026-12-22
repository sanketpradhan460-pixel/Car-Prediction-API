from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.config import settings
from app.core.security import create_token

router = APIRouter()


class AuthInput(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(auth: AuthInput):
    if auth.username == settings.AUTH_USERNAME and auth.password == settings.AUTH_PASSWORD:
        token = create_token({"sub": auth.username})
        return {"access_token": token, "token_type": "bearer"}

    raise HTTPException(status_code=401, detail="Invalid credentials")

