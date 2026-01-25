
from fastapi import APIRouter, Request, Depends
from app.controllers.google_auth_controller import GoogleAuthController
from app.dependencies.google_dependencies import get_google_oauth_controller



route:APIRouter =  APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@route.get("/google/login")
async def google_login(
    request: Request,
    controller: GoogleAuthController = Depends(get_google_oauth_controller)
    ) :
    return await controller.google_login(request=request)

@route.get("/google/callback")
async def google_callback(
    request:Request,
    controller:GoogleAuthController = Depends(get_google_oauth_controller)
) -> dict:
    return await controller.google_callback(request=request)