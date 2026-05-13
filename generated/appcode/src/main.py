from fastapi import FastAPI
from fastapi.responses import JSONResponse
from src.routes import user_routes, auth_routes
from src.config import settings
from src.db import init_db

app = FastAPI(title=settings.APP_NAME)


@app.on_event("startup")
async def on_startup():
    await init_db()


app.include_router(user_routes.router)
app.include_router(auth_routes.router)


@app.get("/", tags=["Root"])
async def read_root():
    return JSONResponse(content={"message": "Welcome to the API"})
