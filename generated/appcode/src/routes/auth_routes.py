from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from src.services import auth_service

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    token = auth_service.authenticate_user(form_data.username, form_data.password)
    if not token:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return {"access_token": token, "token_type": "bearer"}
