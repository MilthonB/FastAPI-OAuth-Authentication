

from fastapi import FastAPI
import logging
from app.routes.google_auth_routes import route
# from starlette.middleware.sessions import SessionMiddleware
# from starlette.middleware.sessions import SessionMiddleware
from starlette.middleware.sessions import SessionMiddleware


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


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Application has started")


@app.on_event("shutdown")
async def shutdown_envent() -> None:
    logger.info("Application is shutting down")


    