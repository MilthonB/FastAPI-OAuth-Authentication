

from fastapi import FastAPI
import logging
from app.routes.google_auth_routes import route
from app.routes.user_routes import route_user
# from starlette.middleware.sessions import SessionMiddleware
# from starlette.middleware.sessions import SessionMiddleware
from starlette.middleware.sessions import SessionMiddleware
# from app.init_db import init_db


app: FastAPI = FastAPI(
    title="FastAPI OAuth Authentication",
    description="A FastAPI application demonstrating OAuth authentication.",
    version="1.0.0",
)

app.add_middleware(
    SessionMiddleware,
    secret_key="your-secret-session-key",  # Replace with a secure secret key in environment variables
)


# configure logging

logger = logging.getLogger(__name__)

app.include_router(route)
app.include_router(route_user)


@app.on_event("startup")
async def startup_event() -> None:
    # await init_db() # si no tienes o no manejas alembic usa esto para inicializar la db
    logger.info("Application has started")


@app.on_event("shutdown")
async def shutdown_envent() -> None:
    logger.info("Application is shutting down")


    