from fastapi import FastAPI
from fastapi.responses import JSONResponse
from src.routes import user, auth

app = FastAPI(title="User Management System")

app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])


@app.get("/health")
def health():
    return JSONResponse(content={"status": "healthy"})
