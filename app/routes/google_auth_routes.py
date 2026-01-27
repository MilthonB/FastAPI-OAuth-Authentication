
from fastapi import APIRouter, Request, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession
from app.controllers.google_auth_controller import GoogleAuthController
from app.dependencies.google_dependencies import get_google_oauth_controller
from app.core.database.db_core import get_db_connection



route:APIRouter =  APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@route.get("/google/login")
async def google_login(
    request: Request,
    controller: GoogleAuthController = Depends(get_google_oauth_controller, )
    ) :
    return await controller.google_login(request=request)

@route.get("/google/callback")
async def google_callback(
    request:Request,
    response:Response,
    controller:GoogleAuthController = Depends(get_google_oauth_controller),
    db_session: AsyncSession = Depends(get_db_connection)
) -> dict:

    res = await controller.google_callback(request=request, db_session=db_session)
    response.set_cookie(
        key="access_token",
        value=res,
        httponly=True,
        secure=True, # Solo Https (pon False en local)
        samesite="lax",
        # max_age=1800 # 30 mintos en segundos
    )

    return res