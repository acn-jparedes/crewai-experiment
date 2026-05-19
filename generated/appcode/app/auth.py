from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

router = APIRouter()


def fake_decode_token(token):
    # Normally you'd use something like jwt.decode()
    # This is just for demo purposes
    if token == "valid-token":
        return {"sub": "testuser"}
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user(token: str = Depends(oauth2_scheme)):
    user = fake_decode_token(token)
    return user


@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Dummy authentication
    if form_data.username == "testuser" and form_data.password == "testpass":
        return {"access_token": "valid-token", "token_type": "bearer"}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Incorrect username or password",
        headers={"WWW-Authenticate": "Bearer"},
    )
