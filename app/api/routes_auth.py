from fastapi import APIRouter
from pydantic import BaseModel
from app.core.security import create_token


router=APIRouter()

class Authinput(BaseModel):
    username:str
    password:str


@router.post('/login')
def login(auth:Authinput):
    if auth.username == 'sanket' and (auth.password == '2006'):
        token=create_token({"sub":auth.username})
        return {'access token':token}

    return {'error':'ivalid credentials'}
