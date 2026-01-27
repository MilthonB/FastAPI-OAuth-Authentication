
from authlib.integrations.starlette_client import OAuth  # type: ignore
from fastapi import Request
from starlette.datastructures import URL
from app.services.user_services import get_or_create_user
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user_model import User
from app.helpers.create_access_token import create_access_token

class GoogleAuthController:

    def __init__(self, oauth: OAuth) -> None:
        self.oauth = oauth


    async def google_login(self,request: Request) -> str:
        redirect_uri: URL = request.url_for("google_callback")
        return await self.oauth.google.authorize_redirect(request,redirect_uri)  # type: ignore

    async def google_callback(self, request: Request, db_session: AsyncSession) -> dict:
        token = await self.oauth.google.authorize_access_token(request)  # type: ignore
        user_info = await self.oauth.google.userinfo(token=token)  # type: ignore

        # print("User Info from Google:", user_info)  # Debugging line to inspect user_info

        result:User = await get_or_create_user(db_session=db_session, google_data=user_info)

        access_token =  create_access_token(data={"sub": result.id, "name": result.name, "email": result.email})

        return {"access_token": access_token, "token_type": "bearer"}